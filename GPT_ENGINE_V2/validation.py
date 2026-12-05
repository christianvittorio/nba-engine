"""Independent legacy benchmark and rolling season backtests."""
import argparse,json
from pathlib import Path
from datetime import datetime,timedelta,timezone
from zoneinfo import ZoneInfo
import numpy as np
from GPT_ENGINE_V2.learning import ROOT,load_history,train,prob_metrics,bands
from gpt_engine.v2.market_run import read_frozen_forecasts,read_jsonl
from gpt_engine.v2.contracts import utc

def legacy_benchmark():
    art=ROOT/"gpt_engine/v2/artifacts"
    docs=read_frozen_forecasts(art/"forecast_log.jsonl",ROOT)
    finals={}
    for r in read_jsonl(art/"final_observations.jsonl"):
        if utc(r["tip_utc"])<utc(r["observed_at_utc"]):
            if r["game_id"] not in finals or utc(r["observed_at_utc"])>utc(finals[r["game_id"]]["observed_at_utc"]):finals[r["game_id"]]=r
    rows=[]
    for d in docs:
        f=finals.get(d["game_id"])
        if not f or utc(d["tip_utc"])!=utc(f["tip_utc"]):continue
        h,a=f["home_score"],f["away_score"]
        if h==a:continue
        r=d["result"];rows.append({"date":d["game_date_eastern"],"id":d["game_id"],"p":r["home_win_probability"],"y":int(h>a),"total_error":r["expected_home_score"]+r["expected_away_score"]-h-a,"margin_error":r["expected_home_score"]-r["expected_away_score"]-h+a})
    today=datetime.now(ZoneInfo("America/New_York")).date()
    def stats(rows):
        p=np.asarray([x["p"] for x in rows]);y=np.asarray([x["y"] for x in rows])
        if not len(y):return {"games":0}
        return {**prob_metrics(p,y),"correct":int(np.sum((p>=.5)==y)),"total_mae":float(np.mean([abs(r["total_error"]) for r in rows])),"total_bias":float(np.mean([r["total_error"] for r in rows])),"margin_mae":float(np.mean([abs(r["margin_error"]) for r in rows]))}
    week=[r for r in rows if (today-timedelta(days=7)).isoformat()<=r["date"]<today.isoformat()]
    return {"all_frozen":stats(rows),"last_seven_completed_eastern_dates":stats(week),"period_start":(today-timedelta(days=7)).isoformat(),"period_end":(today-timedelta(days=1)).isoformat(),"ungraded":len(docs)-len(rows),"note":"Latest independently sourced final revisions, original pretip forecasts; Eastern period to reproduce legacy metric."}
def walk_forward(first,last):
    rows,audit=load_history(first,last)
    folds=[]
    for end in range(max(first+5,last-3),last+1):
        m=train([r for r in rows if r["season"]<=end],[a for a in audit if a["season"]<=end],end)
        folds.append({"holdout_season":end-1,"windows":m["fit_dates"],"metrics":m["validation"]["holdout"],"weights":m["weights"]})
        print("WALK_FORWARD",end-1,m["validation"]["holdout"]["calibrated_ensemble"],flush=True)
    return {"folds":folds,"note":"Each fold trains, selects and calibrates using earlier season segments only; current season is not used for selection. Historical reconstruction, not prospective."}
def main():
    p=argparse.ArgumentParser();p.add_argument("--first",type=int,required=True);p.add_argument("--last",type=int,required=True);p.add_argument("--output",type=Path,required=True);p.add_argument("--benchmark-only",action="store_true");a=p.parse_args()
    out={"legacy_benchmark":legacy_benchmark()}
    print("LEGACY",json.dumps(out),flush=True)
    if not a.benchmark_only:out["walk_forward"]=walk_forward(a.first,a.last)
    a.output.write_text(json.dumps(out,indent=2,allow_nan=False),encoding="utf-8")
if __name__=="__main__":main()
