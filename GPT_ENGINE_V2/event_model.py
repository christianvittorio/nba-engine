"""Box-score event-rate Monte Carlo challenger.
Fits empirical game-level rates, not a full play-by-play possession process.
Samples paired historical rate residuals; not a player-prop probability model.
"""
from pathlib import Path
import argparse,json
import numpy as np
import pandas as pd
import duckdb
from sklearn.linear_model import Ridge,LogisticRegression
from GPT_ENGINE_V2.learning import prob_metrics,logit,sigmoid
RATE_NAMES=("possessions","turnovers_per_possession","offensive_rebounds_per_possession","three_share","two_make_rate","three_make_rate","fta_per_possession","ft_make_rate")
PRIOR=np.array([99,.13,.10,.37,.52,.36,.23,.78])
LOW=np.array([70,.03,.01,.12,.25,.15,.03,.35]);HIGH=np.array([140,.30,.25,.75,.80,.65,.60,.99])

def rates(frame):
    x=frame.copy()
    def div(a,b):return a/b.replace(0,np.nan)
    poss=x.fga-x.oreb+x.tov+.44*x.fta
    x["possessions"]=poss
    x["turnovers_per_possession"]=div(x.tov,poss)
    x["offensive_rebounds_per_possession"]=div(x.oreb,poss)
    x["three_share"]=div(x.fg3a,x.fga)
    x["two_make_rate"]=div(x.fgm-x.fg3m,x.fga-x.fg3a)
    x["three_make_rate"]=div(x.fg3m,x.fg3a)
    x["fta_per_possession"]=div(x.fta,poss)
    x["ft_make_rate"]=div(x.ftm,x.fta)
    x[list(RATE_NAMES)]=x[list(RATE_NAMES)].replace([np.inf,-np.inf],np.nan)
    return x

def source_frame(db,first,last):
    with duckdb.connect(str(db),read_only=True) as con:
        frames=[]
        for y in range(first,last+1):
            q=f"""SELECT t.game_id,t.game_date,t.team_id,t.pts,t.fga,t.fgm,t.fg3a,t.fg3m,t.fta,t.ftm,t.oreb,t.tov,
            CASE WHEN t.team_id=s.home_team_id THEN 1 ELSE 0 END AS home,s.neutral_site
            FROM team_game_logs_{y} t JOIN schedule_{y} s USING(game_id)
            WHERE starts_with(lpad(CAST(t.game_id AS VARCHAR),10,'0'),'002')"""
            f=con.execute(q).df();f["season"]=y;frames.append(f)
    return pd.concat(frames,ignore_index=True)

def feature_frame(raw):
    d=rates(raw).sort_values(["team_id","game_date","game_id"]).reset_index(drop=True)
    opp=d[["game_id","team_id",*RATE_NAMES]].rename(columns={"team_id":"opp_id",**{k:"allowed_"+k for k in RATE_NAMES}})
    d=d.merge(opp,on="game_id");d=d[d.team_id!=d.opp_id].copy().sort_values(["team_id","game_date","game_id"]).reset_index(drop=True)
    if d.duplicated(["team_id","game_date"]).any():raise ValueError("Same-day duplicate team")
    for k,prior in zip(RATE_NAMES,PRIOR):
        for key in (k,"allowed_"+k):
            d["pre_"+key]=d.groupby("team_id")[key].transform(lambda s:s.shift(1).rolling(20,min_periods=1).mean()).fillna(prior)
    opp=d[["game_id","team_id",*["pre_allowed_"+k for k in RATE_NAMES]]].rename(columns={"team_id":"opp_id",**{"pre_allowed_"+k:"opp_"+k for k in RATE_NAMES}})
    d=d.merge(opp,on=["game_id","opp_id"],validate="one_to_one")
    d["venue"]=np.where(d.neutral_site.fillna(False),0,2*d.home-1)
    cols=["pre_"+k for k in RATE_NAMES]+["opp_"+k for k in RATE_NAMES]+["venue"]
    return d,cols

def scores(draw):
    x=np.clip(draw,LOW,HIGH)
    poss,tov,orb,three,p2,p3,fta,pft=np.moveaxis(x,-1,0)
    fga=np.maximum(0,poss*(1-tov+orb-.44*fta))
    return fga*((1-three)*2*p2+three*3*p3)+poss*fta*pft

def simulate_pair(pred,residuals,seed,n=1000):
    rng=np.random.default_rng(seed)
    draw=pred[None,:,:]+residuals[rng.integers(0,len(residuals),size=n)]
    # Same game has shared pace; preserve observed pair residual dependence.
    draw[:,:,0]=np.mean(draw[:,:,0],axis=1)[:,None]
    pts=scores(draw)
    p=(np.count_nonzero(pts[:,0]>pts[:,1])+.5*np.count_nonzero(pts[:,0]==pts[:,1]))/n
    return p,pts.mean(axis=0)
def train(raw,last):
    d,cols=feature_frame(raw)
    sel=last-2;hold=last-1
    date=d.game_date.astype(str).str[:10]
    tr=d.season<sel;ca=(d.season==sel)&(date>=f"{sel}-02-01");te=d.season==hold
    fit=d.loc[tr].dropna(subset=list(RATE_NAMES));model=Ridge(alpha=15).fit(fit[cols],fit[list(RATE_NAMES)])
    d[[f"hat_{k}" for k in RATE_NAMES]]=model.predict(d[cols])
    cal=d[ca].dropna(subset=list(RATE_NAMES))
    pairs=[]
    for _,g in cal.groupby("game_id"):
        if len(g)!=2 or set(g.home)!={0,1}:continue
        g=g.sort_values("home",ascending=False)
        pairs.append(g[list(RATE_NAMES)].to_numpy()-g[["hat_"+k for k in RATE_NAMES]].to_numpy())
    residuals=np.array(pairs)
    if len(residuals)<150:raise ValueError("Insufficient paired rate residuals")
    def evaluate(mask):
        rows=[]
        for gid,g in d[mask].groupby("game_id"):
            if len(g)!=2 or set(g.home)!={0,1}:continue
            g=g.sort_values("home",ascending=False)
            pred=g[["hat_"+k for k in RATE_NAMES]].to_numpy()
            p,pts=simulate_pair(pred,residuals,int(str(gid)[-8:]),1000)
            actual=g.pts.to_numpy()
            rows.append([p,int(actual[0]>actual[1]),*pts,*actual])
        return np.array(rows)
    # Calibration uses only pre-holdout games. Residual sampling pool and
    # probability calibration share a historical segment; holdout is separate.
    C=evaluate(ca);T=evaluate(te)
    platt=LogisticRegression(C=.4).fit(logit(C[:,0]).reshape(-1,1),C[:,1])
    pp=platt.predict_proba(logit(T[:,0]).reshape(-1,1))[:,1]
    metrics=prob_metrics(pp,T[:,1]);metrics.update(total_mae=float(np.mean(abs(T[:,2]+T[:,3]-T[:,4]-T[:,5]))),margin_mae=float(np.mean(abs(T[:,2]-T[:,3]-T[:,4]+T[:,5]))),total_bias=float(np.mean(T[:,2]+T[:,3]-T[:,4]-T[:,5])))
    return {"version":"event-rate-bootstrap-0.1","status":"SHADOW_RESEARCH","training_rows":len(fit),"calibration_games":len(C),"holdout_games":len(T),"rates":list(RATE_NAMES),"columns":cols,"coefficients":model.coef_.tolist(),"intercept":model.intercept_.tolist(),"calibration":{"a":float(platt.coef_[0,0]),"b":float(platt.intercept_[0])},"raw_holdout":prob_metrics(T[:,0],T[:,1]),"calibrated_holdout":metrics,"event_mae":{k:float(np.mean(abs(d.loc[te,k]-d.loc[te,"hat_"+k]))) for k in RATE_NAMES},"residuals":residuals.tolist(),"limitations":"Estimated possessions and game-level rates; no explicit FT trips, player event simulation, live availability or promotion."}
def main():
    p=argparse.ArgumentParser();p.add_argument("--db",type=Path,required=True);p.add_argument("--first",type=int,required=True);p.add_argument("--last",type=int,required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    out=train(source_frame(a.db,a.first,a.last),a.last)
    a.output.write_text(json.dumps(out,allow_nan=False),encoding="utf-8")
    print(json.dumps({k:v for k,v in out.items() if k not in ("coefficients","intercept","residuals")}),flush=True)
if __name__=="__main__":main()
