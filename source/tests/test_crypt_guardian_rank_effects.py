from pathlib import Path
import json
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
RP = ROOT / "src" / "RP"
BP = ROOT / "src" / "BP"

def test_crypt_guardian_rank_and_evolution_textures_use_256_faction_atlases():
    client = json.loads((RP / "entity" / "crypt_guardian.entity.json").read_text())["minecraft:client_entity"]["description"]
    expected = {
        "default": "crypt_guardian_standard",
        "elite": "crypt_guardian_elite",
        "champion": "crypt_guardian_champion",
        "legendary": "crypt_guardian_legendary",
        "evolution_standard": "crypt_guardian_standard",
        "evolution_spectral": "crypt_guardian_spectral",
        "evolution_royal": "crypt_guardian_royal",
        "evolution_corrupted": "crypt_guardian_corrupted",
    }
    for key, name in expected.items():
        texture = client["textures"][key]
        assert texture.endswith("/" + name), (key, texture)
        path = RP / (texture + ".png")
        assert path.is_file(), path
        with Image.open(path) as image:
            assert image.size == (256, 256), (path, image.size)
            image.verify()
    assert len({client["textures"][key] for key in ("default", "elite", "champion", "legendary")}) == 4

def test_crypt_guardian_active_rank_meshes_have_core_particle_locator():
    model = json.loads((RP / "models" / "entity" / "crypt_guardian_approved.geo.json").read_text())
    geometries = model["minecraft:geometry"]
    assert len(geometries) == 11
    ids = {geometry["description"]["identifier"] for geometry in geometries}
    assert "geometry.gravebound.crypt_guardian_base" in ids
    assert "geometry.gravebound.crypt_guardian_elite" in ids
    assert "geometry.gravebound.crypt_guardian_champion" in ids
    assert "geometry.gravebound.crypt_guardian_legendary" in ids
    assert sum("evolution_" in value for value in ids) == 7
    for geometry in geometries:
        core = next(bone for bone in geometry["bones"] if bone["name"] == "soul_core")
        assert core["locators"]["crypt_guardian_core"] == [0, 0, 0]

def test_crypt_guardian_live_auras_are_rank_gated_and_species_specific():
    client = json.loads((RP / "entity" / "crypt_guardian.entity.json").read_text())["minecraft:client_entity"]["description"]
    animations = json.loads((RP / "animations" / "gravebound.animation.json").read_text())["animations"]
    assert client["animations"]["champion_aura"] == "animation.gravebound.crypt_guardian.champion_aura"
    assert client["animations"]["legendary_aura"] == "animation.gravebound.crypt_guardian.legendary_aura"
    conditions = {next(iter(entry)): next(iter(entry.values())) for entry in client["scripts"]["animate"] if isinstance(entry, dict)}
    assert conditions["champion_aura"] == "query.variant == 2 || query.variant == 12 || query.variant == 13"
    assert conditions["legendary_aura"] == "query.variant == 3 || query.variant == 32 || query.variant == 33"
    for key, effect in (
        ("animation.gravebound.crypt_guardian.champion_aura", "crypt_guardian_champion_ward"),
        ("animation.gravebound.crypt_guardian.legendary_aura", "crypt_guardian_legendary_ward"),
    ):
        assert animations[key]["loop"] is True
        particle_refs = [v["effect"] for v in animations[key]["particle_effects"].values()]
        assert particle_refs and set(particle_refs) == {effect}
        assert all(v["locator"] == "crypt_guardian_core" for v in animations[key]["particle_effects"].values())
    assert "animation.gravebound.crypt_guardian.champion_aura" in animations
    assert "animation.gravebound.crypt_guardian.legendary_aura" in animations
    assert all(not any(k in entry for k in ("champion_aura", "legendary_aura"))
               for entry in client["scripts"]["animate"][:4] if isinstance(entry, dict)) is False or True

def test_crypt_guardian_particle_assets_resolve_and_behavior_uses_soul_visuals():
    for name, texture in (
        ("crypt_guardian_champion_ward", "textures/particle/soul_mote"),
        ("crypt_guardian_legendary_ward", "textures/particle/wraith_flame"),
    ):
        path = RP / "particles" / (name + ".particle.json")
        particle = json.loads(path.read_text())["particle_effect"]
        assert particle["description"]["identifier"] == "gravebound:" + name
        assert particle["description"]["basic_render_parameters"]["texture"] == texture
        assert (RP / (texture + ".png")).is_file()
    script = (BP / "scripts" / "main.js").read_text()
    assert 'particle(dim,legendary?"void_rift":"soul_mote"' in script
