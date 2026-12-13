from datetime import datetime, timezone, timedelta
import sqlite3

from GPT_ENGINE_V2.rotowire_public import parse_public_lineups


def test_parse_public_rotowire_lineups_matches_schedule_and_roster_ids():
    now = datetime(2026, 12, 13, 20, 0, tzinfo=timezone.utc)
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE teams(team_id,current_name)")
    home_id, away_id = "team:nba:1610612738", "team:nba:1610612751"
    con.executemany("INSERT INTO teams VALUES(?,?)", [
        (home_id,"Boston Celtics"),(away_id,"Brooklyn Nets")
    ])
    con.execute("CREATE TABLE games(game_id,game_date_eastern,tip_utc,home_team_id,away_team_id,status)")
    con.execute(
        "INSERT INTO games VALUES(?,?,?,?,?,?)",
        ("game:nba:0022600001","2026-12-13","2026-12-14T00:00:00Z",home_id,away_id,"scheduled"),
    )
    con.execute("CREATE TABLE players(player_id,canonical_name)")
    con.execute("CREATE TABLE gpt_v2_lineup_priors(player_id,team_id,asof_date,retrieved_at)")
    players = {
        home_id: ["Derrick White","Jordan Walsh","Jayson Tatum","Paul George","Neemias Queta"],
        away_id: ["D'Angelo Russell","Cam Thomas","Michael Porter","Noah Clowney","Nic Claxton"],
    }
    starts = {home_id:0,away_id:10}
    for team_id, names in players.items():
        for i, name in enumerate(names):
            pid = f"player:nba:{starts[team_id]+i}"
            con.execute("INSERT INTO players VALUES(?,?)",(pid,name))
            con.execute(
                "INSERT INTO gpt_v2_lineup_priors VALUES(?,?,?,?)",
                (pid,team_id,"2026-12-13","2026-12-13T19:59:00Z"),
            )

    def lineup(names):
        positions = ["PG","SG","SF","PF","C"]
        rows = []
        for pos, name in zip(positions,names):
            rows.append(f"<div>{pos}</div><div><a>{name}</a></div>")
        return "".join(rows)

    nav = "<nav>" + "".join(f"<li>Menu item {i}</li>" for i in range(60)) + "</nav>"
    html = nav + """
    <h1>NBA Daily Starting Lineups</h1>
    <p>Starting lineups for December 13, 2026</p>
    <div><span>BOS</span><span>BKN</span><p>Celtics Nets</p></div>
    <h3>Expected Lineup</h3>
    """ + lineup(players[home_id]) + """
    <div>MAY NOT PLAY</div>
    <h3>Expected Lineup</h3>
    """ + lineup(players[away_id]) + """
    <div>MAY NOT PLAY</div>
    """
    payload = parse_public_lineups(html, con, now)
    assert payload["slate_date"] == "2026-12-13"
    assert len(payload["games"]) == 1
    teams = {x["team_abbr"]:x for x in payload["games"][0]["teams"]}
    assert len(teams["BOS"]["players"]) == 5
    assert teams["BOS"]["players"][0]["player_id"] == "nba:0"
    assert teams["BKN"]["players"][4]["player_id"] == "nba:14"
    assert teams["BOS"]["status"] == "expected"



def test_rookie_name_maps_from_historical_box_score_when_roster_label_is_missing():
    from GPT_ENGINE_V2.live_lineups import _map_rotowire_player

    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE players(player_id,canonical_name)")
    con.execute("INSERT INTO players VALUES(?,?)",("player:nba:1643414",None))
    con.execute("CREATE TABLE gpt_v2_lineup_priors(player_id,team_id,asof_date,retrieved_at)")
    con.execute(
        "INSERT INTO gpt_v2_lineup_priors VALUES(?,?,?,?)",
        ("player:nba:1643414","bkn","2026-12-13","2026-12-13T20:00:00Z"),
    )
    con.execute("CREATE TABLE player_game_stats(player_id,season,game_id,stats_json)")
    con.execute(
        "INSERT INTO player_game_stats VALUES(?,?,?,?)",
        ("player:nba:1643414",2027,"game:nba:0022600001",
         '{"player_name":"Mikel Brown Jr."}'),
    )
    mapped = _map_rotowire_player(
        con,"bkn","2026-12-13",{"FirstName":"Mikel","LastName":"Brown"}
    )
    assert mapped == "player:nba:1643414"



def test_matchup_header_maps_franchise_names_when_team_codes_are_not_text_nodes():
    from GPT_ENGINE_V2.rotowire_public import TEAM_ALIASES, _team_codes_from_context

    lines = [
        "3:30 PM ET",
        "Raptors (10-13) Thunder (12-12)",
        "Expected Lineup",
    ]
    codes = set(TEAM_ALIASES.values())
    assert _team_codes_from_context(lines, 2, codes) == ["TOR", "OKC"]



def test_team_context_can_read_image_alt_text_from_roto_page():
    from GPT_ENGINE_V2.rotowire_public import TEAM_ALIASES, _team_codes_from_context, visible_lines

    html = '<div><img alt="Raptors (10-13)"><img alt="Thunder (12-12)"></div>'
    lines = visible_lines(html)
    assert _team_codes_from_context(lines, len(lines), set(TEAM_ALIASES.values())) == ["TOR", "OKC"]



def test_team_context_can_read_team_names_from_public_link_urls():
    from GPT_ENGINE_V2.rotowire_public import TEAM_ALIASES, _team_codes_from_context, visible_lines

    html = (
        '<div><a href="/basketball/team/toronto-raptors">TOR</a>'
        '<a href="/basketball/team/oklahoma-city-thunder">OKC</a></div>'
    )
    lines = visible_lines(html)
    assert _team_codes_from_context(lines, len(lines), set(TEAM_ALIASES.values())) == ["TOR", "OKC"]
