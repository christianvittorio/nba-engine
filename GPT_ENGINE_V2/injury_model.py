"""Historical point-in-time availability, minutes and replacement-impact research.
Uses actual postgame status only as a target, never as a pregame input.
"""
from pathlib import Path
import argparse,json
import duckdb
import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge
from GPT_ENGINE_V2.learning import History,by_day,prob_metrics
from GPT_ENGINE_V2.event_model import source_frame

STATUSES=("Out","Doubtful","Questionable","Probable","Available")
def samples(db,first,last):
    parts=[]
    with duckdb.connect(str(db),read_only=True) as c:
        tables={x[0] for x in c.execute("SHOW TABLES").fetchall()}
        for y in range(max(2019,first),last+1):
            if not {f"injury_report_{y}",f"player_game_status_{y}"}<=tables:continue
            q=f"""
            WITH p AS (SELECT player_id,team_id,game_date,game_id,min,pts,
              avg(min) OVER w AS prior_minutes,avg(pts) OVER w AS prior_points
              FROM player_game_logs_{y}
              WHERE starts_with(lpad(CAST(game_id AS VARCHAR),10,'0'),'002')
              WINDOW w AS(PARTITION BY player_id,team_id ORDER BY game_date ROWS BETWEEN 9 PRECEDING AND CURRENT ROW)),
            r AS(SELECT i.*,s.start_time FROM injury_report_{y} i JOIN schedule_{y} s USING(game_id)
              WHERE i.report_time<=s.start_time-INTERVAL '2 hours'
              AND i.report_time>=s.start_time-INTERVAL '36 hours'
              AND starts_with(lpad(CAST(i.game_id AS VARCHAR),10,'0'),'002')
              QUALIFY i.report_time=max(i.report_time) OVER(PARTITION BY i.game_id)),
            joined AS(SELECT r.*,p.prior_minutes,p.prior_points
              FROM r ASOF LEFT JOIN p ON r.player_id=p.player_id AND r.team_id=p.team_id AND r.game_date>p.game_date)
            SELECT j.game_id,j.team_id,j.player_id,j.status,j.report_time,j.start_time,j.prior_minutes,j.prior_points,
            s.played,s.starter,CASE WHEN s.played=false THEN 0 WHEN s.played THEN a.min END AS actual_minutes
            FROM joined j LEFT JOIN player_game_status_{y} s ON j.game_id=s.game_id AND j.player_id=s.player_id AND j.team_id=s.team_id
            LEFT JOIN player_game_logs_{y} a ON j.game_id=a.game_id AND j.player_id=a.player_id AND j.team_id=a.team_id
            """
            d=c.execute(q).df();d["season"]=y;parts.append(d)
    if not parts:raise ValueError("No verified official injury samples")
    return pd.concat(parts,ignore_index=True)
def train(db,first,last):
    d=samples(db,first,last)
    d=d[d.status.isin(STATUSES)].copy()
    d["known_prior"]=d.prior_minutes.notna()
    fit=d[(d.season<last-2)&d.played.notna()&d.known_prior]
    test=d[(d.season==last-1)&d.played.notna()&d.known_prior].copy()
    if len(fit)<500 or len(test)<100:raise ValueError("Insufficient injury evidence")
    rates={}
    for s in STATUSES:
        z=fit[fit.status==s];t=test[test.status==s]
        # Empirical smoothing, without pretending an unlisted player is healthy.
        p=(float(z.played.sum())+1)/(len(z)+2)
        played=z[z.played & z.actual_minutes.notna() & (z.prior_minutes>0)]
        factor=float(np.clip(np.median(played.actual_minutes/played.prior_minutes),.4,1.5)) if len(played) else 1.
        rates[s]={"training_n":len(z),"play_probability":p,"minute_ratio_if_played":factor,"holdout_n":len(t),"holdout_play_rate":float(t.played.mean()) if len(t) else None}
    test["p"]=test.status.map(lambda s:rates[s]["play_probability"])
    test["pred_minutes"]=test.prior_minutes*test.p*test.status.map(lambda s:rates[s]["minute_ratio_if_played"])
    usable=test.dropna(subset=["actual_minutes"])
    metrics={**prob_metrics(test.p.to_numpy(),test.played.astype(int).to_numpy()),"minutes_mae":float(np.mean(abs(usable.pred_minutes-usable.actual_minutes))),"naive_prior_minutes_mae":float(np.mean(abs(usable.prior_minutes-usable.actual_minutes))),"played_start_rate":float(test.loc[test.played,"starter"].mean()) if test.played.any() else None}
    # Team-level observational injury effect; expected lost production uses only
    # pregame reports and prior minutes. Control for earlier team scoring margin.
    from GPT_ENGINE_V2.event_model import feature_frame
    team,_=feature_frame(source_frame(db,first,last))
    avail=d[d.known_prior].copy()
    avail["lost_minutes"]=avail.prior_minutes*(1-avail.status.map(lambda s:rates[s]["play_probability"]))
    avail["lost_points"]=avail.prior_points.fillna(0)*(1-avail.status.map(lambda s:rates[s]["play_probability"]))
    agg=avail.groupby(["season","game_id","team_id"])[["lost_minutes","lost_points"]].sum().reset_index()
    team=team.merge(agg,on=["season","game_id","team_id"],how="inner")
    rows=[]
    for _,g in team.groupby("game_id"):
        if len(g)!=2 or set(g.home)!={0,1}:continue
        h,a=g.sort_values("home",ascending=False).iloc[0],g.sort_values("home",ascending=False).iloc[1]
        # Prior boxscore efficiency proxy from fitted-event inputs; no actual
        # current-game rates, scores or actual starters in the input.
        base=[h["pre_"+k]-a["pre_"+k] for k in ("two_make_rate","three_make_rate","turnovers_per_possession","offensive_rebounds_per_possession","fta_per_possession")]
        rows.append([int(h.season),h.pts-a.pts,*base,h.venue,h.lost_minutes-a.lost_minutes,h.lost_points-a.lost_points])
    z=np.asarray(rows,float)
    impact={"status":"insufficient paired team reports"}
    if len(z):
        tr=z[:,0]<last-2;te=z[:,0]==last-1
        if tr.sum()>=200 and te.sum()>=100:
            b=Ridge(alpha=100).fit(z[tr,2:-2],z[tr,1]);m=Ridge(alpha=100).fit(z[tr,2:],z[tr,1])
            impact={"status":"SHADOW_RESEARCH","training_games":int(tr.sum()),"holdout_games":int(te.sum()),"baseline_margin_mae":float(np.mean(abs(b.predict(z[te,2:-2])-z[te,1]))),"injury_margin_mae":float(np.mean(abs(m.predict(z[te,2:])-z[te,1]))),"coefficients":m.coef_.tolist(),"intercept":float(m.intercept_),"note":"Observational, limited to games with matched reports on both teams; no causal player value or confirmed starter claim."}
    return {"version":"official-availability-impact-0.1","status":"SHADOW_RESEARCH","source_rows":len(d),"missing_outcome_or_prior":int((~d.known_prior|d.played.isna()).sum()),"by_status":rates,"holdout":metrics,"team_impact":impact,"limitations":"Historical reports are archived near tip; exact T-2h snapshots may be sparse. Actual starter and participation are targets, not pregame evidence. No lineup confirmation feed."}
def main():
    p=argparse.ArgumentParser();p.add_argument("--db",type=Path,required=True);p.add_argument("--first",type=int,required=True);p.add_argument("--last",type=int,required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    out=train(a.db,a.first,a.last);a.output.write_text(json.dumps(out,indent=2,allow_nan=False),encoding="utf-8");print(json.dumps(out),flush=True)
if __name__=="__main__":main()
