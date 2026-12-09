import numpy as np
from GPT_ENGINE_V2.lineup_strength import minute_allocation,vector
def test_minutes_conservation_and_absence():
    w=minute_allocation([100,50,40,30,20,10,0])
    assert abs(w.sum()-240)<1e-6 and w.max()<=48 and w[-1]==0
def test_out_star_reduces_strength():
    r=[{"player_id":str(i),"minutes":30,"status":"Available"} for i in range(8)]
    i={"0":8.}
    a=vector(r,i);r[0]["status"]="Out";b=vector(r,i)
    assert b[0]<a[0] and b[2]<0


def test_unknown_status_is_not_assumed_available():
    r=[{"player_id":str(i),"minutes":30,"status":"Available"} for i in range(8)]
    r[0]["status"]=None
    assert vector(r,{"0":8.}) is None
