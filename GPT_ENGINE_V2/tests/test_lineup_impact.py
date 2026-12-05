import pandas as pd
from GPT_ENGINE_V2.lineup_impact import segments
def test_lineup_and_boundary():
    rot=pd.DataFrame([dict(player_id=str(i),team_id="h" if i<5 else "a",in_time=0,out_time=60) for i in range(10)])
    ev=pd.DataFrame([dict(time=20,team_id="h",pts=2),dict(time=60,team_id="a",pts=1)])
    rows,uncertain=segments(rot,ev,"h","a")
    assert len(rows)==1 and rows[0][3:]==(2,0) and uncertain==1
def test_missing_player_not_filled():
    rot=pd.DataFrame([dict(player_id=str(i),team_id="h" if i<5 else "a",in_time=0,out_time=60) for i in range(9)])
    ev=pd.DataFrame([dict(time=20,team_id="h",pts=2)])
    assert not segments(rot,ev,"h","a")[0]
