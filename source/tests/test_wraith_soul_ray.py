from __future__ import annotations
import json
from pathlib import Path
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
BP=ROOT/"src"/"BP"
RP=ROOT/"src"/"RP"

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def test_wraith_is_ranged_and_uses_synced_cast_states():
    entity=load(BP/"entities"/"wraith.json")["minecraft:entity"]
    assert "minecraft:behavior.melee_attack" not in entity["components"]
    assert all("minecraft:behavior.melee_attack" not in group for group in entity.get("component_groups", {}).values())
    props=entity["description"]["properties"]
    assert all(k in props and props[k]["client_sync"] for k in ("gravebound:aiming","gravebound:charging","gravebound:firing"))
    source=(BP/"scripts"/"main.js").read_text(encoding="utf-8")
    for token in ("function updateWraithSoulRayEntity(", "function updateWraithSoulRay()", "wraithSoulRayCanTarget(entity,target)", "gb_hunt_prey", "getEntitiesFromRay", "getBlockFromRay", "faceLocation", "lineFX(dim,origin,beamEnd,16)", 'if(id==="wraith")return "artillery";'):
        assert token in source
    assert 'if(rank>=2){const t=hostileNear(entity,5)[0]' not in source

def test_wraith_atlas_and_all_geometry_uvs():
    with Image.open(RP/"textures"/"entity"/"wraith.png") as image:
        assert image.size==(128,128)
        image.verify()
    files=("wraith.geo.json","wraith_elite.geo.json","wraith_champion.geo.json","wraith_legendary.geo.json",
      "wraith_champion_soul_sniper.geo.json","wraith_legendary_soul_sniper.geo.json",
      "wraith_champion_bone_ballista.geo.json","wraith_legendary_bone_ballista.geo.json","wraith_evolution.geo.json")
    identifiers=set()
    for filename in files:
        doc=load(RP/"models"/"entity"/filename)
        for geometry in doc["minecraft:geometry"]:
            identifiers.add(geometry["description"]["identifier"])
            assert geometry["description"]["texture_width"]==128
            assert geometry["description"]["texture_height"]==128
            for bone in geometry["bones"]:
                for cube in bone.get("cubes",[]):
                    assert set(cube["uv"])=={"north","south","east","west","up","down"}
                    for face in cube["uv"].values():
                        u,v=face["uv"];w,h=face["uv_size"]
                        assert 0<=u<=112 and 0<=v<=112 and w==16 and h==16
    assert len(identifiers)==15

def test_wraith_client_animations_and_material_aliases():
    client=load(RP/"entity"/"wraith.entity.json")["minecraft:client_entity"]["description"]
    assert all(texture=="textures/entity/wraith" for texture in client["textures"].values())
    assert {"aim","charge","fire"}.issubset(client["animations"])
    controls=json.dumps(client["scripts"]["animate"])
    for state in ("gravebound:aiming","gravebound:charging","gravebound:firing"):
        assert state in controls
    animations=load(RP/"animations"/"gravebound.animation.json")["animations"]
    bones={b["name"] for b in load(RP/"models"/"entity"/"wraith.geo.json")["minecraft:geometry"][0]["bones"]}
    for state in ("aim","charge","fire"):
        assert set(animations["animation.gravebound.wraith."+state]["bones"]).issubset(bones)


def test_wraith_evolution_geometry_is_overlay_only_and_variant_specific():
    base=load(RP/"models"/"entity"/"wraith.geo.json")["minecraft:geometry"][0]
    base_bones={bone["name"]:bone for bone in base["bones"]}
    models=load(RP/"models"/"entity"/"wraith_evolution.geo.json")["minecraft:geometry"]
    assert len(models)==7
    signatures=set()
    for geometry in models:
        by_name={bone["name"]:bone for bone in geometry["bones"]}
        assert set(base_bones).issubset(by_name)
        for name,bone in base_bones.items():
            overlay=by_name[name]
            assert overlay.get("pivot")==bone.get("pivot")
            assert overlay.get("parent")==bone.get("parent")
            assert overlay.get("cubes",[])==[], f"{geometry['description']['identifier']} duplicated base bone {name}"
        additions=[bone for bone in geometry["bones"] if bone["name"] not in base_bones]
        assert additions and sum(len(bone.get("cubes",[])) for bone in additions)>0
        signatures.add(json.dumps([(bone["name"],bone.get("cubes",[])) for bone in additions],sort_keys=True))
    assert len(signatures)==7, "each Wraith evolution needs a distinct overlay silhouette"


def test_wraith_artillery_doctrines_match_role_events_and_geometry():
    entity=load(BP/"entities"/"wraith.json")["minecraft:entity"]
    groups=entity["component_groups"]
    events=entity["events"]
    expected={
      "gravebound:champion_soul_sniper":16,
      "gravebound:champion_bone_ballista":17,
      "gravebound:legendary_soul_sniper":36,
      "gravebound:legendary_bone_ballista":37
    }
    for group,variant in expected.items():
        assert groups[group]["minecraft:variant"]["value"]==variant
        suffix=group.split(":",1)[1]
        assert "gravebound:appearance_"+suffix in events
    client=load(RP/"entity"/"wraith.entity.json")["minecraft:client_entity"]["description"]
    assert client["geometry"]["champion_soul_sniper"]=="geometry.gravebound.wraith_champion_soul_sniper"
    assert client["geometry"]["legendary_soul_sniper"]=="geometry.gravebound.wraith_legendary_soul_sniper"
    assert client["geometry"]["champion_bone_ballista"]=="geometry.gravebound.wraith_champion_bone_ballista"
    assert client["geometry"]["legendary_bone_ballista"]=="geometry.gravebound.wraith_legendary_bone_ballista"
