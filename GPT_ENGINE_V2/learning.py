"""Independent, chronological team-strength challenger. No betting actions."""
from __future__ import annotations
import argparse
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import sqlite3
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.ensemble import GradientBoostingClassifier, GradientBoostingRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import log_loss, brier_score_loss
from gpt_engine.v2.models import Elo

VERSION="gpt-engine-v2-team-ensemble-0.1"
ROOT=Path(__file__).resolve().parents[1]
MODEL=ROOT/"GPT_ENGINE_V2"/"Models"/"challenger.json"
STATS=("pts","off_rating","def_rating","pace","efg_pct","three_point_rate","fta_rate","tm_tov_pct","oreb_pct","dreb_pct")
PRIORS=(112.,112.,112.,98.,.53,.35,.25,.13,.25,.75)
WINDOWS=(5,10,20,60)

def finite(v,default=None):
    try:
        v=float(v)
        return v if np.isfinite(v) else default
    except (ValueError,TypeError): return default

def identifier(v):
    s=str(v).split(":")[-1]
    if s.endswith(".0"): s=s[:-2]
    return s

def records_from_frame(d,schedule=None):
    required={"game_id","game_date","season","team_id","home","pts"}
    if not required<=set(d): raise ValueError("Missing team archive columns")
    out=[]
    for gid,z in d.groupby("game_id",sort=False):
        if len(z)!=2: raise ValueError("Incomplete game "+str(gid))
        key=identifier(gid).zfill(10)
        official=(schedule or {}).get(key)
        mask=z.home.astype(str).str.lower().isin(("1","true"))
        neutral=False
        if official:
            ht,at,neutral=official
            if set(z.team_id.map(identifier))!={ht,at}: raise ValueError('Schedule team mismatch '+key)
            mask=z.team_id.map(identifier)==ht
        if sum(mask)!=1: raise ValueError("Ambiguous home team "+str(gid))
        h,a=z[mask].iloc[0],z[~mask].iloc[0]
        if finite(h.pts) is None or finite(a.pts) is None or h.pts==a.pts:
            raise ValueError("Invalid final score")
        def team(r):
            return {"id":identifier(r.team_id),"stats":[finite(r.get(k)) for k in STATS]}
        out.append({"id":identifier(gid).zfill(10),"date":str(h.game_date)[:10],"season":int(h.season),"home":team(h),"away":team(a),"neutral":neutral})
    return sorted(out,key=lambda x:(x["date"],x["id"]))

def load_history(first,last):
    from data_foundation.build import read_season,normalize_teams
    import duckdb
    out=[]; audit=[]
    with duckdb.connect() as con:
        for year in range(first,last+1):
            p=ROOT/"data_foundation"/"artifacts"/"teams"/f"{year}.csv.gz"
            # Completed seasons may reuse validated local data; current season
            # is requested directly so training diagnostics do not silently lag.
            if p.is_file() and year<last:
                d=pd.read_csv(p,dtype={"game_id":str,"team_id":str,"opp_team_id":str},low_memory=False)
                src=str(p.relative_to(ROOT))
            else:
                d=normalize_teams(read_season(con,"team_game_logs",year),read_season(con,"team_seasons",year),year)
                src="https://basketball-data.billmill.org/nba/stats/team_game_logs/season="+str(year)+"/data.parquet"
            sched=read_season(con,"schedule",year)
            schedule={}
            for r in sched.itertuples(index=False):
                if pd.isna(r.home_team_id) or pd.isna(r.away_team_id): continue
                neutral=getattr(r,"neutral_site",False)
                schedule[identifier(r.game_id).zfill(10)]=(identifier(r.home_team_id),identifier(r.away_team_id),bool(neutral) if pd.notna(neutral) else False)
            regular=d[d.game_type.astype(str)=="regular_season"]
            if set(regular.game_id.map(lambda x:identifier(x).zfill(10)))-set(schedule):raise ValueError("Regular game missing official schedule")
            rows=records_from_frame(regular,schedule)
            expected={2020:1059,2021:1080}.get(year,1230)
            if year<last and len(rows)!=expected: raise ValueError(f"Season {year}: expected {expected} regular games, got {len(rows)}")
            if not rows: raise ValueError(f"No regular games for {year}")
            out+=rows; audit.append({"season":year,"games":len(rows),"source":src,"last_game":max(x["date"] for x in rows)})
            print(json.dumps(audit[-1]),flush=True)
    return sorted(out,key=lambda x:(x["date"],x["id"])),audit

class History:
    def __init__(self,checkpoint=None):
        c=checkpoint or {}
        self.rows=defaultdict(list,c.get("rows",{}))
        self.elo=Elo()
        self.elo.rating=c.get("elo",{}).copy()
        self.elo._season=c.get("season")
        self.league=list(c.get("league",[]))
        self.last=c.get("last","")
    def state(self):
        return {"rows":dict(self.rows),"elo":self.elo.rating,"season":self.elo._season,"league":self.league,"last":self.last}
    def begin(self,season):
        self.elo.start_season(season)
    def features(self,g):
        h,a=g["home"]["id"],g["away"]["id"]
        day=date.fromisoformat(g["date"]); season=g["season"]
        def vector(t,venue):
            rows=self.rows[t]
            if any(x["date"]>=g["date"] for x in rows): raise ValueError("Future or same-day history")
            current=[x for x in rows if x["season"]==season]
            v=[]
            for subset in [rows[-w:] for w in WINDOWS]+[current,[x for x in rows if x["home"]==venue][-20:]]:
                for i,prior in enumerate(PRIORS):
                    vals=[x["stats"][i] for x in subset if x["stats"][i] is not None]
                    v.append((sum(vals)+5*prior)/(len(vals)+5))
                v.append((sum(x["win"] for x in subset)+2.5)/(len(subset)+5))
                v.append(sum(x["opp_elo"]-1500 for x in subset)/(len(subset)+5))
            rest=(day-date.fromisoformat(rows[-1]["date"])).days-1 if rows else 7
            v.extend([min(14,max(0,rest)),float(rest==0),sum((day-date.fromisoformat(x["date"])).days<=4 for x in rows),sum((day-date.fromisoformat(x["date"])).days<=7 for x in rows),len(current),self.elo.rating.get(t,1500)-1500])
            return v
        hv,av=vector(h,True),vector(a,False)
        p=self.elo.predict(h,a,g.get("neutral",False)).p_home
        league=np.mean(self.league[-300:]) if self.league else 224.
        return np.array(hv+av+[x-y for x,y in zip(hv,av)]+[p,float(g.get("neutral",False)),league],dtype=float),p
    def update_day(self,group):
        # All features for an Eastern date are formed before any final that date.
        seen=set(); ratings=self.elo.rating.copy()
        for g in group:
            h,a=g["home"],g["away"]
            if h["id"] in seen or a["id"] in seen: raise ValueError("Team repeated on a date")
            seen|={h["id"],a["id"]}
            hs,as_=h["stats"][0],a["stats"][0]
            for t,o,venue in ((h,a,True),(a,h,False)):
                self.rows[t["id"]].append({"date":g["date"],"season":g["season"],"home":venue,"stats":t["stats"],"win":int(t["stats"][0]>o["stats"][0]),"opp_elo":ratings.get(o["id"],1500.)})
                self.rows[t["id"]]=self.rows[t["id"]][-100:]
            self.elo.update(h["id"],a["id"],int(hs),int(as_),g.get("neutral",False))
            self.league.append(hs+as_)
        self.league=self.league[-300:]
        self.last=group[0]["date"]

def by_day(rows):
    from itertools import groupby
    for _,group in groupby(sorted(rows,key=lambda r:(r["date"],r["id"])),key=lambda r:r["date"]):
        yield list(group)

def dataset(rows,last_completed):
    hist=History(); xs=[]; ys=[]; margins=[]; totals=[]; elos=[]; days=[]; seasons=[]; checkpoint=None
    for group in by_day(rows):
        if checkpoint is None and group[0]["season"]>last_completed:
            checkpoint=json.loads(json.dumps(hist.state()))
        hist.begin(group[0]["season"])
        for g in group:
            x,p=hist.features(g)
            h,a=g["home"]["stats"][0],g["away"]["stats"][0]
            xs.append(x);ys.append(int(h>a));margins.append(h-a);totals.append(h+a);elos.append(p);days.append(g["date"]);seasons.append(g["season"])
        hist.update_day(group)
    if checkpoint is None: checkpoint=hist.state()
    return tuple(np.asarray(v) for v in (xs,ys,margins,totals,elos,days,seasons)),checkpoint

def sigmoid(x): return 1/(1+np.exp(-np.clip(x,-35,35)))
def logit(x):
    x=np.clip(x,1e-6,1-1e-6); return np.log(x/(1-x))
def prob_metrics(p,y):
    p=np.clip(p,1e-6,1-1e-6)
    return {"games":int(len(y)),"accuracy":float(np.mean((p>=.5)==y)),"brier":float(brier_score_loss(y,p)),"log_loss":float(log_loss(y,p,labels=[0,1]))}
def bands(p,y):
    conf=np.maximum(p,1-p);correct=(p>=.5)==y
    return [{"threshold":t,"n":int(sum(conf>=t)),"coverage":float(np.mean(conf>=t)),"accuracy":float(np.mean(correct[conf>=t])) if sum(conf>=t) else None} for t in (.6,.7,.8,.85,.9)]

def tree_export(tree):
    t=tree.tree_
    return {"left":t.children_left.tolist(),"right":t.children_right.tolist(),"feature":t.feature.tolist(),"threshold":t.threshold.tolist(),"value":t.value[:,0,0].tolist()}
def tree_apply(t,X):
    X=np.asarray(X,dtype=np.float32)
    indices=np.zeros(len(X),dtype=int)
    left=np.asarray(t["left"]);right=np.asarray(t["right"]);feature=np.asarray(t["feature"]);threshold=np.asarray(t["threshold"])
    while True:
        active=np.flatnonzero(left[indices]>=0)
        if not len(active):break
        n=indices[active];indices[active]=np.where(X[active,feature[n]]<=threshold[n],left[n],right[n])
    return np.asarray(t["value"])[indices]

def gb_export(model,X):
    # sklearn's constant initial raw score; tree leaves already represent raw updates.
    return {"init":float(model._raw_predict_init(X[:1])[0,0]),"lr":model.learning_rate,"trees":[tree_export(t) for t in model.estimators_[:,0]]}
def gb_apply(obj,X):
    return obj["init"]+obj["lr"]*sum((tree_apply(t,X) for t in obj["trees"]),start=np.zeros(len(X)))
def linear_export(m):
    return {"coef":np.asarray(m.coef_).ravel().tolist(),"intercept":float(np.asarray(m.intercept_).ravel()[0])}
def linear_apply(m,X):return X@np.asarray(m["coef"])+m["intercept"]

def components(m,X,elo):
    Z=(X-np.asarray(m["scaler_mean"]))/np.asarray(m["scaler_scale"])
    margin=linear_apply(m["margin"],Z); total=linear_apply(m["total"],Z)
    gbmargin=gb_apply(m["gbmargin"],Z);gbtotal=gb_apply(m["gbtotal"],Z)
    probs=np.column_stack([elo,sigmoid(linear_apply(m["logistic"],Z)),sigmoid(margin/m["margin_scale"]),sigmoid(gb_apply(m["gbclassifier"],Z))])
    return probs,np.column_stack([margin,gbmargin]),np.column_stack([total,gbtotal])

def predict(m,X,elo):
    p,margin,total=components(m,X,elo)
    raw=p@np.asarray(m["weights"])
    calibrated=sigmoid(m["calibration"]["a"]*logit(raw)+m["calibration"]["b"])
    return calibrated,margin@np.asarray(m["margin_weights"]),total@np.asarray(m["total_weights"]),p,raw

def train(rows,audit,last,adapt_current=False):
    # 8 seasons for training, then a chronological selection/calibration season,
    # a full later holdout, and current-season reconstructed diagnostic.
    (X,y,margin,total,elo,days,seasons),checkpoint=dataset(rows,last-1)
    test_season=last-1; select_season=last-2
    boundary=f"{select_season}-02-01"
    tr=seasons<select_season; select=(seasons==select_season)&(days<boundary)
    cal=(seasons==select_season)&(days>=boundary)
    test=seasons==test_season; current=seasons==last
    if adapt_current:
        # Candidate uses earlier current-season results; most recent dates
        # remain calibration/diagnostic, not training labels.
        from datetime import date as _date
        unique=sorted(set(days[current]))
        if len(unique)<30:raise ValueError("Insufficient current-season dates")
        cut1,cut2=unique[int(len(unique)*.55)],unique[int(len(unique)*.8)]
        tr=seasons<last
        tr=tr | (current & (days<cut1))
        select=current & (days>=cut1)&(days<cut2)
        cal=select.copy()
        # Selection and calibration are separate; avoid the same sample.
        select=(seasons==last-1)&(days<f"{last-1}-02-01")
        tr=tr & ~(seasons==last-1)
        test=current & (days>=cut2)
    minimum=40 if adapt_current else 200
    if min(map(np.count_nonzero,(tr,select,cal,test)))<minimum: raise ValueError("Insufficient chronological sample")
    scale=StandardScaler().fit(X[tr]);Z=scale.transform(X)
    weight=np.power(.83,(last if adapt_current else select_season-1)-seasons[tr])
    lr=LogisticRegression(C=.05,max_iter=1000).fit(Z[tr],y[tr],sample_weight=weight)
    rm=Ridge(alpha=100).fit(Z[tr],margin[tr],sample_weight=weight)
    rt=Ridge(alpha=100).fit(Z[tr],total[tr],sample_weight=weight)
    gc=GradientBoostingClassifier(n_estimators=100,max_depth=2,learning_rate=.035,min_samples_leaf=35,random_state=41).fit(Z[tr],y[tr],sample_weight=weight)
    gm=GradientBoostingRegressor(n_estimators=120,max_depth=2,learning_rate=.035,min_samples_leaf=35,random_state=41).fit(Z[tr],margin[tr],sample_weight=weight)
    gt=GradientBoostingRegressor(n_estimators=120,max_depth=2,learning_rate=.035,min_samples_leaf=35,random_state=42).fit(Z[tr],total[tr],sample_weight=weight)
    m={"version":VERSION,"scaler_mean":scale.mean_.tolist(),"scaler_scale":scale.scale_.tolist(),"logistic":linear_export(lr),"margin":linear_export(rm),"total":linear_export(rt),"margin_scale":float(max(5,np.std(margin[tr]-rm.predict(Z[tr]))*.6)),"gbclassifier":gb_export(gc,Z),"gbmargin":gb_export(gm,Z),"gbtotal":gb_export(gt,Z)}
    P,M,T=components(m,X,elo)
    assert np.max(abs(P[:,3]-gc.predict_proba(Z)[:,1]))<1e-8
    assert np.max(abs(M[:,1]-gm.predict(Z)))<1e-8
    rng=np.random.default_rng(41)
    candidates=np.vstack([np.eye(4),np.full((1,4),.25),rng.dirichlet(np.ones(4),600)])
    m["weights"]=min(candidates,key=lambda w:log_loss(y[select],np.clip(P[select]@w,1e-6,1-1e-6),labels=[0,1])).tolist()
    def score_weights(pred,target):
        return min(([w,1-w] for w in np.linspace(0,1,21)),key=lambda w:np.mean(abs(pred[select]@w-target[select])))
    m["margin_weights"]=score_weights(M,margin);m["total_weights"]=score_weights(T,total)
    raw=P@np.asarray(m["weights"])
    platt=LogisticRegression(C=.4).fit(logit(raw[cal]).reshape(-1,1),y[cal])
    m["calibration"]={"a":float(platt.coef_[0,0]),"b":float(platt.intercept_[0])}
    pred,pm,pt,_,_=predict(m,X,elo)
    # Paired empirical score residuals; this is a statistical score simulation,
    # NOT a fitted possession simulator. Holdout outcomes never set residuals.
    m["residuals"]=np.column_stack([margin[cal]-pm[cal],total[cal]-pt[cal]]).tolist()
    m["checkpoint"]=checkpoint
    m["trained_at"]=datetime.now(timezone.utc).isoformat()
    m["data_audit"]=audit;m["fit_dates"]={"train_before":str(max(days[tr])),"selection_end":str(max(days[select])),"calibration_end":str(max(days[cal])),"holdout_season":last if adapt_current else test_season,"current_season":last,"adapt_current":adapt_current}
    m["validation"]={}
    for label,mask in (("holdout",test),("current_reconstruction",current if not adapt_current else test)):
        if not mask.any():continue
        yy=y[mask]
        report={name:prob_metrics(P[mask,i],yy) for i,name in enumerate(("elo","logistic","ridge_margin","gradient_boosting"))}
        report["coin_flip"]=prob_metrics(np.full(len(yy),.5),yy)
        report["home_always"]={"accuracy":float(np.mean(yy))}
        report["raw_ensemble"]=prob_metrics(raw[mask],yy)
        report["calibrated_ensemble"]=prob_metrics(pred[mask],yy)
        report["calibrated_ensemble"].update({"margin_mae":float(np.mean(abs(pm[mask]-margin[mask]))),"total_mae":float(np.mean(abs(pt[mask]-total[mask]))),"total_bias":float(np.mean(pt[mask]-total[mask]))})
        report["confidence_coverage"]=bands(pred[mask],yy)
        report["monthly"]=[]
        months=pd.to_datetime(days[mask]).to_period("M").astype(str)
        for month in sorted(set(months)):
            mm=months==month
            report["monthly"].append({"month":month,**prob_metrics(pred[mask][mm],yy[mm])})
        report["weekly"]=[]
        weeks=pd.to_datetime(days[mask]).to_period("W-SUN").astype(str)
        for week in sorted(set(weeks)):
            wm=weeks==week
            report["weekly"].append({"week":week,**prob_metrics(pred[mask][wm],yy[wm])})
        m["validation"][label]=report
    m["validation"]["qualification"]={"note":"Historical holdout previously examined by earlier research; only future frozen games establish prospective performance."}
    m["promotion"]={"status":"SHADOW_ONLY","reason":"Historical reconstructed holdout and current-season diagnostic; prospective comparison required."}
    return m

def db_history(con,season,before,after):
    rows=[]
    query="SELECT g.game_id,g.game_date_eastern,g.season,g.home_team_id,g.away_team_id,g.neutral_site,s.team_id,s.stats_json FROM games g JOIN team_game_stats s USING(game_id) WHERE g.season=? AND g.status='final' AND g.game_type='regular_season' AND s.source_id='nba_stats_archive' AND g.game_date_eastern>? AND g.game_date_eastern<? ORDER BY g.game_date_eastern,g.game_id"
    grouped=defaultdict(list)
    for r in con.execute(query,(season,after,before)):grouped[r[0]].append(r)
    for gid,rs in grouped.items():
        if len(rs)!=2:raise ValueError("Missing final team row "+gid)
        by={r[6]:json.loads(r[7]) for r in rs};r=rs[0]
        def team(tid):return {"id":identifier(tid),"stats":[finite(by[tid].get(k)) for k in STATS]}
        h,a=team(r[3]),team(r[4])
        if h["stats"][0] is None or a["stats"][0] is None or h["stats"][0]==a["stats"][0]:raise ValueError("Invalid final")
        rows.append({"id":identifier(gid),"date":r[1],"season":r[2],"home":h,"away":a,"neutral":bool(r[5])})
    return rows

def shadow(con,g,model_path=MODEL):
    if not model_path.is_file():return None
    m=json.loads(model_path.read_text())
    if m["version"]!=VERSION:raise ValueError("Unsupported artifact version")
    trained=datetime.fromisoformat(m["trained_at"])
    tip=datetime.fromisoformat(g["tip_utc"].replace("Z","+00:00"))
    now=datetime.now(timezone.utc)
    if not trained<=now<tip:raise ValueError("No valid pretip challenger artifact")
    hist=History(m["checkpoint"])
    if int(g["season"])!=int(hist.elo._season)+1:raise ValueError("Model checkpoint season mismatch; retrain")
    for group in by_day(db_history(con,g["season"],g["game_date_eastern"],hist.last)):
        hist.begin(group[0]["season"]);hist.update_day(group)
    hist.begin(g["season"])
    x,ep=hist.features({"date":g["game_date_eastern"],"season":g["season"],"home":{"id":identifier(g["home_team_id"])},"away":{"id":identifier(g["away_team_id"])},"neutral":bool(g["neutral_site"])})
    p,margin,total,parts,raw=predict(m,x.reshape(1,-1),np.array([ep]))
    # Empirical joint residual bootstrap preserves margin/total dependence.
    # These are score intervals; calibrated winner probability is separate.
    seed=int(hashlib.sha256(g["game_id"].encode()).hexdigest()[:8],16)
    rng=np.random.default_rng(seed);res=np.asarray(m["residuals"])
    draws=res[rng.integers(0,len(res),10000)]+np.array([margin[0],total[0]])
    h=(draws[:,1]+draws[:,0])/2;a=(draws[:,1]-draws[:,0])/2
    stale=con.execute("SELECT COUNT(*) FROM games WHERE season=? AND game_date_eastern<? AND status IN ('scheduled','in_progress','unknown') AND tip_utc IS NOT NULL AND tip_utc<? AND (home_team_id IN (?,?) OR away_team_id IN (?,?))",(g["season"],g["game_date_eastern"],(now-timedelta(hours=4)).isoformat().replace("+00:00","Z"),g["home_team_id"],g["away_team_id"],g["home_team_id"],g["away_team_id"])).fetchone()[0]
    return {"version":VERSION,"status":"SHADOW_ONLY","model_trained_at":m["trained_at"],"feature_cutoff_utc":now.isoformat(),"model_sha256":hashlib.sha256(model_path.read_bytes()).hexdigest(),"latest_final_date":hist.last,"missing_due_prior_games":int(stale),"home_win_probability":float(p[0]),"raw_ensemble_home_p":float(raw[0]),"component_home_probabilities":dict(zip(("elo","logistic","ridge_margin","gradient_boosting"),map(float,parts[0]))),"expected_home_score":float((total[0]+margin[0])/2),"expected_away_score":float((total[0]-margin[0])/2),"home_interval80":np.quantile(h,[.1,.9]).tolist(),"away_interval80":np.quantile(a,[.1,.9]).tolist(),"score_bootstrap_trials":10000,"limitations":"Historical calibration only; team-level features; no lineup, injuries, live market or fitted possession event parameters."}

def main():
    p=argparse.ArgumentParser();p.add_argument("--first",type=int,default=2017);p.add_argument("--last",type=int,required=True);p.add_argument("--output",type=Path,required=True);p.add_argument("--adapt-current",action="store_true");a=p.parse_args()
    rows,audit=load_history(a.first,a.last)
    m=train(rows,audit,a.last,a.adapt_current)
    a.output.mkdir(parents=True,exist_ok=True)
    (a.output/"challenger.json").write_text(json.dumps(m,separators=(",",":"),allow_nan=False),encoding="utf-8")
    summary={k:m[k] for k in ("version","trained_at","data_audit","fit_dates","weights","calibration","validation","promotion")}
    (a.output/"training-evidence.json").write_text(json.dumps(summary,indent=2,allow_nan=False),encoding="utf-8")
    print(json.dumps({k:summary[k] for k in ("version","fit_dates","weights","promotion")}))
    for label,report in m["validation"].items():print(label,json.dumps({k:v for k,v in report.items() if k not in ("weekly","monthly")}))
if __name__=="__main__":main()
