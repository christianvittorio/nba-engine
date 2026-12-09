"""Pregame player-strength ablation using strictly earlier roster and minute priors.
The rotation APM used for each season is fitted on earlier seasons only.
"""
from pathlib import Path
from datetime import datetime,timezone
from collections import defaultdict
import argparse,json,hashlib
import numpy as np
import pandas as pd
import duckdb
from sklearn.linear_model import LogisticRegression,Ridge
from sklearn.preprocessing import StandardScaler
from data_foundation.build import season_url
from GPT_ENGINE_V2.lineup_impact import load,fit
from GPT_ENGINE_V2.learning import ROOT,load_history,dataset,prob_metrics,logit,sigmoid,linear_export,linear_apply,History,db_history,by_day,identifier
from gpt_engine.v2.contracts import utc,iso
MODEL=ROOT/"GPT_ENGINE_V2/Models/lineup-strength.json"
# Transparent scenario weights, not a claim of calibrated individual availability.
STATUS={"Out":0.,"Doubtful":.15,"Questionable":.75,"Probable":.93,"Available":1.}
def minute_allocation(w):
    w=np.maximum(np.asarray(w,float),0);out=np.zeros(len(w));active=w>0
    if active.sum()<5:return None
    for _ in range(len(w)+1):
        idx=np.flatnonzero(active)
        if not len(idx):break
        remaining=240-out.sum();z=remaining*w[idx]/w[idx].sum()
        cap=z>48
        if not cap.any():out[idx]=z;break
        out[idx[cap]]=48;active[idx[cap]]=False
    return out if abs(out.sum()-240)<1e-5 else None
def vector(rows,impact):
    # Never turn an unlisted/unknown player into a confirmed active player.
    if len(rows)<5:return None
    if any(r.get("status") not in STATUS for r in rows):return None
    w=np.array([max(0,float(r["minutes"] or 0)) for r in rows])
    p=np.array([STATUS[r["status"]] for r in rows])
    known=np.ones(len(rows),dtype=bool)
    apm=np.array([impact.get(identifier(r["player_id"]),0.) for r in rows])
    present=np.array([identifier(r["player_id"]) in impact for r in rows])
    baseline=minute_allocation(w);adjusted=minute_allocation(w*p)
    if baseline is None or adjusted is None:return None
    return np.array([adjusted@apm/48,baseline@apm/48,(adjusted-baseline)@apm/48,np.sum(w*(1-p)),adjusted@present/240,baseline@known/240,float(np.max(adjusted))/48,len(rows)/15])
def pair(h,a):
    return np.r_[h,a,h-a]
def observations(year,cutoff):
    urls={k:season_url(k,year) for k in ("schedule","rosters_daily","player_game_status","player_game_logs","injury_report")}
    # The provider's saved daily roster feed starts in 2026-27.
    # For older seasons, reconstruct membership only from earlier box-score
    # status observations, never the target game's actual roster.
    q="""WITH games AS(
      SELECT game_id,game_date,start_time,home_team_id AS team_id FROM read_parquet(?) WHERE status='final' AND game_date<? AND starts_with(lpad(CAST(game_id AS VARCHAR),10,'0'),'002')
      UNION ALL SELECT game_id,game_date,start_time,away_team_id AS team_id FROM read_parquet(?) WHERE status='final' AND game_date<? AND starts_with(lpad(CAST(game_id AS VARCHAR),10,'0'),'002')),
      history AS(SELECT s.team_id,s.player_id,g.game_date,avg(CASE WHEN s.played THEN a.min ELSE 0 END) OVER w AS minutes,count(*) OVER w AS n
       FROM read_parquet(?) s JOIN read_parquet(?) g USING(game_id)
       LEFT JOIN read_parquet(?) a ON s.game_id=a.game_id AND s.player_id=a.player_id AND s.team_id=a.team_id
       WHERE g.status='final' AND starts_with(lpad(CAST(s.game_id AS VARCHAR),10,'0'),'002')
       WINDOW w AS(PARTITION BY s.team_id,s.player_id ORDER BY g.game_date ROWS BETWEEN 9 PRECEDING AND CURRENT ROW)),
      days AS(SELECT DISTINCT game_date FROM games),
      players AS(SELECT DISTINCT player_id FROM history),
      membership AS(SELECT d.game_date AS target_date,h.* FROM (SELECT * FROM days CROSS JOIN players) d
       ASOF LEFT JOIN history h ON d.player_id=h.player_id AND d.game_date>h.game_date
       WHERE date_diff('day',h.game_date,d.game_date)<=30),
      prior AS(SELECT g.game_id,g.team_id,m.player_id,m.minutes,m.n FROM games g JOIN membership m ON g.game_date=m.target_date AND g.team_id=m.team_id),
      injury AS(SELECT i.game_id,i.team_id,i.player_id,i.status,i.report_time FROM read_parquet(?) i JOIN games g ON i.game_id=g.game_id AND i.team_id=g.team_id
       WHERE i.report_time<=g.start_time-INTERVAL '2 hours' AND i.report_time>=g.start_time-INTERVAL '36 hours'
       QUALIFY i.report_time=max(i.report_time) OVER(PARTITION BY i.game_id,i.team_id)),
      j AS(SELECT p.game_id,p.team_id,p.player_id,p.minutes,p.n,i.status FROM prior p LEFT JOIN injury i ON p.game_id=i.game_id AND p.team_id=i.team_id AND p.player_id=i.player_id)
      SELECT DISTINCT game_id,team_id,player_id,minutes,status FROM j WHERE n>=3 AND minutes IS NOT NULL"""
    with duckdb.connect() as c:
        d=c.execute(q,[urls["schedule"],cutoff,urls["schedule"],cutoff,urls["player_game_status"],urls["schedule"],urls["player_game_logs"],urls["injury_report"]]).df()
    out=defaultdict(list)
    for r in d.to_dict("records"):
        out[(identifier(r["game_id"]).zfill(10),identifier(r["team_id"]))].append(r)
    return out
def train(last,cutoff,output):
    rotations,audit=load(last-4,last-1,cutoff)
    rows,_=load_history(last-4,last)
    (X,y,margin,total,elo,days,seasons),checkpoint=dataset(rows,last-1)
    features={};counts={};impact_by_year={}
    for year in range(last-3,last+1):
        prior=[r for r in rotations if year-3<=r[0]<year]
        ps,m=fit(prior);impact={p:float(m.coef_[i]) for p,i in ps.items()}
        impact_by_year[year]=impact
        if year==last:continue
        observations_by=observations(year,cutoff)
        count=0
        for g in rows:
            if g["season"]!=year:continue
            h=vector(observations_by.get((g["id"],g["home"]["id"]),[]),impact)
            a=vector(observations_by.get((g["id"],g["away"]["id"]),[]),impact)
            if h is None or a is None:continue
            features[g["id"]]=pair(h,a);count+=1
        counts[year]=count;print("LINEUP_FEATURE_COVERAGE",year,count,flush=True)
    # Aligned using original chronological order returned by load_history.
    valid=np.array([g["id"] in features for g in rows])
    F=np.stack([features.get(g["id"],np.zeros(24)) for g in rows])
    tr=(seasons<last-2)&valid;ca=(seasons==last-2)&valid;te=(seasons==last-1)&valid
    if min(tr.sum(),ca.sum(),te.sum())<100:raise ValueError("Insufficient point-in-time roster coverage")
    result={};export={}
    for label,xx in (("team_only",X),("lineup_augmented",np.column_stack([X,F]))):
        scale=StandardScaler().fit(xx[tr]);Z=scale.transform(xx)
        lr=LogisticRegression(C=.025,max_iter=1000).fit(Z[tr],y[tr])
        p=lr.predict_proba(Z)[:,1]
        cal=LogisticRegression(C=.4).fit(logit(p[ca]).reshape(-1,1),y[ca])
        pp=cal.predict_proba(logit(p[te]).reshape(-1,1))[:,1]
        reg=Ridge(alpha=150).fit(Z[tr],margin[tr])
        result[label]={**prob_metrics(pp,y[te]),"margin_mae":float(np.mean(abs(reg.predict(Z[te])-margin[te])))}
        export[label]={"mean":scale.mean_.tolist(),"scale":scale.scale_.tolist(),"logistic":linear_export(lr),"calibration":linear_export(cal),"margin":linear_export(reg)}
    obj={"version":"prior-roster-apm-strength-0.1","trained_at":iso(datetime.now(timezone.utc)),"season":last,"coverage":counts,"metrics":result,"models":export,"current_season_preseason_impact":impact_by_year[last],"checkpoint":checkpoint,"qualification":"Historical membership reconstructed from most recent prior box-score player-status observations within 30 days; daily roster snapshots only available in 2026-27. Live roster source differs; trade, long absence and roster completeness risks remain. Unknown unlisted players provisionally eligible, official T-2h rows only. Player strength observational, not causal. Actual starters excluded from features."}
    output.write_text(json.dumps(obj,allow_nan=False),encoding="utf-8")
    print(json.dumps({k:obj[k] for k in ("coverage","metrics","qualification")}),flush=True)
def shadow(con,g,doc):
    if not MODEL.is_file():return None
    m=json.loads(MODEL.read_text());now=datetime.now(timezone.utc)
    if m["season"]!=g["season"] or not utc(m["trained_at"])<=now<utc(g["tip_utc"]):return None
    if not con.execute("SELECT 1 FROM sqlite_master WHERE name='gpt_v2_lineup_priors'").fetchone():return None
    status={a["player_id"]:str(a.get("provider_status","")).title() for a in doc.get("availability_reports",[]) if a.get("source_id")=="nba_official_injury_report"}
    vs=[]
    for tid in (g["home_team_id"],g["away_team_id"]):
        rs=con.execute("SELECT player_id,asof_date,n,minutes,retrieved_at FROM gpt_v2_lineup_priors WHERE team_id=? AND asof_date<? ORDER BY asof_date DESC",(tid,g["game_date_eastern"])).fetchall()
        if not rs:return None
        stamp=rs[0][1]
        if (datetime.fromisoformat(g["game_date_eastern"]).date()-datetime.fromisoformat(stamp).date()).days>3:return None
        v=vector([{"player_id":pid,"minutes":mins,"status":status.get(pid)} for pid,st,n,mins,retrieved in rs if st==stamp and n>=3 and mins is not None and utc(retrieved)<utc(g["tip_utc"])],m["current_season_preseason_impact"])
        if v is None:return None
        vs.append(v)
    hist=History(m["checkpoint"])
    for group in by_day(db_history(con,g["season"],g["game_date_eastern"],hist.last)):hist.begin(group[0]["season"]);hist.update_day(group)
    hist.begin(g["season"])
    x,_=hist.features({"date":g["game_date_eastern"],"season":g["season"],"home":{"id":identifier(g["home_team_id"])},"away":{"id":identifier(g["away_team_id"])},"neutral":bool(g["neutral_site"])})
    def inference(k,xx):
        model=m["models"][k];z=(xx.reshape(1,-1)-np.asarray(model["mean"]))/np.asarray(model["scale"])
        p=sigmoid(linear_apply(model["logistic"],z))
        return {"home_win_probability":float(sigmoid(linear_apply(model["calibration"],logit(p).reshape(-1,1)))[0]),"expected_margin_home":float(linear_apply(model["margin"],z)[0])}
    base=inference("team_only",x);aug=inference("lineup_augmented",np.r_[x,pair(*vs)])
    return {**aug,"team_only":base,"version":m["version"],"status":"SHADOW_ONLY","model_sha256":hashlib.sha256(MODEL.read_bytes()).hexdigest(),"feature_cutoff_utc":iso(now),"lineup_features_home":vs[0].tolist(),"lineup_features_away":vs[1].tolist(),"qualification":m["qualification"]}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--last",type=int,required=True);p.add_argument("--cutoff",required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args();train(a.last,a.cutoff,a.output)
