"""Predeclared, source-backed NBA niche records for every daily report.

Only corrected historical NBA game rows with Eastern game date STRICTLY
before the game being forecast are used. These are descriptive research,
NOT as-of-originally-captured data, independent betting edges or calibrated
probabilities. Never data-mine arbitrary winning cutoffs.

Predeclared niche conditions for each scheduled team:
- Current-season last five and true uninterrupted game win/loss streak
- Venue + scheduled rest bucket (0,1,2,3+ full days)
- Venue + result of immediately preceding game in same season
- Venue + relative rest advantage (more/equal/less than opponent)
- Head-to-head against this specific opponent (last five of three seasons)
- Current-season consecutive games scoring >=110 and allowing >=115

For conditional streaks, non-matching games are skipped. Exact recent
matching dates/results and the denominator are always rendered.
"""
from __future__ import annotations

import argparse
from datetime import datetime,timedelta,timezone
from pathlib import Path
import json

import pandas as pd

from .situational_streaks import (
    add_finished_game_context, rest_bucket, season_from_eastern_date
)
from .contracts import utc

VERSION="gpt-v2-niche-streaks-0.1"
LOOKBACK=3
MIN_REASONABLE=10


def _tid(team_id:str)->str:
    return str(team_id).split(":")[-1]


def missing_prior_finals(con, day: str, *, now_utc: str | None = None,
                         minimum_hours_past_tip: float = 4.0) -> dict[str,list[str]]:
    """Fail closed when sourced schedule has a finished-eligible game but
    no verified complete pair of team box scores.

    Otherwise yesterday's game vanishes from the history, so the apparent
    'exactly two rest days' is NOT today's real rest condition. This must
    be checked separately from a team's previous *recorded* final.
    """
    if minimum_hours_past_tip < 0:
        raise ValueError("minimum_hours_past_tip must be >=0")
    now=utc(now_utc) if now_utc else datetime.now(timezone.utc)
    season=season_from_eastern_date(day)
    sql=(
        "SELECT g.game_id,g.tip_utc,g.home_team_id,g.away_team_id,"
        "g.status,COUNT(DISTINCT t.team_id) FROM games g "
        "LEFT JOIN team_game_stats t ON t.game_id=g.game_id "
        "WHERE g.game_type='regular_season' AND g.season=? "
        "AND g.game_date_eastern<? AND g.tip_utc IS NOT NULL "
        "GROUP BY g.game_id,g.tip_utc,g.home_team_id,g.away_team_id,g.status"
    )
    missing={}
    for gid,tip,h,a,status,count in con.execute(sql,(season,day)):
        elapsed=(now-utc(tip)).total_seconds()/3600
        if elapsed<minimum_hours_past_tip:
            continue
        if status=="final" and count==2:
            continue
        for tid in (_tid(h),_tid(a)):
            missing.setdefault(tid,[]).append(str(gid))
    return {k:sorted(set(v)) for k,v in sorted(missing.items())}





def prepare(finished:pd.DataFrame)->pd.DataFrame:
    """Enrich existing source-backed final games without changing their rows."""
    if "true_rest_days" not in finished.columns:
        f=add_finished_game_context(finished)
    else:
        f=finished.copy()
    required={"game_id","team_id","season","game_date","venue",
              "venue_valid","rest_bucket","true_rest_days","won",
              "pts","opp_pts"}
    missing=required-set(f.columns)
    if missing:raise ValueError("Incomplete NBA historical context: "+str(missing))
    f=f.copy()
    f["team_id"]=f.team_id.astype(str)
    f["game_date"]=f.game_date.astype(str).str[:10]
    if f.duplicated(["game_id","team_id"]).any():
        raise ValueError("Duplicate NBA team-game observation")
    bygame=f[["game_id","team_id","true_rest_days"]]
    pair=bygame.merge(bygame,on="game_id",suffixes=("_self","_opp"))
    pair=pair[pair.team_id_self!=pair.team_id_opp]
    if len(pair)!=len(f):
        raise ValueError("Missing/duplicated opponent team for NBA final")
    pair=pair.rename(columns={
        "team_id_self":"team_id",
        "team_id_opp":"opponent_team_id",
        "true_rest_days_self":"my_rest",
        "true_rest_days_opp":"their_rest"
    })
    f=f.merge(pair[["game_id","team_id","opponent_team_id","their_rest"]],
              on=["game_id","team_id"],validate="one_to_one")
    # Relative rest on this PAST game; no roster or current-game future data.
    f["rest_edge"]=None
    valid=f.true_rest_days.notna()&f.their_rest.notna()
    f.loc[valid,"rest_edge"]=[
        "more" if a>b else "less" if a<b else "equal"
        for a,b in zip(f.loc[valid,"true_rest_days"],
                       f.loc[valid,"their_rest"])
    ]
    f=f.sort_values(["team_id","season","game_date","game_id"])
    f["previous_won"]=f.groupby(["team_id","season"],sort=False)["won"].shift(1)
    return f


def _current_rest(history:pd.DataFrame,target_day:str)->int|None:
    if history.empty:return None
    prev=datetime.strptime(str(history.iloc[-1].game_date),"%Y-%m-%d").date()
    target=datetime.strptime(target_day,"%Y-%m-%d").date()
    rest=(target-prev).days-1
    if rest<0:
        raise ValueError("Historical team game after scheduled current day")
    return rest


def _recent(records:pd.DataFrame,limit:int=3)->list[dict]:
    d=records.sort_values(["game_date","game_id"],ascending=False).head(limit)
    return [
        {"date_eastern":str(row.game_date),
         "result":"W" if int(row.won) else "L",
         "game_id":str(row.game_id)}
        for row in d.itertuples(index=False)
    ]


def _run(records:pd.DataFrame)->dict:
    d=records.sort_values(["game_date","game_id"])
    if d.empty:
        return {"result":None,"length":0}
    result=int(d.iloc[-1].won)
    n=0
    for outcome in reversed(d.won.astype(int).tolist()):
        if outcome!=result:break
        n+=1
    return {"result":"W" if result else "L","length":n}


def _record(rows:pd.DataFrame,definition:str,*,limit:int=3)->dict:
    n=int(len(rows))
    wins=int(rows.won.astype(int).sum()) if n else 0
    return {
        "definition":definition,
        "sample_games":n,"wins":wins,"losses":n-wins,
        "run":_run(rows),
        "recent_matches":_recent(rows,limit),
        "low_sample":n<MIN_REASONABLE,
        "calibrated_probability":None,
    }


def matchup_snapshot(source:pd.DataFrame,day:str,away_id:str,home_id:str)->dict:
    """Every condition uses only historical rows with dates < target game date."""
    datetime.strptime(day,"%Y-%m-%d")
    season=season_from_eastern_date(day)
    if _tid(away_id)==_tid(home_id):
        raise ValueError("A team cannot play itself")
    f=(prepare(source) if "previous_won" not in source.columns else source)
    prior=f[(f.game_date<day)&(f.season<=season)&
            (f.season>=season-LOOKBACK+1)].copy()
    teams={}
    ids=[(_tid(away_id),"away",_tid(home_id)),
         (_tid(home_id),"home",_tid(away_id))]
    rest={}
    for team_id,venue,opp in ids:
        current=prior[(prior.team_id==team_id)&
                      (prior.season==season)].sort_values(["game_date","game_id"])
        rest[team_id]=_current_rest(current,day)
    for team_id,venue,opp in ids:
        team=prior[prior.team_id==team_id].copy()
        current=team[team.season==season].sort_values(["game_date","game_id"])
        record_rest=rest_bucket(rest[team_id]) if rest[team_id] is not None else None
        recent5=current.tail(5)
        prev_won=int(current.iloc[-1].won) if not current.empty else None
        # Historical venue/rest cells have their own fixed definition;
        # the exact current 4+ days of rest belongs to the 3+ bucket.
        baseline=team[(team.venue_valid)&(team.venue==venue)]
        rest_history=baseline[baseline.rest_bucket==record_rest] if (
            record_rest is not None
        ) else baseline.iloc[0:0]
        prev_history=baseline[baseline.previous_won==prev_won] if (
            prev_won is not None
        ) else baseline.iloc[0:0]
        opp_rest=rest[opp]
        edge=None
        if rest[team_id] is not None and opp_rest is not None:
            edge=("more" if rest[team_id]>opp_rest else
                  "less" if rest[team_id]<opp_rest else "equal")
        edge_history=baseline[baseline.rest_edge==edge] if (
            edge is not None
        ) else baseline.iloc[0:0]
        h2h=team[team.opponent_team_id==opp]
        scoring={}
        for label,col,threshold in (("scored_110_plus","pts",110),
                                    ("allowed_115_plus","opp_pts",115)):
            flags=current[col].astype(float)>=threshold
            seq=0
            for found in reversed(flags.tolist()):
                if not found:break
                seq+=1
            scoring[label]={
                "last_five":int((recent5[col].astype(float)>=threshold).sum()),
                "sample_last_five":len(recent5),
                "consecutive_all_games":seq,
                "last_observed_eastern":(
                    str(current.iloc[-1].game_date) if not current.empty
                    else None),
            }
        teams[team_id]={
            "team_id":team_id,"venue":venue,
            "current_rest_days":rest[team_id],
            "opponent_rest_days":opp_rest,
            "overall_last_five":{"wins":int(recent5.won.sum()),
                                  "losses":len(recent5)-int(recent5.won.sum()),
                                  "sample_games":len(recent5)},
            "overall_uninterrupted_run":_run(current),
            "last_game_result":("W" if prev_won else "L")
                               if prev_won is not None else None,
            "venue_rest":_record(
                rest_history,
                f"{venue}, "+(
                    f"exactly {rest[team_id]} full rest day(s)"
                    if record_rest is not None and record_rest!="3+"
                    else "3+ full rest days"
                    if record_rest else "unknown rest"
                )),
            "venue_after_result":_record(
                prev_history,
                f"{venue} after previous game's "+
                ("win" if prev_won else "loss" if prev_won==0 else "unknown")
            ),
            "venue_rest_edge":_record(
                edge_history,
                f"{venue} with "+(
                    {"more":"more","less":"less","equal":"equal"}[edge]
                    +" rest than opponent"
                    if edge else "unknown opponent rest"
                )
            ),
            "head_to_head":_record(h2h,f"against today's opponent ({opp})"),
            "scoring_runs":scoring,
        }
    return {
        "version":VERSION,"asof_eastern_date":day,
        "game":{"away_team_id":_tid(away_id),"home_team_id":_tid(home_id)},
        "lookback_seasons":LOOKBACK,
        "included_seasons":[season-LOOKBACK+1,season],
        "team_niches":teams,
        "research_only":True,
        "point_in_time_note":(
            "Historical corrected archive; results restricted to prior "
            "Eastern dates, not proof of original acquisition time."
        ),
    }


def _format_record(result:dict)->str:
    sample=result["sample_games"]
    if not sample:return "no qualifying sourced historical games"
    run=result["run"]
    run_text=(f"{run['length']} consecutive "
              f"{'wins' if run['result']=='W' else 'losses'}"
              f" among MATCHING-condition games only") if run["length"] else "no run"
    dates=", ".join(f"{g['date_eastern']} ({g['result']})"
                    for g in result["recent_matches"])
    return (
        f"**{result['wins']}–{result['losses']}** ({sample} games"
        f"{'; SMALL SAMPLE' if result['low_sample'] else ''}); "
        f"{run_text}; latest matching results: {dates}"
    )


def render_snapshot(snapshot:dict,*,away_name:str|None=None,
                    home_name:str|None=None,
                    missing_prior:dict[str,list[str]]|None=None)->list[str]:
    """Short factual Markdown, shared by daily, shadow and late reports."""
    game=snapshot["game"]
    a,h=game["away_team_id"],game["home_team_id"]
    names={a:away_name or a,h:home_name or h}
    missing_prior=missing_prior or {}
    lines=[
        f"### {names[a]} @ {names[h]} — niche situational streaks",
        "",
        "All records use only prior Eastern game dates. **Matching-condition "
        "runs skip other games**; overall streaks never do.",
        "",
    ]
    if any(missing_prior.get(tid) for tid in (a,h)):
        lines+= [
            "**SOURCE FRESHNESS WARNING:** At least one previously scheduled "
            "game is 4+ hours past tip without its verified final two-team "
            "box score. Previous-result, real rest, and conditional-streak "
            "claims are WITHHELD for affected teams. Relative rest is "
            "WITHHELD for both teams until sources are complete.",
            "",
        ]
    for tid in (a,h):
        d=snapshot["team_niches"][tid]
        if missing_prior.get(tid):
            lines.extend([
                f"**{names[tid]} ({d['venue']})**",
                "",
                f"- **UNAVAILABLE — MISSING PRIOR FINALS:** "
                f"{len(missing_prior[tid])} previously scheduled "
                "completed-eligible game(s) have no verified full source "
                "box score. No last-five, real rest-day, or qualifying "
                "streak for this team is asserted.",
                "",
            ])
            continue
        last=d["overall_last_five"]
        run=d["overall_uninterrupted_run"]
        lines += [
            f"**{names[tid]} ({d['venue']})**",
            "",
            f"- **Last five overall:** {last['wins']}–{last['losses']} "
            f"({last['sample_games']} games); **true uninterrupted "
            f"streak:** {run['result'] or 'none'}{run['length'] or ''}.",
            f"- **Venue + full rest days** ({d['venue_rest']['definition']}): "
            +_format_record(d["venue_rest"])+".",
            f"- **Venue + previous game's result** "
            f"({d['venue_after_result']['definition']}): "
            +_format_record(d["venue_after_result"])+".",
            f"- **Venue + opponent rest comparison** "
            f"({d['venue_rest_edge']['definition']}): "
            +(_format_record(d["venue_rest_edge"])
              if not missing_prior.get(h if tid==a else a)
              else "WITHHELD: opponent has an unverified prior final; "
                   "the actual rest differential is unknown")+".",
            f"- **Head-to-head versus {names[h if tid==a else a]}:** "
            +_format_record(d["head_to_head"])+".",
        ]
        score=d["scoring_runs"]
        s=score["scored_110_plus"]; allowed=score["allowed_115_plus"]
        lines += [
            f"- **Scoring niche (overall games):** scored 110+ "
            f"in {s['last_five']}/{s['sample_last_five']} most recent; "
            f"currently {s['consecutive_all_games']} uninterrupted "
            "games at 110+; allowed 115+ in "
            f"{allowed['last_five']}/{allowed['sample_last_five']} most "
            f"recent, currently {allowed['consecutive_all_games']} "
            "uninterrupted games allowing 115+.",
            "",
        ]
    lines += [
        "**Limitations:** historical corrected archives, not proof of "
        "historical source timestamp; no game on or after the target "
        "Eastern date is counted. Conditions and thresholds are "
        "predeclared; small samples and multiple comparisons make these "
        "**descriptive patterns**, not calibrated win probabilities "
        "or verified sportsbook edges.",
        "",
    ]
    return lines


def render_daily_niches(source:pd.DataFrame, day:str,docs:list[dict],
                        team_names:dict[str,str]|None=None,
                        missing_prior:dict[str,list[str]]|None=None)->str:
    prepared=prepare(source)
    team_names=team_names or {}
    missing_prior=missing_prior or {}
    lines=[
        f"# NBA Engine — Niche situation and streaks — {day} (US Eastern)",
        "",
        "**Research-only:** factual pregame venue/rest/last-result/relative "
        "rest/head-to-head/scoring streaks, not calibrated predictions.",
        "",
    ]
    found=0
    for d in sorted(docs,key=lambda x:(x["tip_utc"],x["game_id"])):
        if d["game_date_eastern"]!=day:
            continue
        snapshot=matchup_snapshot(
            prepared,day,d["away_team_id"],d["home_team_id"]
        )
        lines.extend(render_snapshot(
            snapshot,
            away_name=team_names.get(d["away_team_id"]),
            home_name=team_names.get(d["home_team_id"]),
            missing_prior=missing_prior
        ))
        found+=1
    if not found:
        lines.append("No sourced first-issue game forecasts for this slate.")
    return "\n".join(lines)+"\n"


def main(argv=None):
    from .feature_ablation import load_teams
    from .daily_publish import read_ledger, _load_saved_details, REPORTS
    from .research import ROOT
    from .situational_streaks import add_finished_game_context
    import sqlite3
    p=argparse.ArgumentParser()
    p.add_argument("--db",type=Path,required=True)
    p.add_argument("--date",default="")
    p.add_argument("--report-dir",type=Path,default=REPORTS)
    args=p.parse_args(argv)
    days=([datetime.strptime(args.date,"%Y-%m-%d").date().isoformat()]
          if args.date else
          [(datetime.now().astimezone(__import__("zoneinfo").ZoneInfo(
              "America/New_York")).date()+timedelta(days=i)).isoformat()
           for i in (0,1)])
    ledger=read_ledger()
    con=sqlite3.connect(args.db)
    lookup={str(r[0]):str(r[1]) for r in con.execute(
        "SELECT team_id,current_name FROM teams")}
    missing={day:missing_prior_finals(con,day) for day in days}
    con.close()
    all_docs=_load_saved_details(ledger)
    for day in days:
        season=season_from_eastern_date(day)
        years=list(range(max(2020,season-LOOKBACK+1),season+1))
        source=add_finished_game_context(load_teams(years))
        md=render_daily_niches(source,day,all_docs,lookup,
                              missing_prior=missing[day])
        args.report_dir.mkdir(parents=True,exist_ok=True)
        dest=args.report_dir/f"niche_{day}.md"
        dest.write_text(md,encoding="utf-8")
        print(json.dumps({
            "date_eastern":day,"file":str(dest),"research_only":True,
            "teams_with_unverified_prior_finals":len(missing[day]),
            "niche_conditions":["venue_rest","venue_after_result",
                                "venue_rest_edge","head_to_head","scoring_runs"],
        },sort_keys=True))


if __name__=="__main__":
    main()
