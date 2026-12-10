from __future__ import annotations
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
BP=ROOT/"src"/"BP"
RP=ROOT/"src"/"RP"
STAGES=["common","advanced","elite","champion","legendary"]
ABILITIES=["Shield Brace","Shield Bash","Phalanx Guard","Soulflame Cleave","General's Dominion"]

def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))

def test_bone_guard_behavior_pack_has_five_variant_events_and_stage_stats():
    data=read_json(BP/"entities"/"skeletal_thrall.json")["minecraft:entity"]
    groups=data["component_groups"]
    events=data["events"]
    assert data["components"]["minecraft:variant"]["value"]==0
    for index,stage in enumerate(STAGES):
        group=groups[f"gravebound:bone_guard_{stage}"]
        assert group["minecraft:variant"]["value"]==index
        assert group["minecraft:health"]["value"]>0
        assert group["minecraft:attack"]["damage"]>0
        event=events[f"gravebound:bone_guard_stage_{stage}"]
        assert f"gravebound:bone_guard_{stage}" in event["add"]["component_groups"]
        assert all(f"gravebound:bone_guard_{other}" in event["remove"]["component_groups"] for other in STAGES)
    for stage in ("champion_ravager","legendary_ravager","champion_oathbreaker","legendary_oathbreaker"):
        group=groups[f"gravebound:{stage}"]
        assert "minecraft:mark_variant" in group
        assert "minecraft:variant" not in group

def test_bone_guard_render_controller_has_five_geometry_and_texture_choices():
    data=read_json(RP/"render_controllers"/"gravebound.render_controllers.json")
    controller=data["render_controllers"]["controller.render.gravebound"]
    assert len(controller["arrays"]["geometries"]["Array.gravebound_models"])==5
    assert len(controller["arrays"]["textures"]["Array.gravebound_textures"])==5
    assert controller["geometry"]=="Array.gravebound_models[query.variant]"
    assert controller["textures"]==["Array.gravebound_textures[query.variant]"]

def test_bone_guard_five_stage_abilities_are_scripted_and_rank_gated():
    source=(BP/"scripts"/"main.js").read_text(encoding="utf-8")
    for name in ABILITIES:
        assert name in source
    assert "function boneGuardAbilityPulse(entity,now)" in source
    assert "gravebound:bone_guard_ability_next" in source
    assert "gravebound:bone_guard_aura_next" in source
    assert 'entity.typeId!=="gravebound:skeletal_thrall"' in source
    assert "hostileNear(entity" in source and "alliesNear(entity" in source
    assert "function graveboundBattleRank(entity)" in source
    assert "return [0,2,3,4][legacy]" in source
    assert "return value<=1?0:value-1" in source
    assert "boneGuardAbilityPulse(e,now)" in source
    legendary=source[source.index('else{const allies=alliesNear(entity,10)'):source.index("\n}",source.index('else{const allies=alliesNear(entity,10)'))]
    assert 'entity.addEffect("resistance",75' in legendary
    assert 'entity.addEffect("strength",65' in legendary
    assert 'entity.addEffect("absorption",55' in legendary

def test_forge_has_five_battle_stages_and_inserts_advanced_without_relabeling_base_unlocks():
    source=(BP/"scripts"/"main.js").read_text(encoding="utf-8")
    assert 'const names=["Common","Advanced","Elite","Champion","Legendary"]' in source
    assert "const costs=[{mana:45" in source
    summons=source.split('{id:"skeletal_thrall"',1)[1].split("}",1)[0]
    assert "rank:0" in summons
    assert "gravebound:battle_rank" in source
