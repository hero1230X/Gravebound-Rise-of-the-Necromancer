"""Eclipse Abomination rank effect regression checks."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; RP=ROOT/"src"/"RP"; BP=ROOT/"src"/"BP"
def test_rank_selectors():
 d=json.loads((RP/"entity/eclipse_abomination.entity.json").read_text())["minecraft:client_entity"]["description"]
 assert {"eclipse_champion_soul":"query.is_variant(2) || query.is_variant(20) || query.is_variant(21)"} in d["scripts"]["animate"]
 assert {"eclipse_legendary_rift":"query.is_variant(3) || query.is_variant(40) || query.is_variant(41)"} in d["scripts"]["animate"]
def test_locators():
 names=["eclipse_abomination.geo.json","eclipse_abomination_elite.geo.json","eclipse_abomination_champion.geo.json","eclipse_abomination_legendary.geo.json","eclipse_abomination_evolution.geo.json","eclipse_abomination_champion_harbinger.geo.json","eclipse_abomination_champion_plague_oracle.geo.json","eclipse_abomination_legendary_harbinger.geo.json","eclipse_abomination_legendary_plague_oracle.geo.json"]
 total=0
 for name in names:
  for g in json.loads((RP/"models/entity"/name).read_text())["minecraft:geometry"]:
   total+=1; b={x["name"]:x for x in g["bones"]}
   for bone,key in (("eclipse_carapace","eclipse_core"),("maw_head","eclipse_maw"),("rupture_tail","eclipse_tail")): assert key in b[bone]["locators"]
 assert total==15
def test_particle_anchors():
 a=json.loads((RP/"animations/gravebound.animation.json").read_text())["animations"]
 for key,expect in (("animation.gravebound.eclipse_abomination.champion_soul",{"eclipse_core","eclipse_maw"}),("animation.gravebound.eclipse_abomination.legendary_rift",{"eclipse_core","eclipse_maw","eclipse_tail"})):
  assert {v["locator"] for v in a[key]["particle_effects"].values()}==expect
def test_particles_and_textures():
 for name,ident,texture in (("eclipse_champion_soul.particle.json","gravebound:eclipse_champion_soul","textures/particle/soul_mote"),("eclipse_legendary_rift.particle.json","gravebound:eclipse_legendary_rift","textures/particle/grave_sigil")):
  p=json.loads((RP/"particles"/name).read_text())["particle_effect"]; assert p["description"]["identifier"]==ident; assert (RP/(texture+".png")).is_file()
def test_combat_and_rank_values():
 e=json.loads((BP/"entities/eclipse_abomination.json").read_text())["minecraft:entity"]; assert e["components"]["minecraft:attack"]["damage"]==32
 expected={"gravebound:elite":1,"gravebound:champion":2,"gravebound:legendary":3,"gravebound:champion_harbinger":20,"gravebound:legendary_harbinger":40,"gravebound:champion_plague_oracle":21,"gravebound:legendary_plague_oracle":41}
 for k,v in expected.items(): assert e["component_groups"][k]["minecraft:variant"]["value"]==v


def test_grimoire_native_contract_classification_and_owned_progression():
    main = (BP / "scripts/main.js").read_text()
    entry = next(line for line in main.splitlines() if 'id:"eclipse_abomination"' in line)
    for token in ('mana:360', 'rank:4', 'ritual:4', 'cores:2', 'hearts:1',
                  'ancient:12', 'arcane:10', 'void:14', 'sovereign:8', 'refined:2'):
        assert token in entry
    ownable = main.split("GRAVEBOUND_OWNABLE_ENTITY_IDS=new Set([", 1)[1].split("]);", 1)[0]
    assert '"gravebound:eclipse_abomination"' in ownable
    classify = main.split("function classifySoul(entity)", 1)[1].split("function isHostileEntity", 1)[0]
    assert 'id.includes("eclipse_abomination"))return "void"' in classify
    roles = main.split("function legionCombatRole(entity)", 1)[1].split("function legionHealthRatio", 1)[0]
    assert '"eclipse_abomination"' in roles and 'return "hexer"' in roles
    assert "function buildNecromancerKillCredit(dead)" in main
    assert "function grantNecromancerKillProgress(player,credit)" in main
    assert "function queueOfflineNecromancerKillCredit(owner,credit)" in main
    assert "buildNecromancerKillCredit(dead)" in main
    assert "grantNecromancerKillProgress(ownerPlayer,credit)" in main
    assert "queueOfflineNecromancerKillCredit(ownerId,credit)" in main


def test_all_rank_and_hexer_doctrine_stats_and_cleanup():
    entity = json.loads((BP / "entities/eclipse_abomination.json").read_text())["minecraft:entity"]
    expected = {
        "gravebound:elite": (580, 39, 0.25, 1),
        "gravebound:champion": (764, 47, 0.259, 2),
        "gravebound:legendary": (1029, 58, 0.274, 3),
        "gravebound:champion_harbinger": (764, 47, 0.259, 20),
        "gravebound:champion_plague_oracle": (764, 47, 0.259, 21),
        "gravebound:legendary_harbinger": (1029, 58, 0.274, 40),
        "gravebound:legendary_plague_oracle": (1029, 58, 0.274, 41),
    }
    groups = entity["component_groups"]
    for key, (hp, attack, speed, variant) in expected.items():
        group = groups[key]
        assert group["minecraft:health"]["value"] == hp
        assert group["minecraft:attack"]["damage"] == attack
        assert abs(group["minecraft:movement"]["value"] - speed) < 1e-8
        assert group["minecraft:variant"]["value"] == variant
    assert entity["components"]["minecraft:health"]["value"] == 420
    assert entity["components"]["minecraft:movement"]["value"] == 0.24
    doctrine_groups = {key for key in expected if "harbinger" in key or "plague_oracle" in key}
    for event in ("gravebound:set_elite", "gravebound:set_champion", "gravebound:set_legendary"):
        assert doctrine_groups.issubset(groups_for_events(entity, event))
    for stage, doctrine in (("champion", "harbinger"), ("champion", "plague_oracle"),
                            ("legendary", "harbinger"), ("legendary", "plague_oracle")):
        event = entity["events"][f"gravebound:appearance_{stage}_{doctrine}"]
        assert event["add"]["component_groups"] == [f"gravebound:{stage}_{doctrine}"]
        assert doctrine_groups.issubset(set(event["remove"]["component_groups"]))


def groups_for_events(entity, event):
    return set(entity["events"][event]["remove"]["component_groups"])


def test_eclipse_signatures_and_ascended_pulses_are_dispatched():
    main = (BP / "scripts/main.js").read_text()
    ability = main.split("function abilityPulse(entity,ownerProfile)", 1)[1].split("function ascendedSpeciesPulse", 1)[0]
    assert 'if(id==="eclipse_abomination")' in ability
    assert "hostileNear(entity,6.8)" in ability
    assert "targets.slice(0,10)" in ability
    assert "Math.round(14*scale)" in ability
    assert 't.addEffect("poison",80,{amplifier:rank>=3?1:0,showParticles:false})' in ability
    assert "burstFX(entity.dimension,entity.location,3)" in ability

    ascended = main.split("function ascendedSpeciesPulse(entity,id,rank,scale)", 1)[1].split("function ascendedMissingSpeciesPulse", 1)[0]
    assert 'id==="eclipse_abomination"' in ascended
    assert "hostileNear(entity,legendary?9:7).slice(0,legendary?12:9)" in ascended
    assert "Math.round((legendary?11:7)*scale)" in ascended
    assert 't.addEffect("poison",legendary?130:95,{amplifier:legendary?1:0,showParticles:false})' in ascended
    assert 't.addEffect("weakness",80,{amplifier:0,showParticles:false})' in ascended
    assert "ascendedMissingSpeciesPulse(entity,id,rank,scale)" in ascended
