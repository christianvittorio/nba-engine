"""Chronological travel, altitude, fatigue and matchup challenger.
Arena city coordinates are geographic proxies, not actual travel itineraries.
Unmatched venues remain missing with an explicit coverage flag.
"""
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
from collections import defaultdict
import argparse,io,zipfile,urllib.request,json,math,unicodedata
import duckdb
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression,Ridge
from sklearn.preprocessing import StandardScaler
from GPT_ENGINE_V2.learning import load_history,dataset,prob_metrics,logit,identifier,STATS,WINDOWS
from data_foundation.build import read_season

SOURCE="https://download.geonames.org/export/dump/cities15000.zip"
US={"Arizona":"AZ","California":"CA","Colorado":"CO","Florida":"FL","Georgia":"GA","Illinois":"IL","Indiana":"IN","Louisiana":"LA","Massachusetts":"MA","Michigan":"MI","Minnesota":"MN","New York":"NY","North Carolina":"NC","Ohio":"OH","Oklahoma":"OK","Oregon":"OR","Pennsylvania":"PA","Tennessee":"TN","Texas":"TX","Utah":"UT","Wisconsin":"WI","District of Columbia":"DC","Nevada":"NV","New Jersey":"NJ","Washington":"WA","Maryland":"MD","Virginia":"VA","Connecticut":"CT"}
def norm(s):
    return "".join(c for c in unicodedata.normalize("NFKD",str(s)).casefold() if c.isalnum())
def coordinates():
    req=urllib.request.Request(SOURCE,headers={"User-Agent":"NBA-research-context/1.0"})
    with urllib.request.urlopen(req,timeout=60) as r:raw=r.read()
    z=zipfile.ZipFile(io.BytesIO(raw))
    result=defaultdict(list)
    for line in z.read("cities15000.txt").decode().splitlines():
        c=line.split("\t")
        if c[8] not in ("US","CA"):continue
        try:
            item={"lat":float(c[4]),"lon":float(c[5]),"tz":c[17],"elevation":float(c[15] or c[16]),"geoname_id":c[0]}
        except (ValueError,IndexError):continue
        for name in set((norm(c[1]),norm(c[2]))):
            result[(c[8],c[10],name)].append(item)
    return result
def venue(city,state,lookup):
    s=str(state).strip();us=US.get(s,s.upper())
    key=("CA","08",norm(city)) if s.casefold() in ("ontario","on") else ("US",us,norm(city))
    hits=lookup.get(key,[])
    return hits[0] if len(hits)==1 else None
def distance(a,b):
    p,q=math.radians(a["lat"]),math.radians(b["lat"])
    dlat=q-p;dlon=math.radians(b["lon"]-a["lon"])
    h=math.sin(dlat/2)**2+math.cos(p)*math.cos(q)*math.sin(dlon/2)**2
    return 6371*2*math.asin(min(1,math.sqrt(h)))
def context_rows(rows,schedule,lookup):
    hist={};out=[];coverage=0
    for r in sorted(rows,key=lambda x:(x["date"],x["id"])):
        info=schedule.get(r["id"],{})
        loc=venue(info.get("arena_city",""),info.get("arena_state",""),lookup)
        stamp=info.get("start_time")
        if loc:coverage+=1
        values=[]
        for side in ("home","away"):
            tid=r[side]["id"];prior=hist.get(tid)
            if loc and prior and prior[0] and stamp is not None:
                old,t=prior
                km=distance(old,loc)
                dt=stamp.to_pydatetime() if hasattr(stamp,"to_pydatetime") else stamp
                change=(dt.astimezone(ZoneInfo(loc["tz"])).utcoffset()-dt.astimezone(ZoneInfo(old["tz"])).utcoffset()).total_seconds()/3600
                values.extend([km/1000,change,abs(change),loc["elevation"]/1000,(loc["elevation"]-old["elevation"])/1000,0.])
            else:
                values.extend([0.,0.,0.,loc["elevation"]/1000 if loc else 0.,0.,1.])
            hist[tid]=(loc,stamp)
        values.extend([values[i]-values[6+i] for i in range(6)])
        out.append(values)
    return np.asarray(out),coverage
def run(first,last):
    rows,audit=load_history(first,last)
    (X,y,margins,totals,elo,days,seasons),_=dataset(rows,last-1)
    schedule={}
    with duckdb.connect() as c:
        for year in range(first,last+1):
            d=read_season(c,"schedule",year)
            for r in d.to_dict("records"):schedule[identifier(r["game_id"]).zfill(10)]=r
    lookup=coordinates();travel,known=context_rows(rows,schedule,lookup)
    # Explicit interaction variables derived from prior-20 team rate features.
    stride=len(STATS)+2;width=(len(WINDOWS)+2)*stride+6;k=2*stride
    h=X[:,k:k+len(STATS)];a=X[:,width+k:width+k+len(STATS)]
    matchup=np.column_stack([h[:,1]-a[:,2],a[:,1]-h[:,2],h[:,1]*a[:,2],a[:,1]*h[:,2],h[:,3]-a[:,3],h[:,5]*a[:,4],a[:,5]*h[:,4]])
    extra=np.column_stack([X,travel,matchup])
    tr=seasons<last-2;ca=(seasons==last-2)&(days>=f"{last-2}-02-01");te=seasons==last-1
    results={}
    for label,xx in (("core",X),("travel_matchup",extra)):
        s=StandardScaler().fit(xx[tr]);z=s.transform(xx)
        classifier=LogisticRegression(C=.05,max_iter=1000).fit(z[tr],y[tr])
        p=classifier.predict_proba(z)[:,1]
        cal=LogisticRegression(C=.4).fit(logit(p[ca]).reshape(-1,1),y[ca])
        p=cal.predict_proba(logit(p[te]).reshape(-1,1))[:,1]
        m=Ridge(alpha=100).fit(z[tr],margins[tr])
        results[label]={**prob_metrics(p,y[te]),"margin_mae":float(np.mean(abs(m.predict(z[te])-margins[te])))}
    return {"status":"SHADOW_RESEARCH","source":SOURCE,"total_games":len(rows),"venue_matches":known,"paired_travel_coverage":float(np.mean((travel[:,5]==0)&(travel[:,11]==0))),"results":results,"limitations":"City-center straight-line distance and elevation; no actual travel itinerary, arena altitude measurement or coach tactical assignments. Unknown venues explicitly flagged. Historical reconstruction only."}
def main():
    p=argparse.ArgumentParser();p.add_argument("--first",type=int,required=True);p.add_argument("--last",type=int,required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    r=run(a.first,a.last);a.output.write_text(json.dumps(r,indent=2,allow_nan=False));print(json.dumps(r),flush=True)
if __name__=="__main__":main()
