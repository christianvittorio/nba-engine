"""Chronological position-specific allowances.
Each historical role comes from a strictly earlier published daily role date.
Archive reconstruction does not prove original retrieval time.
"""
from collections import defaultdict
from datetime import datetime,timezone
from pathlib import Path
import argparse,json,sqlite3
import duckdb
from GPT_ENGINE_V2.positions import BASE,STATS,stat_value
from GPT_ENGINE_V2.learning import identifier
from gpt_engine.v2.alt_prop_research import _history
from gpt_engine.v2.contracts import iso

EXACT=("PG","SG","SF","PF","C")
def snapshots(rows,team_ids,target):
    by=defaultdict(list)
    for r in rows:by[r["day"]].append(r)
    buckets=defaultdict(lambda:[0.,0.,set()])
    day_ranks={};roles={}
    def ranks():
        result={}
        for pos in EXACT:
            for stat in STATS:
                valid=[]
                for t in team_ids:
                    x=buckets.get((t,pos,stat))
                    if x and x[1]>=150 and len(x[2])>=10:valid.append((t,48*x[0]/x[1]))
                if len(team_ids)!=30 or len(valid)!=30:continue
                # Competition ranks prevent arbitrary favorable designation
                # at a tied boundary; tied values share the same rank.
                for t,v in valid:
                    result[(t,pos,stat)]=(1+sum(w>v for _,w in valid),1+sum(w<v for _,w in valid))
        return result
    for day in sorted(set(by)|{target}):
        if day>target:break
        day_ranks[day]=ranks()
        for r in by[day]:
            pos=r.get("position")
            if pos not in EXACT:continue
            roles[(r["game_id"],r["player_id"])]=pos
            for stat in STATS:
                v=stat_value(r["stats"],stat)
                if v is None:continue
                x=buckets[(r["opponent_id"],pos,stat)]
                x[0]+=v;x[1]+=r["min"];x[2].add(r["game_id"])
    return day_ranks,roles
def capture(con,season,day,history):
    url=f"{BASE}/epm_daily/season={season}/data.parquet"
    with duckdb.connect() as db:
        src=db.execute("""SELECT player_id,team_id,position,as_of_date FROM read_parquet(?)
          WHERE season_type='regular_season' AND as_of_date<?""",[url,day]).fetchall()
    grouped=defaultdict(dict)
    for pid,tid,pos,stamp in src:
        key=("player:nba:"+identifier(pid),"team:nba:"+identifier(tid))
        grouped[key].setdefault(str(stamp)[:10],set()).add(str(pos))
    enriched=[]
    for r in history:
        obs=grouped.get((r["player_id"],r["team_id"]),{})
        before=[d for d in obs if d<r["day"]]
        if not before:continue
        d=max(before)
        if (datetime.fromisoformat(r["day"]).date()-datetime.fromisoformat(d).date()).days>7:continue
        if len(obs[d])!=1:continue
        pos=next(iter(obs[d]))
        if pos not in EXACT:continue
        enriched.append({**r,"position":pos})
    teams={r[0] for r in con.execute("SELECT team_id FROM teams")}
    ranks,roles=snapshots(enriched,teams,day)
    return ranks,roles,{"source":url,"retrieved_at":iso(datetime.now(timezone.utc)),"matched_player_games":len(enriched),"total_player_games":len(history),"ranked_days":sum(bool(v) for v in ranks.values()),"target_rank_count":len(ranks.get(day,{})),"definition":"Prior-date role and prior-game boxscores, per 48 role minutes; archive reconstruction, not original captured ranks."}
def main():
    p=argparse.ArgumentParser();p.add_argument("--db",type=Path,required=True);p.add_argument("--season",type=int,required=True);p.add_argument("--day",required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    with sqlite3.connect(a.db) as con:
        h,_=_history(con,a.season,a.day);ranks,roles,audit=capture(con,a.season,a.day,h)
    a.output.write_text(json.dumps(audit,indent=2));print(json.dumps(audit),flush=True)
if __name__=="__main__":main()
