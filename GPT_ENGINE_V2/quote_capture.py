"""Optional explicitly authorized licensed market observation adapter.
No paid requests unless the repository owner enables the feature.
Only exact provider names mapped to observed roster IDs; no price invention.
"""
import os,json,sqlite3,argparse
from collections import defaultdict
from datetime import datetime,timezone
from zoneinfo import ZoneInfo
from pathlib import Path
from gpt_engine.v2.contracts import iso,utc
from gpt_engine.v2.odds_ingest import fetch_live_odds,normalize_provider_events,append_odds_ledger,PROPS
from gpt_engine.v2.odds_map import map_provider_events

def capture(con,ledger,target_day=None):
    if os.environ.get("GPT_V2_ENABLE_LICENSED_PROPS")!="true" or not os.environ.get("THE_ODDS_API_KEY"):
        return {"status":"NOT_CONFIGURED","quotes":0,"reason":"Licensed source not explicitly enabled/configured. No paid requests made."}
    exists=con.execute("SELECT 1 FROM sqlite_master WHERE name='gpt_v2_lineup_priors'").fetchone()
    if not exists:return {"status":"ROSTER_SOURCE_UNAVAILABLE","quotes":0}
    now=datetime.now(timezone.utc);day=datetime.fromisoformat(target_day).date() if target_day else now.astimezone(ZoneInfo("Asia/Manila")).date()
    games={r["game_id"]:dict(r) for r in con.execute("SELECT * FROM games WHERE status='scheduled' AND tip_utc IS NOT NULL") if utc(r["tip_utc"])>now and utc(r["tip_utc"]).astimezone(ZoneInfo("Asia/Manila")).date()==day}
    if not games:return {"status":"NO_ELIGIBLE_GAMES","quotes":0}
    base=fetch_live_odds(markets=("h2h",))
    mapped=map_provider_events(base,con)
    quotes=[];skipped=[];requests=0
    for event_id,match in mapped["events"].items():
        g=games.get(match["game_id"])
        if not g:continue
        names=defaultdict(set)
        for tid in (g["home_team_id"],g["away_team_id"]):
            rows=con.execute("""SELECT r.player_id,p.canonical_name,r.asof_date FROM gpt_v2_lineup_priors r
              JOIN players p USING(player_id) WHERE r.team_id=? AND r.asof_date<?
              ORDER BY r.asof_date DESC""",(tid,g["game_date_eastern"])).fetchall()
            if not rows:continue
            latest=rows[0][2]
            if (datetime.fromisoformat(g["game_date_eastern"]).date()-datetime.fromisoformat(latest).date()).days>3:continue
            for pid,name,stamp in rows:
                if stamp==latest and name:names[name].add(pid)
        match["players"]={k:next(iter(v)) for k,v in names.items() if len(v)==1}
        if not match["players"]:continue
        try:
            data=fetch_live_odds(event_id=event_id,markets=tuple(PROPS))
            requests+=1
            result=normalize_provider_events(data,{"events":{event_id:match}},retrieved_at_utc=iso(datetime.now(timezone.utc)))
            quotes.extend(result["quotes"]);skipped.extend(result["skipped"])
        except Exception as ex:
            skipped.append({"game_id":g["game_id"],"reason":type(ex).__name__})
    saved=append_odds_ledger(ledger,quotes)
    return {"status":"OBSERVED","quotes":len(quotes),"events_requested":requests,"skipped_count":len(skipped),"ledger":saved,"note":"Original exact provider observations only; redistribution requires permission. Not wagering."}
def main():
    p=argparse.ArgumentParser();p.add_argument("--db",type=Path,required=True);p.add_argument("--ledger",type=Path,required=True);p.add_argument("--output",type=Path,required=True);p.add_argument('--target-day');a=p.parse_args()
    try:
        with sqlite3.connect(a.db) as con:
            con.row_factory=sqlite3.Row;r=capture(con,a.ledger,a.target_day)
    except Exception as e:r={"status":"SOURCE_ERROR","quotes":0,"error":type(e).__name__}
    a.output.write_text(json.dumps(r,indent=2));print(json.dumps(r),flush=True)
if __name__=="__main__":main()
