"""Strict exact-line historical research; never interpret a hit rate as a forecast."""
from collections import defaultdict
from datetime import timedelta
from gpt_engine.v2.contracts import utc
from gpt_engine.v2.alt_prop_research import _history, _num
from GPT_ENGINE_V2.positions import positions, ranks as defense_ranks, stat_value, STATS
from gpt_engine.v2.odds_ingest import PROPS
from gpt_engine.v2.market_value import _validate_quote

def hits(values, line, side):
    if side not in ('over','under'):
        raise ValueError('invalid side')
    return sum(v > line if side == 'over' else v < line for v in values), len(values)

def meets(pair):
    return pair[1] > 0 and 10 * pair[0] >= 7 * pair[1]

def classify(season, recent, split, rank, odds, *, exact_position, confirmed, fresh, stale, unavailable=False, identity_known=True):
    failures=[]
    missing=[]
    if unavailable: failures.append('player listed out or doubtful')
    if not identity_known: missing.append('canonical player name missing')
    if not meets(season): failures.append('season below 70%')
    if recent[1] < 10: missing.append('fewer than ten appearances')
    elif not meets(recent): failures.append('last ten below 70%')
    if rank is None: missing.append('opponent DvP unavailable')
    elif rank > 10: failures.append('opponent outside favorable top ten')
    if split[1] < 5: missing.append('DvP sample under five')
    elif not meets(split): failures.append('DvP split below 70%')
    if odds is None: missing.append('no exact current quote')
    elif odds < 1.50: failures.append('individual odds below 1.50')
    if not exact_position: missing.append('only broad G/F position or no position')
    if not confirmed: missing.append('confirmed lineup/availability missing')
    if not fresh and odds is not None: missing.append('stale quote')
    if stale: missing.append('prior final/boxscore coverage incomplete')
    return ('REJECTED' if failures else 'CONDITIONAL' if missing else 'PASS', failures+missing)

def screen(con, game, quotes, doc, now):
    season,day=int(game['season']),game['game_date_eastern']
    history,teams=_history(con,season,day)
    pos,position_metadata=positions(con,season,day,now)
    ranks,coverage=defense_ranks(history,pos,{tid for _,tid in teams})
    try:
        from GPT_ENGINE_V2.dvp_history import capture
        historical,historical_roles,historical_audit=capture(con,season,day,history)
    except Exception as e:
        historical,historical_roles={},{};historical_audit={'error':type(e).__name__}
    coverage['historical']=historical_audit
    roster=defaultdict(list)
    by_player=defaultdict(list)
    for h in history:
        by_player[h['player_id']].append(h)
        if h['team_id'] in (game['home_team_id'],game['away_team_id']):
            roster[(h['player_id'],h['team_id'])].append(h)
    # Only latest observed team membership; never assume a traded player remains.
    relevant={pid:(tid,rs) for (pid,tid),rs in roster.items() if by_player[pid][-1]['team_id']==tid}
    current={}
    for raw in quotes:
        try: q=_validate_quote(raw)
        except (KeyError,ValueError,TypeError): continue
        if q['game_id']!=game['game_id'] or q['market_type']!='player_prop' or q['player_id'] not in relevant: continue
        if utc(q['tip_utc'])!=utc(game['tip_utc']): continue
        if not q.get('retrieved_at_utc') or utc(q['retrieved_at_utc'])>now: continue
        stat=PROPS.get(q.get('provider_market_key'))
        if not stat: continue
        key=(q['player_id'],stat,q['line'],q['selection'],q['book'])
        if key not in current or q['retrieved_at_utc']>current[key]['retrieved_at_utc']: current[key]=q
    rows=[]
    for pid,(tid,rs) in relevant.items():
        identity_known=bool(rs[-1]['player'].strip())
        player=rs[-1]['player'] if identity_known else pid; position=pos.get((pid,tid))
        opp=game['home_team_id'] if tid==game['away_team_id'] else game['away_team_id']
        stale=bool(con.execute("SELECT 1 FROM games WHERE season=? AND game_date_eastern<? AND status IN ('scheduled','unknown','in_progress') AND tip_utc<=? AND (home_team_id=? OR away_team_id=?) LIMIT 1",(season,day,(now-timedelta(hours=4)).isoformat().replace('+00:00','Z'),tid,tid)).fetchone())
        for stat in STATS:
            history_rows=[(h,stat_value(h['stats'],stat)) for h in by_player[pid]]
            if not history_rows or any(v is None for h,v in history_rows): continue
            vals=[v for h,v in history_rows]
            actual=[(line,side,book,q) for (p,s,line,side,book),q in current.items() if p==pid and s==stat]
            # If no quote exists, inspect historical half-point ladders; show only
            # one qualifying historical line per direction. These are NOT offerings.
            if not actual:
                ordered=sorted(vals)
                n=len(vals)
                over=ordered[max(0,n-(7*n+9)//10)]-.5
                under=ordered[min(n-1,(7*n+9)//10-1)]+.5
                actual=[(over,'over',None,None),(under,'under',None,None)]
            for line,side,book,q in actual:
                if line<0: continue
                # Existing DvP warehouse supports only PTS/REB/AST, not threes.
                def rank(t):
                    d=ranks.get((t,position,stat))
                    if not d: return None
                    return d['rank_most_allowed'] if side=='over' else d['rank_least_allowed']
                target_key=(opp,position,stat)
                target=historical.get(day,{}).get(target_key)
                mode='prior-date historical reconstruction' if target else 'retrospective current ranks'
                if target:
                    direction=0 if side=='over' else 1
                    r=target[direction]
                    eligible=[]
                    for h,v in history_rows:
                        if historical_roles.get((h['game_id'],h['player_id']))!=position:continue
                        old=historical.get(h['day'],{}).get((h['opponent_id'],position,stat))
                        if old:eligible.append((v,old[direction]))
                    split=[v for v,k in eligible if k<=10]
                    rankable=len(eligible)
                else:
                    r=rank(opp)
                    split=[v for h,v in history_rows if rank(h['opponent_id']) is not None and rank(h['opponent_id'])<=10]
                    rankable=sum(rank(h['opponent_id']) is not None for h,v in history_rows)
                se,re,sp=hits(vals,line,side),hits(vals[-10:],line,side),hits(split,line,side)
                availability=next((a for a in (doc or {}).get('availability_reports',[]) if a['player_id']==pid),{})
                projected=(doc or {}).get('result',{}).get('player_statistics',{}).get(pid,{})
                lineup=(doc or {}).get('projected_starting_five',{}).get(tid,{})
                confirmed_starter=lineup.get('status')=='CONFIRMED' and pid in {p['player_id'] for p in lineup.get('players',[])}
                confirmed=bool(confirmed_starter or availability.get('normalized_status')=='confirmed_available')
                fresh=bool(q and now-utc(q['retrieved_at_utc'])<=timedelta(minutes=90) and now-utc(q['observed_at_utc'])<=timedelta(minutes=90))
                status,reasons=classify(se,re,sp,r,q['decimal_odds'] if q else None,exact_position=position in ('PG','SG','SF','PF','C') and ((pid,tid) in position_metadata or position=='C'),confirmed=confirmed,fresh=fresh,stale=stale,unavailable=availability.get('normalized_status') in ('out','doubtful'),identity_known=identity_known)
                if mode!='prior-date historical reconstruction':
                    if status=='PASS':status='CONDITIONAL'
                    reasons.append('historical pregame DvP ranks unavailable; retrospective split only')
                rows.append(dict(dvp_method=mode,dvp_rankable=rankable,game_id=game['game_id'],player=player,stat=stat,side=side,line=line,position=position,position_source=position_metadata.get((pid,tid)),season=se,last10=re,dvp=sp,rank=r,book=book,odds=q['decimal_odds'] if q else None,quote_time=q.get('retrieved_at_utc') if q else None,minutes=projected.get('minutes',{}).get('mean'),availability=availability.get('normalized_status','unknown'),status=status,reasons=reasons))
    return rows,coverage
