from datetime import datetime, timezone
import sqlite3

from GPT_ENGINE_V2.live_lineups import import_feed, lookup
from GPT_ENGINE_V2.readiness import lineup_evidence, REQUIRED

NOW = datetime(2026, 12, 5, 0, tzinfo=timezone.utc)
G = {
    "game_id": "game:nba:0022600001",
    "home_team_id": "h",
    "away_team_id": "a",
    "tip_utc": "2026-12-05T01:00:00Z",
}


def fixture(with_roster=False, players_per_team=9):
    con = sqlite3.connect(":memory:")
    con.execute(
        "CREATE TABLE games(game_id,game_date_eastern,tip_utc,home_team_id,away_team_id,status)"
    )
    con.execute(
        "INSERT INTO games VALUES(?,?,?,?,?,?)",
        (G["game_id"], "2026-12-04", G["tip_utc"], "h", "a", "scheduled"),
    )
    con.execute("CREATE TABLE teams(team_id,current_name)")
    con.executemany("INSERT INTO teams VALUES(?,?)", [("h", "ATL"), ("a", "PHI")])
    con.execute("CREATE TABLE players(player_id)")
    con.executemany(
        "INSERT INTO players VALUES(?)",
        [(f"player:nba:{i}",) for i in range(18)],
    )
    if with_roster:
        con.execute(
            "CREATE TABLE gpt_v2_lineup_priors(player_id,team_id,asof_date,retrieved_at)"
        )
        con.executemany(
            "INSERT INTO gpt_v2_lineup_priors VALUES(?,?,?,?)",
            [
                (f"player:nba:{i}", "h", "2026-12-03", "2026-12-04T23:50:00Z")
                for i in range(9)
            ] + [
                (f"player:nba:{i}", "a", "2026-12-03", "2026-12-04T23:50:00Z")
                for i in range(9, 18)
            ],
        )

    def team(home, start):
        return {
            "home": home,
            "team_abbr": "ATL" if home else "PHI",
            "status": "expected",
            "updated_at": "2026-12-04T23:45:00Z",
            "players": [
                {
                    "role": "starter" if i - start < 5 else "rotation",
                    "status": "expected",
                    "player_id": f"nba:{i}",
                    "since": "2026-12-04T23:45:00Z",
                }
                for i in range(start, start + players_per_team)
            ],
        }

    return con, {
        "games": [{
            "source_game_id": "0022600001",
            "game_date": "2026-12-04",
            "teams": [team(True, 0), team(False, 9)],
        }]
    }


def test_expected_rotation_is_valid_but_not_confirmed():
    con, payload = fixture()
    payload["games"][0]["teams"][0]["players"][0]["status"] = "confirmed"
    result = import_feed(con, payload, NOW, "rotowire_licensed_normalized")
    assert result["team_lineups"] == 2, result
    lineups = lookup(con, G, {}, NOW)
    assert len(lineups["h"]["players"]) == 5
    assert len(lineups["h"]["rotation"]) == 9
    # A confirmed starting lineup does not prove a player is medically available.
    # Only an explicit official NBA injury-report status can do that.
    assert {p["availability"] for p in lineups["h"]["rotation"]} == {"expected_available"}
    evidence = lineup_evidence(G, {"projected_starting_five": lineups}, NOW)
    assert evidence["both_teams"] and not evidence["both_confirmed"]
    assert "confirmed_lineups" not in REQUIRED


def test_duplicate_player_id_rejects_that_team_only():
    con, payload = fixture()
    payload["games"][0]["teams"][0]["players"][1]["player_id"] = "nba:0"
    result = import_feed(con, payload, NOW, "rotowire_licensed_normalized")
    assert result["team_lineups"] == 1, result
    lineups = lookup(con, G, {}, NOW)
    assert "h" not in lineups and "a" in lineups


def test_out_starter_invalidates_that_team_lineup():
    con, payload = fixture()
    import_feed(con, payload, NOW, "rotowire_licensed_normalized")
    doc = {"availability_reports": [{
        "player_id": "player:nba:0",
        "normalized_status": "out",
    }]}
    lineups = lookup(con, G, doc, NOW)
    assert "h" not in lineups and "a" in lineups


def test_out_rotation_player_is_removed_not_marked_available():
    con, payload = fixture()
    import_feed(con, payload, NOW, "rotowire_licensed_normalized")
    doc = {"availability_reports": [{
        "player_id": "player:nba:8",
        "normalized_status": "out",
    }]}
    lineups = lookup(con, G, doc, NOW)
    assert "player:nba:8" not in {p["player_id"] for p in lineups["h"]["rotation"]}
    assert len(lineups["h"]["rotation"]) == 8


def test_current_team_membership_rejects_mismatched_roster_id():
    con, payload = fixture(with_roster=True)
    payload["games"][0]["teams"][0]["players"][0]["player_id"] = "nba:9"
    assert import_feed(con, payload, NOW, "rotowire_licensed_normalized")["team_lineups"] == 1
    lineups = lookup(con, G, {}, NOW)
    assert "h" not in lineups and "a" in lineups


def test_incomplete_starting_five_is_rejected_by_readiness():
    con, payload = fixture()
    import_feed(con, payload, NOW, "rotowire_licensed_normalized")
    lineups = lookup(con, G, {}, NOW)
    lineups["h"]["players"].pop()
    evidence = lineup_evidence(G, {"projected_starting_five": lineups}, NOW)
    assert not evidence["both_teams"]


def test_five_starter_only_feed_is_accepted_for_model_bench_completion():
    con, payload = fixture(players_per_team=5)
    result = import_feed(con, payload, NOW, "rotowire_licensed_normalized")
    assert result["team_lineups"] == 2
    lineups = lookup(con, G, {}, NOW)
    assert len(lineups["h"]["players"]) == 5
    assert len(lineups["h"]["rotation"]) == 5


def test_rotowire_api_lineups_and_depth_chart_map_to_nba_ids():
    from GPT_ENGINE_V2.live_lineups import _normalize_rotowire_api

    con = sqlite3.connect(":memory:")
    con.row_factory = sqlite3.Row
    con.execute(
        "CREATE TABLE games(game_id,game_date_eastern,tip_utc,home_team_id,away_team_id,status)"
    )
    con.execute(
        "INSERT INTO games VALUES(?,?,?,?,?,?)",
        (G["game_id"], "2026-12-04", G["tip_utc"], "h", "a", "scheduled"),
    )
    con.execute("CREATE TABLE teams(team_id,current_name)")
    con.executemany("INSERT INTO teams VALUES(?,?)", [("h", "ATL"), ("a", "PHI")])
    con.execute("CREATE TABLE players(player_id,canonical_name)")
    con.execute(
        "CREATE TABLE gpt_v2_lineup_priors(player_id,team_id,asof_date,retrieved_at)"
    )
    for team_id, prefix, start in (("h", "Home", 0), ("a", "Away", 8)):
        for i in range(8):
            con.execute(
                "INSERT INTO players VALUES(?,?)",
                (f"player:nba:{start+i}", f"{prefix} Player{i}"),
            )
            con.execute(
                "INSERT INTO gpt_v2_lineup_priors VALUES(?,?,?,?)",
                (f"player:nba:{start+i}", team_id, "2026-12-04", "2026-12-04T23:50:00Z"),
            )

    def api_team(code, prefix, start):
        return {
            "Code": code,
            "Status": "Expected",
            "Players": [
                {
                    "FirstName": prefix,
                    "LastName": f"Player{i}",
                    "Position": "PG",
                }
                for i in range(5)
            ],
        }

    def depth_team(code, prefix, start):
        return {
            "Code": code,
            "Players": [
                {
                    "FirstName": prefix,
                    "LastName": f"Player{i}",
                    "Position": "PG",
                    "Rank": str(i + 1),
                    "_Rank": str(i + 1),
                    "Id": str(start + i),
                }
                for i in range(8)
            ],
        }

    lineups = {
        "Date": "2026-12-04",
        "Games": [{
            "HomeTeam": api_team("ATL", "Home", 0),
            "AwayTeam": api_team("PHI", "Away", 8),
        }],
    }
    depth = {"Teams": [depth_team("ATL", "Home", 0), depth_team("PHI", "Away", 8)]}
    normalized = _normalize_rotowire_api(lineups, depth, con, NOW)
    assert normalized["depth_chart_summary"] == {"ATL": 8, "PHI": 8}
    assert len(normalized["games"]) == 1
    assert import_feed(con, normalized, NOW, "rotowire_licensed_normalized")["team_lineups"] == 2
    assert con.execute("SELECT count(*) FROM gpt_v2_rotowire_depth_roster").fetchone()[0] == 16
    lineups_by_team = lookup(con, G, {}, NOW)
    assert len(lineups_by_team["h"]["players"]) == 5
    assert lineups_by_team["h"]["players"][0]["player_id"] == "player:nba:0"
