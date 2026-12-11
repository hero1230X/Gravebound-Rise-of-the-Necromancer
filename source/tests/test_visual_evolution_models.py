from __future__ import annotations
import json
import struct
from pathlib import Path

from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
RP=ROOT/"src"/"RP"
TOOLS=ROOT/"tools"
STAGES=["common","advanced","elite","champion","legendary"]
CORE={"root","body","head","right_arm","left_arm","right_leg","left_leg","sword","shield"}

def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))

def test_bone_guard_has_five_distinct_geometry_forms_with_shared_core_rig():
    files=sorted((RP/"models"/"entity").glob("bone_guard_*.geo.json"))
    assert {p.stem for p in files}=={f"bone_guard_{stage}.geo" for stage in STAGES}
    pivots=[]
    counts=[]
    identifiers=set()
    for stage in STAGES:
        data=read_json(RP/"models"/"entity"/f"bone_guard_{stage}.geo.json")
        geometry=data["minecraft:geometry"][0]
        desc=geometry["description"]
        assert desc["identifier"]==f"geometry.gravebound.bone_guard.{stage}"
        assert desc["texture_width"]==128 and desc["texture_height"]==128
        bones=geometry["bones"]
        by_name={bone["name"]:bone for bone in bones}
        assert CORE.issubset(by_name)
        pivots.append({name:by_name[name]["pivot"] for name in CORE})
        counts.append(sum(len(b.get("cubes",[])) for b in bones))
        identifiers.add(desc["identifier"])
        assert all(len(cube.get("origin",[]))==3 and len(cube.get("size",[]))==3
                   for bone in bones for cube in bone.get("cubes",[]))
        assert by_name["sword"]["pivot"]==[-5,7,0]
        assert by_name["shield"]["pivot"]==[5,7,0]
        assert by_name["crest"]["pivot"]==[0,26,0]
        for side in ("right_arm","left_arm"):
            arm_segments=by_name[side]["cubes"][:4]
            assert [cube["origin"][1] for cube in arm_segments]==[-8,-10,-14,-16]
            assert [cube["size"][1] for cube in arm_segments]==[6,2,4,2]
    assert len(identifiers)==5
    assert all(p==pivots[0] for p in pivots[1:])
    assert counts==sorted(counts) and len(set(counts))==5
    assert max(counts)<=90

def test_bone_guard_has_five_128_pixel_texture_atlases():
    for stage in STAGES:
        path=RP/"textures"/"entity"/"bone_guard"/f"bone_guard_{stage}.png"
        raw=path.read_bytes()
        assert raw[:8]==bytes([137,80,78,71,13,10,26,10])
        assert struct.unpack(">II",raw[16:24])==(128,128)

def test_bone_guard_uv_faces_are_unique_in_bounds_and_use_visible_stage_textures():
    for stage in STAGES:
        geometry=read_json(RP/"models"/"entity"/f"bone_guard_{stage}.geo.json")["minecraft:geometry"][0]
        rectangles=[]
        for bone in geometry["bones"]:
            for cube in bone.get("cubes",[]):
                assert set(cube["uv"])=={"north","south","east","west","up","down"}
                for face,data in cube["uv"].items():
                    x,y=data["uv"]
                    width,height=data["uv_size"]
                    assert x>=0 and y>=0 and width>0 and height>0,(stage,bone["name"],face)
                    assert x+width<=128 and y+height<=128,(stage,bone["name"],face)
                    rectangles.append((x,y,width,height))
        assert len({(x,y) for x,y,_,_ in rectangles})==len(rectangles),stage
        for i,(x,y,w,h) in enumerate(rectangles):
            for ox,oy,ow,oh in rectangles[i+1:]:
                assert x>=ox+ow or x+w<=ox or y>=oy+oh or y+h<=oy,stage

        texture=RP/"textures"/"entity"/"bone_guard"/f"bone_guard_{stage}.png"
        with Image.open(texture) as image:
            rgba=image.convert("RGBA")
            pixels=list(rgba.getdata())
        assert sum(pixel[3]>0 for pixel in pixels)>1000,stage
        assert len(set(pixels))>=8,stage

def test_bone_guard_client_mapping_selects_five_models_textures_and_shared_animations():
    client=read_json(RP/"entity"/"skeletal_thrall.entity.json")["minecraft:client_entity"]["description"]
    assert set(client["geometry"])=={f"bone_guard_{stage}" for stage in STAGES}
    assert set(client["textures"])=={f"bone_guard_{stage}" for stage in STAGES}
    assert set(client["animations"])=={"idle","walk"}
    assert client["render_controllers"]==["controller.render.gravebound_bone_guard"]
    animations=read_json(RP/"animations"/"gravebound.animation.json")["animations"]
    assert {"animation.bone_guard.idle","animation.bone_guard.walk"}<=set(animations)
    assert animations["animation.bone_guard.idle"]["bones"]
    assert animations["animation.bone_guard.walk"]["bones"]


def test_all_revamped_creatures_have_resolved_resource_mappings():
    animations=set(read_json(RP/"animations"/"gravebound.animation.json")["animations"])
    render_controllers=set(read_json(RP/"render_controllers"/"gravebound.render_controllers.json")["render_controllers"])
    geometry_ids=set()
    for path in (RP/"models"/"entity").glob("*.geo.json"):
        for geometry in read_json(path).get("minecraft:geometry",[]):
            geometry_ids.add(geometry["description"]["identifier"])
    texture_ids={
        path.relative_to(RP).as_posix()[:-4]
        for path in (RP/"textures").rglob("*.png")
    }
    entity_files=sorted((RP/"entity").glob("*.entity.json"))
    assert len(entity_files)==24
    for path in entity_files:
        desc=read_json(path)["minecraft:client_entity"]["description"]
        assert desc.get("geometry"),path.name
        assert desc.get("textures"),path.name
        assert desc.get("animations"),path.name
        assert desc.get("render_controllers"),path.name
        for geometry_id in desc["geometry"].values():
            assert geometry_id in geometry_ids,(path.name,geometry_id)
        for texture_id in desc["textures"].values():
            assert texture_id in texture_ids,(path.name,texture_id)
        for animation_id in desc["animations"].values():
            assert animation_id in animations,(path.name,animation_id)
        for controller_id in desc["render_controllers"]:
            assert controller_id in render_controllers,(path.name,controller_id)
        serialized=json.dumps(desc)
        assert "query.is_variant(" not in serialized,path.name

def test_legacy_geometry_generators_and_source_archive_are_absent():
    forbidden=[
        "build_approved_creature_models.py","build_bone_archer_pilot.py",
        "build_bone_archer_revenant_line.py","build_gravebound_second_wave.py",
        "build_gravebound_warbound_court.py","rebuild_bone_archer_standard.py",
        "remodel_low_tier_batch.py","prepare_v2_42_29.py","paint_thrall_texture_atlas.py",
    ]
    for name in forbidden:
        assert not (TOOLS/name).exists(),name
    assert not list(ROOT.parent.glob("*_Source.zip"))
    assert not (RP/"textures"/"entity"/"remodel_low_tier").exists()
    obsolete_thrall_textures = [
        RP/"textures"/"entity"/"skeletal_thrall.png",
        RP/"textures"/"entity"/"variants"/"skeletal_thrall_champion.png",
        RP/"textures"/"entity"/"variants"/"skeletal_thrall_elite.png",
        RP/"textures"/"entity"/"variants"/"skeletal_thrall_legendary.png",
    ]
    assert all(not path.exists() for path in obsolete_thrall_textures)
