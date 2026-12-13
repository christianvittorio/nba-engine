from datetime import datetime, timezone
import json
import sqlite3

import pandas as pd

from gpt_engine.v2.research import (
    _official_report_coverage,
    _current_roster_membership,
    _build_rotation_players,
)


def test_official_coverage_requires_latest_pdf_and_both_team_rows():
    con = sqlite3.connect(":memory:")
    con.row_factory = sqlite3.Row
    con.execute(
        "CREATE TABLE availability_reports(game_id,source_id,report_utc,retrieved_at_utc,quality_flags_json)"
    )
    con.execute(
        "CREATE TABLE gpt_v2_official_injury_audit(game_id,report_utc,retrieved_at_utc,source_url,unresolved_names_json)"
    )
    game_id = "game:nba:0022601230"
    report = "2026-12-08T23:00:00Z"
    retrieved = "2026-12-08T23:10:00Z"
    now = datetime(2026, 12, 8, 23, 20, tzinfo=timezone.utc)
    teams = ["team:nba:1", "team:nba:2"]
    for team in teams:
        con.execute(
            "INSERT INTO availability_reports VALUES(?,?,?,?,?)",
            (
                game_id,
                "nba_official_injury_report",
                report,
                retrieved,
                json.dumps(["team:" + team]),
            ),
        )
    con.execute(
        "INSERT INTO gpt_v2_official_injury_audit VALUES(?,?,?,?,?)",
        (
            game_id,
            report,
            retrieved,
            "https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-08_06_00PM.pdf",
            "[]",
        ),
    )
    assert _official_report_coverage(con, game_id, teams, now)[0] is True

    con.execute(
        "UPDATE gpt_v2_official_injury_audit SET unresolved_names_json=? WHERE game_id=?",
        (json.dumps([{"player_name": "Unknown Player"}]), game_id),
    )
    ok, reason = _official_report_coverage(con, game_id, teams, now)
    assert not ok and "Unknown Player" in reason


def test_current_roster_gate_accepts_fresh_game_date_snapshot():
    con = sqlite3.connect(":memory:")
    con.row_factory = sqlite3.Row
    con.execute(
        "CREATE TABLE gpt_v2_lineup_priors(player_id,team_id,asof_date,retrieved_at)"
    )
    con.executemany(
        "INSERT INTO gpt_v2_lineup_priors VALUES(?,?,?,?)",
        [
            (f"player:{i}", "team:a", "2026-12-08", "2026-12-08T23:10:00Z")
            for i in range(8)
        ],
    )
    now = datetime(2026, 12, 8, 23, 20, tzinfo=timezone.utc)
    ids, roster_date, _ = _current_roster_membership(
        con, "team:a", "2026-12-08", now
    )
    assert len(ids) == 8
    assert roster_date == "2026-12-08"


def test_rotation_uses_roto_starters_current_roster_and_explicit_injury_states():
    starters = [
        {
            "player_id": f"p{i}",
            "role": "starter",
            "availability": "expected_available",
            "source_status": "expected",
        }
        for i in range(5)
    ]
    lineup = {"players": starters, "rotation": starters}
    hist = pd.DataFrame([
        {
            "team_id": "team:a",
            "game_date": "2026-12-07",
            "season": 2026,
            "game_id": f"g{i}",
            "player_id": f"p{i}",
        }
        for i in range(5, 10)
    ])
    roster = {f"p{i}" for i in range(10)}
    status = {"p7": "questionable", "p8": "out", "p9": "probable"}
    con = sqlite3.connect(":memory:")
    con.row_factory = sqlite3.Row
    con.execute(
        "CREATE TABLE gpt_v2_rotowire_depth_roster("
        "team_id,game_date,player_id,position,depth_rank,overall_rank,"
        "rotowire_player_id,retrieved_at,source)"
    )
    con.executemany(
        "INSERT INTO gpt_v2_rotowire_depth_roster VALUES(?,?,?,?,?,?,?,?,?)",
        [
            ("team:a","2026-12-08",f"p{i}","PG",i+1,i+1,str(i),
             "2026-12-08T23:10:00Z","rotowire_api")
            for i in range(10)
        ],
    )
    now = datetime(2026, 12, 8, 23, 20, tzinfo=timezone.utc)
    rotation = _build_rotation_players(
        hist, "team:a", "2026-12-08", 2026, roster, lineup, status, con, now
    )
    by_id = {p["player_id"]: p for p in rotation}
    assert len(rotation) >= 8
    assert {p["player_id"] for p in starters} <= set(by_id)
    assert "p8" not in by_id
    assert by_id["p7"]["availability"] == "questionable"
    assert by_id["p9"]["availability"] == "probable"
    assert by_id["p5"]["availability"] == "expected_available"
