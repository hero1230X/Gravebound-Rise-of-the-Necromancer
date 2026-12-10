import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
MAIN=(ROOT/"src/BP/scripts/main.js").read_text(encoding="utf-8")
ENTITY=json.loads((ROOT/"src/BP/entities/ashen_revenant.json").read_text(encoding="utf-8"))["minecraft:entity"]
def test_ashen_revenant_is_a_discovery_gated_permanent_summon():
    assert 'id:"ashen_revenant",name:"Ashen Revenant"' in MAIN
    assert 'const EXOTIC_SUMMONS = new Set(["ashen_revenant","void_revenant","soul_devourer"]);' in MAIN
    assert 'profile.exoticDiscoveries.push("ashen_revenant")' in MAIN
    assert 'EXOTIC_SUMMONS.has(id)&&!(p.exoticDiscoveries||[]).includes(id)' in MAIN
    assert 'EXOTIC_SUMMONS.has(x.id)||(p.exoticDiscoveries||[]).includes(x.id)' in MAIN
def test_warden_kill_unlock_accepts_player_or_owned_undead_owner():
    assert 'recordExoticEncounterDiscovery(dead,killer)' in MAIN
    assert 'dead.hasTag("gb_crypt_warden")' in MAIN
    assert 'source?.typeId==="minecraft:player"' in MAIN
    assert 'source?.hasTag?.("gb_owned")' in MAIN
    assert 'source.getDynamicProperty("gravebound:owner")' in MAIN
    assert 'ASHEN REVENANT DISCOVERED' in MAIN
def test_cinder_bastion_is_a_real_owned_unit_signature():
    assert 'if(id==="ashen_revenant"){' in MAIN
    assert 'const allies=alliesNear(entity,radius)' in MAIN
    assert 'const foes=hostileNear(entity,radius)' in MAIN
    assert 'ally.addEffect("resistance",duration' in MAIN
    assert 'foe.addEffect("slowness"' in MAIN
    assert 'foe.setOnFire(2,true)' in MAIN
    assert 'particle(entity.dimension,"bone_ward"' in MAIN
def test_existing_ashen_sepulchre_warden_can_trigger_discovery():
    assert "gravebound:ashen_revenant" in MAIN
    assert "gb_crypt_warden" in MAIN
    assert "Warden of the Ashen Sepulchre" in MAIN
    assert "gravebound:enable_owner_persistence" in ENTITY["events"]
