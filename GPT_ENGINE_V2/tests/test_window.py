from datetime import datetime, timedelta, timezone
from GPT_ENGINE_V2.run import window, report_name
def test_gate_boundary():
    t=datetime(2026,12,5,0,tzinfo=timezone.utc)
    assert window([t],t-timedelta(hours=2,seconds=1))=='TOO_EARLY'
    assert window([t],t-timedelta(hours=2))=='ELIGIBLE'
    assert window([t],t)=='AFTER_FIRST_TIP'
    assert window([],t)=='NO_GAMES'
    assert report_name('Pregame','2026-12-05')=='nba-gpt-v2-2026-12-05-pregame.md'
