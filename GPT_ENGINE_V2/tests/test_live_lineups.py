from datetime import datetime,timezone
import sqlite3
from GPT_ENGINE_V2.live_lineups import import_feed,lookup
from GPT_ENGINE_V2.readiness import lineup_evidence,REQUIRED
NOW=datetime(2026,12,5,0,tzinfo=timezone.utc)
G={"game_id":"game:nba:0022600001","home_team_id":"h","away_team_id":"a","tip_utc":"2026-12-05T01:00:00Z"}
def fixture():
    c=sqlite3.connect(":memory:")
    c.execute("CREATE TABLE games(game_id,game_date_eastern,tip_utc,home_team_id,away_team_id,status)")
    c.execute("INSERT INTO games VALUES(?,?,?,?,?,?)",(G["game_id"],"2026-12-04",G["tip_utc"],"h","a","scheduled"))
    c.execute("CREATE TABLE teams(team_id,current_name)")
    c.executemany("INSERT INTO teams VALUES(?,?)",[("h","ATL"),("a","PHI")])
    c.execute("CREATE TABLE players(player_id)")
    c.executemany("INSERT INTO players VALUES(?)",[(f"player:nba:{i}",) for i in range(10)])
    def team(home,start):
        return {"home":home,"team_abbr":"ATL" if home else "PHI","status":"expected","updated_at":"2026-12-04T23:45:00Z","players":[{"role":"starter","status":"expected","player_id":f"nba:{i}","since":"2026-12-04T23:45:00Z"} for i in range(start,start+5)]}
    return c,{"games":[{"source_game_id":"0022600001","game_date":"2026-12-04","teams":[team(True,0),team(False,5)]}]}
def test_expected_valid_but_not_confirmed():
    c,p=fixture()
    assert import_feed(c,p,NOW,"test")["team_lineups"]==2
    line=lookup(c,G,{},NOW)
    e=lineup_evidence(G,{"projected_starting_five":line},NOW)
    assert e["both_teams"] and not e["both_confirmed"]
    assert "confirmed_lineups" not in REQUIRED
def test_duplicate_and_injury_conflict():
    c,p=fixture()
    p["games"][0]["teams"][0]["players"][1]["player_id"]="nba:0"
    assert import_feed(c,p,NOW,"test")["team_lineups"]==1
    assert not lookup(c,G,{"availability_reports":[{"player_id":"player:nba:5","normalized_status":"out"}]},NOW)
def test_incomplete_five_rejected():
    c,p=fixture();import_feed(c,p,NOW,"test")
    line=lookup(c,G,{},NOW)
    line["h"]["players"].pop()
    assert not lineup_evidence(G,{"projected_starting_five":line},NOW)["both_teams"]
