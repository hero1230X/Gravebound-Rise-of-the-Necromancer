import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BP = ROOT / "src" / "BP"
RP = ROOT / "src" / "RP"
MAIN = (BP / "scripts" / "main.js").read_text(encoding="utf-8")
BP_ENTITY = json.loads((BP / "entities" / "death_knight.json").read_text(encoding="utf-8"))["minecraft:entity"]
RP_ENTITY = json.loads((RP / "entity" / "death_knight.entity.json").read_text(encoding="utf-8"))["minecraft:client_entity"]["description"]


def test_death_knight_is_a_rank_three_grimemore_recruit_and_owned_legion_unit():
    summon = '{id:"death_knight",name:"Death Knight",mana:145,rank:3,ritual:3,souls:{warrior:10,ancient:5,void:2}'
    assert summon in MAIN
    assert '"gravebound:death_knight"' in MAIN.split("const GRAVEBOUND_OWNABLE_ENTITY_IDS", 1)[1].split("]);", 1)[0]
    assert 'id.includes("death_knight")' in MAIN.split("function classifySoul", 1)[1].split("function isHostileEntity", 1)[0]
    assert '"gravebound_allied"' in BP_ENTITY["components"]["minecraft:type_family"]["family"]


def test_death_knight_has_distinct_elite_champion_and_legendary_combat_stats():
    groups = BP_ENTITY["component_groups"]
    expected = {
        "elite": (246, 26, 0.25, 1),
        "champion": (324, 31, 0.259, 2),
        "legendary": (436, 38, 0.274, 3),
    }
    for rank, (health, damage, speed, variant) in expected.items():
        group = groups[f"gravebound:{rank}"]
        assert group["minecraft:health"]["value"] == health
        assert group["minecraft:attack"]["damage"] == damage
        assert group["minecraft:movement"]["value"] == speed
        assert group["minecraft:variant"]["value"] == variant
        assert f"gravebound:set_{rank}" in BP_ENTITY["events"]


def test_death_knight_doctrine_variants_have_distinct_physical_rank_models():
    groups = BP_ENTITY["component_groups"]
    events = BP_ENTITY["events"]
    for doctrine, champion_variant, legendary_variant in (
        ("ravager", 10, 30),
        ("oathbreaker", 11, 31),
    ):
        for rank in ("champion", "legendary"):
            group = groups[f"gravebound:{rank}_{doctrine}"]
            assert group["minecraft:variant"]["value"] == (
                champion_variant if rank == "champion" else legendary_variant
            )
            assert f"gravebound:appearance_{rank}_{doctrine}" in events
            alias = f"{rank}_{doctrine}"
            assert RP_ENTITY["geometry"][alias] == f"geometry.gravebound.death_knight_{alias}"


def test_death_knight_reaping_strike_scales_by_rank_and_focuses_hostile_targets():
    assert 'if(id==="death_knight")' in MAIN
    assert 'hostileNear(entity,5.2)' in MAIN
    assert 'targets.slice(0,7)' in MAIN
    assert 't.applyDamage(Math.round(15*scale)' in MAIN
    assert 't.addEffect("weakness",65' in MAIN
    assert 'entity.addEffect("regeneration",65' in MAIN

    ascended = MAIN.split("function ascendedSpeciesPulse", 1)[1].split("function mutationPulse", 1)[0]
    assert 'if(id==="death_knight")' in ascended
    assert 'hostileNear(entity,legendary?7:5.8)' in ascended
    assert '.slice(0,legendary?4:2)' in ascended
    assert 'Math.round((legendary?14:9)*scale)' in ascended
    assert 'if(legendary)entity.addEffect("regeneration",120' in ascended


def test_death_knight_rank_and_evolution_visual_assets_resolve():
    geometry_ids = set()
    for path in (RP / "models" / "entity").glob("*.geo.json"):
        for geometry in json.loads(path.read_text(encoding="utf-8"))["minecraft:geometry"]:
            geometry_ids.add(geometry["description"]["identifier"])

    for key in (
        "default", "elite", "champion", "legendary",
        "champion_ravager", "legendary_ravager",
        "champion_oathbreaker", "legendary_oathbreaker",
        "evolution_standard", "evolution_spectral_ascendant",
        "evolution_royal_ascendant", "evolution_corrupted_ascendant",
        "evolution_spectral_exalted", "evolution_royal_exalted",
        "evolution_corrupted_exalted",
    ):
        assert RP_ENTITY["geometry"][key] in geometry_ids, key

    for key in ("elite", "champion", "legendary"):
        texture = RP_ENTITY["textures"][key]
        assert (RP / (texture + ".png")).is_file()

    animations = json.loads((RP / "animations" / "gravebound.animation.json").read_text(encoding="utf-8"))["animations"]
    for key in ("idle", "move", "attack", "hurt"):
        assert RP_ENTITY["animations"][key] in animations


def test_death_knight_personal_evolution_and_owner_follow_are_separate_from_rank():
    for key in (
        "spectral_ascendant", "royal_ascendant", "corrupted_ascendant",
        "spectral_exalted", "royal_exalted", "corrupted_exalted",
    ):
        assert f"gravebound:visual_{key}" in BP_ENTITY["component_groups"]
        assert f"gravebound:set_visual_{key}" in BP_ENTITY["events"]

    assert "gravebound:follow_owner" in BP_ENTITY["component_groups"]
    assert "gravebound:enable_follow_owner" in BP_ENTITY["events"]
    assert "gravebound:disable_follow_owner" in BP_ENTITY["events"]


def test_death_knight_render_controller_keeps_rank_and_evolution_channels_independent():
    controller = json.loads(
        (RP / "render_controllers" / "gravebound.render_controllers.json").read_text(encoding="utf-8")
    )["render_controllers"]
    body = controller["controller.render.gravebound"]
    body_geometry = body["arrays"]["geometries"]["Array.gravebound_models"]
    assert body_geometry[10] == "Geometry.champion_ravager"
    assert body_geometry[11] == "Geometry.champion_oathbreaker"
    assert body_geometry[30] == "Geometry.legendary_ravager"
    assert body_geometry[31] == "Geometry.legendary_oathbreaker"
    evolution = controller["controller.render.gravebound_evolution"]
    assert "query.mark_variant" in evolution["geometry"]
