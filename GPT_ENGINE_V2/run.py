"""Manila-day runner. Legacy engines are read-only dependencies, not destinations."""
import argparse
import json
import os
import sqlite3
import subprocess
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

from gpt_engine.v2.contracts import iso, utc
from gpt_engine.v2.market_value import _validate_quote
from GPT_ENGINE_V2.screen import screen
from GPT_ENGINE_V2.learning import shadow, MODEL
from GPT_ENGINE_V2.prospective import review as prospective_review
from GPT_ENGINE_V2.comparison import comparison
from GPT_ENGINE_V2.monitor import primary
from GPT_ENGINE_V2.registry import predict_active
from GPT_ENGINE_V2.live_evidence import event_shadow, injury_shadow
from GPT_ENGINE_V2.projected_lineups import projected
from GPT_ENGINE_V2.player_sim import shadow as player_shadow
from GPT_ENGINE_V2.lineup_strength import shadow as lineup_strength_shadow
from GPT_ENGINE_V2.readiness import inspect, game_checks, market_context, sha

ROOT=Path(__file__).resolve().parents[1]
PROJECT=ROOT/'GPT_ENGINE_V2'
MANILA=ZoneInfo('Asia/Manila')
CATEGORIES={'Pregame':'pregame','Player-Props':'player-props','Moneyline':'moneyline','Parlays':'parlays','Niche':'niche','Model-Reviews':'model-review'}
LEGACY=ROOT/'gpt_engine/v2/artifacts/reports'

def now_utc():
    return datetime.now(timezone.utc)

def window(tips, now):
    if not tips: return 'NO_GAMES'
    first=min(tips)
    if now>=first: return 'AFTER_FIRST_TIP'
    if now<first-timedelta(hours=2): return 'TOO_EARLY'
    return 'ELIGIBLE'

def report_name(category,day):
    return ('nba-gpt-v2-' if category=='Pregame' else '')+day+'-'+CATEGORIES[category]+'.md'

def complete(day):
    marker=PROJECT/'Manifests'/day[:7]/(day+'.json')
    if not marker.is_file(): return False
    try:
        obj=json.loads(marker.read_text())
        return inspect(PROJECT,day)['status']=='READY'
    except (ValueError,OSError): return False

def gate(preview_day=None,game_id=None):
    if preview_day and game_id:
        raise ValueError('Preview day and game-specific refresh cannot be combined')
    from gpt_engine.v2.ingest import source_schedule
    import pandas as pd
    now=now_utc(); local=now.astimezone(MANILA); day=local.date().isoformat()
    if preview_day:
        target=datetime.fromisoformat(preview_day).date()
        if target!=local.date()+timedelta(days=1):raise ValueError('Preview only supports the next Philippine date')
        local=datetime.combine(target,datetime.min.time(),tzinfo=MANILA);day=preview_day
    season=local.year+(local.month>=7)
    sched=source_schedule(season)
    tips=[];game_ids=[]
    for row in sched.itertuples(index=False):
        if pd.isna(row.home_team_id) or pd.isna(row.away_team_id): continue
        if pd.isna(row.start_time):
            if str(row.game_date)[:10] in ((local.date()-timedelta(days=1)).isoformat(),day):
                raise ValueError('Named game missing official start time')
            continue
        t=utc(iso(row.start_time))
        if t.astimezone(MANILA).date()==local.date():
            tips.append(t)
            from GPT_ENGINE_V2.learning import identifier
            game_ids.append('game:nba:'+identifier(row.game_id).zfill(10))
    if game_id:
        selected=[(t,gid) for t,gid in zip(tips,game_ids) if gid==game_id]
        if len(selected)!=1:
            raise ValueError('Requested game ID is not on the current Philippine-date slate: '+game_id)
        tips=[selected[0][0]]
        game_ids=[selected[0][1]]
        state='SINGLE_GAME_ELIGIBLE' if now<tips[0] else 'AFTER_TARGET_TIP'
    else:
        state=('PREVIEW_ELIGIBLE' if tips and now<min(tips) else 'NO_GAMES' if not tips else 'AFTER_FIRST_TIP') if preview_day else ('ALREADY_COMPLETE' if complete(day) else window(tips,now))
    result={'date':day,'state':state,'game_count':len(tips),'game_ids':game_ids,'first_tip':iso(min(tips)) if tips else None,'checked_at':iso(now)}
    print(json.dumps(result))
    if os.environ.get('GITHUB_OUTPUT'):
        with open(os.environ['GITHUB_OUTPUT'],'a',encoding='utf-8') as f:
            f.write('state='+state+'\n')
            f.write('eligible='+str(state in ('ELIGIBLE','PREVIEW_ELIGIBLE','SINGLE_GAME_ELIGIBLE')).lower()+'\n')
            f.write('date='+day+'\n')
            f.write('game_ids='+','.join(sorted(game_ids))+'\n')
    return result

def read_quotes(path):
    out=[]
    if path and path.is_file():
        for line in path.read_text(encoding='utf-8').splitlines():
            if line.strip():
                try: out.append(_validate_quote(json.loads(line)))
                except (ValueError,KeyError,TypeError): pass
    return out

def pct(pair):
    return f'{pair[0]}/{pair[1]} ({pair[0]/pair[1]:.1%})' if pair[1] else '0/0 (N/A)'

def markdown_table(rows):
    h=['Player','Stat / line','Season','Last 10','Top-10 split','Opp rank','Pos','Odds','Book / quote UTC','Minutes','Availability','Status / reason']
    lines=['| '+' | '.join(h)+' |','|'+'|'.join(['---']*len(h))+'|']
    permitted=os.getenv('GPT_V2_ODDS_REDISTRIBUTION_ALLOWED')=='true'
    for x in rows:
        price=('not quoted' if x['odds'] is None else f"{x['odds']:.2f}" if permitted else '>=1.50' if x['odds']>=1.50 else '<1.50')
        fields=[x['player'],f"{x['stat']} {x['side']} {x['line']:g}",pct(x['season']),pct(x['last10']),pct(x['dvp'])+' / '+x.get('dvp_method','unknown')+' / rankable '+str(x.get('dvp_rankable','N/A')),str(x['rank'] or 'N/A'),(x['position'] or 'unknown')+(' / '+x['position_source']['asof_date'] if x.get('position_source') else ''),price,(x['book'] or 'none')+' / '+str(x['quote_time'] or 'N/A'),f"{x['minutes']:.1f}" if x['minutes'] is not None else 'N/A',x['availability'],x['status']+' — '+('; '.join(x['reasons']) or 'all historical gates met; not calibrated')]
        lines.append('| '+' | '.join(str(v).replace('|','/') for v in fields)+' |')
    return '\n'.join(lines)

def market_lines(g,quotes,doc,now):
    groups=defaultdict(dict)
    for q in quotes:
        if q['game_id']!=g['game_id'] or q['market_type']!='moneyline' or utc(q['tip_utc'])!=utc(g['tip_utc']): continue
        r=q.get('retrieved_at_utc')
        if not r or not utc(r)<=now or now-utc(r)>timedelta(minutes=90) or now-utc(q['observed_at_utc'])>timedelta(minutes=90): continue
        groups[(q['book'],q['observed_at_utc'],r)][q['selection']]=q
    lines=[]; count=0
    permitted=os.getenv('GPT_V2_ODDS_REDISTRIBUTION_ALLOWED')=='true'
    for (book,stamp,retrieved),pair in sorted(groups.items()):
        if set(pair)!={'home','away'}: continue
        a,h=pair['away']['decimal_odds'],pair['home']['decimal_odds']
        p=(1/a)/(1/a+1/h); count+=1
        prices=f'{a:.3f} / {h:.3f}' if permitted else 'withheld (redistribution permission not established)'
        compare='not compared: no matching model cutoff'
        if doc and utc(retrieved)<=utc(doc['cutoff_utc']) and utc(doc['cutoff_utc'])-utc(retrieved)<=timedelta(minutes=30):
            adjusted=(doc.get('result',{}).get('injury_adjusted') or {}).get('home_win_probability')
            if adjusted is not None:
                compare=f"injury-adjusted conditional home model minus no-vig market: {adjusted-(1-p):+.1%}"
            else:
                compare='not compared: injury-adjusted model unavailable'
        lines.append(f'- {book}; odds away/home: {prices}; no-vig away/home {p:.1%}/{1-p:.1%}; source {stamp}; retrieved {retrieved}; {compare}.')
    if not lines: lines=['- No verified current two-way moneyline pair; no market probability or edge inferred.']
    return '\n'.join(lines),count

def grade(con,day):
    from gpt_engine.v2.research import VERSION as CURRENT_MODEL_VERSION
    errors=[]; brier=[]; wins=0
    frozen={}
    for p in (PROJECT/'Forecasts').glob('*/*.json'):
        try:
            doc=json.loads(p.read_text())
            gid=doc['game_id']
            if doc.get('model_version')!=CURRENT_MODEL_VERSION: continue
            if utc(doc['cutoff_utc'])>=utc(doc['tip_utc']): continue
            if gid not in frozen or utc(doc['cutoff_utc'])<utc(frozen[gid]['cutoff_utc']):
                frozen[gid]=doc
        except (ValueError,KeyError,TypeError): continue
    for d in frozen.values():
        try:
            tip=utc(d['tip_utc'])
            age=(datetime.fromisoformat(day).date()-tip.astimezone(MANILA).date()).days
            if not 1<=age<=7 or utc(d['cutoff_utc'])>=tip: continue
            rows=con.execute("SELECT s.team_id,s.stats_json FROM team_game_stats s JOIN games g USING(game_id) WHERE g.game_id=? AND g.status='final' AND s.source_id='nba_stats_archive'",(d['game_id'],)).fetchall()
            scores={r[0]:json.loads(r[1]).get('pts') for r in rows}
            h,a=scores.get(d['home_team_id']),scores.get(d['away_team_id'])
            if h is None or a is None or h==a: continue
            result=d['result']; probability=result['home_win_probability']; outcome=int(h>a)
            brier.append((probability-outcome)**2)
            errors.append(abs(result['expected_home_score']+result['expected_away_score']-h-a))
            wins+=int((probability>=.5)==bool(outcome))
        except (KeyError,ValueError,TypeError): continue
    n=len(errors)
    return f'New project: {n} independently graded prior-week games. '+(f'Winner accuracy {wins}/{n}; Brier {sum(brier)/n:.4f}; total MAE {sum(errors)/n:.2f}.' if n else 'No eligible new-project forecasts settled; Brier and MAE unavailable.')

def build(args):
    from gpt_engine.v2 import research
    from gpt_engine.v2.niche_streaks import render_daily_niches, missing_prior_finals
    from gpt_engine.v2.feature_ablation import load_teams
    from gpt_engine.v2.situational_streaks import add_finished_game_context, season_from_eastern_date
    start=now_utc(); day=start.astimezone(MANILA).date().isoformat()
    preview=getattr(args,'preview_day',None)
    target_game_id=getattr(args,'game_id',None)
    if preview and target_game_id: raise ValueError('Preview day and game-specific refresh cannot be combined')
    if preview:
        if datetime.fromisoformat(preview).date()!=start.astimezone(MANILA).date()+timedelta(days=1):raise ValueError('Preview only supports tomorrow PHT')
        day=preview
    elif complete(day) and not target_game_id: return 0
    output=args.output; output.mkdir(parents=True,exist_ok=True)
    con=sqlite3.connect(args.db); con.row_factory=sqlite3.Row
    games=[dict(x) for x in con.execute("SELECT * FROM games WHERE tip_utc IS NOT NULL AND status NOT IN ('postponed','cancelled') ORDER BY tip_utc,game_id") if utc(x['tip_utc']).astimezone(MANILA).date().isoformat()==day]
    if target_game_id:
        games=[g for g in games if g["game_id"]==target_game_id]
        if len(games)!=1: raise ValueError("Requested game ID is not scheduled for the current PHT date: "+target_game_id)
    expected=getattr(args,'expected_game_ids',None)
    if expected and {g['game_id'] for g in games}!=set(expected.split(',')):
        raise ValueError('Ingested slate differs from official gate slate; refusing partial coverage')
    tips=[utc(g['tip_utc']) for g in games]
    if target_game_id:
        if not tips or start>=min(tips):
            print('Target game has already tipped; refusing a post-tip forecast.')
            return 2
    elif (not tips or start>=min(tips)) if preview else window(tips,start)!='ELIGIBLE':
        print('No eligible full-slate build at actual start; no late pregame generated.')
        return 2
    names=dict(con.execute('SELECT team_id,current_name FROM teams').fetchall())
    labels={g['game_id']:f"{names[g['away_team_id']]} @ {names[g['home_team_id']]}" for g in games}
    dates=sorted({g['game_date_eastern'] for g in games})
    forecasts=output/'Forecasts'/day[:7]; forecasts.mkdir(parents=True,exist_ok=True)
    # Redirect all writes from the legacy simulator to this isolated staging folder.
    research.REPORTS=forecasts
    from GPT_ENGINE_V2.official_availability import official_asof
    research.asof_availability=official_asof
    failures=[]
    research.BLOCKED_GAMES.clear()
    for et in dates:
        try:
            research.run_day(str(args.db),et,n=args.simulations,only_game_ids={g['game_id'] for g in games if g['game_date_eastern']==et})
        except Exception as ex: failures.append('Simulator '+et+': '+type(ex).__name__)
    docs={}
    for p in forecasts.glob('*.json'):
        d=json.loads(p.read_text(encoding='utf-8'))
        if d['game_id'] in labels and utc(d['cutoff_utc'])<utc(d['tip_utc']): docs[d['game_id']]=d
    # Store a separately labeled challenger beside the original simulator output.
    challenger_errors=[]
    for g in games:
        d=docs.get(g['game_id'])
        if not d: continue
        try:
            candidates,errors=predict_active(con,g,PROJECT)
            challenger_errors.extend(labels[g['game_id']]+': '+str(e) for e in errors)
            if candidates:
                d['team_ensemble_shadow']=candidates[0]
                d['active_challengers']=candidates
                for candidate in candidates:
                    promoted=primary(candidate)
                    if promoted:d['primary_winner_prediction']=promoted
                p=next(p for p in forecasts.glob('*.json') if json.loads(p.read_text())['game_id']==g['game_id'])
                p.write_text(json.dumps(d,indent=2,allow_nan=False)+'\n',encoding='utf-8')
            else: challenger_errors.append(labels[g['game_id']]+': no trained artifact yet')
        except Exception as ex: challenger_errors.append(labels[g['game_id']]+': '+type(ex).__name__)
    for g in games:
        d=docs.get(g['game_id'])
        if not d: continue
        for key,fn in (('event_rate_shadow',lambda:event_shadow(con,g)),('injury_minutes_shadow',lambda:injury_shadow(con,g,d)),('projected_starting_five',lambda:projected(con,g,d)),('player_rotation_shadow',lambda:player_shadow(con,g,d)),('lineup_strength_shadow',lambda:lineup_strength_shadow(con,g,d))):
            try:
                value=fn()
                if key=='projected_starting_five' and value:
                    # Keep the full current-roster rotation built by the
                    # simulator while refreshing the five RotoWire starters.
                    existing=d.get('projected_starting_five',{})
                    for tid,line in value.items():
                        if tid in existing and existing[tid].get('rotation'):
                            line['rotation']=existing[tid]['rotation']
                if value:d[key]=value
                if key=='projected_starting_five' and value:
                    d['confirmed_starting_lineups']=len(value)==2 and all(x.get('status')=='CONFIRMED' for x in value.values())
            except Exception as ex:challenger_errors.append(labels[g['game_id']]+': '+key+' '+type(ex).__name__)
        p=next(p for p in forecasts.glob('*.json') if json.loads(p.read_text())['game_id']==g['game_id'])
        p.write_text(json.dumps(d,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    for g in games:
        d=docs.get(g['game_id'])
        if not d:continue
        try:
            from GPT_ENGINE_V2.advanced import shadow as advanced_shadow
            candidate=advanced_shadow(con,g)
            if candidate:
                d['advanced_stack_shadow']=candidate
                p=next(p for p in forecasts.glob('*.json') if json.loads(p.read_text())['game_id']==g['game_id'])
                p.write_text(json.dumps(d,indent=2,allow_nan=False)+'\n',encoding='utf-8')
        except Exception as ex:challenger_errors.append(labels[g['game_id']]+': advanced_stack_shadow '+type(ex).__name__)
    now=now_utc()
    quotes=read_quotes(args.odds)
    props=['# 70/70/70 player-prop research — '+day+' PHT','Prior-date reconstructed DvP ranks preferred; any fallback using current rankings is marked retrospective and conditional. Archive reconstruction is not proof of original pregame capture. No historical hit rate equals a predictive probability. Exact provider prices are redacted unless redistribution is permitted.']
    money=['# Moneyline research — '+day+' PHT']
    slate=['| Game / PHT tip | Score (away/home) | Win probability (away/home) | Cutoff UTC / simulations |','|---|---|---|---|']
    breakdown=[]; market_coverage=0; prop_quote_games=0
    all_rows=[];game_coverage={}
    for g in games:
        gid=g['game_id']; label=labels[gid]; doc=docs.get(gid); tip=utc(g['tip_utc']).astimezone(MANILA)
        if doc:
            r=doc['result']
            adjusted=r.get('injury_adjusted') or {}
            display_home_p=adjusted.get('home_win_probability',r['home_win_probability'])
            display_away_p=adjusted.get('away_win_probability',r['away_win_probability'])
            display_home_score=adjusted.get('expected_home_score',r['expected_home_score'])
            display_away_score=adjusted.get('expected_away_score',r['expected_away_score'])
            slate.append(f"| {label} / {tip:%H:%M} | {display_away_score:.1f} / {display_home_score:.1f} | {display_away_p:.1%} / {display_home_p:.1%} | {doc['cutoff_utc']} / {r['simulation_count']} base + {adjusted.get('simulation_count',0)} scenario |")
            breakdown.append(f"## {label}\nRotoWire rotation and official NBA injury report applied; starting five confirmed = {doc.get('confirmed_starting_lineups',False)}.\n")
            breakdown.append(f"Base rotation (Questionable/Probable assumed in) home win probability: {r['home_win_probability']:.1%}; injury-adjusted conditional home win probability: {display_home_p:.1%}.")
            for a in doc.get('availability_reports',[]):
                if a.get('normalized_status') not in ('unknown','available','active'):
                    pname=con.execute('SELECT canonical_name FROM players WHERE player_id=?',(a['player_id'],)).fetchone()
                    breakdown.append(f"- {pname[0] if pname else a['player_id']}: {a.get('normalized_status')}, {a.get('source_id')}, {a.get('report_utc')}")
            candidate=doc.get('team_ensemble_shadow')
            if candidate:
                breakdown.append(f"Trained challenger (SHADOW ONLY): {candidate['expected_away_score']:.1f}–{candidate['expected_home_score']:.1f}; home win {candidate['home_win_probability']:.1%}; component home probabilities {json.dumps(candidate['component_home_probabilities'])}; missing prior games {candidate['missing_due_prior_games']}; cutoff {candidate['feature_cutoff_utc']}.")
            if doc.get('active_challengers'):breakdown.append('Active candidate cohort: '+json.dumps([{k:c[k] for k in ('model_sha256','home_win_probability','feature_cutoff_utc','missing_due_prior_games')} for c in doc['active_challengers']]))
            promoted=doc.get('primary_winner_prediction')
            if promoted: breakdown.append(f"Promoted winner predictor: home win {promoted['home_win_probability']:.1%}; raw possession score and probabilities retained for independent grading.")
            for key in ('event_rate_shadow','injury_minutes_shadow','projected_starting_five','player_rotation_shadow','advanced_stack_shadow','lineup_strength_shadow'):
                if doc.get(key):breakdown.append(key+' (research, not confirmed): '+json.dumps(doc[key],sort_keys=True))
            comparison_data=comparison(g,doc,names,games)
            breakdown.append('Cross-model disagreement (separate cutoffs): '+json.dumps(comparison_data,sort_keys=True))
            old=LEGACY/(g['game_date_eastern']+'_'+gid.replace(':','-')+'.json')
            if old.is_file():
                od=json.loads(old.read_text())
                if od['game_id']==gid and utc(od['cutoff_utc'])<utc(g['tip_utc']):
                    o=od['result']; breakdown.append(f"Legacy GPT comparison (separate cutoff {od['cutoff_utc']}): {o['expected_away_score']:.1f}–{o['expected_home_score']:.1f}; home win {o['home_win_probability']:.1%}.")
            breakdown.append('Claude availability source is reused only when its original capture is accepted by the simulator. Claude score evidence is not treated as ground truth; exact same-ID, same-cutoff score join still pending.')
        else:
            slate.append(f'| {label} / {tip:%H:%M} | NO BET — DATA INCOMPLETE | unavailable | no forecast passed the pregame data gate |')
            failures.append('No new forecast for '+label)
        ml,count=market_lines(g,quotes,doc,now)
        context=market_context(g,quotes,now)
        money.append('## '+label)
        if doc:
            r=doc['result']
            adjusted=r.get('injury_adjusted') or {}
            money.append(f"Base rotation (Questionable/Probable assumed in) — away/home: {r['away_win_probability']:.1%}/{r['home_win_probability']:.1%}.")
            if adjusted.get('home_win_probability') is not None:
                money.append(
                    f"Injury-adjusted conditional model — away/home: "
                    f"{adjusted['away_win_probability']:.1%}/{adjusted['home_win_probability']:.1%}; "
                    f"scenario count {adjusted.get('scenario_count',0)}; "
                    f"injury model {adjusted.get('injury_model') or 'not needed'}."
                )
            else:
                money.append("NO BET — DATA INCOMPLETE: injury-adjusted probability missing.")
            ensemble=doc.get('team_ensemble_shadow') or {}
            if ensemble:
                money.append(
                    f"Trained team ensemble (SHADOW ONLY) — away/home: "
                    f"{1-ensemble['home_win_probability']:.1%}/{ensemble['home_win_probability']:.1%}; "
                    f"missing prior games {ensemble.get('missing_due_prior_games','N/A')}."
                )
            else:
                money.append("Trained team ensemble: unavailable.")
            advanced=doc.get('advanced_stack_shadow') or {}
            if advanced:
                money.append(
                    f"Advanced stack (SHADOW ONLY) — away/home: "
                    f"{1-advanced['home_win_probability']:.1%}/{advanced['home_win_probability']:.1%}."
                )
            else:
                money.append("Advanced stack: unavailable.")
            if not count:
                money.append("NO BET — DATA INCOMPLETE: no fresh two-way moneyline market quote.")
            else:
                money.append("Decision: research estimate only; model remains uncalibrated and no bet is authorized.")
        else:
            blocked=getattr(research,'BLOCKED_GAMES',{}).get(gid,[])
            reason='; '.join(blocked) if blocked else 'no forecast passed the pregame data gate'
            money.append("NO BET — DATA INCOMPLETE: "+reason+".")
        money.append(ml)
        money.append('Market-implied points (total/spread, not separately quoted team totals): '+json.dumps(context) if context else 'No verified same-snapshot total/spread pair.')
        market_coverage+=bool(count)
        try: rows,coverage=screen(con,g,quotes,doc,now)
        except Exception as ex:
            rows=[];coverage={};failures.append('Prop screen '+label+': '+type(ex).__name__)
        all_rows+=rows
        evidence=game_checks(g,doc,rows,coverage,count,context,now)
        game_coverage[gid]=evidence
        for key,value in evidence['checks'].items():
            if not value:failures.append(label+': readiness '+key+' missing')
        if any(x.get('quote_time') and now-utc(x['quote_time'])<=timedelta(minutes=90) and 'stale quote' not in x['reasons'] for x in rows): prop_quote_games+=1
        props.extend(['## '+label,'DVP coverage: '+json.dumps(coverage,sort_keys=True),markdown_table(rows) if rows else 'No evaluable player records; not evidence of zero qualifying props.'])
        if not rows: failures.append('No evaluable player history for '+label)
    niche=['# Niche research — '+day+' PHT']
    for et in dates:
        try:
            season=season_from_eastern_date(et)
            hist=add_finished_game_context(load_teams(list(range(max(2020,season-3),season+1))))
            niche_games=[{
                "game_id":g["game_id"],"game_date_eastern":g["game_date_eastern"],
                "tip_utc":g["tip_utc"],"away_team_id":g["away_team_id"],
                "home_team_id":g["home_team_id"],
            } for g in games if g["game_date_eastern"]==et]
            niche.append(render_daily_niches(hist,et,niche_games,names,missing_prior_finals(con,et)))
        except Exception as ex:
            failures.append('Niche '+et+': '+type(ex).__name__)
            niche.append('Niche source error for '+et+'; no streak invented.')
    passes=[x for x in all_rows if x['status']=='PASS']
    parlays=['# Parlay research — '+day+' PHT',f'Historical screen passes: {len(passes)}. No same-book combination is represented as bookable without a verified combination quote; no validated joint probability available. Same-player and same-game correlations are not assumed independent.']
    for g in games:
        parlays.append(f"- {labels[g['game_id']]}: {sum(x['game_id']==g['game_id'] for x in passes)} screen passes; no validated joint ticket.")
    review=['# Model review — '+day+' PHT',grade(con,day),'Legacy weekly grading (separate evidence, not new-model performance):']
    review.extend(['## Prospective champion/challenger comparison',prospective_review(con,PROJECT), 'Challenger coverage: '+str(sum('team_ensemble_shadow' in d for d in docs.values()))+'/'+str(len(games)), *challenger_errors])
    if MODEL.is_file():
        m=json.loads(MODEL.read_text());v=m.get('validation',{}).get('holdout',{});review.append('Historical holdout metrics (not prospective): '+json.dumps({k:v.get(k) for k in ('elo','calibrated_ensemble','confidence_coverage')},sort_keys=True))
    legacy=LEGACY/'weekly_latest.md'
    if legacy.is_file(): review.append(legacy.read_text(encoding='utf-8'))
    review.append('Experimental work: isolate pace and efficiency bias, test minutes/rotation shifts and compare against both baselines on matching game IDs with point-in-time cutoffs. No automatic promotion without forward validation.')
    if market_coverage!=len(games): failures.append(f'Current two-way moneyline coverage {market_coverage}/{len(games)}')
    if prop_quote_games!=len(games): failures.append(f'Player quote coverage {prop_quote_games}/{len(games)}')
    official_coverage=sum(
        {a.get('team_id') for a in d.get('availability_reports',[])
         if a.get('source_id')=='nba_official_injury_report'
         and a.get('report_utc') and now-utc(a['report_utc'])<=timedelta(hours=12)}
        >= {g['home_team_id'],g['away_team_id']}
        for g in games for d in [docs.get(g['game_id']) or {}]
    )
    if official_coverage!=len(games): failures.append(f'Official injury source coverage {official_coverage}/{len(games)}')
    # Confirmed lineups need not exist two hours before tip. Keep individual
    # rows conditional; never treat projected starters as confirmed.
    if not all_rows or not any(x.get('position_source') for x in all_rows):
        failures.append('Granular five-position DvP source coverage not established')
    if now_utc()>=min(tips): failures.append('Build ended after first tip; cannot issue a pregame package')
    if challenger_errors:failures.append('Challenger execution errors: '+str(len(challenger_errors)))
    status='EARLY_PREVIEW — '+('INCOMPLETE_RESEARCH' if failures else 'CHECKS_PASSED_AT_EARLY_CUTOFF') if preview else ('INCOMPLETE_RESEARCH' if failures else 'COMPLETE')
    head=f'# GPT_ENGINE_V2 — {day} PHT\nIssued {now_utc().astimezone(MANILA).isoformat()}; first tip {min(tips).astimezone(MANILA).isoformat()}; {status}.\nSource commit: {os.getenv("GITHUB_SHA","local")}. All simulations uncalibrated.\n'
    head+='\n'.join('- '+f for f in failures)+'\n'
    source='\nSources: official schedule via https://basketball-data.billmill.org/nba/stats/schedule ; existing NBA archive / sportsdataverse ingestion; https://www.espn.com/nba/scoreboard ; https://github.com/christianvittorio/nba-engine/tree/main/gpt_engine/v2 ; https://hashtagbasketball.com/nba-defense-vs-position (reference only, not ingested).\n'
    sections={'Player-Props':props,'Moneyline':money,'Parlays':parlays,'Niche':niche,'Model-Reviews':review}
    sections['Pregame']=[head,*slate,*breakdown,*money,*props,*parlays,*niche,*review]
    for cat,content in sections.items():
        p=output/'Library'/cat/day[:7]/report_name(cat,day);p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text((head+'\n' if cat!='Pregame' else '')+'\n\n'.join(content)+source,encoding='utf-8')
    manifest={'preview':bool(preview),'schema':1,'first_tip_utc':iso(min(tips)),'source_commit':os.getenv('GITHUB_SHA','local'),'build_run':os.getenv('GITHUB_RUN_ID','local'),'game_coverage':game_coverage,'file_sha256':{c:sha(output/'Library'/c/day[:7]/report_name(c,day)) for c in CATEGORIES},'forecast_sha256':{json.loads(p.read_text())['game_id']:sha(p) for p in forecasts.glob('*.json')},'date':day,'complete':not failures and not preview,'games':list(labels),'new_forecast_count':len(docs),'screen_rows':len(all_rows),'pass_count':len(passes),'failures':failures,'issued_at':iso(now_utc())}
    p=output/'Manifests'/day[:7]/(day+'.json');p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    assert all((output/'Library'/cat/day[:7]/report_name(cat,day)).stat().st_size>0 for cat in CATEGORIES)
    print(json.dumps(manifest))
    return 1 if failures else 0

def main():
    ap=argparse.ArgumentParser();sub=ap.add_subparsers(dest='command',required=True)
    gate_parser=sub.add_parser('gate');gate_parser.add_argument('--preview-day');gate_parser.add_argument('--game-id')
    b=sub.add_parser('build');b.add_argument('--db',type=Path,required=True);b.add_argument('--odds',type=Path);b.add_argument('--output',type=Path,required=True);b.add_argument('--simulations',type=int,default=1000);b.add_argument('--expected-game-ids');b.add_argument('--preview-day');b.add_argument('--game-id')
    a=ap.parse_args()
    if a.command=='gate': gate(a.preview_day,a.game_id);return 0
    return build(a)

if __name__=='__main__': sys.exit(main())
