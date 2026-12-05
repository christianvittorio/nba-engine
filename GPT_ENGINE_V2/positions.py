"""Published exact five-position roles and per-stat opponent allowances.
Use strictly prior-date provider position snapshots; never split G into PG/SG.
Retrospective splits reuse today's observed roles; not historical as-of ranks.
"""
import argparse,json,sqlite3
from datetime import datetime,timezone
from zoneinfo import ZoneInfo
from collections import defaultdict
from pathlib import Path
import duckdb
from GPT_ENGINE_V2.learning import identifier
from gpt_engine.v2.alt_prop_research import _positions,_num
POSITIONS=("PG","SG","SF","PF","C","G","F")
STATS=("pts","ast","reb","fg3m","stl","blk","pra","pr","pa","ra")
BASE="https://basketball-data.billmill.org/nba/dunksandthrees"
def stat_value(row,stat):
    keys={"pra":("pts","reb","ast"),"pr":("pts","reb"),"pa":("pts","ast"),"ra":("reb","ast")}.get(stat,(stat,))
    values=[_num(row.get(k)) for k in keys]
    return None if any(v is None or v<0 for v in values) else sum(values)
def capture(con):
    now=datetime.now(timezone.utc);day=now.astimezone(ZoneInfo("America/New_York")).date()
    year=day.year+(day.month>=7);url=f"{BASE}/epm_daily/season={year}/data.parquet"
    with duckdb.connect() as d:
        rows=d.execute("""SELECT player_id,team_id,position,as_of_date FROM read_parquet(?)
          WHERE season_type='regular_season' AND as_of_date<? AND position IN ('PG','SG','SF','PF','C')
          QUALIFY as_of_date=max(as_of_date) OVER()""",[url,day]).fetchall()
    con.execute("CREATE TABLE IF NOT EXISTS gpt_v2_exact_positions(player_id TEXT,team_id TEXT,position TEXT,asof_date TEXT,retrieved_at TEXT,source TEXT,PRIMARY KEY(player_id,team_id,asof_date))")
    for pid,tid,pos,stamp in rows:
        con.execute("INSERT OR IGNORE INTO gpt_v2_exact_positions VALUES(?,?,?,?,?,?)",("player:nba:"+identifier(pid),"team:nba:"+identifier(tid),pos,str(stamp),now.isoformat(),url))
    con.commit()
    return {"source":url,"rows":len(rows),"snapshot_date":str(max(r[3] for r in rows)) if rows else None,"retrieved_at":now.isoformat(),"note":"Provider-assigned season roles; not actual matchup assignments or confirmed starters."}
def positions(con,season,day,now):
    observed=_positions(con,season)
    exists=con.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='gpt_v2_exact_positions'").fetchone()
    if not exists:return observed,{}
    metadata={}
    for pid,tid,pos,stamp,retrieved,source in con.execute("SELECT player_id,team_id,position,asof_date,retrieved_at,source FROM gpt_v2_exact_positions WHERE asof_date<? ORDER BY asof_date",(day,)):
        from gpt_engine.v2.contracts import utc
        if utc(retrieved)>now:continue
        if (datetime.fromisoformat(day).date()-datetime.fromisoformat(stamp).date()).days>3:continue
        observed[(pid,tid)]=pos;metadata[(pid,tid)]={"asof_date":stamp,"retrieved_at":retrieved,"source":source}
    return observed,metadata
def ranks(rows,positions,team_ids):
    aggregate=defaultdict(lambda:[0.,0.,set()])
    for row in rows:
        pos=positions.get((row["player_id"],row["team_id"]))
        if pos not in POSITIONS:continue
        for stat in STATS:
            value=stat_value(row["stats"],stat)
            if value is None:continue
            key=(row["opponent_id"],pos,stat)
            bucket=aggregate[key];bucket[0]+=value;bucket[1]+=row["min"];bucket[2].add(row["game_id"])
    out={};coverage={}
    for pos in POSITIONS:
        coverage[pos]={}
        for stat in STATS:
            entries=[(tid,aggregate[(tid,pos,stat)]) for tid in team_ids if (tid,pos,stat) in aggregate]
            valid=[(tid,48*x[0]/x[1],len(x[2])) for tid,x in entries if x[1]>=150 and len(x[2])>=10]
            coverage[pos][stat]={"teams":len(valid),"required":30}
            if len(team_ids)!=30 or len(valid)!=30:continue
            order=sorted(valid,key=lambda x:(-x[1],x[0]));least=sorted(valid,key=lambda x:(x[1],x[0]))
            least_rank={tid:i+1 for i,(tid,_,_) in enumerate(least)}
            for i,(tid,val,n) in enumerate(order):
                out[(tid,pos,stat)]={"rank_most_allowed":i+1,"rank_least_allowed":least_rank[tid],"allowed_per_48_group_minutes":val,"defense_games":n}
    return out,coverage
def main():
    p=argparse.ArgumentParser();p.add_argument("--db",type=Path,required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    try:
        with sqlite3.connect(a.db) as con:r=capture(con)
    except Exception as e:r={"rows":0,"error":type(e).__name__,"note":"Position provider unavailable; no exact roles invented."}
    a.output.write_text(json.dumps(r,indent=2));print(json.dumps(r),flush=True)
    return 0 if r.get("rows") else 1
if __name__=="__main__":raise SystemExit(main())
