from GPT_ENGINE_V2.readiness import inspect,sha,CATEGORIES,name,REQUIRED
import json
def test_missing_and_legacy_never_ready(tmp_path):
    assert inspect(tmp_path,"2026-12-05")["status"]=="NOT_PUBLISHED"
    p=tmp_path/"Manifests/2026-12";p.mkdir(parents=True)
    (p/"2026-12-05.json").write_text(json.dumps({"complete":True,"games":["g"],"new_forecast_count":1}))
    assert inspect(tmp_path,"2026-12-05")["status"]=="INCOMPLETE"
def test_ready_requires_hash_and_full_evidence(tmp_path):
    day="2026-12-05";month=day[:7];hashes={}
    for c in CATEGORIES:
        p=tmp_path/"Library"/c/month/name(c,day);p.parent.mkdir(parents=True);p.write_text("fixture");hashes[c]=sha(p)
    p=tmp_path/"Forecasts"/month/"fixture.json";p.parent.mkdir(parents=True)
    p.write_text(json.dumps({"game_id":"g","tip_utc":"2026-12-05T01:00:00Z","cutoff_utc":"2026-12-05T00:00:00Z"}))
    m={"schema":1,"date":day,"complete":True,"games":["g"],"new_forecast_count":1,"issued_at":"2026-12-05T00:30:00Z","first_tip_utc":"2026-12-05T01:00:00Z","file_sha256":hashes,"forecast_sha256":{"g":sha(p)},"game_coverage":{"g":{"checks":{k:True for k in REQUIRED}}}}
    f=tmp_path/"Manifests"/month/(day+".json");f.parent.mkdir(parents=True);f.write_text(json.dumps(m))
    assert inspect(tmp_path,day,["g"])["status"]=="READY"
    assert inspect(tmp_path,day,["g","missing"])["status"]=="INCOMPLETE"
    (tmp_path/"Library"/"Pregame"/month/name("Pregame",day)).write_text("changed")
    assert inspect(tmp_path,day)["status"]=="INCOMPLETE"
