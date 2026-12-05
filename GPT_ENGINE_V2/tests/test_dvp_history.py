from GPT_ENGINE_V2.dvp_history import snapshots
def test_same_day_outcome_never_in_rank():
    teams={str(x) for x in range(30)}
    rows=[{"day":f"2026-11-{d:02d}","game_id":f"{d}-{t}","player_id":t,"opponent_id":t,"position":"PG","min":30,"stats":{"pts":int(t)+1}} for d in range(1,12) for t in sorted(teams)]
    rs,_=snapshots(rows,teams,"2026-11-12")
    assert not rs["2026-11-10"]
    assert rs["2026-11-11"][("29","PG","pts")][0]==1
    changed=[dict(r,stats={"pts":999}) if r["day"]=="2026-11-11" else r for r in rows]
    other,_=snapshots(changed,teams,"2026-11-12")
    assert rs["2026-11-11"]==other["2026-11-11"]
