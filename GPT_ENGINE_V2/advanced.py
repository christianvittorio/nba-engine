"""Independent LightGBM/XGBoost/CatBoost benchmark and chronological stack."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,json,hashlib
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from lightgbm import LGBMClassifier,Booster
from xgboost import XGBClassifier
from catboost import CatBoostClassifier
from GPT_ENGINE_V2.learning import ROOT,load_history,dataset,prob_metrics,bands,logit,sigmoid,linear_export,linear_apply,History,db_history,by_day,identifier
from gpt_engine.v2.contracts import utc,iso
MODEL=ROOT/"GPT_ENGINE_V2/Models/Advanced"
VERSION="advanced-stack-0.1"
def train(first,last,output):
    rows,audit=load_history(first,last)
    (X,y,margin,total,elo,days,seasons),checkpoint=dataset(rows,last-1)
    sel_year=last-2;boundary=f"{sel_year}-02-01"
    tr=seasons<sel_year;se=(seasons==sel_year)&(days<boundary);ca=(seasons==sel_year)&(days>=boundary)
    te=seasons==last-1;cu=seasons==last
    weights=np.power(.83,sel_year-1-seasons[tr])
    models={
        "lightgbm":LGBMClassifier(n_estimators=140,num_leaves=15,max_depth=4,learning_rate=.035,min_child_samples=50,reg_lambda=8,verbosity=-1,n_jobs=2,random_state=41),
        "xgboost":XGBClassifier(n_estimators=140,max_depth=3,learning_rate=.035,min_child_weight=15,reg_lambda=12,subsample=.9,colsample_bytree=.85,n_jobs=2,random_state=41),
        "catboost":CatBoostClassifier(iterations=160,depth=4,learning_rate=.035,l2_leaf_reg=12,verbose=False,thread_count=2,random_seed=41,allow_writing_files=False)}
    P=[elo]
    for name,m in models.items():
        m.fit(X[tr],y[tr],sample_weight=weights)
        P.append(m.predict_proba(X)[:,1])
    scale=StandardScaler().fit(X[tr]);Z=scale.transform(X)
    lr=LogisticRegression(C=.05,max_iter=1000).fit(Z[tr],y[tr],sample_weight=weights)
    P.append(lr.predict_proba(Z)[:,1])
    P=np.column_stack(P)
    # Stacker learns only from chronologically later selection predictions.
    stack=LogisticRegression(C=.15).fit(logit(P[se]),y[se])
    raw=stack.predict_proba(logit(P))[:,1]
    cal=LogisticRegression(C=.4).fit(logit(raw[ca]).reshape(-1,1),y[ca])
    calibrated=cal.predict_proba(logit(raw).reshape(-1,1))[:,1]
    report={}
    for name,mask in (("holdout",te),("current_reconstruction",cu)):
        if not mask.any():continue
        report[name]={k:prob_metrics(P[mask,i],y[mask]) for i,k in enumerate(("elo",*models,"logistic"))}
        report[name]["stack_raw"]=prob_metrics(raw[mask],y[mask])
        report[name]["stack_calibrated"]=prob_metrics(calibrated[mask],y[mask])
        report[name]["confidence_coverage"]=bands(calibrated[mask],y[mask])
    output.mkdir(parents=True,exist_ok=True)
    models["lightgbm"].booster_.save_model(str(output/"lightgbm.txt"))
    models["xgboost"].save_model(str(output/"xgboost.json"))
    models["catboost"].save_model(str(output/"catboost.cbm"))
    hashes={n:hashlib.sha256((output/n).read_bytes()).hexdigest() for n in ("lightgbm.txt","xgboost.json","catboost.cbm")}
    meta={"version":VERSION,"trained_at":iso(datetime.now(timezone.utc)),"training_through":str(max(days[tr])),"selection_through":str(max(days[se])),"calibration_through":str(max(days[ca])),"holdout_season":last-1,"current_season":last,"hashes":hashes,"checkpoint":checkpoint,"logistic":linear_export(lr),"mean":scale.mean_.tolist(),"scale":scale.scale_.tolist(),"stack":linear_export(stack),"calibration":linear_export(cal),"validation":report,"qualification":"Historical team-level research, no lineup/availability features. Holdout examined before by other models, not pristine."}
    (output/"metadata.json").write_text(json.dumps(meta,allow_nan=False),encoding="utf-8")
    (output/"evidence.json").write_text(json.dumps({k:v for k,v in meta.items() if k!="checkpoint"},indent=2,allow_nan=False),encoding="utf-8")
    print(json.dumps(report,allow_nan=False),flush=True)
def shadow(con,g,model_dir=MODEL):
    p=model_dir/"metadata.json"
    if not p.is_file():return None
    m=json.loads(p.read_text());now=datetime.now(timezone.utc)
    if not utc(m["trained_at"])<=now<utc(g["tip_utc"]):return None
    if m["current_season"]!=g["season"]:return None
    for f,h in m["hashes"].items():
        if hashlib.sha256((model_dir/f).read_bytes()).hexdigest()!=h:raise ValueError("Model artifact hash mismatch")
    hist=History(m["checkpoint"])
    for group in by_day(db_history(con,g["season"],g["game_date_eastern"],hist.last)):
        hist.begin(group[0]["season"]);hist.update_day(group)
    hist.begin(g["season"])
    x,ep=hist.features({"date":g["game_date_eastern"],"season":g["season"],"home":{"id":identifier(g["home_team_id"])},"away":{"id":identifier(g["away_team_id"])},"neutral":bool(g["neutral_site"])})
    X=x.reshape(1,-1)
    lgb=Booster(model_file=str(model_dir/"lightgbm.txt"))
    xgb=XGBClassifier();xgb.load_model(str(model_dir/"xgboost.json"))
    cat=CatBoostClassifier();cat.load_model(str(model_dir/"catboost.cbm"))
    lr=float(sigmoid(linear_apply(m["logistic"],(X-np.asarray(m["mean"]))/np.asarray(m["scale"])))[0])
    vals=np.array([ep,lgb.predict(X)[0],xgb.predict_proba(X)[0,1],cat.predict_proba(X)[0,1],lr])
    raw=float(sigmoid(linear_apply(m["stack"],logit(vals.reshape(1,-1))))[0])
    cp=float(sigmoid(linear_apply(m["calibration"],logit(np.array([[raw]]))))[0])
    return {"version":VERSION,"status":"SHADOW_ONLY","model_trained_at":m["trained_at"],"feature_cutoff_utc":iso(now),"model_sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"home_win_probability":cp,"component_home_probabilities":dict(zip(("elo","lightgbm","xgboost","catboost","logistic"),map(float,vals))),"latest_final_date":hist.last,"qualification":"Historically calibrated, not prospectively validated; not promoted."}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--first",type=int,required=True);p.add_argument("--last",type=int,required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args();train(a.first,a.last,a.output)
