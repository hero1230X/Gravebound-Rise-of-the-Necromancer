import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAIN = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
ENTITY = json.loads((ROOT / "src/BP/entities/soul_devourer.json").read_text(encoding="utf-8"))["minecraft:entity"]
RP = json.loads((ROOT / "src/RP/entity/soul_devourer.entity.json").read_text(encoding="utf-8"))["minecraft:client_entity"]["description"]
GEO_DIR = ROOT / "src/RP/models/entity"

def test_soul_devourer_is_a_rank_five_discovery_gated_permanent_summon():
    assert 'id:"soul_devourer",name:"Soul Devourer",mana:265,rank:5,ritual:4' in MAIN
    assert 'const EXOTIC_SUMMONS = new Set(["ashen_revenant","void_revenant","soul_devourer"]);' in MAIN
    assert 'EXOTIC_SUMMONS.has(x.id)||(p.exoticDiscoveries||[]).includes(x.id)' in MAIN
    assert 'EXOTIC_SUMMONS.has(id)&&!(p.exoticDiscoveries||[]).includes(id)' in MAIN
    assert 'if(temp&&EXOTIC_SUMMONS.has(id))' in MAIN

def test_soulfall_site_awakens_ashen_soulkeeper_from_corrupted_altar():
    assert 'name:"Soulfall Site"' in MAIN
    assert 'keybearer:"gravebound:soul_devourer",keybearerName:"Ashen Soulkeeper"' in MAIN
    assert 'soul_devourer:{siteStyle:3,roleTag:"gb_crypt_keybearer"' in MAIN
    assert 'if(site.style!==3)spawnCryptEntity' in MAIN
    assert 'function handleSoulfallAltarInteraction(player,block)' in MAIN
    assert 'block.location.x===x.x&&block.location.y===x.floorY+1&&block.location.z===x.z-1' in MAIN
    assert 'site.soulkeeperSummoned=true' in MAIN
    assert 'x.style===3&&!x.cleared&&!x.soulkeeperSummoned' in MAIN

def test_soulkeeper_discovery_credits_player_or_owned_legion_kills():
    assert 'dead.hasTag(rule.roleTag)' in MAIN
    assert 'site.style!==rule.siteStyle' in MAIN
    assert 'source?.typeId==="minecraft:player"' in MAIN
    assert 'source?.hasTag?.("gb_owned")' in MAIN
    assert 'source.getDynamicProperty("gravebound:owner")' in MAIN
    assert 'profile.exoticDiscoveries.push(id)' in MAIN

def test_soul_feast_stores_souls_then_heals_and_pulses():
    assert 'if(id==="soul_devourer"){' in MAIN
    assert 'gravebound:soul_feast_reserve' in MAIN
    assert 'const threshold=rank>=2?28:36;' in MAIN
    assert 'entity.setDynamicProperty("gravebound:soul_feast_reserve",0)' in MAIN
    assert 'foe.applyDamage(pulseDamage,{cause:"magic",damagingEntity:entity})' in MAIN
    assert 'ally.addEffect("strength"' in MAIN
    assert 'ally.addEffect("regeneration"' in MAIN

def test_soul_devourer_keeps_owner_persistence_and_beast_soul_identity():
    assert "gravebound:enable_owner_persistence" in ENTITY["events"]
    for path in ("champion_ravager", "champion_oathbreaker", "legendary_ravager", "legendary_oathbreaker"):
        assert f"gravebound:appearance_{path}" in ENTITY["events"]
        assert f"gravebound:{path}" in ENTITY["component_groups"]
    assert 'id.includes("soul_devourer")' in MAIN


def test_soul_devourer_rank_stats_and_vanguard_doctrines_are_registered():
    groups = ENTITY["component_groups"]
    assert (ENTITY["components"]["minecraft:health"]["value"],
            ENTITY["components"]["minecraft:attack"]["damage"],
            ENTITY["components"]["minecraft:movement"]["value"]) == (86, 13, 0.27)
    expected = {
        "gravebound:elite": (119, 16, 0.281, 1),
        "gravebound:champion": (157, 19, 0.292, 2),
        "gravebound:legendary": (211, 24, 0.308, 3),
        "gravebound:champion_ravager": (157, 19, 0.292, 10),
        "gravebound:champion_oathbreaker": (157, 19, 0.292, 11),
        "gravebound:legendary_ravager": (211, 24, 0.308, 30),
        "gravebound:legendary_oathbreaker": (211, 24, 0.308, 31),
    }
    for name, (hp, attack, speed, variant) in expected.items():
        group = groups[name]
        assert group["minecraft:health"]["value"] == hp
        assert group["minecraft:attack"]["damage"] == attack
        assert group["minecraft:movement"]["value"] == speed
        assert group["minecraft:variant"]["value"] == variant
    assert 'if(id==="soul_devourer")return "vanguard";' in MAIN
    assert 'id:"ravager",name:"Grave Ravager",role:"Executioner",roleKey:"vanguard"' in MAIN
    assert 'id:"oathbreaker",name:"Oathbreaker",role:"Armour Breaker",roleKey:"vanguard"' in MAIN
    assert "gravebound:appearance_champion_ravager" in ENTITY["events"]
    assert "gravebound:appearance_champion_oathbreaker" in ENTITY["events"]
    assert "gravebound:appearance_legendary_ravager" in ENTITY["events"]
    assert "gravebound:appearance_legendary_oathbreaker" in ENTITY["events"]
    assert RP["geometry"]["champion_ravager"] == "geometry.gravebound.soul_devourer_champion_ravager"
    assert RP["geometry"]["champion_oathbreaker"] == "geometry.gravebound.soul_devourer_champion_oathbreaker"
    assert RP["geometry"]["legendary_ravager"] == "geometry.gravebound.soul_devourer_legendary_ravager"
    assert RP["geometry"]["legendary_oathbreaker"] == "geometry.gravebound.soul_devourer_legendary_oathbreaker"

def test_recruited_soul_devourer_switches_to_allied_target_profile():
    assert 'if(["gravebound:void_revenant","gravebound:soul_devourer"].includes(String(e.typeId||"")))e.triggerEvent("gravebound:make_boss_ally");' in MAIN
    ally_group = ENTITY["component_groups"]["gravebound:boss_bound_minion"]
    assert "gravebound_allied" in ally_group["minecraft:type_family"]["family"]
    target = ally_group["minecraft:behavior.nearest_attackable_target"]["entity_types"]
    assert all(not any(rule.get("test") == "is_family" and rule.get("value") == "player"
                       for rule in entry["filters"].get("any_of", [])) for entry in target)
    assert all(not any(rule.get("test") == "is_family" and rule.get("value") == "gravebound_allied"
                       for rule in entry["filters"].get("any_of", [])) for entry in target)

def test_soul_feast_reserve_counts_successful_siphons_and_champion_releases_earlier():
    assert 'const applied=foe.applyDamage(amount,{cause:"magic",damagingEntity:entity});' in MAIN
    assert "if(!applied)continue;" in MAIN
    assert "stolen+=amount;feeds++;" in MAIN
    assert "const threshold=rank>=2?28:36;" in MAIN
    assert 'gravebound:soul_feast_reserve' in MAIN
    assert 'entity.setDynamicProperty("gravebound:soul_feast_reserve",0)' in MAIN
    assert 'hp.setCurrentValue(Math.min(hp.effectiveMax,hp.currentValue+Math.max(4,Math.floor(reserve*0.62))))' in MAIN
    assert 'foe.applyDamage(pulseDamage,{cause:"magic",damagingEntity:entity})' in MAIN
    assert 'ally.addEffect("strength"' in MAIN
    assert 'ally.addEffect("regeneration"' in MAIN
    assert 'ally.addEffect("absorption"' in MAIN

def test_all_soul_devourer_rank_doctrine_and_evolution_meshes_have_feast_anchors():
    files = [
        "soul_devourer.geo.json", "soul_devourer_elite.geo.json",
        "soul_devourer_champion.geo.json", "soul_devourer_legendary.geo.json",
        "soul_devourer_champion_ravager.geo.json", "soul_devourer_champion_oathbreaker.geo.json",
        "soul_devourer_legendary_ravager.geo.json", "soul_devourer_legendary_oathbreaker.geo.json",
        "soul_devourer_evolution.geo.json",
    ]
    expected = {"feast_core", "feast_crown", "feast_tendril_left", "feast_tendril_right"}
    geometries = []
    for filename in files:
        data = json.loads((GEO_DIR / filename).read_text(encoding="utf-8"))
        geometries.extend(data["minecraft:geometry"])
    assert len(geometries) == 15
    for geometry in geometries:
        locators = {name for bone in geometry["bones"] for name in bone.get("locators", {})}
        assert expected.issubset(locators)

def test_soul_devourer_keeps_six_personal_evolution_marks_and_render_registration():
    marks = [name for name in ENTITY["component_groups"] if name.startswith("gravebound:visual_")]
    assert len(marks) == 6
    assert len(set(RP["geometry"].values())) >= 15
    assert len(RP["render_controllers"]) == 2
