"""Isolated orchestration test, not a live forecast or market test."""
from datetime import datetime,timezone
from pathlib import Path
from types import SimpleNamespace
import json,sqlite3
from GPT_ENGINE_V2 import run
from GPT_ENGINE_V2.archive import archive
from gpt_engine.v2 import research,niche_streaks,feature_ablation,situational_streaks

def test_two_game_six_file_package_and_retry(monkeypatch,tmp_path):
    now=datetime(2026,12,5,0,0,tzinfo=timezone.utc)
    monkeypatch.setattr(run,"now_utc",lambda:now)
    monkeypatch.setattr(run,"PROJECT",tmp_path/"project")
    monkeypatch.setattr(run,"MODEL",tmp_path/"no-model.json")
    monkeypatch.setattr(run,"LEGACY",tmp_path/"legacy")
    db=tmp_path/"fixture.sqlite"
    gids=["fixture-1","fixture-2"]
    with sqlite3.connect(db) as c:
        c.execute("CREATE TABLE games(game_id TEXT,tip_utc TEXT,status TEXT,game_date_eastern TEXT,home_team_id TEXT,away_team_id TEXT)")
        c.executemany("INSERT INTO games VALUES(?,?,?,?,?,?)",[(gids[0],"2026-12-05T01:00:00Z","scheduled","2026-12-04","h1","a1"),(gids[1],"2026-12-05T02:00:00Z","scheduled","2026-12-04","h2","a2")])
        c.execute("CREATE TABLE teams(team_id TEXT,current_name TEXT)")
        c.executemany("INSERT INTO teams VALUES(?,?)",[("h1","Fixture H1"),("a1","Fixture A1"),("h2","Fixture H2"),("a2","Fixture A2")])
    def fake_sim(*a,**k):
        for i,gid in enumerate(gids):
            d={"game_id":gid,"cutoff_utc":"2026-12-05T00:00:00Z","tip_utc":f"2026-12-05T0{i+1}:00:00Z","availability_reports":[],"result":{"expected_away_score":110,"expected_home_score":112,"away_win_probability":.45,"home_win_probability":.55,"simulation_count":1000}}
            (research.REPORTS/(gid+".json")).write_text(json.dumps(d))
    monkeypatch.setattr(research,"run_day",fake_sim)
    monkeypatch.setattr(research,"REPORTS",tmp_path/"unused")
    monkeypatch.setattr(research,"asof_availability",research.asof_availability)
    monkeypatch.setattr(run,"predict_active",lambda *a:([],[]))
    for k in ("event_shadow","injury_shadow","projected","player_shadow","lineup_strength_shadow"):monkeypatch.setattr(run,k,lambda *a:None)
    monkeypatch.setattr(run,"comparison",lambda *a:{"fixture":True})
    monkeypatch.setattr(run,"screen",lambda *a:([],{}))
    monkeypatch.setattr(feature_ablation,"load_teams",lambda *a:[])
    monkeypatch.setattr(situational_streaks,"add_finished_game_context",lambda *a:[])
    monkeypatch.setattr(niche_streaks,"render_daily_niches",lambda *a:"Fixture niche evidence")
    monkeypatch.setattr(niche_streaks,"missing_prior_finals",lambda *a:[])
    monkeypatch.setattr(run,"prospective_review",lambda *a:"Fixture: no real grading")
    monkeypatch.setattr(run,"grade",lambda *a:"Fixture: no real grading")
    output=tmp_path/"package"
    args=SimpleNamespace(db=db,output=output,odds=None,simulations=1000,expected_game_ids="fixture-1,fixture-2")
    assert run.build(args)==1 # missing source evidence, not complete
    man=json.loads((output/"Manifests/2026-12/2026-12-05.json").read_text())
    assert man["games"]==gids and man["new_forecast_count"]==2 and man["complete"] is False
    for c in run.CATEGORIES:
        p=output/"Library"/c/"2026-12"/run.report_name(c,"2026-12-05")
        assert p.stat().st_size>0
    txt=(output/"Library/Pregame/2026-12/nba-gpt-v2-2026-12-05-pregame.md").read_text()
    assert "Fixture H1" in txt and "Fixture H2" in txt and "INCOMPLETE_RESEARCH" in txt
    assert archive(output,run.PROJECT)
    assert not run.complete("2026-12-05")
    assert not archive(output,run.PROJECT) # first incomplete archive immutable
    monkeypatch.setattr(run,"now_utc",lambda:datetime(2026,12,5,1,0,tzinfo=timezone.utc))
    late=tmp_path/"late"
    assert run.build(SimpleNamespace(db=db,output=late,odds=None,simulations=1000,expected_game_ids="fixture-1,fixture-2"))==2
    assert not (late/"Manifests").exists()
