import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RP = ROOT / "src" / "RP"
MODEL_DIR = RP / "models" / "entity"
CORE_RIG = {"root", "torso_core", "helm", "helm_crest", "shoulder_left",
 "shoulder_right", "mantle", "mantle_left_tail", "mantle_right_tail",
 "pelvis", "tasset_left", "tasset_right", "leg_left", "leg_right",
 "arm_bow", "arm_draw", "oathbow_stave", "bowstring", "drawn_arrow",
 "soul_reliquary", "back_sigil", "quiver_case", "quiver_fletching"}
LEGACY_RIG = {"spine_lattice", "beak_mask", "draw_arm", "hook_arm",
 "stilt_leg_left", "stilt_leg_right", "bow_frame", "shoulder_quill",
 "back_mantle", "hood_shell", "waist_tasset"}
RANK_FILES = ("bone_archer.geo.json", "bone_archer_elite.geo.json",
 "bone_archer_champion.geo.json", "bone_archer_legendary.geo.json",
 "bone_archer_champion_soul_sniper.geo.json",
 "bone_archer_legendary_soul_sniper.geo.json",
 "bone_archer_champion_bone_ballista.geo.json",
 "bone_archer_legendary_bone_ballista.geo.json")


def read_geometry(filename):
    data = json.loads((MODEL_DIR / filename).read_text(encoding="utf-8"))
    return data["minecraft:geometry"]


def cube_count(form):
    return sum(len(bone.get("cubes", [])) for bone in form.get("bones", []))


def test_bow_parts_follow_the_bow_arm_in_every_bone_archer_form():
    for filename in ("bone_archer.geo.json", "bone_archer_evolution.geo.json") + RANK_FILES[1:]:
        for form in read_geometry(filename):
            bones = {bone["name"]: bone for bone in form.get("bones", [])}
            for name in ("oathbow_stave", "bowstring", "drawn_arrow"):
                assert bones[name].get("parent") == "arm_bow", f"{filename}:{name}"
            assert CORE_RIG.issubset(bones)
            assert not (LEGACY_RIG & set(bones))
            assert form["description"]["texture_width"] == 256
            assert form["description"]["texture_height"] == 256


def test_rank_and_doctrine_forms_have_distinct_full_meshes():
    signatures = set()
    for filename in RANK_FILES:
        forms = read_geometry(filename)
        assert len(forms) == 1, filename
        form = forms[0]
        signatures.add((len(form["bones"]), cube_count(form),
                        tuple(sorted(set(b["name"] for b in form["bones"]) - CORE_RIG))))
        assert cube_count(form) >= 189
    assert len(signatures) == len(RANK_FILES)


def test_seven_evolution_forms_are_independent_full_meshes():
    forms = read_geometry("bone_archer_evolution.geo.json")
    assert len(forms) == 7
    assert len({f["description"]["identifier"] for f in forms}) == 7
    assert len({(len(f["bones"]), cube_count(f)) for f in forms}) == 7
    for form in forms:
        bones = {b["name"]: b for b in form["bones"]}
        assert CORE_RIG.issubset(bones)
        for name in ("oathbow_stave", "bowstring", "drawn_arrow"):
            assert bones[name]["parent"] == "arm_bow"


def test_rank_aliases_resolve_to_dedicated_geometry_ids():
    entity = json.loads((RP / "entity" / "bone_archer.entity.json").read_text(encoding="utf-8"))
    geometry = entity["minecraft:client_entity"]["description"]["geometry"]
    expected = {
        "elite": "geometry.gravebound.bone_archer_elite",
        "champion": "geometry.gravebound.bone_archer_champion",
        "legendary": "geometry.gravebound.bone_archer_legendary",
        "champion_soul_sniper": "geometry.gravebound.bone_archer_champion_soul_sniper",
        "legendary_soul_sniper": "geometry.gravebound.bone_archer_legendary_soul_sniper",
        "champion_bone_ballista": "geometry.gravebound.bone_archer_champion_bone_ballista",
        "legendary_bone_ballista": "geometry.gravebound.bone_archer_legendary_bone_ballista",
    }
    for alias, identifier in expected.items():
        assert geometry[alias] == identifier


def test_animation_tracks_only_reference_the_new_bone_archer_rig():
    animations = json.loads((RP / "animations" / "gravebound.animation.json").read_text(encoding="utf-8"))["animations"]
    names = ("animation.gravebound.bone_archer.idle", "animation.gravebound.bone_archer.move",
             "animation.gravebound.bone_archer.attack", "animation.gravebound.bone_archer.hurt")
    for name in names:
        assert name in animations
        assert set(animations[name].get("bones", {})).issubset(CORE_RIG)


def test_generator_includes_rank_forms_and_arm_parenting():
    builder = (ROOT / "tools" / "build_bone_archer_revenant_line.py").read_text(encoding="utf-8")
    for name, pivot in (("oathbow_stave", "(-12,27,-8)"), ("bowstring", "(-12,27,-7)"),
                        ("drawn_arrow", "(-7,31,-12)")):
        assert f"self.bone('{name}',{pivot},'arm_bow')" in builder
    assert "def build_rank_geometry" in builder
    assert "bone_archer_legendary_bone_ballista.geo.json" in builder
