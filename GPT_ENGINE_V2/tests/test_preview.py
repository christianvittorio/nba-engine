import json
import pytest
from GPT_ENGINE_V2.archive import archive
from GPT_ENGINE_V2.readiness import inspect
def test_preview_never_archived_as_official(tmp_path):
    p=tmp_path/'stage/Manifests/2026-12';p.mkdir(parents=True)
    (p/'2026-12-06.json').write_text(json.dumps({'preview':True,'complete':False,'date':'2026-12-06'}))
    with pytest.raises(ValueError,match='Early preview'):archive(tmp_path/'stage',tmp_path/'official')
    assert inspect(tmp_path/'official','2026-12-06')['status']=='NOT_PUBLISHED'
