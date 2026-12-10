import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAIN = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
BP_ENTITY = json.loads((ROOT / "src/BP/entities/crypt_stalker.json").read_text(encoding="utf-8"))["minecraft:entity"]
RP_ENTITY = json.loads((ROOT / "src/RP/entity/crypt_stalker.entity.json").read_text(encoding="utf-8"))["minecraft:client_entity"]["description"]


def test_crypt_stalker_is_a_grimemore_rank_and_resource_summon():
    assert 'id:"crypt_stalker",name:"Crypt Stalker",mana:96,rank:2,ritual:2' in MAIN
    assert 'souls:{beast:5,warrior:3,void:2}' in MAIN
    assert "crypt_stalker" not in MAIN.split('const EXOTIC_SUMMONS = new Set([', 1)[1].split("]);", 1)[0]
    assert "EXOTIC_SUMMONS.has(id)&&!(p.exoticDiscoveries||[]).includes(id)" in MAIN


def test_crypt_stalker_has_distinct_grave_pounce_signature_at_each_rank_tier():
    assert 'if(id==="crypt_stalker")' in MAIN
    assert 'hostileNear(entity,6.2)[0]' in MAIN
    assert 't.addEffect("poison",45' in MAIN
    assert 't.addEffect("slowness",35' in MAIN
    assert 'if(id==="crypt_stalker"){' in MAIN
    assert 'hostileNear(entity,legendary?9:7)' in MAIN
    assert 'legendary?11:8' in MAIN


def test_crypt_stalker_has_all_three_physical_ranks_and_evolution_visuals():
    groups = BP_ENTITY["component_groups"]
    for rank in ("elite", "champion", "legendary"):
        assert f"gravebound:{rank}" in groups
    for doctrine in ("champion_veil_stalker", "legendary_veil_stalker", "champion_riftblade", "legendary_riftblade"):
        assert f"gravebound:{doctrine}" in groups
    for visual in ("spectral_ascendant", "royal_ascendant", "corrupted_ascendant", "spectral_exalted", "royal_exalted", "corrupted_exalted"):
        assert f"gravebound:visual_{visual}" in groups
        assert f"gravebound:set_visual_{visual}" in BP_ENTITY["events"]
    assert RP_ENTITY["geometry"]["champion_veil_stalker"] == "geometry.gravebound.crypt_stalker_champion_veil_stalker"
    assert RP_ENTITY["geometry"]["legendary_veil_stalker"] == "geometry.gravebound.crypt_stalker_legendary_veil_stalker"
    assert RP_ENTITY["geometry"]["champion_riftblade"] == "geometry.gravebound.crypt_stalker_champion_riftblade"
    assert RP_ENTITY["geometry"]["legendary_riftblade"] == "geometry.gravebound.crypt_stalker_legendary_riftblade"


def test_crypt_stalker_remains_a_natural_crypt_encounter_and_owned_units_are_persistent():
    assert "gravebound:crypt_stalker" in MAIN
    assert "gb_owned" in MAIN
    assert "gravebound:enable_owner_persistence" in BP_ENTITY["events"]
