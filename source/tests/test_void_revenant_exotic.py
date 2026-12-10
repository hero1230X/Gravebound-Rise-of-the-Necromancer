import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
MAIN=(ROOT/"src/BP/scripts/main.js").read_text(encoding="utf-8")
ENTITY=json.loads((ROOT/"src/BP/entities/void_revenant.json").read_text(encoding="utf-8"))["minecraft:entity"]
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
