from pathlib import Path
import json, re, zipfile
ROOT=Path(__file__).resolve().parents[1]
BP=ROOT/'src'/'BP'; RP=ROOT/'src'/'RP'
JS=(BP/'scripts'/'main.js').read_text(encoding='utf-8')

def test_profile_schema_and_migration():
    assert 'version:7,unitChronicle:[],unitEvolutionChronicle:[]' in JS
    assert 'p={...base,...p,souls:{...base.souls,...(p.souls||{})},schools:{...base.schools,...(p.schools||{})}}' in JS
    assert 'p.version=7' in JS
    assert 'unit_evolution_visual_next' in JS

def test_stages_and_branch_costs():
    assert re.search(r'\{stage:1,name:"Awakened",xp:60,kills:5,battles:3',JS)
    assert re.search(r'\{stage:2,name:"Ascendant",xp:180,kills:18,battles:8',JS)
    assert re.search(r'\{stage:3,name:"Exalted",xp:380,kills:40,battles:18',JS)
    for branch in ('reaver','bastion','soulweaver'):
        assert f'id:"{branch}"' in JS
    assert 'exaltedCost:{warrior:7,beast:4,void:2,sovereign:1}' in JS
    assert 'exaltedCost:{ancient:7,warrior:4,sovereign:2}' in JS
    assert 'exaltedCost:{arcane:6,refined:4,void:2,sovereign:1}' in JS
    assert 'if(nextStage===3)souls.ancient=(souls.ancient||0)+4' in JS

def test_transaction_rollback_and_ownership():
    section=JS[JS.index('function evolvePersonalUnit'):JS.index('function applyPersonalEvolutionPassives')]
    for token in ('gravebound:owner','isPermanentLegionEntity','personalEvolutionEligibility','transaction(profile','if(!saveProfile(player,profile))','refund(profile,tx)'):
        assert token in section
    assert 'nextStage!==current+1' in section
    assert 'oldStage===undefined?0:oldStage' in section
    assert 'oldHistory===undefined?"[]":oldHistory' in section

def test_branch_effects_and_visual_throttling():
    section=JS[JS.index('function applyPersonalEvolutionPassives'):JS.index('function personalEvolutionSummary')]
    for token in ('strength','resistance','regeneration','gravebound:unit_evolution_visual_next','blood_hex','bone_ward','soul_mote','wraith_afterimage','grave_sigil','soul_arc'):
        assert token in section
    assert 'gravebound:command' not in section
    assert 'gravebound:target_decree' not in section

def test_personal_visual_particle_refs_exist():
    for name in ('blood_hex','bone_ward','soul_mote','wraith_afterimage','grave_sigil','soul_arc'):
        f=RP/'particles'/f'{name}.particle.json'
        data=json.loads(f.read_text())['particle_effect']['description']
        assert data['identifier']==f'gravebound:{name}'
        assert (RP/f"{data['basic_render_parameters']['texture']}.png").is_file()

def test_manifest_versions_are_aligned():
    bm=json.loads((BP/'manifest.json').read_text()); rm=json.loads((RP/'manifest.json').read_text())
    assert bm['header']['version']==[2,42,31]==rm['header']['version']
    assert all(x.get('version')==[2,42,31] for x in bm['modules'] if 'version' in x)
    assert all(x.get('version')==[2,42,31] for x in rm['modules'] if 'version' in x)
    assert any(d.get('uuid')==rm['header']['uuid'] and d.get('version')==[2,42,31] for d in bm['dependencies'])


def test_advanced_targeting_respects_player_priority_and_personal_instincts():
    section=JS[JS.index('function chooseTacticalTarget'):JS.index('function doctrineSafeNudge')]
    assert section.index('const manual=') < section.index('const commanderMarked=') < section.index('if(unitHasLearnedTrait(entity,"vengeful"))')
    assert 'if(adaptiveThreat&&rank>=2)return adaptiveThreat' not in section
    assert 'if(sharedThreat&&rank>=2)return sharedThreat' not in section
    assert 'if(rank>=2&&adaptiveThreat&&String(target.id)===String(adaptiveThreat.id))score-=' in section
    assert 'if(rank>=2&&sharedThreat&&String(target.id)===String(sharedThreat.id))score-=' in section

def test_aggressive_and_pursuit_doctrine_boss_priority():
    section=JS[JS.index('function chooseTacticalTarget'):JS.index('function doctrineSafeNudge')]
    assert 'score=(boss?-80:0)+hp*18+d*0.22+bias;' in section
    assert 'score=(boss?-80:0)+isolation*5+hp*16+d*0.2+bias;' in section
    assert 'score-=rank>=3?25:19' in section
    assert 'score-=rank>=3?17:13' in section

def test_advanced_target_commitment():
    section=JS[JS.index('function chooseTacticalTarget'):JS.index('function doctrineSafeNudge')]
    assert 'gravebound:brain_target_lock_until' in section
    assert 'now<lockUntil&&priorScore<=candidateScore+margin' in section
    assert 'rank>=3?120:90' in section


def test_general_focus_is_squad_local_and_respects_player_authority():
    rally=JS[JS.index('function generalRally'):JS.index('// TERRAIN-AWARE LEGION STEERING')]
    assert 'issueGeneralSquadDirective(squad,focus,now' in rally
    assert 'focus.setDynamicProperty(focusUntilProperty(ownerId)' not in rally
    selector=JS[JS.index('function chooseTacticalTarget'):JS.index('function doctrineSafeNudge')]
    assert 'generalThreat&&String(target.id)===String(generalThreat.id)' in selector
    assert selector.index('const manual=') < selector.index('if(unitHasLearnedTrait(entity,"vengeful"))')
    assert 'gravebound:general_focus_target' in JS and 'gravebound:general_focus_until' in JS
    recorder=JS[JS.index('function recordSquadThreat'):JS.index('function updateSquadIntelligence')]
    assert 'focusUntilProperty(owner)' not in recorder
    assert 'profile.squadIntel[squadIndex]=candidate' in recorder


def test_beginner_handbook_and_first_spawn_intro():
    for token in ('HANDBOOK_CHAPTERS','openHandbook(player)','openFirstAwakening(player)','openFirstSummoningGuide(player)','p.guide.introSeen','p.guide.read','mana:32'):
        assert token in JS
    assert 'warrior:2,raw:1' in JS
    assert 'openHandbook(player)' in JS and 'function openHandbookChapter' in JS
    assert 'event.initialSpawn&&!p.guide?.introSeen' in JS

def test_general_led_role_formation_geometry():
    section=JS[JS.index('function squadEngagementPosition'):JS.index('function updateSquadRecovery')]
    for token in ('role==="bulwark"?3.8','role==="vanguard"?4.8','role==="skirmisher"?6.1','stableTacticalFlankSide(unit,target)','ranged?9.0:role==="skirmisher"?7.2:role==="bulwark"?4.8:5.8'):
        assert token in section
    assert 'roleSlots.get(unit)' in JS
    assert 'memberRole==="support"' in JS and 'memberRole==="skirmisher"' in JS



def test_gravebound_menu_theme_layer():
    for token in ('GRAVEBOUND_UI_SEALS','graveboundMenuTheme','graveboundButtonSeal','graveboundMenuTitle','graveboundMenuBody','THE WAR TABLE','THE SOUL VAULT','THE RITUAL CHAMBER'):
        assert token in JS
    section=JS[JS.index('const GRAVEBOUND_UI_SEALS'):JS.index('function openForm')]
    for texture in ('necromancers_grimoire','lich_crown','warrior_soul','sovereign_soul','soul_crucible','arcane_soul','bone_forge','architects_sigil','grave_key','soul_staff','soul_altar','ancient_soul','void_soul','beast_soul','raw_soul','refined_soul'):
        assert f'textures/items/{texture}' in section
    used=set(re.findall(r'textures/items/[a-z0-9_]+',section))
    for icon in used:
        assert (RP/(icon+'.png')).is_file(), f'missing themed menu icon: {icon}'
    form=JS[JS.index('function openForm'):JS.index('function unlockedEpithets')]
    assert 'graveboundMenuTheme(title)' in form
    assert 'graveboundMenuBody(body,theme)' in form
    assert 'explicit||graveboundButtonSeal(buttons[i],theme)' in form


def test_p0_death_recovery_and_safe_natural_hunts():
    for token in ('gravebound:necromancers_grimoire','gravebound:soul_lantern','gravebound:spawn_grace_until','gravebound:starter_kit_v2','gravebound:starter_supply_recovery_v1','gravebound:bound_bone','gravebound:raw_soul','player.addEffect("resistance",160'):
        assert token in JS
    assert 'world.getAbsoluteTime()%24000' in JS and 'timeOfDay<13000||timeOfDay>23000' in JS
    assert 'world.getDefaultSpawnLocation()' in JS and 'Math.hypot(player.location.x-worldSpawn.x,player.location.z-worldSpawn.z)<96' in JS
    assert 'range=42+Math.random()*12' in JS
    assert 'function naturalCryptSpawn()' in JS
    crypt=JS[JS.index('function naturalCryptSpawn()'):JS.index('function handleCryptGateInteraction')]
    assert 'world.getAbsoluteTime()%24000' in crypt and 'timeOfDay<13000||timeOfDay>23000' in crypt
    assert 'gravebound:spawn_grace_until' in crypt and '<160' in crypt
    generator=JS[JS.index('function tryGenerateCryptNearPlayer'):JS.index('function naturalCryptSpawn')]
    assert 'forced?28+Math.random()*12:72+Math.random()*24' in generator
    assert 'Math.hypot(cx-worldSpawn.x,cz-worldSpawn.z)<128' in generator
    assert 'HAZARDOUS_ENCOUNTER_FLOORS' in JS and 'minecraft:magma_block' in JS
    lang=(RP/'texts'/'en_US.lang').read_text()
    for ident in ('crypt_stalker','soul_devourer','void_revenant','ashen_revenant','skeletal_thrall','wraith'):
        assert f'entity.gravebound:{ident}.name=' in lang





def test_grimoire_native_screen_restored_and_clicks_preserved():
    assert not (RP/'ui'/'server_form.json').exists()
    section=JS[JS.index('function openGrimoire(player)'):JS.index('function soulCostText')]
    for token in ('.title("✦ GRIMOIRE OF THE GRAVE ✦")','new ActionFormData()','form.show(player)','openForm(player','Close the Grimoire','openProfile(player)','openHandbook(player)','openSummons(player)','openCommands(player)','openVault(player)','openSchools(player)','openRituals(player)','openSpellCodex(player)','openLichdom(player)'):
        assert token in section
    assert 'isGraveboundOperator(player)' in section

def test_all_custom_entities_have_localized_names():
    lang=(RP/'texts'/'en_US.lang').read_text()
    entity_ids={p.stem for p in (BP/'entities').glob('*.json')}
    localized=set(re.findall(r'^entity\.gravebound:([^\.]+)\.name=',lang,re.M))
    assert len(entity_ids)==24
    assert entity_ids <= localized

if __name__=='__main__':
    tests=[v for k,v in globals().items() if k.startswith('test_') and callable(v)]
    for t in tests:
        t(); print('PASS',t.__name__)
    print(f'{len(tests)}/{len(tests)} source invariant tests passed')
def test_client_entity_attack_molang_uses_supported_variable():
    for path in (RP/"entity").glob("*.entity.json"):
        text=path.read_text(encoding="utf-8")
        assert "query.attack_time" not in text,path.name
        assert "query.is_attacking" not in text,path.name
        assert "query.is_variant(" not in text,path.name
    thrall=(RP/"entity"/"skeletal_thrall.entity.json").read_text(encoding="utf-8")
    assert "query.modified_move_speed" in thrall


def test_published_localization_files_are_valid_single_line_key_value_entries():
    locales=json.loads((RP/'texts'/'languages.json').read_text(encoding='utf-8'))
    assert locales, "at least one locale must be registered"
    for locale in locales:
        path=RP/'texts'/f'{locale}.lang'
        assert path.is_file(), f'missing registered locale: {locale}'
        for number,line in enumerate(path.read_text(encoding='utf-8').splitlines(),1):
            if not line.strip():
                continue
            assert not line.lstrip().startswith('#'), f'comment syntax is not supported: {path.name}:{number}'
            assert '=' in line, f'expected key=value: {path.name}:{number}'
            key,value=line.split('=',1)
            assert key and key.strip()==key, f'invalid localization key: {path.name}:{number}'
            assert '\\n' not in value and '\\r' not in value, f'multiline localization value: {path.name}:{number}'

# v2.42.21 model-rig package trigger.

# Revalidate package after the second creature geometry pass.

# Re-run tests after connected Hunter limb and exposed Colossus chain rig update.

# Re-run after Colossus clearance update.

# Validate the rebuilt six-joint Hunter appendage rig.

# Verify final Hunter leg attachment geometry.

# Validate latest inboard Hunter hip sockets.

def test_bone_guard_evolution_has_distinct_mesh_and_material_growth():
    stages=("common","advanced","elite","champion","legendary")
    counts=[]
    for stage in stages:
        data=json.loads((RP/"models"/"entity"/f"bone_guard_{stage}.geo.json").read_text(encoding="utf-8"))
        counts.append(sum(len(b.get("cubes",[])) for b in data["minecraft:geometry"][0]["bones"]))
    assert counts==sorted(counts) and len(set(counts))==5
    textures=[(RP/"textures"/"entity"/"bone_guard"/f"bone_guard_{stage}.png").read_bytes() for stage in stages]
    assert len(set(textures))==5
    assert all(x[:8]==bytes([137,80,78,71,13,10,26,10]) for x in textures)


# Re-run after updating the visual evolution manifest-version invariant.

# Validate the rebuilt Warden infantry silhouette and Bone Archer material balance.

# Run the final regression and package pass for the clean Warden rebuild.

# Verify final connected Warden head, neck, shoulder and cleaver geometry.

# Validate the final detailed Warden armour and violet soul accents.

def test_bone_guard_stage_titles_and_abilities_are_unique():
    for token in ("Bone Guard","Bone Captain","Bone Knight","Bone Champion","Bone General",
                  "Shield Brace","Shield Bash","Phalanx Guard","Soulflame Cleave","General's Dominion"):
        assert token in JS
    assert "function boneGuardAbilityPulse(entity,now)" in JS
    assert "gravebound:bone_guard_ability_next" in JS
    assert "gravebound:bone_guard_aura_next" in JS
    assert "function graveboundBattleRank(entity)" in JS


# Revalidate widened Warden silhouette and exposed Grave Cleaver geometry.

def test_bone_guard_animations_only_target_shared_rig_bones():
    animations=json.loads((RP/"animations"/"gravebound.animation.json").read_text(encoding="utf-8"))["animations"]
    for stage in ("common","advanced","elite","champion","legendary"):
        geometry=json.loads((RP/"models"/"entity"/f"bone_guard_{stage}.geo.json").read_text(encoding="utf-8"))["minecraft:geometry"][0]
        rig={bone["name"] for bone in geometry["bones"]}
        for animation_id in ("animation.bone_guard.idle","animation.bone_guard.walk"):
            animated=set(animations[animation_id].get("bones",{}))
            assert animated and animated<=rig


# Re-run complete package validation for v2.42.23 combat-follow and all-form animation updates.
# Re-run full release checks after rig-matched animation and attack-trigger repairs.
# Validate the repaired Bone Archer and full creature animation batch.
# Revalidate attack query consistency across all 24 client entities.
# Recheck Guardian shared-root animation compatibility across all rank geometries.
# Recheck Guardian root motion across idle, movement, attack and hurt states.
# Revalidate Hunter root tracks against all elite and evolution rig variants.
# Validate shared root tracks for Warden rank and evolution geometries.
# Validate removal of superseded duplicate low-tier geometry files.
# Re-run geometry uniqueness checks after removing legacy duplicate files.
# Confirm all superseded Guardian geometry identifiers are removed.


def test_client_entity_animation_selectors_use_supported_molang_variables():
    for path in (RP/"entity").glob("*.entity.json"):
        data=json.loads(path.read_text(encoding="utf-8"))
        desc=data["minecraft:client_entity"]["description"]
        animate=desc.get("scripts",{}).get("animate",[])
        encoded=json.dumps(animate)
        assert "query.attack_time" not in encoded,path.name
        assert "query.is_attacking" not in encoded,path.name
        assert "query.is_variant(" not in encoded,path.name
        for entry in animate:
            if isinstance(entry,dict):
                alias=next(iter(entry))
                assert alias in desc.get("animations",{}),path.name


def test_player_prey_assist_and_hunting_squad_storage():
    assert 'target.addTag("gb_player_marked_prey")' in JS
    assert 'function openHuntingCommand(player)' in JS
    assert 'function updateHuntingSquads()' in JS
    assert 'function openArmyLootChest(player)' in JS
    assert 'function depositHuntDrops(' in JS
    assert 'system.runInterval(updateHuntingSquads,40)' in JS
    assert 'maxDistance:56' in JS
    assert 'gravebound:hunting_active' in JS
    for p in BP.glob("entities/*.json"):
        ent=json.loads(p.read_text())["minecraft:entity"]
        goal=ent.get("components",{}).get("minecraft:behavior.nearest_attackable_target")
        if goal:
            filters=goal["entity_types"][0]["filters"]
            assert any(x.get("test")=="has_tag" and x.get("value")=="gb_player_marked_prey" for x in filters["any_of"])
            assert not any(x.get("test")=="has_tag" and x.get("value")=="gb_hunt_prey" for x in filters["any_of"])
            assert "gravebound:hunting_mode" in ent["component_groups"]
            hunt_filters=ent["component_groups"]["gravebound:hunting_mode"]["minecraft:behavior.nearest_attackable_target"]["entity_types"][0]["filters"]["any_of"]
            assert any(x.get("test")=="has_tag" and x.get("value")=="gb_hunt_prey" for x in hunt_filters)
            assert "gravebound:enable_hunting" in ent["events"]
            assert "gravebound:disable_hunting" in ent["events"]
