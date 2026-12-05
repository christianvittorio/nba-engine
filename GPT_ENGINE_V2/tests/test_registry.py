import json
from datetime import datetime,timezone
from GPT_ENGINE_V2.registry import active_paths
def test_invalid_chronology_excluded(tmp_path):
    base=tmp_path/"Models";base.mkdir()
    good={"trained_at":"2026-12-05T00:00:00Z","fit_dates":{"train_before":"2026-11-08","selection_end":"2026-11-16","calibration_end":"2026-11-24"}}
    (base/"challenger.json").write_text(json.dumps(good))
    d=base/"Candidates/2026-12-05/1";d.mkdir(parents=True)
    bad={**good,"fit_dates":{**good["fit_dates"],"selection_end":"2026-01-31"}}
    (d/"challenger.json").write_text(json.dumps(bad))
    assert active_paths(tmp_path,datetime(2026,12,5,2,tzinfo=timezone.utc))==[base/"challenger.json"]
