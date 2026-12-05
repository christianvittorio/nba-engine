import numpy as np
import pytest
from GPT_ENGINE_V2.learning import History, dataset, bands, records_from_frame
def game(day, gid, pts=120):
    return {"date":day,"id":gid,"season":2026,"neutral":False,"home":{"id":"h","stats":[pts,115,105,99,.55,.4,.2,.12,.25,.75]},"away":{"id":"a","stats":[100,105,115,99,.5,.3,.2,.14,.24,.76]}}
def test_same_game_outcome_does_not_enter_features():
    a=game("2026-01-01","1");b=game("2026-01-03","2")
    x,_=dataset([a,b],2026)
    b2=game("2026-01-03","2",150)
    z,_=dataset([a,b2],2026)
    assert np.array_equal(x[0],z[0])
    assert x[1][-1]!=z[1][-1] or x[3][-1]!=z[3][-1]
def test_history_blocks_same_day():
    g=game("2026-01-01","1")
    h=History();h.begin(2026);h.update_day([g])
    with pytest.raises(ValueError):h.features(g)
def test_coverage_denominator():
    b=bands(np.array([.91,.51,.1]),np.array([1,0,1]))[-1]
    assert b["n"]==2 and b["accuracy"]==.5
