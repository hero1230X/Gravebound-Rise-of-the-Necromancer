import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
MAIN=(ROOT/"src/BP/scripts/main.js").read_text(encoding="utf-8")
ENTITY=json.loads((ROOT/"src/BP/entities/void_revenant.json").read_text(encoding="utf-8"))["minecraft:entity"]
RP=json.loads((ROOT/"src/RP/entity/void_revenant.entity.json").read_text(encoding="utf-8"))["minecraft:client_entity"]["description"]
GEO_DIR=ROOT/"src/RP/models/entity"
def test_void_revenant_is_a_discovery_gated_permanent_summon():
    assert 'id:"void_revenant",name:"Void Revenant"' in MAIN
    assert 'const EXOTIC_SUMMONS = new Set(["ashen_revenant","void_revenant","soul_devourer"]);' in MAIN
    assert 'EXOTIC_SUMMONS.has(id)&&!(p.exoticDiscoveries||[]).includes(id)' in MAIN
    assert 'EXOTIC_SUMMONS.has(x.id)||(p.exoticDiscoveries||[]).includes(x.id)' in MAIN
def test_veilbound_curator_discovery_credits_player_or_owned_undead():
    assert 'void_revenant:{siteStyle:1,roleTag:"gb_crypt_keybearer"' in MAIN
    assert 'dead.hasTag(rule.roleTag)' in MAIN
    assert 'site.style!==rule.siteStyle' in MAIN
    assert 'source?.typeId==="minecraft:player"' in MAIN
    assert 'source?.hasTag?.("gb_owned")' in MAIN
    assert 'source.getDynamicProperty("gravebound:owner")' in MAIN
    assert 'profile.exoticDiscoveries.push(id)' in MAIN
def test_veil_rift_repositions_owned_allies_and_disrupts_enemies():
    assert 'if(id==="void_revenant"){' in MAIN
    assert 'alliesNear(entity,rank>=3?15:12)' in MAIN
    assert 'findLegionNavigationPoint(dim,focus.location.x+Math.cos(angle)*r' in MAIN
    assert 'ally.teleport(landing,{checkForBlocks:true})' in MAIN
    assert 'foe.applyImpulse' in MAIN
    assert 'foe.addEffect("slowness"' in MAIN
    assert 'particle(dim,"void_rift"' in MAIN
    assert 'particle(dim,"void_collapse"' in MAIN
def test_existing_veilbound_reliquary_supplies_the_curator_encounter():
    assert 'name:"Veilbound Reliquary"' in MAIN
    assert 'keybearer:"gravebound:void_revenant"' in MAIN
    assert 'keybearerName:"Veilbound Curator"' in MAIN
    assert "gravebound:enable_owner_persistence" in ENTITY["events"]


def test_void_revenant_rank_stats_and_skirmisher_doctrines_are_consistent():
    groups=ENTITY["component_groups"]
    assert (ENTITY["components"]["minecraft:health"]["value"],
            ENTITY["components"]["minecraft:attack"]["damage"],
            ENTITY["components"]["minecraft:movement"]["value"]) == (112,16,0.29)
    expected={
        "gravebound:elite":(155,19,0.302,1),
        "gravebound:champion":(204,24,0.313,2),
        "gravebound:legendary":(275,29,0.331,3),
        "gravebound:champion_veil_stalker":(204,24,0.313,14),
        "gravebound:legendary_veil_stalker":(275,29,0.331,34),
        "gravebound:champion_riftblade":(204,24,0.313,15),
        "gravebound:legendary_riftblade":(275,29,0.331,35),
    }
    for name,(hp,attack,speed,variant) in expected.items():
        group=groups[name]
        assert group["minecraft:health"]["value"] == hp
        assert group["minecraft:attack"]["damage"] == attack
        assert group["minecraft:movement"]["value"] == speed
        assert group["minecraft:variant"]["value"] == variant
    assert 'if(id==="wraith")return "artillery";\n  if(["crypt_stalker","void_revenant"].includes(id))return "skirmisher";' in MAIN
    assert 'id:"veil_stalker",name:"Veil Stalker",role:"Flanker",roleKey:"skirmisher"' in MAIN
    assert 'id:"riftblade",name:"Riftblade",role:"Phase Duelist",roleKey:"skirmisher"' in MAIN
    assert "gravebound:appearance_champion_veil_stalker" in ENTITY["events"]
    assert "gravebound:appearance_legendary_veil_stalker" in ENTITY["events"]
    assert "gravebound:appearance_champion_riftblade" in ENTITY["events"]
    assert "gravebound:appearance_legendary_riftblade" in ENTITY["events"]

def test_veil_rift_never_moves_unowned_allies_or_targets_players():
    assert 'const owner=entity.getDynamicProperty("gravebound:owner")' in MAIN
    assert 'tags:[tag]' in MAIN
    assert 'a.getDynamicProperty("gravebound:owner")===owner' in MAIN
    assert 't.typeId!=="minecraft:player"&&!t.hasTag("gb_owned")' in MAIN
    assert 'a.dimension.id===dim.id' in MAIN
    assert 'findLegionNavigationPoint(dim,focus.location.x+Math.cos(angle)*r' in MAIN
    assert 'ally.teleport(landing,{checkForBlocks:true})' in MAIN
    assert 'entity.setDynamicProperty("gravebound:void_rift_next"' in MAIN

def test_void_revenant_exotic_discovery_survives_offline_owner():
    assert "function queueOfflineExoticDiscovery(owner,id)" in MAIN
    assert "function applyOfflineExoticDiscoveries(player,profile)" in MAIN
    assert "if(!player)return queueOfflineExoticDiscovery(ownerId,id)" in MAIN
    assert "if(!saveProfile(player,profile)){" in MAIN
    assert "restoreProfileState(profile,profileBefore);" in MAIN
    assert "queueOfflineExoticDiscovery(ownerId,id);" in MAIN
    assert "applyOfflineExoticDiscoveries(player,p);" in MAIN
    assert "const source=resolveDamageSourceEntity(killer)" in MAIN
    assert 'source?.hasTag?.("gb_owned")' in MAIN

def test_all_void_revenant_meshes_have_four_veil_rift_anchors():
    files=[
        "void_revenant.geo.json","void_revenant_elite.geo.json",
        "void_revenant_champion.geo.json","void_revenant_legendary.geo.json",
        "void_revenant_champion_riftblade.geo.json",
        "void_revenant_champion_veil_stalker.geo.json",
        "void_revenant_legendary_riftblade.geo.json",
        "void_revenant_legendary_veil_stalker.geo.json",
        "void_revenant_evolution.geo.json",
    ]
    expected={"rift_core","veil_crown","rift_fin_left","rift_fin_right"}
    geometries=[]
    for filename in files:
        data=json.loads((GEO_DIR/filename).read_text(encoding="utf-8"))
        geometries.extend(data["minecraft:geometry"])
    assert len(geometries)==15
    for geometry in geometries:
        bones={bone["name"]:bone for bone in geometry["bones"]}
        assert expected.issubset(bones["coil_core"]["locators"].keys() |
                                 bones["void_mask"]["locators"].keys() |
                                 bones["veil_fin_l"]["locators"].keys() |
                                 bones["veil_fin_r"]["locators"].keys())

def test_six_personal_evolution_marks_and_render_meshes_are_registered():
    marks=[name for name in ENTITY["component_groups"] if name.startswith("gravebound:visual_")]
    assert len(marks)==6
    assert len(set(RP["geometry"].values())) >= 15
    assert RP["geometry"]["champion_veil_stalker"]=="geometry.gravebound.void_revenant_champion_veil_stalker"
    assert RP["geometry"]["legendary_veil_stalker"]=="geometry.gravebound.void_revenant_legendary_veil_stalker"
    assert RP["geometry"]["champion_riftblade"]=="geometry.gravebound.void_revenant_champion_riftblade"
    assert RP["geometry"]["legendary_riftblade"]=="geometry.gravebound.void_revenant_legendary_riftblade"


def test_recruited_void_revenant_switches_to_ally_target_profile():
    assert 'if(["gravebound:void_revenant","gravebound:soul_devourer"].includes(String(e.typeId||"")))e.triggerEvent("gravebound:make_boss_ally")' in MAIN
    ally_group=ENTITY["component_groups"]["gravebound:boss_bound_minion"]
    assert "gravebound_allied" in ally_group["minecraft:type_family"]["family"]
    target=ally_group["minecraft:behavior.nearest_attackable_target"]["entity_types"]
    assert all(not any(rule.get("test")=="is_family" and rule.get("value")=="player" for rule in entry["filters"].get("any_of",[])) for entry in target)
    assert all(not any(rule.get("test")=="is_family" and rule.get("value")=="gravebound_allied" for rule in entry["filters"].get("any_of",[])) for entry in target)
