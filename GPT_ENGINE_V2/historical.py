"""Build a source-audited historical warehouse, not a point-in-time archive."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,json
import duckdb
from data_foundation.build import season_url
CORE=("schedule","team_game_logs","player_game_logs")
OPTIONAL={"injury_report":2019,"player_game_status":2017,"game_rotations":2017}
def build(db,first,last):
    if db.exists():raise FileExistsError(db)
    db.parent.mkdir(parents=True,exist_ok=True)
    audit=[]
    with duckdb.connect(str(db)) as con:
        for year in range(first,last+1):
            season_audit={"season":year,"sources":{}}
            for dataset in CORE+tuple(k for k,v in OPTIONAL.items() if year>=v):
                url=season_url(dataset,year)
                table=f"{dataset}_{year}"
                try:
                    con.execute(f"CREATE TABLE {table} AS SELECT * FROM read_parquet(?)",[url])
                    n=con.execute(f"SELECT count(*) FROM {table}").fetchone()[0]
                    if not n: raise ValueError("Empty source")
                    season_audit["sources"][dataset]={"url":url,"rows":n,"status":"loaded"}
                except Exception as e:
                    if dataset in CORE:raise
                    season_audit["sources"][dataset]={"url":url,"status":"unavailable","error":type(e).__name__}
            t=f"team_game_logs_{year}";p=f"player_game_logs_{year}";s=f"schedule_{year}"
            regular="starts_with(lpad(CAST(game_id AS VARCHAR),10,'0'),'002')"
            games=con.execute(f"SELECT count(*) FROM (SELECT game_id FROM {t} WHERE {regular} GROUP BY game_id HAVING count(*)=2 AND count(DISTINCT team_id)=2)").fetchone()[0]
            total=con.execute(f"SELECT count(DISTINCT game_id) FROM {t} WHERE {regular}").fetchone()[0]
            if games!=total:raise ValueError(f"Unpaired team boxes {year}")
            expected={2020:1059,2021:1080}.get(year,1230)
            if year<last and total!=expected:raise ValueError(f"Regular season {year}: {total}/{expected}")
            orphan=con.execute(f"SELECT count(*) FROM {p} p LEFT JOIN {t} t ON p.game_id=t.game_id AND p.team_id=t.team_id WHERE starts_with(lpad(CAST(p.game_id AS VARCHAR),10,'0'),'002') AND t.game_id IS NULL").fetchone()[0]
            dup=con.execute(f"SELECT count(*) FROM (SELECT game_id,player_id FROM {p} WHERE {regular} GROUP BY ALL HAVING count(*)>1)").fetchone()[0]
            wrong=con.execute(f"SELECT count(*) FROM {t} WHERE {regular} AND (pts IS NULL OR pts<>2*fgm+fg3m+ftm)").fetchone()[0]
            missing=con.execute(f"SELECT count(DISTINCT t.game_id) FROM {t} t LEFT JOIN {s} s ON t.game_id=s.game_id WHERE starts_with(lpad(CAST(t.game_id AS VARCHAR),10,'0'),'002') AND (s.game_id IS NULL OR s.start_time IS NULL OR (t.team_id<>s.home_team_id AND t.team_id<>s.away_team_id))").fetchone()[0]
            if orphan or dup or wrong or missing:raise ValueError(f"Source reconciliation failed {year}: orphan={orphan}, duplicate={dup}, scores={wrong}, schedule={missing}")
            season_audit.update(regular_games=total,expected_full_season=expected,core_checks="passed",last_regular_date=str(con.execute(f"SELECT max(game_date) FROM {t} WHERE {regular}").fetchone()[0]))
            audit.append(season_audit);print(json.dumps(season_audit),flush=True)
        con.execute("CHECKPOINT")
    return {"retrieved_at_utc":datetime.now(timezone.utc).isoformat(),"season_count":len(audit),"regular_games":sum(x["regular_games"] for x in audit),"seasons":audit,"qualification":"Corrected historical archives; official report publication time is not evidence of our original capture. Optional source gaps remain explicit."}
def main():
    p=argparse.ArgumentParser();p.add_argument("--db",type=Path,required=True);p.add_argument("--first",type=int,required=True);p.add_argument("--last",type=int,required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    r=build(a.db,a.first,a.last);a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(r,indent=2),encoding="utf-8")
if __name__=="__main__":main()
