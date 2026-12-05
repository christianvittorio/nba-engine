"""Import timestamped official NBA report rows from the public stats archive.
Never infer that a player absent from the report is available or starting.
"""
from datetime import datetime, timedelta, timezone
import argparse
import hashlib
import json
from pathlib import Path
import sqlite3
from zoneinfo import ZoneInfo
import duckdb
from gpt_engine.v2.contracts import iso,utc
from gpt_engine.v2.warehouse import register_source,asof_availability
from GPT_ENGINE_V2.learning import identifier

SOURCE="nba_official_injury_report"
BASE="https://basketball-data.billmill.org/nba/stats"
MANILA=ZoneInfo("Asia/Manila")
STATUS={"out":"out","doubtful":"doubtful","questionable":"questionable","probable":"probable","available":"confirmed_available"}

def import_rows(con,rows,games,retrieved):
    # Latest report version for the game, not latest individual listing
    # across a sequence of reports (a player could have been removed).
    grouped={}
    for row in rows:
        gid="game:nba:"+identifier(row["game_id"]).zfill(10)
        g=games.get(gid)
        if not g: continue
        stamp=iso(row["report_time"])
        if not utc(stamp)<=utc(retrieved)<utc(g["tip_utc"]):continue
        if utc(retrieved)-utc(stamp)>timedelta(hours=12):continue
        prev=grouped.get(gid)
        if prev is None or stamp>prev[0]:grouped[gid]=(stamp,[row])
        elif stamp==prev[0]:prev[1].append(row)
    register_source(con,SOURCE,"NBA official injury reports via NBA stats archive",BASE+"/injury_report")
    imported=0;missing=0
    for gid,(stamp,items) in grouped.items():
        game=games[gid]
        for row in items:
            player="player:nba:"+identifier(row["player_id"])
            team="team:nba:"+identifier(row["team_id"])
            status=STATUS.get(str(row["status"]).lower())
            if team not in (game["home_team_id"],game["away_team_id"]) or not status or not con.execute("SELECT 1 FROM players WHERE player_id=?",(player,)).fetchone():
                missing+=1;continue
            rid="official:"+hashlib.sha256(json.dumps([gid,player,stamp,status]).encode()).hexdigest()[:32]
            con.execute("INSERT OR IGNORE INTO availability_reports(report_id,game_id,player_id,provider_status,normalized_status,is_confirmed,report_utc,source_id,source_timestamp,retrieved_at_utc,quality_flags_json) VALUES(?,?,?,?,?,?,?,?,?,?,?)",(rid,gid,player,str(row["status"]),status,int(status=="confirmed_available"),stamp,SOURCE,stamp,retrieved,json.dumps(["official_report_via_archive","not_confirmed_starting_lineup","team:"+team])))
            imported+=1
    con.commit()
    return {"rows":imported,"unresolved":missing,"game_reports":{gid:stamp for gid,(stamp,_) in grouped.items()},"retrieved_at":retrieved,"source":SOURCE,"coverage_limit":"Archive may be delayed; absence of rows is not proof of player availability or a team's submission."}

def capture(con,target_day=None):
    con.row_factory=sqlite3.Row
    now=datetime.now(timezone.utc)
    day=datetime.fromisoformat(target_day).date() if target_day else now.astimezone(MANILA).date()
    games={g["game_id"]:dict(g) for g in con.execute("SELECT * FROM games WHERE status='scheduled' AND tip_utc IS NOT NULL") if utc(g["tip_utc"])>now and utc(g["tip_utc"]).astimezone(MANILA).date()==day}
    rows=[]
    with duckdb.connect() as db:
        for season in sorted({g["season"] for g in games.values()}):
            ids=[identifier(gid).zfill(10) for gid,g in games.items() if g["season"]==season]
            url=f"{BASE}/injury_report/season={season}/data.parquet"
            d=db.execute("SELECT game_id, team_id, player_id, report_time, status FROM read_parquet(?) WHERE lpad(CAST(game_id AS VARCHAR),10,'0') IN (SELECT unnest(?)) AND report_time <= ?",[url,ids,now]).df()
            rows.extend(d.to_dict("records"))
    return import_rows(con,rows,games,iso(datetime.now(timezone.utc)))

def official_asof(con,game_id,cutoff):
    # Prioritize explicit official listed status over an unofficial unknown
    # (or same/older unofficial status). A newer explicit status is visible.
    result={r["player_id"]:r for r in asof_availability(con,game_id,cutoff)}
    rows=con.execute("SELECT player_id,normalized_status,provider_status,report_utc,source_id,source_timestamp,retrieved_at_utc,quality_flags_json FROM availability_reports WHERE game_id=? AND source_id=? AND report_utc<=? AND retrieved_at_utc<=? ORDER BY report_utc DESC",(game_id,SOURCE,cutoff,cutoff)).fetchall()
    if rows:
        latest=rows[0]["report_utc"]
        if utc(cutoff)-utc(latest)<=timedelta(hours=12):
            for row in rows:
                if row["report_utc"]!=latest:continue
                r=dict(row);old=result.get(r["player_id"])
                if not old or old["normalized_status"]=="unknown" or utc(old["report_utc"])<=utc(r["report_utc"]):
                    result[r["player_id"]]=r
    return list(result.values())

def main():
    p=argparse.ArgumentParser();p.add_argument("--db",type=Path,required=True);p.add_argument("--output",type=Path,required=True);p.add_argument('--target-day');a=p.parse_args()
    try:
        with sqlite3.connect(a.db) as con:report=capture(con,a.target_day)
    except Exception as ex:
        report={"source":SOURCE,"rows":0,"error":type(ex).__name__,"coverage_limit":"Source unavailable; no injuries or active statuses fabricated."}
        print(json.dumps(report),flush=True)
        a.output.write_text(json.dumps(report,indent=2))
        return 1
    a.output.write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True);return 0
if __name__=="__main__":raise SystemExit(main())
