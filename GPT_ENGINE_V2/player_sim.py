"""Experimental lineup-constrained player event simulation.
No claim of calibrated player distributions or validated winner probabilities.
Every possession has five active players; rotations are coarse four-minute blocks.
"""
from datetime import datetime,timezone
from collections import defaultdict
import hashlib,json
import numpy as np
from GPT_ENGINE_V2.lineup_impact import MODEL
from GPT_ENGINE_V2.event_model import RATE_NAMES,LOW,HIGH
from GPT_ENGINE_V2.live_evidence import artifact
from GPT_ENGINE_V2.learning import identifier
from gpt_engine.v2.contracts import utc,iso

def roster(con,g,doc,tid):
    if not con.execute("SELECT 1 FROM sqlite_master WHERE name='gpt_v2_lineup_priors'").fetchone():return []
    line=doc.get("projected_starting_five",{}).get(tid,{})
    rotation_info={x["player_id"]:x for x in line.get("rotation",[])}
    if len(rotation_info)<8:return []
    rows=con.execute("""SELECT player_id,asof_date,n,start_rate,minutes FROM gpt_v2_lineup_priors WHERE team_id=? AND asof_date<=? ORDER BY asof_date DESC""",(tid,g["game_date_eastern"])).fetchall()
    if not rows:return []
    stamp=rows[0][1]
    if (datetime.fromisoformat(g["game_date_eastern"]).date()-datetime.fromisoformat(stamp).date()).days>3:return []
    status={a["player_id"]:a["normalized_status"] for a in doc.get("availability_reports",[])}
    injury,_=artifact("injury-model.json");learned=(injury or {}).get("by_status",{})
    impact=json.loads(MODEL.read_text()) if MODEL.is_file() else {}
    if impact and (utc(impact["trained_at"])>=utc(g["tip_utc"]) or impact["prior_date_exclusive"]>g["game_date_eastern"]):impact={}
    out=[]
    for pid,date,n,start,minutes in rows:
        if date!=stamp or n<3 or minutes is None or pid not in rotation_info:continue
        hist=con.execute("""SELECT s.stats_json FROM player_game_stats s JOIN games g USING(game_id)
         WHERE s.player_id=? AND s.team_id=? AND g.game_date_eastern<? AND g.status='final' AND g.game_type='regular_season'
         AND s.source_id='nba_stats_archive' ORDER BY g.game_date_eastern DESC,g.game_id DESC LIMIT 20""",(pid,tid,g["game_date_eastern"])).fetchall()
        h=[json.loads(x[0]) for x in hist];h=[x for x in h if float(x.get("min") or 0)>0]
        if len(h)<3:continue
        mins=sum(float(x["min"]) for x in h)
        def total(k):return sum(float(x.get(k) or 0) for x in h)
        def rate(k,prior):return (total(k)+prior*50)/(mins+50)
        st=status.get(pid)
        if st in (None,"unknown"):
            st=rotation_info[pid].get("availability","unknown")
        if st=="out":p=0.
        elif st=="confirmed_available":p=1.
        elif st=="expected_available":p=1. # Conditional on the licensed source's expected rotation; not confirmed.
        else:
            learned_row=learned.get(st.replace("confirmed_","").title())
            if not learned_row or learned_row.get("play_probability") is None:
                return []  # Unknown availability is not silently treated as active.
            p=float(learned_row["play_probability"])
        out.append({"id":pid,"status":st,"p":float(p),"minutes":float(minutes),"start":float(start or 0),"fga":rate("fga",.32),"three":rate("fg3a",.13),"tov":rate("tov",.055),"reb":rate("reb",.16),"ast":rate("ast",.105),"fta":rate("fta",.1),"p2":(total("fgm")-total("fg3m")+10.4)/(max(0,total("fga")-total("fg3a"))+20),"p3":(total("fg3m")+7.2)/(total("fg3a")+20),"pft":(total("ftm")+7.8)/(total("fta")+10),"impact":impact.get("player_impact",{}).get(identifier(pid))})
    if len(out)<8:return []
    starters={x["player_id"] for x in line.get("players",[])}
    for player in out:
        player["source_starter"]=player["id"] in starters
    return out

def rotations(r,rng,n):
    m=len(r)
    active=rng.random((n,m))<np.array([x["p"] for x in r])
    # Invalid injury scenarios are removed, not silently filled with out players.
    valid=active.sum(axis=1)>=5
    if not np.any(valid):raise ValueError("No five-player eligible rotation")
    active=active[valid];n=len(active)
    w=np.array([max(.1,x["minutes"]) for x in r]);start=np.array([x["start"] for x in r])
    line=[]
    source_starters=np.array([x.get("source_starter",False) for x in r])
    for block in range(12):
        weight=w*(1+2*start if block==0 else 1)
        u=np.maximum(rng.random((n,m)),1e-12)
        rank=np.where(active,-np.log(u)/weight,np.inf)
        if block==0 and source_starters.any():rank=np.where(active & source_starters,-1.,rank)
        line.append(np.argpartition(rank,4,axis=1)[:,:5])
    return np.stack(line,axis=1),valid

def choose(rng,line,weights):
    w=np.maximum(1e-9,weights[line]);cdf=np.cumsum(w,axis=1)
    i=(cdf<rng.random((len(line),1))*cdf[:,-1:]).sum(axis=1)
    return line[np.arange(len(line)),i]

def simulate(home,away,rates,seed,n=10000):
    if min(len(home),len(away))<5:raise ValueError("Roster incomplete")
    rng=np.random.default_rng(seed)
    # Sample paired scenarios; align the accepted trial indexes.
    h,hvalid=rotations(home,rng,n);a,avalid=rotations(away,rng,n)
    joint=hvalid&avalid
    h=h[joint[hvalid]];a=a[joint[avalid]];n=len(h)
    if n<100:raise ValueError("Too few valid rotation scenarios")
    idx=np.arange(n)
    boxes=[np.zeros((n,len(r),4),dtype=np.float32) for r in (home,away)] # points, rebounds, assists, minutes
    arrays=[{k:np.asarray([x[k] for x in r],float) for k in ("fga","three","tov","reb","ast","fta","p2","p3","pft")} for r in (home,away)]
    for j,l in enumerate((h,a)):
        for block in range(12):
            np.add.at(boxes[j][:,:,3],(np.repeat(idx,5),l[:,block,:].ravel()),4)
    # Team expected event rates are fitted; this discrete allocation model
    # is experimental and must be backtested before promotion.
    rates=np.clip(np.asarray(rates),LOW,HIGH)
    poss=int(np.clip(round(np.mean(rates[:,0])),70,130))
    for j in (0,1):
        off=(h,a)[j];defense=(a,h)[j];rr=rates[j];p=arrays[j];opp=arrays[1-j]
        for k in range(poss):
            block=min(11,k*12//poss);L=off[:,block];D=defense[:,block]
            alive=rng.random(n)>=rr[1]
            for attempt in range(3):
                if not alive.any():break
                ft=alive&(rng.random(n)<min(.35,rr[6]/2))
                shooter=choose(rng,L,p["fta"])
                made=(rng.random(n)<np.clip(p["pft"][shooter],.35,.98)).astype(int)+(rng.random(n)<np.clip(p["pft"][shooter],.35,.98))
                np.add.at(boxes[j][:,:,0],(idx,shooter),made*ft)
                shot=alive&~ft
                is3=rng.random(n)<rr[3]
                s3=choose(rng,L,p["three"]);s2=choose(rng,L,np.maximum(.01,p["fga"]-p["three"]))
                shooter=np.where(is3,s3,s2)
                # Player rates shrink toward fitted team rate to avoid
                # doubling offense/defense adjustments.
                pct=np.where(is3,.7*p["p3"][shooter]+.3*rr[5],.7*p["p2"][shooter]+.3*rr[4])
                good=shot&(rng.random(n)<np.clip(pct,.1,.9))
                np.add.at(boxes[j][:,:,0],(idx,shooter),good*np.where(is3,3,2))
                assister=choose(rng,L,p["ast"])
                assist=good&(assister!=shooter)&(rng.random(n)<.65)
                np.add.at(boxes[j][:,:,2],(idx,assister),assist)
                miss=shot&~good
                orb=miss&(rng.random(n)<min(.5,rr[2]/max(.25,1-rr[4])))
                rebounder=choose(rng,L,p["reb"]);defender=choose(rng,D,opp["reb"])
                np.add.at(boxes[j][:,:,1],(idx,rebounder),orb)
                np.add.at(boxes[1-j][:,:,1],(idx,defender),miss&~orb)
                alive=orb
    score=[b[:,:,0].sum(axis=1) for b in boxes]
    return {"trials":n,"requested_trials":int(len(joint)),"expected_home_score_regulation":float(score[0].mean()),"expected_away_score_regulation":float(score[1].mean()),"regulation_win_share_half_ties":float(np.mean(score[0]>score[1])+.5*np.mean(score[0]==score[1])),"tie_rate":float(np.mean(score[0]==score[1])),"players":{p["id"]:{"pts_mean":float(boxes[j][:,i,0].mean()),"reb_mean":float(boxes[j][:,i,1].mean()),"ast_mean":float(boxes[j][:,i,2].mean()),"minutes_mean":float(boxes[j][:,i,3].mean()),"minutes_prior":p["minutes"],"availability":p["status"],"impact_per48":p["impact"]} for j,r in enumerate((home,away)) for i,p in enumerate(r)}}

def shadow(con,g,doc):
    event=doc.get("event_rate_shadow",{});rates=event.get("predicted_rates")
    if not rates:return None
    now=datetime.now(timezone.utc)
    if now>=utc(g["tip_utc"]):return None
    h,a=[roster(con,g,doc,t) for t in (g["home_team_id"],g["away_team_id"])]
    if min(len(h),len(a))<5:return None
    data=simulate(h,a,rates,int(hashlib.sha256(g["game_id"].encode()).hexdigest()[:8],16))
    for team,ps in (("home",h),("away",a)):
        known=[p for p in ps if p["impact"] is not None]
        data[team+"_impact_minutes_covered"]=sum(data["players"][p["id"]]["minutes_mean"] for p in known)
        data[team+"_weighted_impact_per48"]=sum(data["players"][p["id"]]["minutes_mean"]*p["impact"]/48 for p in known)
    return {**data,"version":"player-rotation-event-shadow-0.1","status":"SHADOW_UNVALIDATED","feature_cutoff_utc":iso(now),"note":"Four-minute rotation blocks, five players per side, prior player shot/usage rates and fitted team events; RotoWire expected availability is conditional, unknown players are excluded rather than promoted to active; selected starters are prioritized in the opening block; no overtime, validated player calibration or bet probabilities."}
