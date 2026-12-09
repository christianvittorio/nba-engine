from datetime import datetime, timezone
import sqlite3

from GPT_ENGINE_V2.official_availability import (
    EASTERN, LINK_RE, _parse_report_text, _name_key
)


def fixture():
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE teams(team_id,current_name)")
    con.executemany(
        "INSERT INTO teams VALUES(?,?)",
        [
            ("team:nba:1610612759", "SAS"),
            ("team:nba:1610612763", "MEM"),
        ],
    )
    con.execute("CREATE TABLE players(player_id,canonical_name)")
    con.executemany(
        "INSERT INTO players VALUES(?,?)",
        [
            ("player:nba:1", "Tobias Harris"),
            ("player:nba:2", "Jayden Quaintance"),
            ("player:nba:3", "Cedric Coward"),
            ("player:nba:4", "Scotty Pippen Jr."),
        ],
    )
    games = {
        "game:nba:0022601230": {
            "game_date_eastern": "2026-12-08",
            "home_team_id": "team:nba:1610612763",
            "away_team_id": "team:nba:1610612759",
        }
    }
    return con, games


def test_report_filename_timestamp():
    match = LINK_RE.search(
        "/referee/injury/Injury-Report_2026-12-08_06_30PM.pdf"
    )
    assert match.groups() == ("2026-12-08", "06", "30", "PM")


def test_official_pdf_rows_map_to_nba_ids_and_teams():
    con, games = fixture()
    report_time = datetime(2026, 12, 8, 18, 30, tzinfo=EASTERN)
    text = """
    12/08/2026 09:30 (ET) SAS@MEM San Antonio Spurs
    Harris, Tobias Out Injury/Illness - Left Calf Strain
    Quaintance, Jayden Out Injury/Illness - Right Knee Surgery
    Memphis Grizzlies Coward, Cedric Questionable Injury/Illness - Right Calf Soreness
    Pippen Jr., Scotty Questionable Injury/Illness - Lumbar Disc Herniation
    """
    rows, unresolved = _parse_report_text(text, report_time, games, con)
    assert not unresolved
    assert len(rows) == 4
    statuses = {(r["player_id"], r["team_id"], r["status"]) for r in rows}
    assert ("player:nba:1", "team:nba:1610612759", "out") in statuses
    assert ("player:nba:3", "team:nba:1610612763", "questionable") in statuses


def test_name_normalization_handles_suffix_and_accents():
    assert _name_key("Scotty Pippen Jr.") == "scottypippenjr"
    assert _name_key("Mouhamed Gueye") == _name_key("Mouhamed Guèye")


def test_unmatched_official_injury_name_is_not_silently_dropped():
    con, games = fixture()
    report_time = datetime(2026, 12, 8, 18, 30, tzinfo=EASTERN)
    text = """
    12/08/2026 09:30 (ET) SAS@MEM Memphis Grizzlies
    Newcomer, Unknown Questionable Injury/Illness - undisclosed
    """
    rows, unresolved = _parse_report_text(text, report_time, games, con)
    assert rows == []
    assert unresolved == [{
        "game_id": "game:nba:0022601230",
        "team_id": "team:nba:1610612763",
        "player_name": "Unknown Newcomer",
    }]
