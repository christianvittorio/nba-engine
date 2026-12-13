from datetime import datetime, timezone, timedelta
import json
import sqlite3

from GPT_ENGINE_V2.projected_lineups import projected


def test_public_five_starters_are_completed_from_current_roster_priors():
    now = datetime.now(timezone.utc)
    game_date = now.date().isoformat()
    tip = (now + timedelta(hours=2)).isoformat().replace("+00:00","Z")
    retrieved = now.isoformat().replace("+00:00","Z")
    con = sqlite3.connect(":memory:")
    con.execute(
        "CREATE TABLE gpt_v2_live_lineups(game_id,team_id,observed_at,retrieved_at,source,status,players_json)"
    )
    con.execute(
        "CREATE TABLE gpt_v2_lineup_priors(player_id,team_id,asof_date,n,start_rate,minutes,retrieved_at)"
    )
    game = {
        "game_id":"game:nba:0022600001",
        "game_date_eastern":game_date,
        "tip_utc":tip,
        "home_team_id":"h",
        "away_team_id":"a",
    }
    for tid, start in (("h",0),("a",10)):
        starters = [
            {"player_id":f"player:nba:{start+i}","role":"starter","position":p,
             "source_status":"expected","since":retrieved}
            for i,p in enumerate(("PG","SG","SF","PF","C"))
        ]
        con.execute(
            "INSERT INTO gpt_v2_live_lineups VALUES(?,?,?,?,?,?,?)",
            (game["game_id"],tid,retrieved,retrieved,"rotowire_public_html","expected",
             json.dumps(starters)),
        )
        for i in range(10):
            con.execute(
                "INSERT INTO gpt_v2_lineup_priors VALUES(?,?,?,?,?,?,?)",
                (f"player:nba:{start+i}",tid,game_date,10,0.5-i*0.02,34-i*2,retrieved),
            )
    doc = {"availability_reports":[
        {"player_id":"player:nba:5","normalized_status":"questionable"},
        {"player_id":"player:nba:6","normalized_status":"out"},
    ]}
    result = projected(con,game,doc)
    for tid in ("h","a"):
        line = result[tid]
        assert line["source"] == "rotowire_public_html"
        assert len(line["players"]) == 5
        assert 8 <= len(line["rotation"]) <= 12
        if tid == "h":
            assert "player:nba:5" in {p["player_id"] for p in line["rotation"]}
            assert "player:nba:6" not in {p["player_id"] for p in line["rotation"]}
            q = next(p for p in line["rotation"] if p["player_id"]=="player:nba:5")
            assert q["availability"] == "questionable"
        assert line["rotation_source"] == "current_nba_roster_plus_prior_participation"
