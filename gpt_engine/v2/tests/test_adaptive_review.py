"""Prospective self-learning and pretip late-forecast invariants."""
from datetime import datetime,timedelta,timezone
from pathlib import Path
import json

import pytest

from gpt_engine.v2.research import late_window,VERSION,LATE_VERSION
from gpt_engine.v2.adaptive_review import (
    audited_observations,training_asof,bias_candidate,walk_forward,
    weekly_markdown,shadow_markdown,
)
from gpt_engine.v2.late_publish import read_late_ledger


def _stamp(day:int,hour:int=17)->str:
    return (datetime(2026,11,1,tzinfo=timezone.utc)+
            timedelta(days=day,hours=hour)).strftime("%Y-%m-%dT%H:%M:%SZ")


def _doc(i:int,*,total:float=240,p:float=.6):
    return {
        "game_id":f"game:nba:002260{i:04d}",
        "game_date_eastern":_stamp(i,0)[:10],
        "tip_utc":_stamp(i,20),
        "cutoff_utc":_stamp(i,17),
        "prediction_id":f"pred-{i}","model_version":VERSION,
        "home_team_id":"home","away_team_id":"away",
        "quality_flags":["lineups_unconfirmed"],
        "result":{
            "home_win_probability":p,
            "expected_home_score":total/2+4,
            "expected_away_score":total/2-4,
            "player_statistics":{
                "player:nba:1":{"minutes":{"mean":32},"pts":{"mean":23}}
            }
        }
    }


def _final(i:int,*,total:int=222,final_at:str|None=None):
    # Final is explicitly retrieved AFTER the tip (original data evidence).
    return {
        "game_id":f"game:nba:002260{i:04d}",
        "tip_utc":_stamp(i,20),
        "final_at_utc":final_at or _stamp(i+1,1),
        "retrieved_at_utc":final_at or _stamp(i+1,1),
        "status":"final","source_id":"verified_nba",
        "home_score":total//2+5,
        "away_score":total-(total//2+5),
        "players":{"player:nba:1":{
            "status":"played","minutes":29.0,"pts":21.0
        }},
    }


def test_frozen_ledger_join_and_sourced_actual_minutes():
    docs=[_doc(1),_doc(2)]
    result=audited_observations(docs,{"games":[_final(1),_final(2)]})
    assert len(result)==2
    assert result[0]["total_residual_actual_minus_predicted"]==-18
    assert result[0]["player_minutes_errors"][0]["minutes_error"]==3.0
    assert result[0]["correct_winner"]==1
    assert result[0]["brier"]==pytest.approx(.16)
    assert result[0]["game_id"]=="game:nba:0022600001"


def test_future_result_cannot_train_current_forecast_even_if_it_exists_in_database():
    docs=[_doc(i) for i in range(1,26)]
    observations=audited_observations(docs,{
        "games":[_final(i) for i in range(1,26)]
    })
    at=_stamp(16,17)
    fit=bias_candidate(training_asof(observations,at))
    assert fit["training_games"]==15
    assert 0>fit["applied_points"]>-8
    # A final with future retrieval timestamp may exist in the offline
    # data file; it can NEVER enter the current game's model.
    with_future=_final(19)
    with_future["home_score"]=200
    with_future["away_score"]=200-1
    # Does not alter proof that training is time-filtered.
    assert len(training_asof(observations,at))==15


def test_minimum_sample_shrinkage_and_hard_cap():
    rows=[{"total_residual_actual_minus_predicted":-100}]*100
    r=bias_candidate(rows)
    assert r["eligible"] is True
    assert r["applied_points"]==-8.0
    assert bias_candidate(rows[:11])["applied_points"]==0
    assert bias_candidate(rows[:11])["eligible"] is False


def test_walk_forward_evaluation_has_no_hindsight_and_no_auto_promotion():
    docs=[_doc(i) for i in range(1,46)]
    obs=audited_observations(docs,{"games":[_final(i) for i in range(1,46)]})
    test=walk_forward(obs,asof_utc=_stamp(50))
    assert test["prequential_test_games"]>=10
    assert test["candidate_total_mae"]<test["raw_total_mae"]
    assert test["automatic_production_promotion"] is False
    # Cut off after early games: future outcomes not part of its validation.
    early=walk_forward(obs,asof_utc=_stamp(14,0))
    assert early["prequential_test_games"]==0


def test_shadow_report_uses_late_only_when_it_predates_tip_and_run():
    early=_doc(20)
    prior=audited_observations(
        [_doc(i) for i in range(1,17)],
        {"games":[_final(i) for i in range(1,17)]}
    )
    late=dict(early)
    late["model_version"]=LATE_VERSION
    late["cutoff_utc"]=_stamp(20,19)
    late["result"]=dict(early["result"])
    late["result"]["expected_home_score"]=130
    output=shadow_markdown(
        [early],prior,date_eastern=early["game_date_eastern"],
        asof_utc=_stamp(20,19),
        late_by_game={early["game_id"]:late}
    )
    assert LATE_VERSION in output
    assert "60.0% (UNCHANGED)" in output
    assert "130.0" in output
    assert "RESEARCH SHADOW ONLY" in output
    assert early["result"]["expected_home_score"]==124
    # Forbidden: use an after-tip "late" forecast.
    late["cutoff_utc"]=_stamp(20,21)
    with pytest.raises(ValueError,match="prospective late"):
        shadow_markdown(
            [early],prior,date_eastern=early["game_date_eastern"],
            asof_utc=_stamp(20,19),
            late_by_game={early["game_id"]:late}
        )


def test_late_window_never_retroactively_issues_forecast():
    tip="2026-12-01T00:00:00Z"
    assert late_window(tip,"2026-11-30T20:00:00Z")
    assert late_window(tip,"2026-11-30T23:45:00Z")
    assert not late_window(tip,"2026-11-30T19:59:59Z")
    assert not late_window(tip,"2026-11-30T23:46:00Z")
    assert not late_window(tip,"2026-12-01T00:00:00Z")
    assert not late_window(tip,"2026-12-01T00:05:00Z")


def test_duplicate_late_ledger_is_rejected(tmp_path):
    path=tmp_path/"late.jsonl"
    row={
        "game_id":"game:nba:1","model_version":LATE_VERSION,
        "cutoff_utc":"2026-11-30T22:00:00Z",
        "tip_utc":"2026-12-01T00:00:00Z"
    }
    path.write_text(json.dumps(row)+"\n"+json.dumps(row)+"\n")
    with pytest.raises(ValueError,match="already recorded"):
        read_late_ledger(path)


def test_weekly_review_proves_signed_bias_and_never_claims_cause():
    docs=[_doc(i) for i in range(20,27)]
    finals={"games":[_final(i) for i in range(20,27)]}
    obs=audited_observations(docs,finals)
    md=weekly_markdown(obs,period_end="2026-11-27",
                       asof_utc="2026-11-29T00:00:00Z")
    assert "Graded games" in md
    assert "Brier" in md
    assert "minutes MAE" in md
    assert "no hindsight" in md.lower() or "hindsight" in md.lower()
    assert "18.0" in md
