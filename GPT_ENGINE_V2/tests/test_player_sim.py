import numpy as np
from GPT_ENGINE_V2.player_sim import simulate
from GPT_ENGINE_V2.event_model import PRIOR
def test_player_totals_and_minutes():
    def team(prefix):
        return [dict(id=prefix+str(i),status="unknown",p=1.0,minutes=30,start=.5,fga=.32,three=.13,tov=.05,reb=.16,ast=.10,fta=.1,p2=.52,p3=.36,pft=.78,impact=None) for i in range(8)]
    h,a=team("h"),team("a")
    out=simulate(h,a,[PRIOR,PRIOR],1,120)
    assert abs(sum(out["players"][p["id"]]["minutes_mean"] for p in h)-240)<.001
    assert abs(sum(out["players"][p["id"]]["pts_mean"] for p in h)-out["expected_home_score_regulation"])<.001
    assert out["trials"]==120
