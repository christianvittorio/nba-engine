"""Grade the same actual games, with no retrospective replacement of forecasts."""
import json
from collections import defaultdict
from datetime import datetime, timezone
import numpy as np
from GPT_ENGINE_V2.learning import prob_metrics,bands
from gpt_engine.v2.contracts import utc

def review(con,project):
    frozen={}
    for p in sorted((project/'Forecasts').glob('*/*.json')):
        d=json.loads(p.read_text())
        c=d.get('team_ensemble_shadow')
        if not c: continue
        tip=utc(d['tip_utc']);cut=utc(c['feature_cutoff_utc'])
        if not (utc(c['model_trained_at'])<=cut<tip and utc(d['cutoff_utc'])<tip): continue
        if c.get('missing_due_prior_games'): continue
        gid=d['game_id']
        if gid not in frozen or cut<utc(frozen[gid]['team_ensemble_shadow']['feature_cutoff_utc']): frozen[gid]=d
    versions=defaultdict(list)
    for gid,d in frozen.items():
        s=con.execute("SELECT s.team_id,s.stats_json FROM team_game_stats s JOIN games g USING(game_id) WHERE g.game_id=? AND g.status='final' AND s.source_id='nba_stats_archive'",(gid,)).fetchall()
        scores={r[0]:json.loads(r[1]).get('pts') for r in s}
        h,a=scores.get(d['home_team_id']),scores.get(d['away_team_id'])
        if h is None or a is None or h==a: continue
        c=d['team_ensemble_shadow'];base=d['result']
        versions[c['model_sha256']].append((int(h>a),base['home_win_probability'],c['home_win_probability'],abs(base['expected_home_score']-base['expected_away_score']-h+a),abs(c['expected_home_score']-c['expected_away_score']-h+a),abs(base['expected_home_score']+base['expected_away_score']-h-a),abs(c['expected_home_score']+c['expected_away_score']-h-a)))
    lines=['All games are paired by stable NBA game ID; earliest eligible forecast per game; incomplete final rows excluded.']
    for version,rows in versions.items():
        z=np.asarray(rows);y=z[:,0].astype(int);a=prob_metrics(z[:,1],y);b=prob_metrics(z[:,2],y)
        a.update(margin_mae=float(z[:,3].mean()),total_mae=float(z[:,5].mean()));b.update(margin_mae=float(z[:,4].mean()),total_mae=float(z[:,6].mean()))
        gate=len(y)>=200 and b['brier']<a['brier'] and b['log_loss']<a['log_loss'] and b['accuracy']>=a['accuracy']
        lines.append(json.dumps({'model_sha256':version,'baseline':a,'challenger':b,'confidence_coverage':bands(z[:,2],y),'review_gate':'ELIGIBLE_FOR_REVIEW' if gate else 'SHADOW_ONLY','automatic_promotion':False},sort_keys=True))
    if not versions:lines.append('No paired settled shadow games yet; no prospective accuracy claim.')
    return '\n\n'.join(lines)
