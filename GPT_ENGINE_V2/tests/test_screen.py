from GPT_ENGINE_V2.screen import hits, classify, meets

def test_thresholds():
    assert meets((7,10))
    assert not meets((6,10))
    assert hits([3,4,5],4,'under')==(1,3)
    assert hits([3,4,5],4,'over')==(1,3)

def test_strict_gates():
    args=dict(exact_position=True,confirmed=True,fresh=True,stale=False)
    assert classify((14,20),(7,10),(7,10),10,1.5,**args)[0]=='PASS'
    assert classify((14,20),(7,10),(7,10),11,1.5,**args)[0]=='REJECTED'
    assert classify((14,20),(7,10),(4,4),10,1.5,**args)[0]=='CONDITIONAL'
    assert classify((14,20),(7,10),(7,10),10,None,**args)[0]=='CONDITIONAL'
    assert classify((14,20),(6,10),(7,10),10,1.5,**args)[0]=='REJECTED'
    assert classify((14,20),(7,10),(7,10),10,1.49,**args)[0]=='REJECTED'


def test_unavailable_rejected():
    assert classify((14,20),(7,10),(7,10),10,1.5,exact_position=True,confirmed=False,fresh=True,stale=False,unavailable=True)[0]=='REJECTED'
