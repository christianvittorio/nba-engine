"""Run source-backed integration smoke checks without publishing predictions.
Select a future Philippine slate, use disposable forecast files, emit only QA metrics.
Not a T-2h report and not prospective evaluation.
"""
from pathlib import Path
from datetime import datetime,timezone
from zoneinfo import ZoneInfo
import argparse,json,sqlite3,tempfile
from gpt_engine.v2 import research
from gpt_engine.v2.contracts import utc,iso
from GPT_ENGINE_V2.official_availability import official_asof,capture as injuries
from GPT_ENGINE_V2.positions import capture as roles
from GPT_ENGINE_V2.projected_lineups import capture as lineup_inputs,projected
from GPT_ENGINE_V2.registry import predict_active
from GPT_ENGINE_V2.live_evidence import event_shadow,injury_shadow
from GPT_ENGINE_V2.player_sim import shadow as player_shadow
from GPT_ENGINE_V2.lineup_strength import shadow as strength_shadow
from GPT_ENGINE_V2.dvp_history import capture as historical_dvp
from gpt_engine.v2.alt_prop_research import _history

def run(db):
    now=datetime.now(timezone.utc);manila=ZoneInfo("Asia/Manila")
    today=now.astimezone(manila).date()
    result={"checked_at":iso(now),"mode":"SOURCE_INTEGRATION_QA_ONLY","checks":{}}
    def check(name,fn):
        try:
            r=fn()
            result["checks"][name]={"status":"PASS" if r else "UNAVAILABLE","evidence":r}
            return r
        except Exception as e:
            result["checks"][name]={"status":"ERROR","type":type(e).__name__,"detail":str(e)[:300]}
            return None
    with sqlite3.connect(db) as con:
        con.row_factory=sqlite3.Row
        check("official_injury_adapter",lambda:injuries(con))
        check("exact_position_adapter",lambda:roles(con))
        check("projected_rotation_adapter",lambda:lineup_inputs(con))
        games=[dict(g) for g in con.execute("SELECT * FROM games WHERE status='scheduled' AND tip_utc IS NOT NULL ORDER BY tip_utc,game_id") if utc(g["tip_utc"]).astimezone(manila).date()>today]
        if not games:
            result["fixture_status"]="NO_FUTURE_LOCAL_SLATE";return result
        g=games[0];result["fixture_game_id"]=g["game_id"]
        def dvp():
            h,_=_history(con,g["season"],g["game_date_eastern"])
            _,_,audit=historical_dvp(con,g["season"],g["game_date_eastern"],h)
            return audit if audit["target_rank_count"] else None
        check("historical_dvp",dvp)
    with tempfile.TemporaryDirectory() as tmp:
        research.REPORTS=Path(tmp);research.asof_availability=official_asof
        def baseline():
            research.run_day(str(db),g["game_date_eastern"],n=100,only_game_ids={g["game_id"]})
            paths=list(Path(tmp).glob("*.json"))
            if len(paths)!=1:return None
            return json.loads(paths[0].read_text())
        doc=baseline()
        result["checks"]["possession_simulator"]={"status":"PASS" if doc else "UNAVAILABLE","evidence":{"forecast_files":int(bool(doc)),"trials":100}}
        if not doc:return result
        with sqlite3.connect(db) as con:
            con.row_factory=sqlite3.Row
            values=check("active_team_candidates",lambda:{"count":len(predict_active(con,g)[0])})
            event=event_shadow(con,g)
            result["checks"]["fitted_event_model"]={"status":"PASS" if event else "UNAVAILABLE","evidence":{"artifact_present":bool(event)}}
            if event:doc["event_rate_shadow"]=event
            check("projected_lineups",lambda:{"teams":len(projected(con,g,doc))})
            check("injury_minutes",lambda:{"observed_players":len((injury_shadow(con,g,doc) or {}).get("observed_players",[]))})
            def player():
                r=player_shadow(con,g,doc)
                return {"trials":r["trials"],"players":len(r["players"])} if r else None
            check("player_rotation_simulation",player)
            def strength():
                return {"computed":True} if strength_shadow(con,g,doc) else None
            check("lineup_strength",strength)
            def advanced():
                from GPT_ENGINE_V2.advanced import shadow
                return {"computed":True} if shadow(con,g) else None
            check("advanced_stack",advanced)
    return result
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--db",type=Path,required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    r=run(a.db)
    a.output.write_text(json.dumps(r,indent=2,default=str),encoding="utf-8");print(json.dumps(r,default=str),flush=True)
