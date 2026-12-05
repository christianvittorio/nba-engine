"""Live shadow outputs from fitted event/availability evidence.
Read only committed model artifacts, never fit or use same-day game outcomes.
"""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
from collections import defaultdict
import numpy as np
import pandas as pd
from GPT_ENGINE_V2.learning import ROOT,sigmoid,logit,identifier
from GPT_ENGINE_V2.event_model import RATE_NAMES,PRIOR,rates,simulate_pair
from gpt_engine.v2.contracts import utc,iso
PROJECT=ROOT/"GPT_ENGINE_V2"
def artifact(name):
    paths=sorted((PROJECT/"Models/Evidence").glob("*/*/"+name),reverse=True)
    return (json.loads(paths[0].read_text()),paths[0]) if paths else (None,None)
def event_shadow(con,g):
    m,p=artifact("event-model.json")
    if not m:return None
    now=datetime.now(timezone.utc)
    if now>=utc(g["tip_utc"]):return None
    def vec(tid,opponent,home):
        q="""SELECT g.game_id,g.game_date_eastern,s.stats_json,o.stats_json
          FROM games g JOIN team_game_stats s ON g.game_id=s.game_id
          JOIN team_game_stats o ON g.game_id=o.game_id AND o.team_id<>s.team_id
          WHERE g.status='final' AND g.game_type='regular_season' AND g.game_date_eastern<?
          AND s.team_id=? AND s.source_id='nba_stats_archive' AND o.source_id='nba_stats_archive'
          ORDER BY g.game_date_eastern DESC,g.game_id DESC LIMIT 20"""
        own=con.execute(q,(g["game_date_eastern"],tid)).fetchall()
        opp=con.execute(q,(g["game_date_eastern"],opponent)).fetchall()
        if len(own)<10 or len(opp)<10:raise ValueError("Insufficient prior games")
        def mean_rate(rows,index):
            frame=pd.DataFrame([json.loads(r[index]) for r in rows])
            v=rates(frame)[list(RATE_NAMES)].mean().to_numpy(float)
            return np.where(np.isfinite(v),v,PRIOR)
        return np.r_[mean_rate(own,2),mean_rate(opp,3),0 if g["neutral_site"] else (1 if home else -1)]
    X=np.stack([vec(g["home_team_id"],g["away_team_id"],True),vec(g["away_team_id"],g["home_team_id"],False)])
    pred=X@np.asarray(m["coefficients"]).T+np.asarray(m["intercept"])
    seed=int(hashlib.sha256(g["game_id"].encode()).hexdigest()[:8],16)
    raw,score=simulate_pair(pred,np.asarray(m["residuals"]),seed,10000)
    cp=float(sigmoid(m["calibration"]["a"]*logit(raw)+m["calibration"]["b"]))
    return {"status":"SHADOW_ONLY","model_version":m["version"],"model_path":str(p.relative_to(ROOT)),"model_sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"feature_cutoff_utc":iso(now),"trials":10000,"predicted_rates":pred.tolist(),"raw_p_home":raw,"home_win_probability":cp,"expected_home_score":float(score[0]),"expected_away_score":float(score[1]),"note":"Fitted team box-score event rates, separate from possession simulation; no confirmed lineups or player-level probability calibration."}
def injury_shadow(con,g,doc):
    m,p=artifact("injury-model.json")
    if not m:return None
    observed=[]
    for a in doc.get("availability_reports",[]):
        if a.get("source_id")!="nba_official_injury_report":continue
        status=str(a.get("provider_status","")).title()
        if status not in m["by_status"]:continue
        pid=a["player_id"]
        q="""SELECT s.team_id,s.stats_json FROM player_game_stats s JOIN games g USING(game_id)
         WHERE s.player_id=? AND g.game_date_eastern<? AND g.status='final' AND g.game_type='regular_season'
         AND s.source_id='nba_stats_archive' ORDER BY g.game_date_eastern DESC,g.game_id DESC LIMIT 10"""
        hist=con.execute(q,(pid,g["game_date_eastern"])).fetchall()
        if not hist or hist[0][0] not in (g["home_team_id"],g["away_team_id"]):continue
        tid=hist[0][0];values=[json.loads(r[1]) for r in hist if r[0]==tid]
        mins=[float(v["min"]) for v in values if v.get("min") is not None and float(v["min"])>0]
        if len(mins)<3:continue
        r=m["by_status"][status];mean=float(np.mean(mins))
        observed.append({"player_id":pid,"team_id":tid,"status":status,"report_utc":a["report_utc"],"prior_played_minutes":mean,"training_n":r["training_n"],"historical_play_probability":r["play_probability"],"expected_minutes_research":mean*r["play_probability"]*r["minute_ratio_if_played"]})
    return {"status":"SHADOW_ONLY","model_path":str(p.relative_to(ROOT)),"observed_players":observed,"note":"Status-conditioned minutes from historical official reports; no assumptions about unlisted players, no inferred confirmed starters, no automatic team-win adjustment."}
