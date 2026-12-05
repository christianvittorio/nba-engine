import numpy as np
from GPT_ENGINE_V2.event_model import PRIOR,scores,simulate_pair
def test_scores_finite_and_equal():
    p=np.stack([PRIOR,PRIOR])
    prob,means=simulate_pair(p,np.zeros((200,2,8)),7,1000)
    assert prob==.5 and means[0]==means[1] and 80<means[0]<150
def test_shooting_increases_score():
    a=PRIOR.copy();b=a.copy();b[4]+=.04
    assert scores(b)>scores(a)
