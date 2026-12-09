import json
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
RP = ROOT / "src" / "RP"
CLIENT = RP / "entity" / "skeletal_thrall.entity.json"
GEOMETRY = RP / "models" / "entity" / "gravebound_warden.geo.json"
ANIMATION = RP / "animations" / "gravebound_warden.animation.json"
FORMS = (
    "base", "elite", "champion", "legendary",
    "evolution_standard", "evolution_spectral_ascendant",
    "evolution_royal_ascendant", "evolution_corrupted_ascendant",
    "evolution_spectral_exalted", "evolution_royal_exalted",
    "evolution_corrupted_exalted",
)
EXPECTED_BONES = {
    "root", "torso", "skull", "helmet_crest", "arm_left", "arm_right",
    "cleaver", "leg_left", "leg_right", "back_cloth", "coffin_pauldron",
    "wrapped_shoulder", "belt_hardware", "left_tasset", "right_tasset",
    "left_greave", "right_greave", "weapon_bracer", "neck_wrap",
}

def _read():
    geo = json.loads(GEOMETRY.read_text())["minecraft:geometry"]
    client = json.loads(CLIENT.read_text())["minecraft:client_entity"]["description"]
    anim = json.loads(ANIMATION.read_text())["animations"]
    return geo, client, anim

def test_warden_has_four_rank_and_seven_evolution_geometries():
    geo, client, _ = _read()
    assert len(geo) == 11
    ids = {g["description"]["identifier"] for g in geo}
    for key in FORMS:
        assert client["geometry"][key if key != "base" else "default"] in ids
    signatures = {
        json.dumps([(b["name"], b.get("parent"), b.get("cubes", []))
                    for b in g["bones"]], sort_keys=True)
        for g in geo
    }
    # The normal standard body is reused as the standard evolution baseline;
    # the remaining rank/evolution silhouettes are independently built.
    assert len(signatures) == 10

def test_warden_rig_preserves_animation_bones_and_valid_parent_links():
    geo, _, _ = _read()
    for model in geo:
        bones = {b["name"]: b for b in model["bones"]}
        assert EXPECTED_BONES.issubset(bones)
        for bone in model["bones"]:
            assert bone.get("parent") is None or bone["parent"] in bones
        assert sum(len(b.get("cubes", [])) for b in model["bones"]) >= 60

def test_warden_rank_textures_use_the_faction_atlas():
    _, client, _ = _read()
    expected = {
        "default": "textures/entity/remodel_low_tier/skeletal_thrall_standard",
        "elite": "textures/entity/variants/skeletal_thrall_elite",
        "champion": "textures/entity/variants/skeletal_thrall_champion",
        "legendary": "textures/entity/variants/skeletal_thrall_legendary",
        "evolution_standard": "textures/entity/remodel_low_tier/skeletal_thrall_standard",
        "evolution_spectral": "textures/entity/remodel_low_tier/skeletal_thrall_spectral",
        "evolution_royal": "textures/entity/remodel_low_tier/skeletal_thrall_royal",
        "evolution_corrupted": "textures/entity/remodel_low_tier/skeletal_thrall_corrupted",
    }
    for key, texture in expected.items():
        assert client["textures"][key] == texture
        assert (RP / (texture + ".png")).is_file()

def test_warden_champion_and_legendary_effects_are_rank_gated():
    geo, client, animations = _read()
    scripts = client["scripts"]["animate"]
    conditions = {next(iter(item)): next(iter(item.values())) for item in scripts}
    assert conditions["champion_aura"] == "query.variant == 2 || query.variant == 10 || query.variant == 11"
    assert conditions["legendary_aura"] == "query.variant == 3 || query.variant == 30 || query.variant == 31"
    for alias, animation_name in (
        ("champion_aura", "animation.gravebound.warden.champion_aura"),
        ("legendary_aura", "animation.gravebound.warden.legendary_aura"),
    ):
        assert animation_name in animations
        assert alias in client["particle_effects"]
        assert animations[animation_name]["loop"] is True
        for event in animations[animation_name]["particle_effects"].values():
            assert event["locator"] in {
                locator
                for model in geo
                for bone in model["bones"]
                for locator in bone.get("locators", {})
            }

def test_warden_particle_definitions_resolve_to_existing_particle_textures():
    for filename, identifier, texture in (
        ("warden_champion_mote.particle.json", "gravebound:warden_champion_mote", "textures/particle/soul_mote"),
        ("warden_legendary_flame.particle.json", "gravebound:warden_legendary_flame", "textures/particle/wraith_flame"),
    ):
        data = json.loads((RP / "particles" / filename).read_text())["particle_effect"]
        assert data["description"]["identifier"] == identifier
        assert (RP / (texture + ".png")).is_file()
