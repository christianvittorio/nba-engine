"""Leakage-safe daily learning audit and NON-PROMOTED scoring-bias shadow.

Daily observations: immutable first-issue forecasts + sourced official final
scores with retrieval times. Every learning feature is before its evaluation
cutoff. Proposed correction never mutates frozen forecasts, win probabilities,
player props, or market eligibility. Continuous review != trained predictor.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from math import log
from pathlib import Path
import json
from statistics import mean
from zoneinfo import ZoneInfo

from .contracts import iso,utc
from .daily_publish import LEDGER
from .late_publish import LATE_LEDGER, read_late_ledger, _source_doc
from .market_run import read_frozen_forecasts
from .market_grade import _finals_index
from .research import ROOT,REPORTS

NEW_YORK=ZoneInfo("America/New_York")
VERSION="gpt-v2-online-learning-audit-0.1"
MIN_TRAIN=12
MIN_SHADOW_EVAL=10
SHRINKAGE_GAMES=40
MAX_TOTAL_ADJUSTMENT=8.0
PROMOTION_TOLERANCE=0.75


def audited_observations(docs:list[dict],finals:dict)->list[dict]:
    games=_finals_index(finals)
    observations=[]
    seen=set()
    for doc in docs:
        gid=doc["game_id"]
        if gid in seen:
            raise ValueError("Duplicate first-issue game")
        seen.add(gid)
        fin=games.get(gid)
        if fin is None:
            continue
        if iso(fin["tip_utc"])!=iso(doc["tip_utc"]):
            raise ValueError("Final/source tip mismatch: "+gid)
        cutoff=utc(doc["cutoff_utc"])
        actual_at=utc(fin["retrieved_at_utc"])
        if not (cutoff<utc(doc["tip_utc"])<actual_at):
            raise ValueError("Invalid pretip/final time order: "+gid)
        home=float(doc["result"]["expected_home_score"])
        away=float(doc["result"]["expected_away_score"])
        home_actual=int(fin["home_score"])
        away_actual=int(fin["away_score"])
        if home_actual==away_actual:
            raise ValueError("No NBA game ends tied")
        probability=float(doc["result"]["home_win_probability"])
        if not 0<=probability<=1:
            raise ValueError("Invalid frozen probability")
        truth=int(home_actual>away_actual)
        predicted_total=home+away
        actual_total=home_actual+away_actual
        player_err=[]
        predicted_players=doc["result"].get("player_statistics",{})
        for pid,actual in (fin.get("players") or {}).items():
            source=predicted_players.get(pid)
            if not isinstance(source,dict) or actual.get("status")!="played":
                continue
            minutes=actual.get("minutes")
            projected=source.get("minutes",{}).get("mean")
            if minutes is not None and projected is not None:
                player_err.append({
                    "player_id":pid,"projected_minutes":float(projected),
                    "actual_minutes":float(minutes),
                    "minutes_error":float(projected)-float(minutes),
                })
        observations.append({
            "game_id":gid,
            "date_eastern":doc["game_date_eastern"],
            "away_team_id":doc["away_team_id"],
            "home_team_id":doc["home_team_id"],
            "cutoff_utc":iso(doc["cutoff_utc"]),
            "tip_utc":iso(doc["tip_utc"]),
            "final_retrieved_utc":iso(fin["retrieved_at_utc"]),
            "prediction_id":doc["prediction_id"],
            "model_version":doc["model_version"],
            "predicted_home_score":home,
            "predicted_away_score":away,
            "actual_home_score":home_actual,
            "actual_away_score":away_actual,
            "predicted_total":predicted_total,
            "actual_total":actual_total,
            "total_residual_actual_minus_predicted":actual_total-predicted_total,
            "margin_error":(home-away)-(home_actual-away_actual),
            "home_win_probability":probability,
            "correct_winner":int((probability>=.5)==truth),
            "brier":(probability-truth)**2,
            "log_loss":-(truth*log(max(1e-9,probability))+
                         (1-truth)*log(max(1e-9,1-probability))),
            "quality_flags":doc.get("quality_flags",[]),
            "player_minutes_errors":player_err,
        })
    return sorted(observations,key=lambda r:(r["cutoff_utc"],r["game_id"]))


def training_asof(rows:list[dict],cutoff:str,*,exclude_game_id:str|None=None
                  )->list[dict]:
    """Actuals must have been RETRIEVED before cutoff, not merely played."""
    time=utc(cutoff)
    return [
        x for x in rows
        if x["game_id"]!=exclude_game_id
        and utc(x["final_retrieved_utc"])<=time
        and utc(x["cutoff_utc"])<time
        and utc(x["tip_utc"])<time
    ]


def bias_candidate(rows:list[dict])->dict:
    n=len(rows)
    residual=mean([x["total_residual_actual_minus_predicted"] for x in rows]
                  ) if rows else 0.0
    if n<MIN_TRAIN:
        return {"training_games":n,"raw_residual":round(residual,3),
                "applied_points":0.0,"eligible":False,
                "reason":"MINIMUM_12_VERIFIED_PRE_CUTOFF_FINALS"}
    # Shrink aggressively toward zero. Small noisy weeks must not
    # self-promote large retrospective corrections.
    correction=max(-MAX_TOTAL_ADJUSTMENT,min(
        MAX_TOTAL_ADJUSTMENT,residual*n/(n+SHRINKAGE_GAMES)
    ))
    return {"training_games":n,"raw_residual":round(residual,3),
            "applied_points":round(correction,3),"eligible":True,
            "reason":"SHRUNK_40_GAME_PRIOR_8_POINT_CAP"}


def walk_forward(rows:list[dict],*,asof_utc:str)->dict:
    """Prequential validation: candidate for each game was fit on earlier
    FINALS RECORDED BEFORE THAT GAME'S forecast cutoff. Never retro-fit.
    """
    eligible=[x for x in rows if utc(x["final_retrieved_utc"])<=utc(asof_utc)]
    examined=[]
    for row in eligible:
        training=training_asof(eligible,row["cutoff_utc"],
                              exclude_game_id=row["game_id"])
        fit=bias_candidate(training)
        if not fit["eligible"]:
            continue
        raw=abs(row["total_residual_actual_minus_predicted"])
        shifted=abs(row["total_residual_actual_minus_predicted"]-
                    fit["applied_points"])
        examined.append({
            "game_id":row["game_id"],"date_eastern":row["date_eastern"],
            "raw_total_abs_error":raw,
            "shadow_total_abs_error":shifted,
            "training_games":fit["training_games"]
        })
    raw_mae=mean([r["raw_total_abs_error"] for r in examined]) if examined else None
    cand_mae=mean([r["shadow_total_abs_error"] for r in examined]) if examined else None
    improve=(raw_mae-cand_mae) if raw_mae is not None else None
    by_day=defaultdict(list)
    for r in examined:
        by_day[r["date_eastern"]].append(
            r["raw_total_abs_error"]-r["shadow_total_abs_error"]
        )
    winning_days=sum(mean(v)>0 for v in by_day.values())
    gate=(len(examined)>=MIN_SHADOW_EVAL and len(by_day)>=2 and
          improve is not None and improve>=PROMOTION_TOLERANCE and
          winning_days>=2)
    return {
        "prequential_test_games":len(examined),
        "raw_total_mae":round(raw_mae,3) if raw_mae is not None else None,
        "candidate_total_mae":round(cand_mae,3) if cand_mae is not None else None,
        "mae_improvement":round(improve,3) if improve is not None else None,
        "winning_days":winning_days,
        "days_evaluated":len(by_day),
        "shadow_evidence_gate_passed":gate,
        "automatic_production_promotion":False,
        "note":("Candidate remains separate even after evidence gate; "
                "no bets or calibration guarantee."),
    }


def _summarize(rows:list[dict])->dict:
    total=len(rows)
    if not total:
        return {"games":0,"winner_accuracy":None,"total_mae":None,
                "signed_total_bias":None,"margin_mae":None,
                "home_win_brier":None,"home_win_log_loss":None,
                "minutes_mae":None,"player_minutes_with_actual":0}
    errs=[x["total_residual_actual_minus_predicted"] for x in rows]
    minutes=[abs(y["minutes_error"]) for x in rows
             for y in x["player_minutes_errors"]]
    return {
        "games":total,
        "winner_accuracy":round(mean(x["correct_winner"] for x in rows),4),
        "total_mae":round(mean(abs(v) for v in errs),3),
        "signed_total_bias":round(-mean(errs),3),
        "margin_mae":round(mean(abs(x["margin_error"]) for x in rows),3),
        "home_win_brier":round(mean(x["brier"] for x in rows),4),
        "home_win_log_loss":round(mean(x["log_loss"] for x in rows),4),
        "minutes_mae":round(mean(minutes),3) if minutes else None,
        "player_minutes_with_actual":len(minutes),
    }


def weekly_markdown(rows:list[dict],*,period_end:str,
                    asof_utc:str)->str:
    end=datetime.strptime(period_end,"%Y-%m-%d").date()
    start=(end-timedelta(days=6)).isoformat()
    week=[x for x in rows if start<=x["date_eastern"]<=period_end
          and utc(x["final_retrieved_utc"])<=utc(asof_utc)]
    stats=_summarize(week)
    last=walk_forward(rows,asof_utc=asof_utc)
    lines=[
        f"# NBA Engine — Rolling weekly forecast postmortem — {start} to {period_end} ET",
        "",
        f"**Generated (UTC):** {iso(asof_utc)}",
        "**Method:** original immutable first-issue forecasts only, "
        "joined by NBA game ID to independently sourced verified finals.",
        "**Missing results remain UNGRADED**, not losses or wins.",
        "**Status:** research / not statistically validated.",
        "",
        "## Weekly metrics",
        "",
        f"- **Graded games:** {stats['games']}.",
        f"- **Correct winners:** {sum(x['correct_winner'] for x in week)}"
        f"/{stats['games']} ({stats['winner_accuracy']:.1%})."
        if stats["games"] else "- **Correct winners:** no graded games.",
        f"- **Total MAE:** {stats['total_mae']} points; "
        f"**signed total bias (pred minus actual):** "
        f"{stats['signed_total_bias']} points.",
        f"- **Margin MAE:** {stats['margin_mae']} points.",
        f"- **Brier:** {stats['home_win_brier']}; "
        f"**log loss:** {stats['home_win_log_loss']}.",
        f"- **Actual minutes matched to earlier projected minutes:** "
        f"{stats['player_minutes_with_actual']}; "
        f"**minutes MAE:** {stats['minutes_mae']}.",
        "",
        "## Biggest forecast misses",
        "",
        "| Eastern date | Game ID | Favored winner confidence | Actual winner | "
        "Winner correct? | Pred total | Final total | Total error | "
        "Home margin error |",
        "|---|---|---:|---|---|---:|---:|---:|---:|",
    ]
    top=sorted(week,key=lambda r:(
        -abs(r["total_residual_actual_minus_predicted"]),
        r["game_id"]
    ))[:10]
    if not top:
        lines.append("| No verified settled forecasts in this period | — | — | — | — | — | — | — | — |")
    for r in top:
        confidence=max(r["home_win_probability"],1-r["home_win_probability"])
        winner=("home" if r["actual_home_score"]>r["actual_away_score"] else "away")
        lines.append(
            f"| {r['date_eastern']} | {r['game_id']} | {confidence:.1%} | "
            f"{winner} | {'YES' if r['correct_winner'] else 'NO'} | "
            f"{r['predicted_total']:.1f} | {r['actual_total']} | "
            f"{-r['total_residual_actual_minus_predicted']:+.1f} | "
            f"{r['margin_error']:+.1f} |"
        )
    lines += [
        "",
        "## Evidence-driven error diagnosis",
        "",
        "- Consistent positive total bias suggests inspecting the possession "
        "generator's pace, estimated shooting efficiency, free-throw trip "
        "rate, three-point mix and offensive-rebound chains. Which component "
        "caused each loss is NOT proven by final score alone.",
        "- Large player-minute MAE and unconfirmed-lineup flags indicate "
        "uncertain rotations; compare to a separate pretip late forecast "
        "before claiming an injury effect.",
        "- A one-point loss from a 70% favorite is a real error but "
        "does not by itself prove overconfidence. Use probability calibration.",
        "",
        "## Guarded online scoring-bias experiment",
        "",
        f"- **Walk-forward games meeting the 12-prior-final gate:** "
        f"{last['prequential_test_games']}.",
        f"- **Raw → shadow total MAE:** "
        f"{last['raw_total_mae']} → {last['candidate_total_mae']}.",
        f"- **Improvement in MAE:** {last['mae_improvement']}.",
        f"- **Positive dates:** {last['winning_days']}/{last['days_evaluated']}.",
        f"- **Evidence gate:** "
        f"{'PASSED (research only)' if last['shadow_evidence_gate_passed'] else 'NOT PASSED'}.",
        "- No automatic release of corrections, odds, player props or "
        "winner probabilities. Candidate evaluated strictly against games "
        "after each of its actual training-time cutoffs.",
        "",
        "## Data limitations",
        "",
        "- Archive can contain corrected historical game data, which does "
        "not establish the original retrieval time for every feature.",
        "- Game timestamps for original forecasts and first verified final "
        "retrievals are preserved; no hindsight revisions.",
        "- Missing injury/lineup source is not proof that everyone played.",
        "- No wagering or guaranteed accuracy.",
        "",
    ]
    return "\n".join(lines)


def shadow_markdown(docs:list[dict], rows:list[dict], *,
                    date_eastern:str,asof_utc:str,
                    late_by_game:dict[str,dict]|None=None)->str:
    late_by_game=late_by_game or {}
    fit=bias_candidate(training_asof(rows,asof_utc))
    validation=walk_forward(rows,asof_utc=asof_utc)
    lines=[
        f"# NBA Engine — Continuously learned scoring shadow — {date_eastern} ET",
        "",
        f"**Issued at:** {iso(asof_utc)}",
        "**RESEARCH SHADOW ONLY:** original forecasts and win probabilities "
        "are unchanged. No betting or staking recommendation.",
        "**Inputs:** original first-issue NBA model forecasts, "
        "source-verified final observations retrieved before issuance, "
        "and optional independent late pretip forecasts.",
        "",
        f"**Eligible prior verified games:** {fit['training_games']}; "
        f"raw historical residual (actual minus predicted): "
        f"{fit['raw_residual']:+.2f} total points.",
        f"**Shrunk, capped research correction:** "
        f"{fit['applied_points']:+.2f} combined points, "
        "split evenly between teams and NEVER used to change win probabilities.",
        f"**Prequential accuracy evidence:** "
        f"{validation['prequential_test_games']} validation games, "
        f"{validation['raw_total_mae']} raw total MAE versus "
        f"{validation['candidate_total_mae']} shadow total MAE.",
        f"**Auto-release gate:** "
        f"{'research test passed but still NOT PRODUCTION' if validation['shadow_evidence_gate_passed'] else 'not met; shadow remains experimental'}.",
        "",
        "| Matchup IDs (away @ home) | Prediction version | Tip UTC | "
        "Source cutoff UTC | Raw away–home | Shadow away–home | "
        "Raw / shadow combined total | Model home win P |",
        "|---|---|---|---|---|---|---|---:|",
    ]
    remaining=0
    future=0
    for d in sorted(docs,key=lambda x:(x["tip_utc"],x["game_id"])):
        if d["game_date_eastern"]!=date_eastern:
            continue
        if utc(d["tip_utc"])<=utc(asof_utc):
            remaining+=1
            continue
        future+=1
        source=d
        shadow=late_by_game.get(d["game_id"])
        if shadow is not None:
            if not (utc(d["cutoff_utc"])<utc(shadow["cutoff_utc"])
                    <=utc(asof_utc)<utc(shadow["tip_utc"])):
                raise ValueError("Invalid prospective late forecast source")
            source=shadow
        val=source["result"]
        a=float(val["expected_away_score"])
        h=float(val["expected_home_score"])
        pts=fit["applied_points"]
        lines.append(
            f"| {d['away_team_id']} @ {d['home_team_id']} | "
            f"{source['model_version']} | {d['tip_utc']} | "
            f"{source['cutoff_utc']} | {a:.1f}–{h:.1f} | "
            f"{a+pts/2:.1f}–{h+pts/2:.1f} | "
            f"{a+h:.1f} / {a+h+pts:.1f} | "
            f"{val['home_win_probability']:.1%} (UNCHANGED) |"
        )
    if not future:
        lines.append("| No still-untipped recorded game in this Eastern slate | — | — | — | — | — | — | — |")
    lines+=["",f"**Still-untipped original game forecasts:** {future}.",
            f"**Already tipped at this run:** {remaining}, not re-forecast.",
            "**Important:** Learned totals are NOT source-priced betting "
            "lines. Player projections, margin and win odds are not modified.",
            "The scoring adjustment must undergo larger prospective "
            "validation before any automatic promotion.",
            ""]
    return "\n".join(lines)


def run(*,ledger:Path,root:Path,finals_file:Path,report_dir:Path,
        dates:list[str],asof_utc:str,
        late_ledger:Path|None=None)->dict:
    data=json.loads(finals_file.read_text(encoding="utf-8"))
    early_docs=read_frozen_forecasts(ledger,root)
    rows=audited_observations(early_docs,data)
    historical=[r for r in rows if utc(r["final_retrieved_utc"])<=utc(asof_utc)]
    yesterday=(utc(asof_utc).astimezone(NEW_YORK).date()-
               timedelta(days=1)).isoformat()
    report_dir.mkdir(parents=True,exist_ok=True)
    weekly=report_dir/"weekly_latest.md"
    weekly.write_text(weekly_markdown(rows,period_end=yesterday,
                                     asof_utc=asof_utc),encoding="utf-8")
    extras={}
    if late_ledger and late_ledger.is_file():
        for x in read_late_ledger(late_ledger):
            if utc(x["cutoff_utc"])<=utc(asof_utc):
                extras[x["game_id"]]=_source_doc(x)
    shadow_files=[]
    for day in dates:
        name=report_dir/f"shadow_{day}.md"
        rendered=shadow_markdown(
            early_docs,historical,date_eastern=day,asof_utc=asof_utc,
            late_by_game=extras
        )
        niche_file=report_dir/f"niche_{day}.md"
        if niche_file.is_file():
            rendered+=(
                "\n## Verified historical niche and matchup streaks\n\n"
                +niche_file.read_text(encoding="utf-8")
            )
        else:
            rendered+=(
                "\n## Historical niche streaks\n\n"
                "No audited source-backed niche report available; "
                "never infer a winning run from the learned scoring correction.\n"
            )
        name.write_text(rendered,encoding="utf-8")
        shadow_files.append(str(name))
    return {
        "research_only":True,"auto_promoted":False,
        "weekly_report":str(weekly),
        "prospective_shadow_reports":shadow_files,
        "sourced_verified_finals":len(historical),
        "learning_validation":walk_forward(historical,asof_utc=asof_utc),
    }


def main(argv=None):
    p=argparse.ArgumentParser()
    p.add_argument("--forecast-ledger",required=True,type=Path)
    p.add_argument("--root",default=".",type=Path)
    p.add_argument("--finals",required=True,type=Path)
    p.add_argument("--report-dir",required=True,type=Path)
    p.add_argument("--late-ledger",type=Path)
    p.add_argument("--date",default="")
    args=p.parse_args(argv)
    at=iso(datetime.now(timezone.utc))
    d=datetime.now(NEW_YORK).date()
    dates=[datetime.strptime(args.date,"%Y-%m-%d").date().isoformat()
           ] if args.date else [(d+timedelta(days=k)).isoformat()
                                for k in (0,1)]
    print(json.dumps(run(
        ledger=args.forecast_ledger,root=args.root,
        finals_file=args.finals,report_dir=args.report_dir,
        dates=dates,asof_utc=at,late_ledger=args.late_ledger
    ),sort_keys=True),flush=True)


if __name__=="__main__":
    main()
