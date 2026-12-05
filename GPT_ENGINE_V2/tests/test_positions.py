from GPT_ENGINE_V2.positions import ranks,stat_value
def test_exact_dvp_requires_all_teams():
    rows=[{"player_id":"p","team_id":"t","opponent_id":"o","game_id":str(i),"min":30,"stats":{"pts":10}} for i in range(10)]
    r,c=ranks(rows,{("p","t"):"PG"},{"o"})
    assert not r and c["PG"]["pts"]["teams"]==1
def test_missing_combined_stat_not_zero():
    assert stat_value({"pts":20,"reb":5},"pra") is None
    assert stat_value({"pts":20,"reb":5,"ast":3},"pra")==28
