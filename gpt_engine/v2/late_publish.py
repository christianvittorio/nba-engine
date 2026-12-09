"""Append-only SECOND pretip forecast for late lineup-sensitive checks.

This is a separate model version and separate ledger. It never replaces the
first-issue pregame prediction, and late forecasts are made only 15m–4h
BEFORE scheduled tip. No retrospective predictions or betting automation.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timedelta
import json
from pathlib import Path

from .contracts import iso, utc
from .daily_publish import LEDGER, NEW_YORK, read_ledger, _load_saved_details
from .research import ROOT, REPORTS, LATE_VERSION, run_day

LATE_LEDGER=ROOT/"gpt_engine"/"v2"/"artifacts"/f"late_forecast_log_{LATE_VERSION}.jsonl"
VERSION="gpt-v2-late-report-0.1"


def read_late_ledger(path:Path=LATE_LEDGER)->list[dict]:
    if not path.is_file():
        return []
    entries=[]
    seen=set()
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        row=json.loads(line)
        if row["model_version"]!=LATE_VERSION:
            raise ValueError("Late ledger cannot mix model versions")
        if utc(row["cutoff_utc"])>=utc(row["tip_utc"]):
            raise ValueError("Late forecast issued at or after tip")
        key=row["game_id"]
        if key in seen:
            raise ValueError("Late forecast already recorded for game "+key)
        seen.add(key)
        entries.append(row)
    return entries


def _source_doc(row:dict)->dict:
    file=ROOT/row["file"]
    if not file.is_file():
        raise FileNotFoundError("Missing immutable late forecast file: "+str(file))
    doc=json.loads(file.read_text(encoding="utf-8"))
    for field in ("game_id","cutoff_utc","tip_utc","prediction_id","model_version"):
        if doc[field]!=row[field]:
            raise ValueError("Late ledger and saved forecast disagree: "+field)
    if doc["forecast_stage"]!="late":
        raise ValueError("Incorrect stage for late forecast")
    return doc


def publish_late(db_path:str, dates:list[str], *,
                 simulations:int=1000, seed:int=20261121,
                 early_ledger:Path=LEDGER,
                 late_ledger:Path=LATE_LEDGER,
                 report_folder:Path=REPORTS)->dict:
    if simulations<50 or simulations>10000:
        raise ValueError("Simulation count must be 50–10000")
    original=read_ledger(early_ledger)
    first={x["game_id"]:x for x in original}
    saved=read_late_ledger(late_ledger)
    done={x["game_id"] for x in saved}
    reports=[]
    for day in dates:
        # A *late* prediction MUST reference an earlier issued original.
        allowed={x["game_id"] for x in original
                 if x["game_date_eastern"]==day}
        before=set(done)
        added=run_day(
            db_path,day,n=simulations,seed=seed,stage="late",
            only_game_ids=allowed,skip_game_ids=done
        ) if allowed else []
        fresh=[]
        for result in added:
            gid=result["game_id"]
            if gid not in allowed or gid in before:
                raise ValueError("No early reference or duplicated late prediction")
            filename=report_folder/(
                "late_"+day+"_"+gid.replace(":","-")+".json"
            )
            doc=json.loads(filename.read_text(encoding="utf-8"))
            if doc["model_version"]!=LATE_VERSION or doc["forecast_stage"]!="late":
                raise ValueError("Unexpected late source model")
            parent=first[gid]
            if utc(parent["cutoff_utc"])>=utc(doc["cutoff_utc"]):
                raise ValueError("Late forecast cutoff must follow original")
            if utc(doc["cutoff_utc"])>=utc(doc["tip_utc"]):
                raise ValueError("Late forecast must precede tip")
            item={
                "game_id":gid,
                "game_date_eastern":day,
                "tip_utc":doc["tip_utc"],
                "cutoff_utc":doc["cutoff_utc"],
                "model_version":LATE_VERSION,
                "prediction_id":doc["prediction_id"],
                "file":str(filename.relative_to(ROOT)),
                "parent_prediction_id":parent["prediction_id"],
                "parent_cutoff_utc":parent["cutoff_utc"],
                "simulation_count":int(doc["result"]["simulation_count"]),
            }
            fresh.append(item)
            done.add(gid)
        if fresh:
            late_ledger.parent.mkdir(parents=True,exist_ok=True)
            with late_ledger.open("a",encoding="utf-8") as fp:
                for row in fresh:
                    fp.write(json.dumps(row,sort_keys=True,allow_nan=False)+"\n")
            saved+=fresh

        rows=[x for x in saved if x["game_date_eastern"]==day]
        lines=[
            f"# NBA Engine — Late pretip forecast — {day} (US Eastern)",
            "",
            "**Status:** separately versioned **UNCALIBRATED / RESEARCH ONLY**.",
            "The first-issue forecast is never modified or backdated.",
            "**Timing:** 15 minutes to 4 hours before actual scheduled tip.",
            "**Availability:** most recent source data available before this "
            "forecast cutoff; starting lineups are NOT presumed confirmed.",
            f"**Issued late forecasts:** {len(rows)} of "
            f"{len(allowed)} eligible original forecasts.",
            "",
            "| Game | Original cutoff | Late cutoff | Original away–home | "
            "Late away–home | Home win original → late |",
            "|---|---|---|---:|---:|---|",
        ]
        if not rows:
            lines.append("| No eligible late forecast issued yet | — | — | — | — | — |")
        for row in sorted(rows,key=lambda x:(x["tip_utc"],x["game_id"])):
            doc=_source_doc(row)
            parent=_load_saved_details([first[row["game_id"]]])[0]
            p=parent["result"]
            v=doc["result"]
            lines.append(
                f"| {row['game_id']} | {row['parent_cutoff_utc']} | "
                f"{row['cutoff_utc']} | "
                f"{p['expected_away_score']:.1f}–{p['expected_home_score']:.1f} | "
                f"{v['expected_away_score']:.1f}–{v['expected_home_score']:.1f} | "
                f"{p['home_win_probability']:.1%} → "
                f"{v['home_win_probability']:.1%} |"
            )
            lines += [
                "",
                f"### {row['game_id']}",
                "",
                f"- First prediction: \`{row['parent_prediction_id']}\`.",
                f"- Late prediction: \`{row['prediction_id']}\`.",
                f"- Source confidence: "
                f"{', '.join(doc.get('quality_flags',[])[:8])}.",
            ]
            conditional=doc.get("conditional_out_scenarios",[])
            if conditional:
                for c in conditional:
                    lines += [
                        f"- **{c['label']}** (conditional only, NOT probability-weighted): "
                        f"home win {c['home_win_probability']:.1%}; "
                        f"away {c['expected_away_score']:.1f}, "
                        f"home {c['expected_home_score']:.1f}."
                    ]
            else:
                lines.append(
                    "- No eligible questionable/doubtful 5+ minute player "
                    "in this current sourced roster snapshot."
                )
        niche=report_folder/f"niche_{day}.md"
        lines += ["","## Source-backed niche and matchup streaks",""]
        if niche.is_file():
            lines += [
                line if not line.startswith("#") else "##"+line.lstrip("#")
                for line in niche.read_text(encoding="utf-8").splitlines()
            ]
        else:
            lines.append(
                "No audited niche file for this slate; historical "
                "conditions are not being fabricated."
            )
        lines += [
            "",
            "## Interpretation",
            "",
            "- This is a **second** forecast, not a correction to historical claims.",
            "- Scoring, winner confidence, and prop projections are "
            "experimental and require independent forward evaluation.",
            "- Conditional injury scenarios have no invented likelihood.",
            "- Only original verified observations can inform any comparison "
            "with sportsbook prices. Never backfill a pretip quote.",
            "- No betting or staking recommendations.",
            "",
        ]
        report_folder.mkdir(parents=True,exist_ok=True)
        target=report_folder/f"late_{day}.md"
        target.write_text("\n".join(lines),encoding="utf-8")
        reports.append({"date_eastern":day,"new_late_forecasts":len(fresh),
                        "total_late_forecasts":len(rows),"early_forecasts":len(allowed),
                        "markdown":str(target.relative_to(ROOT))})
    return {"research_only":True,"model_version":LATE_VERSION,
            "original_ledger_unchanged":True,"days":reports}


def main(argv=None):
    p=argparse.ArgumentParser()
    p.add_argument("--db",required=True)
    p.add_argument("--date",default="")
    p.add_argument("--n",type=int,default=1000)
    args=p.parse_args(argv)
    days=([datetime.strptime(args.date,"%Y-%m-%d").date().isoformat()]
          if args.date else
          [(datetime.now(NEW_YORK).date()+timedelta(days=i)).isoformat()
           for i in (0,1)])
    print(json.dumps(publish_late(args.db,days,simulations=args.n),
                     sort_keys=True),flush=True)


if __name__=="__main__":
    main()
