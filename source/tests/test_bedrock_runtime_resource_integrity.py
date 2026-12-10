import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
RP=ROOT/"src"/"RP"

def test_geometry_reset_has_no_old_geometry_or_bone_data():
    assert not list((RP/"models"/"entity").rglob("*.geo.json"))
    data=json.loads((RP/"animations"/"gravebound.animation.json").read_text(encoding="utf-8"))
    assert data.get("animations")=={}

def test_client_entities_do_not_use_unsupported_is_variant_molang_query():
    for path in (RP/"entity").glob("*.entity.json"):
        assert "query.is_variant(" not in path.read_text(encoding="utf-8")
