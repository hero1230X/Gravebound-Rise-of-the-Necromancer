from __future__ import annotations
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
RP=ROOT/"src"/"RP"
STAGES=("common","advanced","elite","champion","legendary")

def test_thrall_resource_pack_registers_all_five_bone_guard_forms():
    client=json.loads((RP/"entity"/"skeletal_thrall.entity.json").read_text(encoding="utf-8"))["minecraft:client_entity"]["description"]
    assert len(client["geometry"])==5
    assert len(client["textures"])==5
    assert client["render_controllers"]==["controller.render.gravebound"]
    for stage in STAGES:
        geometry=RP/"models"/"entity"/f"bone_guard_{stage}.geo.json"
        texture=RP/"textures"/"entity"/"bone_guard"/f"bone_guard_{stage}.png"
        assert geometry.is_file()
        assert texture.is_file()
        assert client["geometry"][f"bone_guard_{stage}"]==f"geometry.gravebound.bone_guard.{stage}"
        assert client["textures"][f"bone_guard_{stage}"]==f"textures/entity/bone_guard/bone_guard_{stage}"

def test_thrall_idle_and_walk_tracks_match_every_evolution_rig():
    client=json.loads((RP/"entity"/"skeletal_thrall.entity.json").read_text(encoding="utf-8"))["minecraft:client_entity"]["description"]
    animations=json.loads((RP/"animations"/"gravebound.animation.json").read_text(encoding="utf-8"))["animations"]
    for alias in ("idle","walk"):
        animation_id=client["animations"][alias]
        animated=set(animations[animation_id]["bones"])
        assert animated
        for stage in STAGES:
            data=json.loads((RP/"models"/"entity"/f"bone_guard_{stage}.geo.json").read_text(encoding="utf-8"))
            available={bone["name"] for bone in data["minecraft:geometry"][0]["bones"]}
            assert animated<=available,(stage,alias,sorted(animated-available))
