"""Project starters from prior actual starts and prior roster snapshots.
Postgame actual starter labels are never read on or after target date.
"""
import argparse,json,sqlite3
from pathlib import Path
from datetime import datetime,timezone,timedelta
from zoneinfo import ZoneInfo
import duckdb
from GPT_ENGINE_V2.learning import identifier
from data_foundation.build import season_url
from gpt_engine.v2.contracts import utc,iso
def capture(con):
    now=datetime.now(timezone.utc);day=now.astimezone(ZoneInfo("America/New_York")).date()
    season=day.year+(day.month>=7)
    urls={k:season_url(k,season) for k in ("rosters_daily","player_game_status","player_game_logs","schedule")}
    with duckdb.connect() as db:
        q="""WITH roster AS(SELECT player_id,team_id,as_of_date FROM read_parquet(?) WHERE as_of_date<?
              QUALIFY as_of_date=max(as_of_date) OVER(PARTITION BY team_id)),
             recent AS(SELECT p.player_id,p.team_id,p.starter,p.played,g.game_date,
             CASE WHEN p.played THEN a.min ELSE 0 END AS min FROM read_parquet(?) p
             JOIN read_parquet(?) g ON p.game_id=g.game_id
             LEFT JOIN read_parquet(?) a ON p.game_id=a.game_id AND p.player_id=a.player_id AND p.team_id=a.team_id
             WHERE g.game_date<? AND starts_with(lpad(CAST(p.game_id AS VARCHAR),10,'0'),'002')
             QUALIFY row_number() OVER(PARTITION BY p.player_id,p.team_id ORDER BY g.game_date DESC)<=10)
             SELECT r.player_id,r.team_id,r.as_of_date,count(t.game_date),avg(CASE WHEN t.starter THEN 1.0 ELSE 0.0 END),avg(t.min)
             FROM roster r LEFT JOIN recent t ON r.player_id=t.player_id AND r.team_id=t.team_id GROUP BY ALL"""
        rows=db.execute(q,[urls["rosters_daily"],day,urls["player_game_status"],urls["schedule"],urls["player_game_logs"],day]).fetchall()
    con.execute("CREATE TABLE IF NOT EXISTS gpt_v2_lineup_priors(player_id TEXT,team_id TEXT,asof_date TEXT,n INT,start_rate REAL,minutes REAL,retrieved_at TEXT,PRIMARY KEY(player_id,team_id,asof_date))")
    for pid,tid,stamp,n,rate,minutes in rows:
        con.execute("INSERT OR IGNORE INTO gpt_v2_lineup_priors VALUES(?,?,?,?,?,?,?)",("player:nba:"+identifier(pid),"team:nba:"+identifier(tid),str(stamp),int(n),rate,minutes,iso(now)))
    con.commit();return {"players":len(rows),"source":urls,"retrieved_at":iso(now),"note":"Historical role priors only; not confirmed lineups."}
def projected(con,g,doc):
    from GPT_ENGINE_V2.live_lineups import lookup
    now=datetime.now(timezone.utc)
    result=lookup(con,g,doc,now)
    if not con.execute("SELECT 1 FROM sqlite_master WHERE name='gpt_v2_lineup_priors'").fetchone():return result
    known={a["player_id"]:a["normalized_status"] for a in doc.get("availability_reports",[])}
    for tid in (g["home_team_id"],g["away_team_id"]):
        if tid in result:
            # RotoWire's public page supplies the five expected starters. Its
            # full depth charts are subscriber-only for most clubs, so complete
            # the bench from our independently captured current NBA roster and
            # prior-date participation/minutes. Never use players outside that
            # current roster snapshot.
            line=result[tid]
            rs=con.execute(
                "SELECT player_id,asof_date,n,start_rate,minutes,retrieved_at "
                "FROM gpt_v2_lineup_priors WHERE team_id=? AND asof_date<=? "
                "ORDER BY asof_date DESC",
                (tid,g["game_date_eastern"]),
            ).fetchall()
            if not rs:continue
            latest=rs[0][1]
            if (datetime.fromisoformat(g["game_date_eastern"]).date()
                    - datetime.fromisoformat(latest).date()).days>3:
                continue
            rotation={p["player_id"]:dict(p) for p in line.get("rotation",[])}
            candidates=[]
            for pid,stamp,n,rate,minutes,retrieved in rs:
                if stamp!=latest or pid in rotation or n<3 or minutes is None:
                    continue
                status=known.get(pid,"unknown")
                if status in ("out","doubtful"):
                    continue
                if status in (None,"unknown"):
                    # Current-roster membership plus recent prior participation
                    # is a conditional rotation assumption, not a medical
                    # confirmation. Official Q/D/P designations remain intact.
                    status="expected_available"
                candidates.append({
                    "player_id":pid,"role":"rotation","availability":status,
                    "prior_start_rate":rate,"prior_minutes":minutes,"sample":n,
                })
            candidates.sort(key=lambda x:(-float(x["prior_minutes"] or 0),
                                          -float(x["prior_start_rate"] or 0),
                                          x["player_id"]))
            for player in candidates:
                if len(rotation)>=12:break
                rotation[player["player_id"]]=player
            line["rotation"]=list(rotation.values())
            line["rotation_source"]="current_nba_roster_plus_prior_participation"
            line["roster_asof"]=latest
            continue
        rs=con.execute("SELECT player_id,asof_date,n,start_rate,minutes,retrieved_at FROM gpt_v2_lineup_priors WHERE team_id=? AND asof_date<=? ORDER BY asof_date DESC",(tid,g["game_date_eastern"])).fetchall()
        if not rs:continue
        latest=rs[0][1];eligible=[]
        for pid,stamp,n,rate,min_,retrieved in rs:
            if stamp!=latest or n<3 or rate is None or min_ is None or not now-timedelta(minutes=90)<=utc(retrieved)<=now<utc(g["tip_utc"]):continue
            if (datetime.fromisoformat(g["game_date_eastern"]).date()-datetime.fromisoformat(stamp).date()).days>3:continue
            status=known.get(pid,"unknown")
            if status in ("out","doubtful"):continue
            eligible.append({"player_id":pid,"availability":status,"prior_start_rate":rate,"prior_minutes":min_,"sample":n})
        eligible.sort(key=lambda x:(-x["prior_start_rate"],-x["prior_minutes"],x["player_id"]))
        if len(eligible)>=5:result[tid]={"status":"PROJECTED_NOT_CONFIRMED","roster_asof":latest,"source":"historical_roster_and_start_rate","retrieved_at":rs[0][5],"players":eligible[:5]}
    return result
def main():
    p=argparse.ArgumentParser();p.add_argument("--db",type=Path,required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    try:
        with sqlite3.connect(a.db) as c:r=capture(c)
    except Exception as e:r={"players":0,"error":type(e).__name__}
    a.output.write_text(json.dumps(r,indent=2));print(json.dumps(r));return 0 if r.get("players") else 1
if __name__=="__main__":raise SystemExit(main())
