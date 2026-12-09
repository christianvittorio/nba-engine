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


def fixture():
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
        [(f"player:nba:{i}",) for i in range(16)],
    )

    def team(home, start):
        return {
            "home": home,
            "team_abbr": "ATL" if home else "PHI",
            "status": "expected",
            "updated_at": "2026-12-04T23:45:00Z",
            "players": [
                {
                    "role": "starter" if i < 5 else "rotation",
                    "status": "expected",
                    "player_id": f"nba:{i}",
                    "since": "2026-12-04T23:45:00Z",
                }
                for i in range(start, start + 8)
            ],
        }

    return con, {
        "games": [{
            "source_game_id": "0022600001",
            "game_date": "2026-12-04",
            "teams": [team(True, 0), team(False, 8)],
        }]
    }


def test_expected_rotation_is_valid_but_not_confirmed():
    con, payload = fixture()
    assert import_feed(con, payload, NOW, "rotowire_licensed_normalized")["team_lineups"] == 2
    lineups = lookup(con, G, {}, NOW)
    assert len(lineups["h"]["players"]) == 5
    assert len(lineups["h"]["rotation"]) == 8
    assert {p["availability"] for p in lineups["h"]["rotation"]} == {"expected_available"}
    evidence = lineup_evidence(G, {"projected_starting_five": lineups}, NOW)
    assert evidence["both_teams"] and not evidence["both_confirmed"]
    assert "confirmed_lineups" not in REQUIRED


def test_duplicate_player_id_rejects_that_team():
    con, payload = fixture()
    payload["games"][0]["teams"][0]["players"][1]["player_id"] = "nba:0"
    assert import_feed(con, payload, NOW, "rotowire_licensed_normalized")["team_lineups"] == 1
    assert not lookup(con, G, {}, NOW)


def test_out_starter_invalidates_stale_expected_five():
    con, payload = fixture()
    import_feed(con, payload, NOW, "rotowire_licensed_normalized")
    doc = {"availability_reports": [{
        "player_id": "player:nba:8",
        "normalized_status": "out",
    }]}
    assert not lookup(con, G, doc, NOW)


def test_out_rotation_player_is_removed_not_marked_available():
    con, payload = fixture()
    import_feed(con, payload, NOW, "rotowire_licensed_normalized")
    doc = {"availability_reports": [{
        "player_id": "player:nba:13",
        "normalized_status": "out",
    }]}
    lineups = lookup(con, G, doc, NOW)
    assert "player:nba:13" not in {p["player_id"] for p in lineups["a"]["rotation"]}


def test_incomplete_starting_five_is_rejected_by_readiness():
    con, payload = fixture()
    import_feed(con, payload, NOW, "rotowire_licensed_normalized")
    lineups = lookup(con, G, {}, NOW)
    lineups["h"]["players"].pop()
    evidence = lineup_evidence(G, {"projected_starting_five": lineups}, NOW)
    assert not evidence["both_teams"]
