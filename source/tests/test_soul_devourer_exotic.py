import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAIN = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
ENTITY = json.loads((ROOT / "src/BP/entities/soul_devourer.json").read_text(encoding="utf-8"))["minecraft:entity"]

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
    assert 'const threshold=rank>=3?28:36;' in MAIN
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
