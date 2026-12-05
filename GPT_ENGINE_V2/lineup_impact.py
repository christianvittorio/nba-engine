"""Verified rotation-based adjusted plus-minus, lineup and on/off research.
Units are points per 48 minutes (not possession-adjusted RAPM).
Same-clock substitution/scoring attribution is ambiguous and excluded.
"""
import argparse,json
from collections import defaultdict
from datetime import datetime,timezone
from pathlib import Path
import numpy as np
import pandas as pd
import duckdb
from scipy.sparse import csr_matrix
from sklearn.linear_model import Ridge
from data_foundation.build import season_url
from GPT_ENGINE_V2.learning import ROOT,identifier
MODEL=ROOT/"GPT_ENGINE_V2/Models/lineup-impact.json"

def segments(rot,events,home,away):
    # Each segment must have exactly five distinct players per side.
    rot=rot[rot.out_time>rot.in_time]
    if rot.empty:return [],0
    times=np.unique(np.r_[rot.in_time.to_numpy(),rot.out_time.to_numpy()])
    start,end=rot.in_time.to_numpy(),rot.out_time.to_numpy()
    ids=rot.player_id.astype(str).to_numpy();teams=rot.team_id.astype(str).to_numpy()
    # Ignore scoring exactly on lineup boundaries rather than guess assignment.
    points=events[(events.pts>0)&events.time.notna()]
    et=points.time.to_numpy(); ep=points.pts.to_numpy(); side=points.team_id.astype(str).to_numpy()
    ambiguous=int(ep[np.isin(et,times)].sum())
    out=[]
    for lo,hi in zip(times[:-1],times[1:]):
        active=(start<=lo)&(end>=hi)
        h=tuple(sorted(ids[active&(teams==home)]));a=tuple(sorted(ids[active&(teams==away)]))
        if len(h)!=5 or len(a)!=5 or len(set(h+a))!=10:continue
        mask=(et>lo)&(et<hi)
        hp=int(ep[mask&(side==home)].sum());ap=int(ep[mask&(side==away)].sum())
        out.append((h,a,float(hi-lo),hp,ap))
    return out,ambiguous

def load(first,last,cutoff):
    rows=[]; audit=[]
    with duckdb.connect() as con:
        for year in range(first,last+1):
            urls=[season_url(k,year) for k in ("schedule","game_rotations","game_events")]
            games=con.execute("""SELECT game_id,game_date,home_team_id,away_team_id,neutral_site FROM read_parquet(?)
              WHERE status='final' AND game_date<? AND starts_with(lpad(CAST(game_id AS VARCHAR),10,'0'),'002')""",[urls[0],cutoff]).df()
            rot=con.execute("""SELECT game_id,team_id,player_id,in_time,out_time FROM read_parquet(?)
              WHERE matches_box_score AND starts_with(lpad(CAST(game_id AS VARCHAR),10,'0'),'002')""",[urls[1]]).df()
            ev=con.execute("""SELECT game_id,team_id,time,pts FROM read_parquet(?)
              WHERE matches_box_score AND pts>0 AND starts_with(lpad(CAST(game_id AS VARCHAR),10,'0'),'002')""",[urls[2]]).df()
            rg={str(k):v for k,v in rot.groupby("game_id",sort=False)};eg={str(k):v for k,v in ev.groupby("game_id",sort=False)}
            accepted=ambiguous=skipped=0
            for g in games.itertuples(index=False):
                gid=str(g.game_id);h,a=str(g.home_team_id),str(g.away_team_id)
                if gid not in rg or gid not in eg:skipped+=1;continue
                seg,uncertain=segments(rg[gid],eg[gid],h,a)
                duration=sum(s[2] for s in seg)
                if duration<2879:skipped+=1;continue
                accepted+=1;ambiguous+=uncertain
                for x in seg:rows.append((year,str(g.game_date)[:10],gid,h,a,not bool(g.neutral_site),*x))
            a={"season":year,"accepted_games":accepted,"excluded_games":skipped,"ambiguous_boundary_points":ambiguous};audit.append(a);print(json.dumps(a),flush=True)
    return rows,audit
def matrix(rows,players):
    ii=[];jj=[];vv=[];y=[];w=[]
    for i,r in enumerate(rows):
        _,_,_,_,_,venue,h,a,sec,hp,ap=r
        # Regress margin per 48 min, weight by observed time.
        y.append((hp-ap)*2880/sec);w.append(sec/2880)
        for p,sign in [(x,1) for x in h]+[(x,-1) for x in a]:
            if p in players:ii.append(i);jj.append(players[p]);vv.append(sign)
        ii.append(i);jj.append(len(players));vv.append(int(venue))
    X=csr_matrix((vv,(ii,jj)),shape=(len(rows),len(players)+1))
    return X,np.asarray(y),np.asarray(w)
def fit(rows,alpha=15):
    players={p:i for i,p in enumerate(sorted({p for r in rows for p in r[6]+r[7]}))}
    X,y,w=matrix(rows,players)
    model=Ridge(alpha=alpha,fit_intercept=False,solver="lsqr").fit(X,y,sample_weight=w)
    return players,model
def grade(rows,players,model):
    X,y,w=matrix(rows,players);p=model.predict(X)
    # Given realized lineups, not a pregame test. Aggregate by game.
    g=defaultdict(lambda:[0.,0.])
    for r,a,b,c in zip(rows,p,y,w):
        g[r[2]][0]+=a*c;g[r[2]][1]+=b*c
    z=np.asarray(list(g.values()))
    return {"games":len(z),"conditional_realized_lineup_margin_mae":float(np.mean(abs(z[:,0]-z[:,1]))),"home_only_margin_mae":float(np.mean(abs(model.coef_[-1]-z[:,1]))),"qualification":"Actual lineups are known only after tip; not pregame accuracy."}
def summarize(rows):
    lineup=defaultdict(lambda:[0.,0.,0.]);on=defaultdict(lambda:[0.,0.,0.]);team=defaultdict(lambda:[0.,0.,0.])
    for r in rows:
        _,_,_,h,a,_,hs,as_,sec,hp,ap=r
        for tid,ps,pf,pa in ((h,hs,hp,ap),(a,as_,ap,hp)):
            for x in (lineup[(tid,ps)],team[tid],*[on[(tid,p)] for p in ps]):
                x[0]+=sec;x[1]+=pf;x[2]+=pa
    def rating(x):
        return {"minutes":round(x[0]/60,2),"off_points_per48":round(2880*x[1]/x[0],3),"def_points_per48":round(2880*x[2]/x[0],3),"net_points_per48":round(2880*(x[1]-x[2])/x[0],3)}
    line=[{"team_id":t,"players":list(p),**rating(x)} for (t,p),x in lineup.items() if x[0]>=600]
    player=[]
    for (t,p),x in on.items():
        off=np.asarray(team[t])-np.asarray(x)
        if x[0]>=600 and off[0]>=600:
            player.append({"team_id":t,"player_id":p,"on":rating(x),"off":rating(off),"on_off_net":rating(x)["net_points_per48"]-rating(off)["net_points_per48"]})
    return line,player

def main():
    p=argparse.ArgumentParser();p.add_argument("--last",type=int,required=True);p.add_argument("--cutoff",required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    rows,audit=load(a.last-4,a.last,a.cutoff)
    train=[r for r in rows if r[0]<a.last-1];test=[r for r in rows if r[0]==a.last-1]
    if len(train)<10000 or len(test)<1000:raise ValueError("Insufficient verified rotations")
    ps,m=fit(train);validation=grade(test,ps,m)
    live=[r for r in rows if r[0]>=a.last-2]
    ps,m=fit(live);line,on=summarize([r for r in live if r[0]==a.last])
    obj={"version":"rotation-apm-0.1","trained_at":datetime.now(timezone.utc).isoformat(),"prior_date_exclusive":a.cutoff,"audit":audit,"validation":validation,"player_impact":{p:float(m.coef_[i]) for p,i in ps.items()},"home_effect":float(m.coef_[-1]),"current_lineups":line,"current_on_off":on,"qualification":"Per-48 minute rate estimates; scoring at substitution boundaries excluded, not official per-100-possession RAPM; no causal or pregame validation claim."}
    a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(obj,allow_nan=False),encoding="utf-8")
    print(json.dumps({"validation":validation,"players":len(ps),"lineups":len(line),"on_off":len(on),"audit":audit}),flush=True)
if __name__=="__main__":main()
