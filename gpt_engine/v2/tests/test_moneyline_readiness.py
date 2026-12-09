from gpt_engine.v2.moneyline_readiness import assess_moneyline_game

NOW = "2026-12-09T00:00:00Z"
DOC = {
    "home_team_id": "1610612738", "away_team_id": "1610612737",
    "availability_evidence": {"teams": {
        "home": {"nba_team_id": "1610612738", "captured_at": NOW,
                 "roster": [{"nba_id": 1}, {"nba_id": 2}],
                 "injuries": [{"nba_id": 1, "status": "out"},
                              {"nba_id": 2, "status": "questionable"}]},
        "away": {"nba_team_id": "1610612737", "captured_at": NOW,
                 "roster": [{"nba_id": 3}],
                 "injuries": [{"nba_id": 3, "status": "confirmed_available"}]},
    }},
}

def test_missing_evidence_fails_closed():
    result = assess_moneyline_game({"home_team_id": "1", "away_team_id": "2"},
                                   now_utc=NOW)
    assert not result["eligible"]
    assert result["decision"] == "NO BET — DATA INCOMPLETE"

def test_complete_roster_and_injury_coverage_passes_and_exposes_scenarios():
    result = assess_moneyline_game(DOC, now_utc=NOW)
    assert result["eligible"]
    assert result["out_players"][0]["nba_id"] == "1"
    assert result["questionable_players"][0]["nba_id"] == "2"

def test_incomplete_injury_coverage_blocks():
    doc = {**DOC, "availability_evidence": {"teams": {
        **DOC["availability_evidence"]["teams"],
        "away": {**DOC["availability_evidence"]["teams"]["away"], "injuries": []}
    }}}
    result = assess_moneyline_game(doc, now_utc=NOW)
    assert not result["eligible"]
    assert any("INJURY_COVERAGE_INCOMPLETE" in x for x in result["errors"])

def test_stale_roster_blocks():
    doc = {**DOC, "availability_evidence": {"teams": {
        **DOC["availability_evidence"]["teams"],
        "home": {**DOC["availability_evidence"]["teams"]["home"],
                 "captured_at": "2026-12-08T00:00:00Z"}
    }}}
    result = assess_moneyline_game(doc, now_utc=NOW)
    assert not result["eligible"]
