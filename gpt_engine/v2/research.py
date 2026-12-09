"""Source-backed, research-only live game runner for GPT NBA v2.

Run from repository root after ingesting historical seasons:
  python -m gpt_engine.v2.ingest --seasons 2020 2021 2022 2023 2024 2025 2026 2027 --output /tmp/nba-v2.sqlite
  python -m gpt_engine.v2.research --db /tmp/nba-v2.sqlite --date 2026-11-21 --n 1000

This never overwrites prior forecasts. No games after their sourced tipoffs.
Moneyline forecasts require a fresh licensed RotoWire five-player starting lineup,
current NBA roster membership, and the latest official injury report for both
teams. Missing evidence blocks the forecast. Injury probabilities are research
estimates conditional on the supplied rotation, not betting recommendations.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone, timedelta
import itertools
import json
from pathlib import Path
import sqlite3

import pandas as pd

from .contracts import GameContext, Prediction, FeatureSnapshot, display_tip, iso, utc
from .features import build_team_features
from .players import estimate_player,allocate_minutes,conditional_rotation
from .simulation import TeamSettings,Matchup,simulate_game
from .warehouse import connect,asof_availability,asof_lineup,save_snapshot,save_model_version,save_prediction
from .shared_availability import (
    ARCHIVE, CLAUDE_SNAPSHOT, compact_snapshot, latest_asof_archive,
    ingest_availability_snapshot, _team_codes, SOURCE
)

VERSION="gpt-v2-research-0.2-rotowire-injury"
LATE_VERSION="gpt-v2-research-late-0.2-rotowire-injury"
# Only issue a separately versioned late forecast in [15 minutes, 4 hours]
# before independently verified tip-off. Never overwrite the first issue.
LATE_MIN_MINUTES=15
LATE_MAX_MINUTES=240


def late_window(tip_utc:str,cutoff_utc:str)->bool:
    """Exact local test; no backfilled/after-tip or >4h pseudo-late forecast."""
    gap=(utc(tip_utc)-utc(cutoff_utc)).total_seconds()/60
    return LATE_MIN_MINUTES<=gap<=LATE_MAX_MINUTES


ROOT=Path(__file__).resolve().parents[2]
REPORTS=ROOT/"gpt_engine"/"v2"/"artifacts"/"reports"/VERSION
BLOCKED_GAMES={}
OFFICIAL_SOURCE="nba_official_injury_report"

def history_frame(con,kind):
    if kind=="team":
        rows=con.execute(
            "SELECT g.game_id,g.season,g.game_date_eastern,g.game_type,"
            "s.team_id,s.stats_json FROM team_game_stats s JOIN games g USING(game_id)"
            " WHERE g.status='final'").fetchall()
    elif kind=="player":
        rows=con.execute(
            "SELECT g.game_id,g.season,g.game_date_eastern,"
            "s.player_id,s.team_id,s.stats_json FROM player_game_stats s "
            "JOIN games g USING(game_id) WHERE g.status='final'").fetchall()
    else:
        raise ValueError("Expected team or player history")
    values=[]
    for r in rows:
        d=json.loads(r["stats_json"])
        d.update({"game_id":r["game_id"],"season":int(r["season"]),
                  "game_date":r["game_date_eastern"],"team_id":r["team_id"]})
        if kind=="team":
            d["game_type"]=r["game_type"]
            if d.get("opp_team_id") and not str(d["opp_team_id"]).startswith("team:"):
                d["opp_team_id"]="team:nba:"+str(d["opp_team_id"])
        else:d["player_id"]=r["player_id"]
        values.append(d)
    return pd.DataFrame(values)

def team_parameters(team_id,vec):
    def bounded(name,prior,lo,hi):
        return max(lo,min(hi,float(vec.get(name,prior))))
    pace=bounded("rolling20_pace",99,75,125)
    return TeamSettings(
        team_id=team_id,
        offense_rating=bounded("opponent_adjusted_off_rating",114,70,155),
        defense_rating=bounded("rolling20_def_rating",114,70,155),
        three_attempt_rate=bounded("rolling20_three_point_rate",.38,.20,.65),
        turnover_probability=bounded("rolling20_tov",13,4,25)/pace,
        offensive_rebound_probability=bounded("rolling20_oreb_pct",.26,.14,.48),
        free_throw_trip_probability=bounded("rolling20_fta_rate",.24,.10,.48)*.58
    )

def _current_roster_membership(con,team_id,game_date,now):
    exists=con.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name='gpt_v2_lineup_priors'"
    ).fetchone()
    if not exists:
        raise ValueError("current NBA daily roster table missing")
    rows=con.execute(
        "SELECT player_id,asof_date,retrieved_at FROM gpt_v2_lineup_priors "
        "WHERE team_id=? AND asof_date<=? ORDER BY asof_date DESC",
        (team_id,game_date)
    ).fetchall()
    if not rows:
        raise ValueError("current NBA roster membership missing for "+team_id)
    latest=str(rows[0][1])
    age=(datetime.fromisoformat(game_date).date()-datetime.fromisoformat(latest).date()).days
    if age<0 or age>3:
        raise ValueError("NBA roster snapshot stale for "+team_id+": "+latest)
    retrieved=max((r[2] for r in rows if str(r[1])==latest),key=utc)
    if not now-timedelta(minutes=90)<=utc(retrieved)<=now:
        raise ValueError("NBA roster capture stale for "+team_id)
    ids={str(r[0]) for r in rows if str(r[1])==latest}
    if len(ids)<8:
        raise ValueError("current NBA roster has fewer than 8 IDs for "+team_id)
    return ids,latest,retrieved


def _official_report_coverage(con,game_id,team_ids,now):
    audit_table=con.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name='gpt_v2_official_injury_audit'"
    ).fetchone()
    if not audit_table:
        return False,"latest official NBA PDF audit missing"
    audit=con.execute(
        "SELECT report_utc,retrieved_at_utc,source_url,unresolved_names_json "
        "FROM gpt_v2_official_injury_audit WHERE game_id=?",
        (game_id,)
    ).fetchone()
    if not audit:
        return False,"official NBA PDF audit missing for game"
    if "Injury-Report_" not in str(audit[2]):
        return False,"latest official NBA PDF was not captured; archive-only fallback is insufficient"
    if not now-timedelta(minutes=90)<=utc(audit[1])<=now:
        return False,"official NBA PDF capture is stale"
    if not now-timedelta(hours=12)<=utc(audit[0])<=now:
        return False,"official NBA PDF audit older than 12 hours"
    unresolved=json.loads(audit[3] or "[]")
    if unresolved:
        names=[x.get("player_name") or x.get("reason","unresolved player") for x in unresolved]
        return False,"official injury player names could not be reconciled to NBA IDs: "+", ".join(names)
    rows=con.execute(
        "SELECT report_utc,retrieved_at_utc,quality_flags_json FROM availability_reports "
        "WHERE game_id=? AND source_id=? AND report_utc<=? AND retrieved_at_utc<=?",
        (game_id,OFFICIAL_SOURCE,iso(now),iso(now))
    ).fetchall()
    if not rows:
        return False,"latest official NBA report missing"
    latest=max(r[0] for r in rows)
    if not now-timedelta(hours=12)<=utc(latest)<=now:
        return False,"official NBA report older than 12 hours"
    if utc(latest)!=utc(audit[0]):
        return False,"official injury rows do not match the latest captured NBA PDF"
    covered=set()
    for report_utc,retrieved,raw_flags in rows:
        if report_utc!=latest:
            continue
        for flag in json.loads(raw_flags or "[]"):
            if flag.startswith("team:"):
                covered.add(flag[5:])
    missing=set(team_ids)-covered
    if missing:
        return False,"official NBA report lacks both-team coverage: "+",".join(sorted(missing))
    return True,latest



def _build_rotation_players(hist,team,day,season,rostered_ids,lineup,status,con=None,now=None):
    if con is None or now is None:
        raise ValueError("database connection and current timestamp required for RotoWire depth chart")
    table=con.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name='gpt_v2_rotowire_depth_roster'"
    ).fetchone()
    if not table:
        raise ValueError("RotoWire depth chart missing for "+team)
    depth_rows=con.execute(
        "SELECT player_id,position,depth_rank,overall_rank,retrieved_at "
        "FROM gpt_v2_rotowire_depth_roster WHERE team_id=? AND game_date=? "
        "ORDER BY overall_rank,depth_rank,player_id",
        (team,day)
    ).fetchall()
    if len(depth_rows)<8:
        raise ValueError("fewer than 8 mapped RotoWire depth-chart players for "+team)
    retrieved=max((r["retrieved_at"] for r in depth_rows),key=utc)
    if not now-timedelta(minutes=90)<=utc(retrieved)<=now:
        raise ValueError("RotoWire depth chart is stale for "+team)
    depth_ids={r["player_id"] for r in depth_rows}
    starters={p["player_id"] for p in lineup.get("players",[])}
    if len(starters)!=5 or not starters<=set(rostered_ids) or not starters<=depth_ids:
        raise ValueError("RotoWire starters failed current NBA and RotoWire depth-roster reconciliation for "+team)
    candidates=[]
    seen=set()
    for player in lineup.get("rotation",[]):
        player=dict(player)
        pid=player["player_id"]
        if pid in seen or pid not in depth_ids or pid not in rostered_ids:
            raise ValueError("supplied RotoWire rotation ID failed roster reconciliation for "+team)
        seen.add(pid)
        current=status.get(pid)
        if current in ("out","doubtful"):
            if pid in starters:
                raise ValueError("RotoWire starter is OUT/Doubtful; refresh lineup for "+team)
            continue
        if current in (None,"unknown"):
            current=player.get("availability")
        if current in (None,"unknown"):
            current="expected_available" if player.get("source_status")=="expected" else "confirmed_available"
        player["availability"]=current
        candidates.append(player)
    # Every official Questionable/Probable player on the current NBA roster
    # must also be represented in the fresh RotoWire depth chart.
    missing_uncertain=[
        pid for pid,current in status.items()
        if pid in rostered_ids and current in ("questionable","probable") and pid not in depth_ids
    ]
    if missing_uncertain:
        raise ValueError("Questionable/Probable NBA player missing from RotoWire depth chart for "+team)
    for pid,current in status.items():
        if pid in seen or pid not in depth_ids or pid not in rostered_ids:
            continue
        if current not in ("questionable","probable"):
            continue
        depth=next(r for r in depth_rows if r["player_id"]==pid)
        candidates.append({
            "player_id":pid,"role":"rotation","availability":current,
            "source_status":"nba_official_injury_report","position":depth["position"]
        })
        seen.add(pid)
    # Complete the bench from RotoWire's current position-by-position depth
    # chart, not stale historical team membership. Unlisted players are
    # expected participants, never confirmed available.
    for depth in depth_rows:
        pid=depth["player_id"]
        if pid in seen or pid not in rostered_ids:
            continue
        current=status.get(pid)
        if current in ("out","doubtful"):
            continue
        if current in (None,"unknown"):
            current="expected_available"
        candidates.append({
            "player_id":pid,"role":"rotation","availability":current,
            "source_status":"rotowire_depth_chart","position":depth["position"]
        })
        seen.add(pid)
        if len(candidates)>=12:
            break
    candidates.sort(key=lambda p:(p["player_id"] not in starters,p.get("availability") not in ("questionable","probable")))
    if len(candidates)<8:
        raise ValueError("fewer than 8 eligible current-roster rotation players after OUT/Doubtful removal for "+team)
    return candidates[:12]

def _injury_adjusted_simulation(match,home,away,n,seed,baseline):
    uncertain=[p for p in home+away if p.availability in ("questionable","probable")]
    if not uncertain:
        return {
            "status":"INJURY_ADJUSTED_NO_CONDITIONAL_PLAYERS",
            "home_win_probability":baseline["home_win_probability"],
            "away_win_probability":baseline["away_win_probability"],
            "expected_home_score":baseline["expected_home_score"],
            "expected_away_score":baseline["expected_away_score"],
            "simulation_count":0,
            "scenario_count":1,
            "injury_model":None,
            "note":"RotoWire rotation and official report applied; no Questionable/Doubtful/Probable rotation scenarios required."
        }
    from GPT_ENGINE_V2.live_evidence import artifact
    model,path=artifact("injury-model.json")
    if not model or not model.get("by_status"):
        raise ValueError("validated historical injury play-probability artifact missing")
    if len(uncertain)>5:
        raise ValueError("more than five conditional injury players; scenario set exceeds safe cap")
    probabilities={}
    for player in uncertain:
        label=player.availability.title()
        rate=model["by_status"].get(label)
        if not rate or rate.get("play_probability") is None:
            raise ValueError("injury play probability unavailable for "+label)
        probabilities[player.player_id]=float(rate["play_probability"])
    scenarios=list(itertools.product((True,False),repeat=len(uncertain)))
    per_scenario=max(100,n//len(scenarios))
    weighted=[]
    weight_total=0.0
    for index,plays in enumerate(scenarios):
        overrides={}
        weight=1.0
        labels=[]
        for player,will_play in zip(uncertain,plays):
            probability=probabilities[player.player_id]
            weight*=probability if will_play else (1.0-probability)
            overrides[player.player_id]="expected_available" if will_play else "out"
            labels.append(player.player_id+("=IN" if will_play else "=OUT"))
        if weight<=0:
            continue
        hrot=conditional_rotation(home,overrides)
        arot=conditional_rotation(away,overrides)
        result=simulate_game(
            match,hrot,arot,n=per_scenario,seed=seed+1000+index,
            include_market_distributions=False
        )
        weighted.append((weight,result,";".join(labels)))
        weight_total+=weight
    if not weighted or weight_total<=0:
        raise ValueError("injury scenario weights collapsed to zero")
    home_p=sum(w*r["home_win_probability"] for w,r,_ in weighted)/weight_total
    home_score=sum(w*r["expected_home_score"] for w,r,_ in weighted)/weight_total
    away_score=sum(w*r["expected_away_score"] for w,r,_ in weighted)/weight_total
    mc_error=(sum(
        (w/weight_total)**2 *
        float(r.get("mc_sampling_error",{}).get("home_win_probability",0))**2
        for w,r,_ in weighted
    ))**0.5
    return {
        "status":"INJURY_ADJUSTED_CONDITIONAL",
        "home_win_probability":home_p,
        "away_win_probability":1.0-home_p,
        "expected_home_score":home_score,
        "expected_away_score":away_score,
        "simulation_count":sum(r["simulation_count"] for _,r,_ in weighted),
        "scenario_count":len(weighted),
        "mc_sampling_error_home_win_probability":mc_error,
        "injury_model":str(path),
        "injury_model_holdout":model.get("holdout",{}),
        "questionable_play_probabilities":probabilities,
        "scenarios":[{
            "weight":w/weight_total,
            "home_win_probability":r["home_win_probability"],
            "label":label
        } for w,r,label in weighted],
        "note":"Questionable/Probable players are scenario-weighted using the historical official-report play model. RotoWire expected players and unlisted current-roster bench participants remain expected, never relabelled confirmed. Probability is conditional on the RotoWire starters, current-roster bench rotation, and no additional unreported scratches."
    }


def estimate_rotation(hist,team,day,season,status,rostered_ids=None,rotation_players=None):
    prior=hist[(hist.team_id.astype(str)==team)&
               (hist.game_date.astype(str)<day)&
               (hist.season.astype(int)<=season)].sort_values(["game_date","game_id"])
    if rostered_ids is not None:
        prior=prior[prior.player_id.isin(rostered_ids)]
    if rotation_players is None:
        candidates=prior.tail(180).player_id.value_counts().head(12).index.tolist()
        if len(candidates)<8:
            raise ValueError("Fewer than 8 evidenced recent player participants")
        parts=[]
        for pid in candidates:
            parts.append(estimate_player(
                prior[prior.player_id==pid],pid,team,day,
                season=season,availability=status.get(pid,"unknown")
            ))
        return allocate_minutes(parts)
    if len(rotation_players)<8 or len(rotation_players)>12:
        raise ValueError("RotoWire rotation must contain 8-12 players")
    ids=[p["player_id"] for p in rotation_players]
    if len(ids)!=len(set(ids)):
        raise ValueError("duplicate player in RotoWire rotation")
    if rostered_ids is None or not set(ids)<=set(rostered_ids):
        raise ValueError("RotoWire player ID failed current team membership reconciliation")
    starters={p["player_id"] for p in rotation_players if p.get("role")=="starter"}
    if len(starters)!=5:
        raise ValueError("RotoWire rotation must contain exactly five starters")
    ordered=sorted(rotation_players,key=lambda p:(p["player_id"] not in starters))
    parts=[]
    for player in ordered:
        pid=player["player_id"]
        availability=status.get(pid)
        if availability in (None,"unknown"):
            availability=player.get("availability","unknown")
        if availability in (None,"unknown"):
            raise ValueError("unknown availability is not promoted to available: "+pid)
        parts.append(estimate_player(
            prior[prior.player_id==pid],pid,team,day,
            season=season,availability=availability
        ))
    return allocate_minutes(parts)

def run_day(db_path:str,day:str,n:int=1000,seed:int=20261121,
            skip_game_ids:set[str]|None=None, *,
            stage:str="early", only_game_ids:set[str]|None=None):
    if stage not in ("early","late"):
        raise ValueError("Only early and late immutable forecast stages supported")
    now_dt=datetime.now(timezone.utc)
    now=iso(now_dt)
    current_version=VERSION if stage=="early" else LATE_VERSION
    con=connect(db_path)
    games=con.execute("SELECT * FROM games WHERE game_date_eastern=? "
                      "AND status='scheduled' AND tip_utc>? ORDER BY tip_utc,game_id",
                      (day,now)).fetchall()
    if not games:
        return []
    team_data=history_frame(con,"team")
    player_data=history_frame(con,"player")
    if team_data.empty or player_data.empty:
        raise ValueError("Missing source-backed game/player history")
    save_model_version(con,current_version,"possession_events_experimental",{
        "forecast_stage":stage,
        "calibration":"not_yet_holdout_calibrated",
        "availability":"latest_official_nba_report_plus_rotowire_starters",
        "rotation":"current_nba_roster_recent_participants",
        "injury_adjustment":"official_injury_play_probability_scenarios",
        "winner_probability_calibration":"not_yet_holdout_calibrated",
        "mc_target":10000
    })
    # Read Claude's SOURCE observations (ESPN JSON), not its model scores.
    # Prefer the latest verified compact snapshot, but allow a fresh original
    # availability.json when the snapshot workflow has not yet archived it.
    shared=latest_asof_archive(ARCHIVE,now,max_age_hours=12)
    if CLAUDE_SNAPSHOT.exists():
        try:
            current=compact_snapshot(
                json.loads(CLAUDE_SNAPSHOT.read_text(encoding="utf-8")),
                cutoff_utc=now,max_age_hours=12)
            if shared is None or current["generated_utc"]>shared["generated_utc"]:
                shared=current
        except (ValueError,KeyError,TypeError) as exc:
            print("IGNORED stale/incomplete Claude source availability:",exc,flush=True)
    official_codes=_team_codes(con,int(games[0]["season"]))
    team_id_to_code={v:k for k,v in official_codes.items()}
    outcomes=[]
    for row in games:
        # Early and late stages are both strictly pre-tip. A direct research
        # or daily-publish invocation must never bypass the main runner's gate.
        if utc(row["tip_utc"])<=now:
            continue
        if row["game_id"] in (skip_game_ids or set()):
            continue
        if only_game_ids is not None and row["game_id"] not in only_game_ids:
            continue
        # Direct research smoke runs do not always supply a ledger skip set.
        # Never overwrite a first-issue report already tracked in GitHub.
        if stage=="early" and (REPORTS/(
                day+"_"+row["game_id"].replace(":","-")+".json"
        )).exists():
            continue
        if stage=="late":
            if not late_window(row["tip_utc"],now):
                continue
            output=REPORTS/("late_"+day+"_"+row["game_id"].replace(":","-")+".json")
            if output.exists():
                # Reruns cannot rewrite a previously issued late model.
                continue
        gc=GameContext(row["game_id"],int(row["season"]),row["game_date_eastern"],
                       row["tip_utc"],row["home_team_id"],row["away_team_id"],
                       bool(row["neutral_site"]))
        source_quality=[]
        imported_shared_source=False
        if shared is not None:
            try:
                imported=ingest_availability_snapshot(con,gc.game_id,now,shared)
                imported_shared_source=True
                source_quality.append("espn_source_observed_at_"+imported["source_generated_utc"])
                if imported["unmatched_player_ids"]:
                    source_quality.append(
                        f'espn_unresolved_injury_ids_{imported["unmatched_player_ids"]}')
            except (ValueError,KeyError) as error:
                source_quality.append("shared_availability_unavailable:"+str(error))
        else:
            source_quality.append("shared_availability_missing_or_stale")
        avail=asof_availability(con,gc.game_id,now)
        warehouse_lineups=asof_lineup(con,gc.game_id,now)
        known={r["player_id"]:r["normalized_status"] for r in avail}
        from GPT_ENGINE_V2.live_lineups import lookup as lookup_rotowire
        rotowire=lookup_rotowire(
            con,gc,{"availability_reports":avail},now_dt
        )
        blockers=[]
        if len(rotowire)!=2:
            blockers.append("fresh RotoWire five-player starting lineup missing for one or both teams")
        roster_ids_by_team={}
        rotation_players_by_team={}
        for team_id in (gc.home_team_id,gc.away_team_id):
            try:
                roster_ids,roster_date,roster_retrieved=_current_roster_membership(
                    con,team_id,gc.game_date_eastern,now_dt
                )
                roster_ids_by_team[team_id]=roster_ids
                if team_id not in rotowire:
                    continue
                lineup=rotowire[team_id]
                if lineup.get("source")!="rotowire_licensed_normalized":
                    blockers.append("lineup source is not licensed RotoWire for "+team_id)
                starters=lineup.get("players",[])
                if len(starters)!=5:
                    blockers.append("RotoWire must supply exactly five starters for "+team_id)
                feed_ids={p.get("player_id") for p in lineup.get("rotation",[])}
                if any(pid not in roster_ids for pid in feed_ids):
                    blockers.append("RotoWire NBA ID does not match current team roster for "+team_id)
                if any(p.get("availability") in (None,"unknown") for p in lineup.get("rotation",[])):
                    blockers.append("unknown status in supplied RotoWire rotation for "+team_id)
                rotation_players_by_team[team_id]=_build_rotation_players(
                    player_data,team_id,day,gc.season,roster_ids,
                    lineup,known,con,now_dt
                )
            except ValueError as error:
                blockers.append(str(error))
        official_ok,official_detail=_official_report_coverage(
            con,gc.game_id,(gc.home_team_id,gc.away_team_id),now_dt
        )
        if not official_ok:
            blockers.append(official_detail)
        if blockers:
            BLOCKED_GAMES[gc.game_id]=list(dict.fromkeys(blockers))
            print("BLOCKED "+gc.game_id+": "+"; ".join(BLOCKED_GAMES[gc.game_id]),flush=True)
            continue
        base_snap=build_team_features(
            team_data,gc,now,availability=avail,lineup=warehouse_lineups)
        source_quality.extend([
            "official_nba_injury_report_coverage_both_teams",
            "rotowire_licensed_rotation_reconciled_to_current_nba_roster",
        ])
        snap=FeatureSnapshot(
            base_snap.game_id,base_snap.cutoff_utc,base_snap.definition_version,
            base_snap.features,base_snap.missingness,
            tuple(dict.fromkeys(base_snap.sources+(
                (SOURCE,) if imported_shared_source else ()
            )+(OFFICIAL_SOURCE,"rotowire_licensed_normalized"))),
            tuple(dict.fromkeys(base_snap.quality_flags+tuple(source_quality)))
        )
        try:
            hp=estimate_rotation(
                player_data,gc.home_team_id,day,gc.season,known,
                roster_ids_by_team[gc.home_team_id],rotation_players_by_team[gc.home_team_id]
            )
            ap=estimate_rotation(
                player_data,gc.away_team_id,day,gc.season,known,
                roster_ids_by_team[gc.away_team_id],rotation_players_by_team[gc.away_team_id]
            )
        except ValueError as error:
            BLOCKED_GAMES[gc.game_id]=[str(error)]
            print("BLOCKED "+gc.game_id+": "+str(error),flush=True)
            continue
        state=snap.features
        match=Matchup(
            team_parameters(gc.home_team_id,state["home"]),
            team_parameters(gc.away_team_id,state["away"]),
            max(70,min(130,float(state["expected_possessions"]))),
            float(state["home_court_points"]),
            -1.0 if state["home"].get("b2b") else 0.0,
            -1.0 if state["away"].get("b2b") else 0.0
        )
        sim=simulate_game(match,hp,ap,n=n,seed=seed,
                          include_market_distributions=True)
        try:
            sim["injury_adjusted"]=_injury_adjusted_simulation(
                match,hp,ap,n,seed,sim
            )
        except ValueError as error:
            BLOCKED_GAMES[gc.game_id]=[str(error)]
            print("BLOCKED "+gc.game_id+": "+str(error),flush=True)
            continue
        conditional=sim["injury_adjusted"].get("scenarios",[])
        quality=list(snap.quality_flags)+source_quality+[
            "UNVALIDATED_RESEARCH_MODEL",
            "rotowire_starters_plus_current_roster_rotation_used_unlisted_players_expected_not_confirmed",
        ]
        if not imported_shared_source:
            quality.append("supplemental_espn_availability_snapshot_missing_or_stale")
        sid=save_snapshot(con,snap,generated_at_utc=now)
        pred=Prediction(gc.game_id,sid,current_version,now,now,
                        "recent_participants_conditional_"+stage,{
            "home_win_probability":sim["home_win_probability"],
            "expected_home_score":sim["expected_home_score"],
            "expected_away_score":sim["expected_away_score"],
            "total":sim["total"],
            "player_statistics":sim["player_statistics"],
            "quality_flags":quality,
        })
        try:pid=save_prediction(con,pred)
        except sqlite3.IntegrityError:
            # Same cutoff previously saved. Respect immutable claims.
            continue
        con.execute(
            "INSERT INTO simulation_summaries(simulation_id,prediction_id,seed,"
            "simulation_count,batch_size,parameters_json,summary_json,"
            "sample_error_json,created_at_utc) VALUES(?,?,?,?,?,?,?,?,?)",
            (pid+":sim",pid,seed,n,500,
             json.dumps({"scenario":"recent_participants_conditional_"+stage}),
             json.dumps({k:v for k,v in sim.items() if k!="player_statistics"}),
             json.dumps(sim["mc_sampling_error"]),now)
        )
        con.commit()
        REPORTS.mkdir(parents=True,exist_ok=True)
        report=REPORTS/(
            ("late_" if stage=="late" else "")+
            day+"_"+gc.game_id.replace(":","-")+".json"
        )
        if report.exists():
            raise FileExistsError("Never overwrite an immutable "+stage+" forecast: "+str(report))
        source_team_for_player={}
        if imported_shared_source:
            for tid in (gc.home_team_id,gc.away_team_id):
                team_code=team_id_to_code.get(tid)
                for injury in shared["teams"].get(team_code,{}).get("injuries",[]):
                    if injury.get("nba_id"):
                        source_team_for_player[
                            "player:nba:"+str(injury["nba_id"])
                        ]=tid
        report.write_text(json.dumps({
            "game_id":gc.game_id,"tip_utc":gc.tip_utc,
            "tip_manila":display_tip(gc.tip_utc),
            "game_date_eastern":gc.game_date_eastern,
            "home_team_id":gc.home_team_id,
            "away_team_id":gc.away_team_id,
            "cutoff_utc":now,"model_version":current_version,
            "forecast_stage":stage,"prediction_id":pid,
            "result":sim,"quality_flags":quality,
            "conditional_out_scenarios":conditional,
            "availability_reports":[{
                "player_id":r["player_id"],
                "team_id":r["team_id"] if "team_id" in r.keys() else None,
                "normalized_status":r["normalized_status"],
                "provider_status":r["provider_status"],
                "report_utc":r["report_utc"],
                "source_id":r["source_id"],
            } for r in avail],
            "confirmed_starting_lineups":len(rotowire)==2 and all(x.get("status")=="CONFIRMED" for x in rotowire.values()),
            "projected_starting_five":{tid:{**rotowire[tid],"rotation":rotation_players_by_team[tid]} for tid in rotowire},
            "betting_recommendation":False,
        },indent=2)+"\n",encoding="utf-8")
        outcomes.append({
            "game_id":gc.game_id,"prediction_id":pid,
            "home_win_probability":sim["home_win_probability"],
            "home_score":sim["expected_home_score"],
            "away_score":sim["expected_away_score"],
            "quality":"RESEARCH_UNCALIBRATED",
        })
    con.close()
    return outcomes

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--db",required=True)
    parser.add_argument("--date",required=True)
    parser.add_argument("--n",type=int,default=1000)
    parser.add_argument("--seed",type=int,default=20261121)
    a=parser.parse_args()
    print(json.dumps(run_day(a.db,a.date,a.n,a.seed),indent=2))

if __name__=="__main__":
    main()
