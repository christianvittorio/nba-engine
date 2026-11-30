"""First-observed finals persist and never become retroactive evidence."""
import json

import pytest

from gpt_engine.v2.final_observations import reconcile,read_events
from gpt_engine.v2.adaptive_review import audited_observations, training_asof
from gpt_engine.v2.research import VERSION


def _fin(h:int=111,a:int=101, stamp:str="2026-11-21T03:00:00Z"):
    return {"games":[{
        "game_id":"game:nba:1","tip_utc":"2026-11-21T00:00:00Z",
        "final_at_utc":stamp,"retrieved_at_utc":stamp,
        "status":"final","source_id":"nba_archive",
        "home_score":h,"away_score":a,
    }]}


def _pred():
    return {
        "game_id":"game:nba:1","game_date_eastern":"2026-11-20",
        "tip_utc":"2026-11-21T00:00:00Z",
        "cutoff_utc":"2026-11-20T17:00:00Z",
        "home_team_id":"home","away_team_id":"away",
        "prediction_id":"pred1","model_version":VERSION,
        "result":{"home_win_probability":.6,"expected_home_score":110,
                  "expected_away_score":100,"player_statistics":{}},
    }


def test_rebuild_keeps_first_observed_time_not_latest_retrieval(tmp_path):
    ledger=tmp_path/"final_observations.jsonl"
    original=reconcile(_fin(),ledger,at_utc="2026-11-21T04:00:00Z")
    assert original["source_evidence_events_appended"]==1
    assert len(read_events(ledger))==1
    later=reconcile(
        _fin(stamp="2026-11-25T09:00:00Z"),ledger,
        at_utc="2026-11-25T10:00:00Z"
    )
    assert later["source_evidence_events_appended"]==0
    assert later["games"][0]["retrieved_at_utc"]=="2026-11-21T03:00:00Z"
    assert later["games"][0]["final_at_utc"]=="2026-11-21T03:00:00Z"
    assert len(read_events(ledger))==1
    obs=audited_observations([_pred()],later)
    assert len(training_asof(obs,"2026-11-22T12:00:00Z"))==1
    assert len(training_asof(obs,"2026-11-21T02:00:00Z"))==0


def test_corrected_final_requires_new_source_retrieval_and_preserves_revision(tmp_path):
    ledger=tmp_path/"evidence.jsonl"
    reconcile(_fin(),ledger,at_utc="2026-11-21T04:00:00Z")
    updated=reconcile(
        _fin(h=112,stamp="2026-11-22T03:00:00Z"),
        ledger,at_utc="2026-11-22T05:00:00Z"
    )
    assert updated["source_evidence_events_appended"]==1
    assert updated["games"][0]["retrieved_at_utc"]=="2026-11-22T03:00:00Z"
    assert len(read_events(ledger))==2
    obs=audited_observations([_pred()],updated)
    assert len(training_asof(obs,"2026-11-22T02:00:00Z"))==0
    assert len(training_asof(obs,"2026-11-22T04:00:00Z"))==1


def test_tampered_or_backdated_observation_fails_closed(tmp_path):
    ledger=tmp_path/"evidence.jsonl"
    reconcile(_fin(),ledger,at_utc="2026-11-21T04:00:00Z")
    with pytest.raises(ValueError,match="backdate"):
        reconcile(_fin(h=112,stamp="2026-11-21T03:00:00Z"),
                  ledger,at_utc="2026-11-21T05:00:00Z")
    with pytest.raises(ValueError,match="tip mismatch"):
        revised=_fin()
        revised["games"][0]["tip_utc"]="2026-11-20T23:00:00Z"
        reconcile(revised,ledger,at_utc="2026-11-22T12:00:00Z")


def test_reconciliation_does_not_treat_unknown_finals_as_losses(tmp_path):
    result=reconcile({"games":[]},tmp_path/"missing.jsonl",
                     at_utc="2026-11-21T04:00:00Z")
    assert result["games"]==[]
    assert result["source_evidence_events_appended"]==0
    assert not (tmp_path/"missing.jsonl").exists()
