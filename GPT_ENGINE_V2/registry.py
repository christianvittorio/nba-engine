"""Bounded active candidate cohort; frozen hash identifies exact artifact.
Keep incumbent and candidates active for 35 days; latest candidate always enters.
"""
from datetime import datetime,timedelta,timezone
import hashlib,json
from pathlib import Path
from GPT_ENGINE_V2.learning import ROOT,MODEL,shadow
from gpt_engine.v2.contracts import utc
PROJECT=ROOT/"GPT_ENGINE_V2"
def active_paths(project=PROJECT,now=None):
    now=now or datetime.now(timezone.utc)
    paths=[project/"Models/challenger.json",*sorted((project/"Models/Candidates").glob("*/*/challenger.json"))]
    champion=project/"Models/champion.json"
    champion_sha=json.loads(champion.read_text()).get("model_sha256") if champion.is_file() else None
    out=[];seen=set();new=[]
    for path in paths:
        if not path.is_file():continue
        raw=path.read_bytes();sha=hashlib.sha256(raw).hexdigest()
        if sha in seen:continue
        seen.add(sha);m=json.loads(raw)
        dates=m.get("fit_dates",{})
        # Reject invalid chronological artifacts, including superseded first adaptive experiment.
        if not dates.get("train_before") or not dates["train_before"]<dates.get("selection_end","")<dates.get("calibration_end",""):continue
        stamp=utc(m["trained_at"])
        if stamp>now:continue
        if path==paths[0] or sha==champion_sha:out.append(path)
        elif now-stamp<=timedelta(days=35):new.append((stamp,path))
    # Weekly training => typically five candidates. Keep oldest eligible cohort
    # plus newest, never drop a promoted artifact merely because it is old.
    recent=sorted(new,key=lambda x:x[0])
    out.extend(p for _,p in (recent if len(recent)<=5 else recent[:4]+recent[-1:]))
    return out
def predict_active(con,g,project=PROJECT):
    values=[];errors=[]
    for path in active_paths(project):
        try:
            d=shadow(con,g,model_path=path)
            if d:values.append(d)
        except Exception as e:errors.append({"artifact":str(path.relative_to(project)),"error":type(e).__name__})
    return values,errors
