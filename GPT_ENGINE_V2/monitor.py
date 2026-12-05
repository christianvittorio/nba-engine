"""Daily, independent final-score observations and model promotion evidence.
No after-tip predictions, no retroactive edits, no single-week promotion.
"""
from pathlib import Path
from datetime import datetime,timedelta,timezone
from zoneinfo import ZoneInfo
import argparse,json,hashlib
from collections import defaultdict
import duckdb
import numpy as np
from gpt_engine.v2.contracts import utc,iso
from GPT_ENGINE_V2.learning import ROOT,MODEL,prob_metrics,bands
from data_foundation.build import season_url
PROJECT=ROOT/"GPT_ENGINE_V2"
MANILA=ZoneInfo("Asia/Manila")

def read_jsonl(p):
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()] if p.is_file() else []
def frozen(project):
    by={}
    for p in sorted((project/"Forecasts").glob("*/*.json")):
        d=json.loads(p.read_text())
        if utc(d["cutoff_utc"])>=utc(d["tip_utc"]):raise ValueError("After-tip archived forecast")
        gid=d["game_id"]
        if gid not in by or utc(d["cutoff_utc"])<utc(by[gid]["cutoff_utc"]):by[gid]=d
    return by
def fetch_finals(docs,now):
    years=sorted({int(d["game_date_eastern"][:4])+(int(d["game_date_eastern"][5:7])>=7) for d in docs.values()})
    out={}
    with duckdb.connect() as db:
        for year in years:
            s,t=season_url("schedule",year),season_url("team_game_logs",year)
            rows=db.execute("""SELECT s.game_id,s.start_time,s.home_team_id,s.away_team_id,h.pts,a.pts
            FROM read_parquet(?) s JOIN read_parquet(?) h ON s.game_id=h.game_id AND s.home_team_id=h.team_id
            JOIN read_parquet(?) a ON s.game_id=a.game_id AND s.away_team_id=a.team_id
            WHERE s.status='final' AND s.start_time<?""",[s,t,t,now]).fetchall()
            for gid,tip,hid,aid,h,a in rows:
                gid="game:nba:"+str(gid).zfill(10)
                if gid not in docs:continue
                d=docs[gid]
                if utc(tip)!=utc(d["tip_utc"]) or "team:nba:"+str(hid)!=d["home_team_id"] or "team:nba:"+str(aid)!=d["away_team_id"]:continue
                if h is None or a is None or int(h)==int(a):continue
                out[gid]={"game_id":gid,"tip_utc":iso(tip),"home_score":int(h),"away_score":int(a),"observed_at_utc":iso(now),"source":t}
    return out
def score(z,p):
    if not len(z):return {"games":0}
    y=np.asarray([r["y"] for r in z]);ps=np.asarray([r[p] for r in z])
    return {**prob_metrics(ps,y),"confidence_coverage":bands(ps,y)}
def paired_gate(rows):
    if len(rows)<200:return {"eligible":False,"reason":"Need >=200 paired prospectively settled games","games":len(rows)}
    y=np.asarray([r["y"] for r in rows]);a=np.clip(np.asarray([r["baseline"] for r in rows]),1e-6,1-1e-6);b=np.clip(np.asarray([r["candidate"] for r in rows]),1e-6,1-1e-6)
    d=(b-y)**2-(a-y)**2
    ll=-(y*np.log(b)+(1-y)*np.log1p(-b))+(y*np.log(a)+(1-y)*np.log1p(-a))
    by=defaultdict(list)
    for i,r in enumerate(rows):by[r["day"]].append(i)
    groups=list(by.values());rng=np.random.default_rng(41);diff=[]
    for _ in range(1000):
        idx=np.concatenate([groups[i] for i in rng.integers(0,len(groups),len(groups))])
        diff.append([d[idx].mean(),ll[idx].mean()])
    upper=np.quantile(diff,.95,axis=0)
    acc_a=float(np.mean((a>=.5)==y));acc_b=float(np.mean((b>=.5)==y))
    # All forecast rows retained for coverage; missing-data candidate rows
    # excluded from promotion with their count displayed.
    eligible=bool(len(groups)>=20 and upper[0]<0 and upper[1]<0 and acc_b>=acc_a)
    return {"eligible":eligible,"games":len(rows),"days":len(groups),"baseline_accuracy":acc_a,"candidate_accuracy":acc_b,"brier_delta":float(d.mean()),"logloss_delta":float(ll.mean()),"day_block_bootstrap_upper95":upper.tolist(),"reason":"Prospective paired evidence gate met" if eligible else "No conclusive prospective improvement"}
def run(project=PROJECT):
    now=datetime.now(timezone.utc);today=now.astimezone(MANILA).date().isoformat()
    docs=frozen(project);folder=project/"Monitoring";folder.mkdir(parents=True,exist_ok=True)
    ledger=folder/"final_observations.jsonl";prior=read_jsonl(ledger)
    finals={r["game_id"]:r for r in prior}
    new=fetch_finals(docs,now)
    with ledger.open("a",encoding="utf-8") as f:
        for gid,row in sorted(new.items()):
            old=finals.get(gid)
            if not old or (old["home_score"],old["away_score"])!=(row["home_score"],row["away_score"]):
                f.write(json.dumps(row,sort_keys=True)+"\n");finals[gid]=row
    baseline=[];paired=defaultdict(list);specialized=defaultdict(list);missing=0
    for gid,d in docs.items():
        f=finals.get(gid)
        if not f or utc(f["tip_utc"])!=utc(d["tip_utc"]):continue
        if utc(f["observed_at_utc"])<=utc(d["tip_utc"]):continue
        h,a=f["home_score"],f["away_score"]
        day=utc(d["tip_utc"]).astimezone(MANILA).date().isoformat()
        p=d["result"]["home_win_probability"];r={"game_id":gid,"day":day,"y":int(h>a),"baseline":p}
        baseline.append(r)
        r.update(total_error=d["result"]["expected_home_score"]+d["result"]["expected_away_score"]-h-a,margin_error=d["result"]["expected_home_score"]-d["result"]["expected_away_score"]-h+a)
        candidates=d.get("active_challengers") or ([d["team_ensemble_shadow"]] if d.get("team_ensemble_shadow") else [])
        seen=set()
        for c in candidates:
            if c["model_sha256"] in seen or c.get("missing_due_prior_games") or not utc(c["model_trained_at"])<=utc(c["feature_cutoff_utc"])<utc(d["tip_utc"]):continue
            seen.add(c["model_sha256"])
            paired[c["model_sha256"]].append({**r,"candidate":c["home_win_probability"],"total_error":c["expected_home_score"]+c["expected_away_score"]-h-a,"margin_error":c["expected_home_score"]-c["expected_away_score"]-h+a})
        if not seen:missing+=1
        for kind in ("advanced_stack_shadow","event_rate_shadow","player_rotation_shadow","lineup_strength_shadow"):
            c=d.get(kind)
            if not c or not c.get("feature_cutoff_utc") or utc(c["feature_cutoff_utc"])>=utc(d["tip_utc"]):continue
            p=c.get("home_win_probability",c.get("regulation_win_share_half_ties"))
            if p is None:continue
            key=kind+":"+c.get("model_sha256",c.get("version","unversioned"))
            specialized[key].append({**r,"candidate":p})
    week=[r for r in baseline if (datetime.fromisoformat(today).date()-timedelta(days=7)).isoformat()<=r["day"]<today]
    result={"issued_at_utc":iso(now),"forecast_count":len(docs),"settled":len(baseline),"ungraded":len(docs)-len(baseline),"baseline_all":score(baseline,"baseline"),"baseline_last7_completed_pht":score(week,"baseline"),"missing_or_stale_challenger":missing,"models":{}}
    for key,rows in paired.items():
        result["models"][key]={"baseline":score(rows,"baseline"),"challenger":score(rows,"candidate"),"gate":paired_gate(rows)}
    registry=project/"Models/champion.json"
    from GPT_ENGINE_V2.registry import active_paths
    active={hashlib.sha256(p.read_bytes()).hexdigest() for p in active_paths(project,now)}
    incumbent=json.loads(registry.read_text()) if registry.is_file() else {}
    incumbent_sha=incumbent.get("model_sha256")
    # Never silently switch a live model. Roll back to the original baseline
    # if a promoted candidate has convincingly deteriorated after promotion.
    if incumbent.get("status")=="PROMOTED_WINNER_ONLY":
        recent=[r for r in paired.get(incumbent_sha,[]) if r["day"]>utc(incumbent["promoted_at_utc"]).astimezone(MANILA).date().isoformat()]
        reverse=[{**r,"baseline":r["candidate"],"candidate":r["baseline"]} for r in recent]
        rollback=paired_gate(reverse)
        if rollback.get("eligible"):
            incumbent={**incumbent,"status":"ROLLED_BACK","rollback_at_utc":iso(now),"rollback_evidence":rollback}
            registry.write_text(json.dumps(incumbent,indent=2)+"\n")
    # First promotion only. Subsequent replacement needs a direct comparison
    # with the incumbent, not merely improvement against the old baseline.
    if not incumbent or incumbent.get("status")=="ROLLED_BACK":
        eligible=[(key,v["gate"]) for key,v in result["models"].items() if key in active and v["gate"].get("eligible") and key!=incumbent_sha]
        if eligible:
            key,gate=min(eligible,key=lambda x:x[1]["brier_delta"])
            registry.write_text(json.dumps({"status":"PROMOTED_WINNER_ONLY","model_sha256":key,"promoted_at_utc":iso(now),"validation":gate,"note":"Winner probability only; raw possession baseline retained."},indent=2)+"\n")
    result["active_candidate_hashes"]=sorted(active)
    result["specialized_shadow_models"]={k:{"baseline":score(v,"baseline"),"candidate":score(v,"candidate"),"note":"Research only; regulation-only probabilities are diagnostics, not final-game calibrated."} for k,v in specialized.items()}
    result["error_diagnosis"]={"baseline_total_bias":float(np.mean([r["total_error"] for r in baseline])) if baseline else None,"baseline_margin_mae":float(np.mean([abs(r["margin_error"]) for r in baseline])) if baseline else None,"candidate_score_errors":{k:{"total_bias":float(np.mean([r["total_error"] for r in z])),"margin_mae":float(np.mean([abs(r["margin_error"]) for r in z]))} for k,z in paired.items()}}
    dest=folder/"latest.json";dest.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    report=project/"Library/Model-Reviews"/today[:7]/(today+"-monitor.md")
    report.parent.mkdir(parents=True,exist_ok=True)
    # First daily audit is immutable; latest.json holds subsequent corrections.
    if not report.exists():
        report.write_text("# Prospective monitoring — "+today+" PHT\n\nAll recorded forecasts and source final observations, not a selective win list.\n\n```json\n"+json.dumps(result,indent=2,allow_nan=False)+"\n```\n",encoding="utf-8")
    print(json.dumps(result,allow_nan=False),flush=True)
    return result
def primary(candidate,project=PROJECT):
    p=project/"Models/champion.json"
    if not candidate or not p.is_file() or candidate.get("missing_due_prior_games"):return None
    r=json.loads(p.read_text())
    if r.get("status")!="PROMOTED_WINNER_ONLY" or r.get("model_sha256")!=candidate.get("model_sha256"):return None
    if utc(r["promoted_at_utc"])>utc(candidate["feature_cutoff_utc"]):return None
    if not r.get("validation",{}).get("eligible"):return None
    return {"version":candidate["version"],"home_win_probability":candidate["home_win_probability"],"promotion_evidence":r}
if __name__=="__main__":run()
