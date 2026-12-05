from GPT_ENGINE_V2.monitor import paired_gate
def test_promotion_sample_gate():
    rows=[{"y":1,"baseline":.6,"candidate":.9,"day":"2026-01-01"} for _ in range(199)]
    assert paired_gate(rows)["eligible"] is False
def test_no_improvement_no_promotion():
    rows=[{"y":i%2,"baseline":.6,"candidate":.6,"day":str(i//10)} for i in range(240)]
    assert not paired_gate(rows)["eligible"]
