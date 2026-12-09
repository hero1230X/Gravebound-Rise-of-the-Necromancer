from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
BP=ROOT/"src"/"BP"; RP=ROOT/"src"/"RP"
STYLES=("standard","spectral","royal","corrupted")
MARKS={"spectral_ascendant":1,"royal_ascendant":2,"corrupted_ascendant":3,"spectral_exalted":4,"royal_exalted":5,"corrupted_exalted":6}

def test_all_24_entities_have_evolution_visuals():
    bps=sorted((BP/"entities").glob("*.json")); rps=sorted((RP/"entity").glob("*.entity.json"))
    assert len(bps)==len(rps)==24
    for p in bps:
        ent=json.loads(p.read_text())["minecraft:entity"]
        assert ent["components"]["minecraft:mark_variant"]["value"]==0
        for key,value in MARKS.items():
            group=ent["component_groups"][f"gravebound:visual_{key}"]
            assert group["minecraft:mark_variant"]["value"]==value
            assert f"gravebound:set_visual_{key}" in ent["events"]

def test_evolution_geometry_and_texture_refs_are_complete():
    geometry_ids=set()
    for p in (RP/"models"/"entity").glob("*.geo.json"):
        for g in json.loads(p.read_text())["minecraft:geometry"]:
            geometry_ids.add(g["description"]["identifier"])
    for p in (RP/"entity").glob("*.entity.json"):
        d=json.loads(p.read_text())["minecraft:client_entity"]["description"]
        if p.name == "bone_archer.entity.json":
            assert d["render_controllers"] == [
                "controller.render.gravebound_bone_archer_base",
                "controller.render.gravebound_bone_archer_evolution",
            ]
        elif p.name in {"skeletal_thrall.entity.json", "crypt_stalker.entity.json", "crypt_guardian.entity.json"}:
            assert d["render_controllers"] == [
                "controller.render.gravebound_full_body_base",
                "controller.render.gravebound_full_body_evolution",
            ]
        else:
            assert "controller.render.gravebound_evolution" in d["render_controllers"]
        for key in ("evolution_standard","evolution_spectral_ascendant","evolution_royal_ascendant","evolution_corrupted_ascendant","evolution_spectral_exalted","evolution_royal_exalted","evolution_corrupted_exalted"):
            assert d["geometry"][key] in geometry_ids
        for style in STYLES:
            assert (RP/(d["textures"][f"evolution_{style}"]+".png")).is_file()

def test_render_controller_preserves_both_variant_channels():
    rc=json.loads((RP/"render_controllers"/"gravebound.render_controllers.json").read_text())["render_controllers"]
    body=rc["controller.render.gravebound"]
    evo=rc["controller.render.gravebound_evolution"]
    assert len(body["arrays"]["geometries"]["Array.gravebound_models"])==42
    assert len(body["arrays"]["textures"]["Array.gravebound_skins"])==42
    assert "query.variant" in body["geometry"] and "query.variant" in body["textures"][0]
    assert len(evo["arrays"]["geometries"]["Array.gravebound_evolution_models"])==7
    assert evo["arrays"]["geometries"]["Array.gravebound_evolution_models"][0]=="Geometry.evolution_standard"
    assert len(evo["arrays"]["textures"]["Array.gravebound_evolution_skins"])==7
    assert "query.mark_variant" in evo["geometry"] and "query.mark_variant" in evo["textures"][0]

def test_all_render_controller_aliases_resolve_for_all_sixteen_entities():
    rc=json.loads((RP/"render_controllers"/"gravebound.render_controllers.json").read_text())["render_controllers"]
    arrays=rc["controller.render.gravebound"]["arrays"]
    for p in (RP/"entity").glob("*.entity.json"):
        d=json.loads(p.read_text())["minecraft:client_entity"]["description"]
        for value in arrays["geometries"]["Array.gravebound_models"]:
            assert value.split(".",1)[1] in d["geometry"], (p.name,value)
        for value in arrays["textures"]["Array.gravebound_skins"]:
            assert value.split(".",1)[1] in d["textures"], (p.name,value)

def test_every_resource_texture_is_a_decodable_png():
    from PIL import Image
    for p in (RP/"textures").rglob("*.png"):
        assert p.stat().st_size>0, p
        with Image.open(p) as im:
            assert im.width>0 and im.height>0, p
            im.verify()

def test_evolution_geometry_uses_overlays_for_legacy_entities_and_standalone_models_for_bone_archer():
    for p in (RP/"models"/"entity").glob("*_evolution.geo.json"):
        data=json.loads(p.read_text())
        assert len(data["minecraft:geometry"])==7, p
        entity=p.name.replace("_evolution.geo.json","")
        client=json.loads((RP/"entity"/f"{entity}.entity.json").read_text())["minecraft:client_entity"]["description"]
        base_id=client["geometry"]["default"]
        base_geo=None
        for q in (RP/"models"/"entity").glob("*.geo.json"):
            base_geo=next((g for g in json.loads(q.read_text())["minecraft:geometry"] if g["description"]["identifier"]==base_id),None)
            if base_geo: break
        assert base_geo, (entity,base_id)
        base_bones={b["name"]:b for b in base_geo["bones"]}
        signatures=[]
        for idx,g in enumerate(data["minecraft:geometry"]):
            cubes=sum(len(b.get("cubes",[])) for b in g["bones"])
            assert cubes>0, (p.name,g["description"]["identifier"])
            by_name={b["name"]:b for b in g["bones"]}
            for b in g["bones"]:
                parent=b.get("parent")
                assert parent is None or parent in by_name, (entity,b["name"],parent)
            if entity not in {"bone_archer", "dread_cavalier", "grave_lancer", "grave_arcanist", "soulweaver", "soul_reaver", "crypt_chariot", "plague_hierophant", "archlich", "skeletal_thrall", "crypt_stalker", "crypt_guardian"}:
                assert set(base_bones).issubset(by_name), (p.name,"base animation bones missing")
                for name,base_bone in base_bones.items():
                    mirrored=by_name[name]
                    assert mirrored.get("pivot")==base_bone.get("pivot") and mirrored.get("parent")==base_bone.get("parent")
                    assert mirrored.get("cubes")==[], (entity,name,"legacy overlay should not duplicate base cubes")
            elif entity == "bone_archer":
                # Bone Archer is a completely new armoured-revenant rig. Legacy bird-skeleton bones are forbidden.
                required={"torso_core","helm","helm_crest","shoulder_left","shoulder_right","mantle","pelvis","leg_left","leg_right","arm_bow","arm_draw","oathbow_stave","bowstring","drawn_arrow","soul_reliquary","quiver_case"}
                forbidden={"spine_lattice","beak_mask","draw_arm","hook_arm","stilt_leg_left","stilt_leg_right","bow_frame","shoulder_quill","back_mantle","hood_shell","waist_tasset"}
                assert required.issubset(by_name), (p.name,idx,required-set(by_name))
                assert not (forbidden & set(by_name)), (p.name,idx,forbidden & set(by_name))
                assert all(by_name[n].get("cubes") for n in required), (p.name,idx)
                sig=tuple((b["name"], tuple((tuple(c["origin"]), tuple(c["size"])) for c in b.get("cubes",[]))) for b in g["bones"])
                signatures.append(sig)
        if entity in {"dread_cavalier", "grave_lancer", "grave_arcanist", "soulweaver", "soul_reaver", "crypt_chariot", "plague_hierophant", "archlich", "skeletal_thrall", "crypt_stalker", "crypt_guardian"}:
            assert len({json.dumps([(b["name"],b.get("parent"),b.get("cubes",[])) for b in g["bones"]],sort_keys=True) for g in data["minecraft:geometry"]})==7
            assert len(set(base_bones))>=8
        if entity=="bone_archer":
            assert len(set(signatures))==7, "Bone Archer evolution slots must have independent geometry"
            # Custom controllers hide the default body only for evolved forms and keep mark_variant separate from rank variant.
            rc=json.loads((RP/"render_controllers"/"gravebound.render_controllers.json").read_text())["render_controllers"]
            body=rc["controller.render.gravebound_bone_archer_base"]
            evo=rc["controller.render.gravebound_bone_archer_evolution"]
            assert "query.mark_variant" in body["textures"][0] and "Texture.invisible" in body["textures"][0]
            assert "query.variant" in body["geometry"]
            assert evo["geometry"]=="Array.gravebound_evolution_models[math.clamp(query.mark_variant, 0.0, 6.0)]"
            assert evo["arrays"]["textures"]["Array.gravebound_evolution_skins"][0]=="Texture.invisible"

def test_main_script_maps_each_personal_legacy_to_visual_form():
    js=(BP/"scripts"/"main.js").read_text()
    for token in ('reaver:{style:"corrupted",ascendant:3,exalted:6}','bastion:{style:"royal",ascendant:2,exalted:5}','soulweaver:{style:"spectral",ascendant:1,exalted:4}','syncPersonalEvolutionAppearance(entity)','gravebound:visual_evolution_mark'):
        assert token in js

def test_all_manifest_versions_are_aligned():
    b=json.loads((BP/"manifest.json").read_text()); r=json.loads((RP/"manifest.json").read_text())
    assert b["header"]["version"]==r["header"]["version"]==[2,42,26]
    assert any(x.get("uuid")==r["header"]["uuid"] and x.get("version")==[2,42,25] for x in b["dependencies"])

def test_personal_evolution_events_do_not_overwrite_physical_rank_or_doctrine():
    for p in (BP/"entities").glob("*.json"):
        ent=json.loads(p.read_text())["minecraft:entity"]
        visual_names=[f"gravebound:visual_{k}" for k in MARKS]
        for key in MARKS:
            event=ent["events"][f"gravebound:set_visual_{key}"]
            removed=event.get("remove",{}).get("component_groups",[])
            added=event.get("add",{}).get("component_groups",[])
            assert set(removed)==set(visual_names), (p.name,key,removed)
            assert added==[f"gravebound:visual_{key}"]
            assert not any(x in removed or x in added for x in ("gravebound:elite","gravebound:champion","gravebound:legendary"))
            group=ent["component_groups"][f"gravebound:visual_{key}"]
            assert set(group)=={"minecraft:mark_variant"}
            assert "minecraft:variant" not in group
        standard=ent["events"]["gravebound:visual_standard"]
        assert set(standard.get("remove",{}).get("component_groups",[]))==set(visual_names)
        assert "add" not in standard


def test_physical_rank_and_doctrine_variant_indices_match_controller_arrays():
    import re
    rc=json.loads((RP/"render_controllers"/"gravebound.render_controllers.json").read_text())["render_controllers"]
    arrays=rc["controller.render.gravebound"]["arrays"]
    geom=arrays["geometries"]["Array.gravebound_models"]
    tex=arrays["textures"]["Array.gravebound_skins"]
    assert geom[:4]==["Geometry.default","Geometry.elite","Geometry.champion","Geometry.legendary"]
    assert tex[:4]==["Texture.default","Texture.elite","Texture.champion","Texture.legendary"]
    doctrine_order=["ravager","oathbreaker","bastion","grave_sentinel","veil_stalker","riftblade","soul_sniper","bone_ballista","grave_cantor","soul_shepherd","harbinger","plague_oracle"]
    for i,path in enumerate(doctrine_order):
        assert geom[10+i]==f"Geometry.champion_{path}"
        assert geom[30+i]==f"Geometry.legendary_{path}"
        assert tex[10+i]=="Texture.champion"
        assert tex[30+i]=="Texture.legendary"
    for p in (BP/"entities").glob("*.json"):
        ent=json.loads(p.read_text())["minecraft:entity"]
        groups=ent["component_groups"]
        for rank,index in (("elite",1),("champion",2),("legendary",3)):
            group=groups.get(f"gravebound:{rank}")
            if group:
                assert group["minecraft:variant"]["value"]==index, (p.name,rank)
        for group_name,group in groups.items():
            if group_name.startswith("gravebound:champion_") or group_name.startswith("gravebound:legendary_"):
                stage,path=group_name.split(":",1)[1].split("_",1)
                assert path in doctrine_order, (p.name,group_name)
                expected=(10 if stage=="champion" else 30)+doctrine_order.index(path)
                assert group["minecraft:variant"]["value"]==expected, (p.name,group_name,expected)


def test_full_body_evolutions_never_render_two_complete_bodies():
    rc=json.loads((RP/"render_controllers"/"gravebound.render_controllers.json").read_text())["render_controllers"]
    base=rc["controller.render.gravebound_full_body_base"]
    evo=rc["controller.render.gravebound_full_body_evolution"]
    assert "query.variant" in base["geometry"]
    assert "query.mark_variant" in base["textures"][0]
    assert "Texture.invisible" in base["textures"][0]
    assert evo["geometry"] == "Array.gravebound_evolution_models[math.clamp(query.mark_variant, 0.0, 6.0)]"
    evo_textures=evo["arrays"]["textures"]["Array.gravebound_evolution_skins"]
    assert evo_textures[0] == "Texture.invisible"
    for name in ("skeletal_thrall","crypt_stalker","crypt_guardian"):
        d=json.loads((RP/"entity"/f"{name}.entity.json").read_text())["minecraft:client_entity"]["description"]
        assert d["render_controllers"] == [
            "controller.render.gravebound_full_body_base",
            "controller.render.gravebound_full_body_evolution",
        ]
        assert (RP/(d["textures"]["invisible"]+".png")).is_file()
