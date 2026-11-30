"""No-hindsight, denominators, definition and streak separation for NBA niches."""
import pandas as pd

from gpt_engine.v2.niche_streaks import (
    prepare,matchup_snapshot,render_snapshot,render_daily_niches
)

DAYS=["2026-10-01","2026-10-04","2026-10-07",
      "2026-10-10","2026-10-13","2026-10-16","2026-10-19"]
WINNERS=["A","B","A","A","B","A","A"]


def _season_source(*,future=False):
    rows=[]
    for i,(day,winner) in enumerate(zip(DAYS,WINNERS)):
        for team in ("A","B"):
            pts=(120 if team==winner else 101)
            rows.append({
                "game_id":f"002260{i:04d}",
                "game_date":day,"season":2027,
                "game_type":"regular_season",
                "team_id":team,"team":team,
                "home":team=="A","pts":pts
            })
    # Give B a separate recent game, only 1 day of rest before target.
    for team in ("B","C"):
        rows.append({
            "game_id":"0022600099","game_date":"2026-10-20",
            "season":2027,"game_type":"regular_season",
            "team_id":team,"team":team,
            "home":team=="C","pts":104 if team=="B" else 107
        })
    if future:
        # Poisoned final score on target date should never change pretip stats.
        for team in ("A","B"):
            rows.append({
                "game_id":"0022600100","game_date":"2026-10-22",
                "season":2027,"game_type":"regular_season",
                "team_id":team,"team":team,
                "home":team=="A","pts":50 if team=="A" else 170
            })
    return pd.DataFrame(rows)


def _snapshot(*,future=False):
    return matchup_snapshot(
        prepare(_season_source(future=future)),
        "2026-10-22","team:nba:B","team:nba:A"
    )


def test_real_venue_rest_is_separate_from_true_overall_game_streak():
    result=_snapshot()
    a=result["team_niches"]["A"]
    b=result["team_niches"]["B"]
    assert result["lookback_seasons"]==3
    assert result["research_only"] is True
    assert a["venue"]=="home"
    assert a["current_rest_days"]==2
    assert b["current_rest_days"]==1
    assert a["opponent_rest_days"]==1
    assert a["overall_last_five"]=={
        "wins":4,"losses":1,"sample_games":5
    }
    assert a["overall_uninterrupted_run"]=={"result":"W","length":2}
    assert a["venue_rest"]["wins"]==4
    assert a["venue_rest"]["losses"]==2
    assert a["venue_rest"]["sample_games"]==6
    assert a["venue_rest"]["run"]=={"result":"W","length":2}
    assert a["venue_rest"]["recent_matches"][0]["date_eastern"]=="2026-10-19"
    assert a["venue_rest"]["low_sample"] is True
    assert a["venue_rest_edge"]["definition"]=="home with more rest than opponent"
    assert b["venue_rest_edge"]["definition"]=="away with less rest than opponent"
    assert b["head_to_head"]["sample_games"]==7
    assert a["head_to_head"]["sample_games"]==7
    assert a["head_to_head"]["wins"]==5
    assert a["head_to_head"]["losses"]==2
    assert a["scoring_runs"]["scored_110_plus"]["consecutive_all_games"]==2
    assert a["scoring_runs"]["allowed_115_plus"]["consecutive_all_games"]==0


def test_no_target_or_future_game_scores_enter_any_niche():
    original=_snapshot()
    poisoned=_snapshot(future=True)
    assert original==poisoned
    a=original["team_niches"]["A"]
    for field in ("venue_rest","venue_after_result","venue_rest_edge","head_to_head"):
        assert all(x["date_eastern"]<"2026-10-22"
                   for x in a[field]["recent_matches"])


def test_every_streak_is_labeled_and_dated_with_sample_size():
    lines=render_snapshot(_snapshot(),away_name="B Team",home_name="A Team")
    md="\n".join(lines)
    assert "B Team @ A Team" in md
    assert "Last five overall" in md
    assert "true uninterrupted streak" in md
    assert "Venue + full rest days" in md
    assert "Venue + previous game's result" in md
    assert "Venue + opponent rest comparison" in md
    assert "Head-to-head versus" in md
    assert "Scoring niche" in md
    assert "4–2" in md and "6 games" in md
    assert "2026-10-19 (W)" in md
    assert "SMALL SAMPLE" in md
    assert "matching" in md.lower()
    assert "not calibrated win probabilities" in md or "not calibrated" in md.lower()


def test_predeclared_missing_data_does_not_claim_perfect_records():
    empty=_season_source().iloc[0:0].copy()
    out=matchup_snapshot(prepare(empty),"2026-10-22","B","A")
    for team in ("A","B"):
        record=out["team_niches"][team]["venue_rest"]
        assert record["sample_games"]==0
        assert record["calibrated_probability"] is None
    md="\n".join(render_snapshot(out))
    assert "no qualifying sourced historical games" in md


def test_niche_markdown_for_source_backed_slate(tmp_path):
    data=_season_source()
    docs=[{
        "game_id":"game:nba:999",
        "game_date_eastern":"2026-10-22",
        "away_team_id":"team:nba:B",
        "home_team_id":"team:nba:A",
        "tip_utc":"2026-10-23T00:00:00Z"
    }]
    rendered=render_daily_niches(data,"2026-10-22",docs,{
        "team:nba:B":"B Team","team:nba:A":"A Team"
    })
    assert "# NBA Engine — Niche situation and streaks" in rendered
    assert "B Team @ A Team" in rendered
    assert "Head-to-head" in rendered
    assert "source" in rendered.lower()
    assert "2026-10-22 (W)" not in rendered


def test_rest_unknown_first_current_season_game_not_assumed():
    empty=_season_source().iloc[0:0].copy()
    snapshot=matchup_snapshot(prepare(empty),"2026-10-22","B","A")
    assert snapshot["team_niches"]["B"]["current_rest_days"] is None
    assert snapshot["team_niches"]["A"]["current_rest_days"] is None
    assert snapshot["team_niches"]["B"]["venue_rest"]["sample_games"]==0


def test_missing_previous_nba_final_blocks_fabricated_current_rest():
    import sqlite3
    from gpt_engine.v2.niche_streaks import missing_prior_finals
    db=sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE games(
            game_id TEXT,season INT,game_date_eastern TEXT,tip_utc TEXT,
            home_team_id TEXT,away_team_id TEXT,status TEXT,game_type TEXT
        );
        CREATE TABLE team_game_stats(
            game_id TEXT,team_id TEXT,stats_json TEXT,source_id TEXT
        );
    """)
    db.execute("INSERT INTO games VALUES (?,?,?,?,?,?,?,?)",(
        "game:nba:missing-yesterday",2027,"2026-11-29",
        "2026-11-30T00:30:00Z","team:nba:A","team:nba:B",
        "scheduled","regular_season"
    ))
    # Earlier archive may mistakenly say last game was Nov 27.
    # No fabricated 'two rest days' despite yesterday's missing final.
    holes=missing_prior_finals(
        db,"2026-11-30",now_utc="2026-11-30T22:00:00Z"
    )
    assert holes=={
        "A":["game:nba:missing-yesterday"],
        "B":["game:nba:missing-yesterday"],
    }
    # The presence of one of two team box scores is still incomplete.
    db.execute("INSERT INTO team_game_stats VALUES (?,?,?,?)",(
        "game:nba:missing-yesterday","team:nba:A","{}","nba"
    ))
    db.execute("UPDATE games SET status='final'")
    assert missing_prior_finals(
        db,"2026-11-30",now_utc="2026-11-30T22:00:00Z"
    )==holes
    db.execute("INSERT INTO team_game_stats VALUES (?,?,?,?)",(
        "game:nba:missing-yesterday","team:nba:B","{}","nba"
    ))
    assert missing_prior_finals(
        db,"2026-11-30",now_utc="2026-11-30T22:00:00Z"
    )=={}
    db.close()


def test_niche_stale_team_and_relative_rest_fails_closed_but_clean_team_kept():
    snap=_snapshot()
    md="\n".join(render_snapshot(
        snap,away_name="B Team",home_name="A Team",
        missing_prior={"A":["game:nba:missing-yesterday"]},
    ))
    assert "SOURCE FRESHNESS WARNING" in md
    assert "A Team (home)" in md
    assert "A Team" in md and "UNAVAILABLE — MISSING PRIOR FINALS" in md
    assert "B Team (away)" in md
    assert "WITHHELD: opponent has an unverified prior final" in md
    # Stale A source 4–2 home rest cannot be asserted as today's valid condition.
    assert "4–2" not in md


def test_no_completed_eligible_game_before_cutoff_does_not_trigger_false_block():
    import sqlite3
    from gpt_engine.v2.niche_streaks import missing_prior_finals
    db=sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE games(
            game_id TEXT,season INT,game_date_eastern TEXT,tip_utc TEXT,
            home_team_id TEXT,away_team_id TEXT,status TEXT,game_type TEXT
        );
        CREATE TABLE team_game_stats(
            game_id TEXT,team_id TEXT,stats_json TEXT,source_id TEXT
        );
    """)
    db.execute("INSERT INTO games VALUES (?,?,?,?,?,?,?,?)",(
        "game:nba:scheduled",2027,"2026-11-29",
        "2026-11-30T22:15:00Z","team:nba:A","team:nba:B",
        "scheduled","regular_season"
    ))
    assert missing_prior_finals(
        db,"2026-11-30",now_utc="2026-11-30T22:20:00Z"
    )=={}
    db.close()
