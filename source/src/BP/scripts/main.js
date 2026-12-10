import { world, system, ItemStack, PlayerPermissionLevel } from "@minecraft/server";
import { ActionFormData } from "@minecraft/server-ui";

const PROFILE_KEY = "gravebound:profile_v2";
const BLOODLINES = {beast:"Feral",warrior:"Warbound",arcane:"Arcanist",ancient:"Elder",sovereign:"Sovereign",void:"Umbral",refined:"Transmuted",raw:"Hollow"};
const LINEAGE_FX = {beast:"wraith_flame",warrior:"bone_shard",arcane:"soul_arc",ancient:"grave_rune",sovereign:"lich_crown",void:"void_rift",refined:"soul_mote",raw:"necrotic_ash"};
const OWNER_PREFIX = "gb_owner_";
const RANKS = [
  {name:"Initiate",xp:0,mana:100}, {name:"Acolyte",xp:150,mana:135},
  {name:"Adept",xp:420,mana:175}, {name:"Reaper",xp:900,mana:225},
  {name:"Archon",xp:1700,mana:285}, {name:"Lich Candidate",xp:3000,mana:360},
  {name:"Lich",xp:5000,mana:460}
];
const SCHOOLS = {bonecraft:"Bonecraft",wraithcraft:"Wraithcraft",bloodcraft:"Bloodcraft",soulweaving:"Soulweaving"};
const SOUL_KEYS = ["raw","beast","warrior","arcane","ancient","sovereign","void","refined"];
const SOUL_ITEMS = {raw:"gravebound:raw_soul",beast:"gravebound:beast_soul",warrior:"gravebound:warrior_soul",arcane:"gravebound:arcane_soul",ancient:"gravebound:ancient_soul",sovereign:"gravebound:sovereign_soul",void:"gravebound:void_soul",refined:"gravebound:refined_soul"};
const TRAITS = {
  raw:["Faint Echo","Unshaped Memory"], beast:["Feral Instinct","Keen Senses","Predator's Patience"],
  warrior:["Iron Will","Battle Memory","Vanguard's Oath"], arcane:["Arcane Echo","Spell Hunger","Veil Sight"],
  ancient:["Ancient Memory","Stone Resolve","Grave Wisdom"], sovereign:["Sovereign Resolve","Dominion","Unbroken Will"],
  void:["Abyss-Touched","Unquiet","Night Hunger"], refined:["Transmuted","Harmonic Core"]
};
const QUALITY = {raw:["Faint",1],beast:["Common",2],warrior:["Common",2],arcane:["Uncommon",3],void:["Rare",4],ancient:["Epic",4],sovereign:["Legendary",5],refined:["Refined",4]};
const SUMMONS = [
 {id:"skeletal_thrall",name:"Bone Guard",mana:32,rank:0,ritual:1,souls:{warrior:2,raw:1},desc:"Frontline skeletal infantry with a sword and shield."},
 {id:"bone_archer",name:"Bone Archer",mana:42,rank:1,ritual:1,souls:{warrior:1,arcane:2},desc:"Long-range skeletal marksman."},
 {id:"grave_knight",name:"Grave Knight",mana:78,rank:2,ritual:2,souls:{warrior:5,ancient:1},desc:"Armoured shock unit with a heavy cleaver."},
 {id:"wraith",name:"Wraith",mana:74,rank:2,ritual:2,souls:{arcane:4,void:2},desc:"Aerial spectral skirmisher."},
 {id:"crypt_guardian",name:"Tombbound Colossus",mana:118,rank:3,ritual:3,souls:{warrior:7,ancient:4},desc:"Armoured quadruped guardian; excels at holding ground."},
 {id:"crypt_stalker",name:"Ossuary Hunter",mana:96,rank:2,ritual:2,souls:{beast:5,warrior:3,void:2},desc:"Grimemore pursuit predator. Uses Grave Pounce to surge into prey, rend the target with venom and keep pressure on fleeing enemies."},
 {id:"death_knight",name:"Death Knight",mana:145,rank:3,ritual:3,souls:{warrior:10,ancient:5,void:2},desc:"Executioner with a signature reaping strike."},
 {id:"soul_colossus",name:"Soul Colossus",mana:225,rank:4,ritual:4,souls:{ancient:10,void:7,sovereign:3},desc:"Four-armed siege monolith with a ground-shattering pulse."},
 {id:"dread_cavalier",name:"Dread Cavalier",mana:110,rank:2,ritual:2,souls:{warrior:5,beast:4,ancient:2},desc:"Armoured shock cavalry. A barded warhorse and revenant rider break the enemy line with a crushing lance charge."},
 {id:"grave_lancer",name:"Grave Lancer",mana:138,rank:3,ritual:3,souls:{warrior:6,beast:5,arcane:3},desc:"Fast pursuit cavalry. A spectral lance pins priority targets while the rider sweeps around the flank."},
 {id:"grave_arcanist",name:"Grave Arcanist",mana:105,rank:2,ritual:2,souls:{arcane:6,raw:2,void:1},desc:"Offensive caster. Hurls homing soulfire bolts and weakens enemies before the infantry closes."},
 {id:"soulweaver",name:"Soulweaver",mana:136,rank:3,ritual:3,souls:{arcane:7,ancient:3,refined:1},desc:"Legion support mystic. Weaves regeneration and protective wards through nearby allied undead."},
 {id:"soul_reaver",name:"Soul Reaver",mana:165,rank:3,ritual:3,souls:{warrior:8,beast:6,ancient:4,void:2},desc:"Mounted executioner with a hooked soul-scythe. Hunts wounded enemies and returns stolen vitality to itself."},
 {id:"crypt_chariot",name:"Crypt Chariot",mana:210,rank:4,ritual:4,souls:{warrior:9,ancient:8,beast:7,refined:2},desc:"A coffin-armoured mobile siege platform pulled by two spectral steeds. Its necrotic ballista disrupts clustered enemies."},
 {id:"plague_hierophant",name:"Plague Hierophant",mana:175,rank:3,ritual:3,souls:{arcane:10,void:4,ancient:3},desc:"Masked plague priest whose censer and contagion rites weaken enemy formations from range."},
 {id:"archlich",name:"Archlich",mana:290,rank:5,ritual:4,souls:{arcane:15,sovereign:5,void:8,ancient:7},desc:"A floating sovereign archmage with four arms and a crown of orbiting soul-crystals. Commands devastating void rites."},
 {id:"ashen_revenant",name:"Ashen Revenant",mana:185,rank:3,ritual:3,souls:{warrior:8,ancient:7,void:3},desc:"The Cinder Bastion. A rare sepulchral guardian that anchors the frontline with an ash ward, hardening allied undead and smothering nearby enemies."},
 {id:"void_revenant",name:"Void Revenant",mana:195,rank:3,ritual:3,souls:{arcane:7,void:8,ancient:4},desc:"The Veilbound Curator. Opens battlefield rifts to reposition allied undead around priority targets and drag hostile formations off balance."},
 {id:"soul_devourer",name:"Soul Devourer",mana:265,rank:5,ritual:4,souls:{beast:10,warrior:8,ancient:8,void:5},desc:"The Ashen Soulkeeper. Feasts on hostile vitality, restoring itself and empowering nearby allied undead with stolen soul-essence."}
];
const UNIQUE = [
 {id:"eclipse_abomination",name:"Eclipse Abomination",mana:360,rank:4,ritual:4,cores:2,hearts:1,souls:{ancient:12,arcane:10,void:14,sovereign:8,refined:2},desc:"A six-limbed fusion beast. Ritual-bound."},
 {id:"grave_seraph",name:"Grave Seraph",mana:330,rank:4,ritual:4,cores:2,souls:{ancient:12,arcane:14,sovereign:8,refined:2},desc:"Six-winged aerial warden that strengthens allied undead."}
];
const BOSSES = [
 {id:"crypt_king",name:"Crypt King",mana:300,rank:3,ritual:3,cores:1,souls:{ancient:18,warrior:20,sovereign:6},desc:"Three-stage regal warlord. Marks a sweeping cleave before impact and calls crypt-stalker reinforcements at each ascension."},
 {id:"hollow_king",name:"The Hollow King",mana:480,rank:5,ritual:4,cores:2,hearts:1,souls:{ancient:24,void:24,sovereign:14,refined:4},desc:"Three-stage spectral monarch. Marks a rift beneath its quarry before calling down a delayed void collapse."},
 {id:"abyssal_colossus",name:"Abyssal Colossus",mana:620,rank:5,ritual:4,cores:3,hearts:2,souls:{void:30,ancient:24,sovereign:18,refined:6},desc:"Three-stage leviathan. Warns with a wide pressure ring before unleashing an abyssal undertow."}
];
const SOUL_RESONANCES = [
 {id:"feral",name:"Feral Resonance",rank:1,ritual:1,mana:55,souls:{beast:5,warrior:2,refined:1},quality:"Rare",potential:3.4,traits:["Feral Ascendance","Predatory Memory"],desc:"Predatory speed and more violent signature attacks."},
 {id:"bastion",name:"Bastion Resonance",rank:2,ritual:2,mana:82,souls:{warrior:5,ancient:4,refined:1},quality:"Epic",potential:4.1,traits:["Graveplate","Unbroken Will"],desc:"A defensive soul-shell that protects its bearer and nearby allies."},
 {id:"arcanist",name:"Arcanist Resonance",rank:3,ritual:3,mana:112,souls:{arcane:6,void:3,refined:2},quality:"Epic",potential:4.35,traits:["Soul Conduit","Veil Sight"],desc:"A living conduit that strengthens spectral and restorative powers."},
 {id:"sovereign",name:"Sovereign Resonance",rank:5,ritual:4,mana:190,souls:{sovereign:4,ancient:6,void:4,refined:3},quality:"Legendary",potential:4.9,traits:["Sovereign Mantle","Dominion","Ancient Memory"],desc:"A sovereign imprint that empowers the bearer and its entire squad."}
];
const ASCENSION_PATHS = [
 {id:"ravager",name:"Grave Ravager",role:"Executioner",roleKey:"vanguard",primary:true,desc:"A relentless finisher. Champions execute weakened prey; Legendary Ravagers chain a brief frenzy into each kill-window."},
 {id:"oathbreaker",name:"Oathbreaker",role:"Armour Breaker",roleKey:"vanguard",desc:"A siege duellist that studies the strongest enemy, tears down its guard and exposes it to the legion."},
 {id:"bastion",name:"Bastion Warden",role:"Bulwark",roleKey:"bulwark",primary:true,desc:"A fortress soul that hardens its bearer and projects defensive wards over nearby legion allies."},
 {id:"grave_sentinel",name:"Grave Sentinel",role:"Intercessor",roleKey:"bulwark",desc:"A bodyguard doctrine that detects the most wounded ally, shields it and drives nearby enemies away."},
 {id:"veil_stalker",name:"Veil Stalker",role:"Flanker",roleKey:"skirmisher",primary:true,desc:"A spectral hunter that circles threats, vanishes during approach and strikes from an exposed angle."},
 {id:"riftblade",name:"Riftblade",role:"Phase Duelist",roleKey:"skirmisher",desc:"A mobile execution duellist that cuts across the target's flank with a rift-charged dash."},
 {id:"soul_sniper",name:"Soul Sniper",role:"Marksman",roleKey:"artillery",primary:true,desc:"A patient marksman that selects a priority target and delivers a long-range soul-piercing shot."},
 {id:"bone_ballista",name:"Bone Ballista",role:"Volley Artillery",roleKey:"artillery",desc:"A siege archer that suppresses several enemies with a staggered bone volley."},
 {id:"grave_cantor",name:"Grave Cantor",role:"Field Medic",roleKey:"support",primary:true,desc:"A battlefield cantor that identifies the most wounded ally and restores it with a focused soul hymn."},
 {id:"soul_shepherd",name:"Soul Shepherd",role:"Ward Keeper",roleKey:"support",desc:"A guardian of the legion that shares regenerative soul-light and a protective reserve with nearby allies."},
 {id:"harbinger",name:"Soul Harbinger",role:"Hexer",roleKey:"hexer",primary:true,desc:"A focused curse-bearer that suppresses the strongest enemy with a weakening soul lance."},
 {id:"plague_oracle",name:"Plague Oracle",role:"Area Controller",roleKey:"hexer",desc:"A master of attrition that spreads necrotic poison and slows enemy clusters before the legion advances."}
];

// Each ascension doctrine has its own battlefield instinct, preferred target logic,
// engagement spacing and identity shown in the Unit Dossier.
const DOCTRINE_PERSONALITIES = {
  ravager:{title:"Predatory Executioner",instinct:"Cull the wounded before they can recover.",stance:"Execution Hunt",stickiness:3,range:[2.8,6.2]},
  oathbreaker:{title:"Siege Duelist",instinct:"Challenge the most durable or dangerous enemy and break its guard.",stance:"Armour Challenge",stickiness:5,range:[2.8,6.4]},
  bastion:{title:"Immovable Fortress",instinct:"Keep the legion's wounded within reach; never abandon the line for distant prey.",stance:"Defensive Anchor",stickiness:7,range:[3.5,6.5]},
  grave_sentinel:{title:"Intercessor",instinct:"Place yourself between the most vulnerable ally and its nearest attacker.",stance:"Bodyguard Intercept",stickiness:8,range:[2.8,5.5]},
  veil_stalker:{title:"Patient Ambusher",instinct:"Prefer isolated prey and approach from a committed flank.",stance:"Veil Stalk",stickiness:4,range:[3.5,7.0]},
  riftblade:{title:"Opening-Seeking Duelist",instinct:"Wait for an exposed target, then cross the gap in one decisive lunge.",stance:"Rift Opening",stickiness:2,range:[3.0,7.5]},
  soul_sniper:{title:"Measured Marksman",instinct:"Preserve a firing lane and punish the greatest threat from range.",stance:"Long Sight",stickiness:8,range:[13.0,20.0]},
  bone_ballista:{title:"Siege Coordinator",instinct:"Suppress clustered enemies without surrendering the rear line.",stance:"Volley Control",stickiness:6,range:[9.0,15.0]},
  grave_cantor:{title:"Field Chirurgeon",instinct:"Stay close enough to restore the most injured ally before it falls.",stance:"Triage Hymn",stickiness:7,range:[5.5,9.0]},
  soul_shepherd:{title:"Cohort Keeper",instinct:"Keep the cohort together and sustain the whole formation, not one favoured warrior.",stance:"Soul-Weft Cohesion",stickiness:9,range:[5.0,10.0]},
  harbinger:{title:"Sovereign Suppressor",instinct:"Silence the strongest threat before it can break the legion.",stance:"High-Value Hex",stickiness:7,range:[8.0,15.0]},
  plague_oracle:{title:"Attrition Savant",instinct:"Find the densest enemy cluster and weaken it before the advance.",stance:"Necrotic Containment",stickiness:6,range:[6.0,10.0]}
};
const LEGENDARY_TEMPERAMENTS = [
  {id:"resolute",name:"The Resolute",description:"Protective, disciplined and reluctant to abandon an assigned objective.",retreat:0.035,lock:38,priority:"ally"},
  {id:"calculating",name:"The Calculating",description:"Patient, selective and willing to hold a valuable target through a changing battle.",retreat:0.015,lock:28,priority:"value"},
  {id:"vengeful",name:"The Vengeful",description:"Remembers its recent attacker and turns retaliation into a personal priority.",retreat:-0.015,lock:12,priority:"attacker"},
  {id:"zealous",name:"The Zealous",description:"Aggressive, fast to commit and reluctant to yield ground while a target remains.",retreat:-0.035,lock:-12,priority:"pressure"}
];
function doctrinePersonality(pathId){return DOCTRINE_PERSONALITIES[String(pathId||"")]||null;}
function legendaryTemperament(entity,rank=Number(entity?.getDynamicProperty?.("gravebound:rank")||0)){
  if(rank<3)return null;
  try{
    const saved=String(entity.getDynamicProperty("gravebound:legendary_temperament")||"");
    const existing=LEGENDARY_TEMPERAMENTS.find(x=>x.id===saved);if(existing)return existing;
    const key=String(entity.getDynamicProperty("gravebound:unit_key")||entity.id||entity.typeId||"gravebound");
    let hash=2166136261;for(let i=0;i<key.length;i++){hash^=key.charCodeAt(i);hash=Math.imul(hash,16777619);}
    const selected=LEGENDARY_TEMPERAMENTS[(hash>>>0)%LEGENDARY_TEMPERAMENTS.length];
    entity.setDynamicProperty("gravebound:legendary_temperament",selected.id);
    return selected;
  }catch{return LEGENDARY_TEMPERAMENTS[0];}
}
function defaultAscensionPath(roleKey){return ASCENSION_PATHS.find(x=>x.roleKey===roleKey&&x.primary)||ASCENSION_PATHS[0];}
function doctrineForRole(roleKey){return ASCENSION_PATHS.filter(x=>x.roleKey===roleKey);}
// Physical ascension forms use dedicated Bedrock variant IDs. Values 10-21 are Champion looks;
// values 30-41 are Legendary looks. Dynamic properties remain the source of doctrine identity.
// Five-stage battle evolution is stored separately from the legacy combat tier.
// This preserves existing AI thresholds while new visuals and progression are migrated.
function graveboundBattleRank(entity){
  try{
    const saved=entity.getDynamicProperty("gravebound:battle_rank");
    if(saved!==undefined&&saved!==null&&Number.isFinite(Number(saved)))return Math.max(0,Math.min(4,Math.floor(Number(saved))));
    const legacy=Math.max(0,Math.min(3,Math.floor(Number(entity.getDynamicProperty("gravebound:rank")||0))));
    return [0,2,3,4][legacy]??0;
  }catch{return 0;}
}
function graveboundLegacyRank(stage){const value=Math.max(0,Math.min(4,Math.floor(Number(stage)||0)));return value<=1?0:value-1;}
function ensureBattleRankMigration(entity){
  try{
    if(!entity||!entity.isValid)return 0;
    const saved=entity.getDynamicProperty("gravebound:battle_rank"),stage=graveboundBattleRank(entity);
    if(saved===undefined||saved===null)entity.setDynamicProperty("gravebound:battle_rank",stage);
    if(entity.typeId==="gravebound:skeletal_thrall"){
      const visual=Number(entity.getDynamicProperty("gravebound:bone_guard_visual_stage")??-1);
      if(visual!==stage){
        const names=["common","advanced","elite","champion","legendary"];
        entity.triggerEvent("gravebound:bone_guard_stage_"+names[stage]);
        entity.setDynamicProperty("gravebound:bone_guard_visual_stage",stage);
      }
    }
    return stage;
  }catch(e){console.warn("[Gravebound] battle-rank migration: "+e);return 0;}
}
function setGraveboundBattleRank(entity,stage){
  const value=Math.max(0,Math.min(4,Math.floor(Number(stage)||0))),legacy=graveboundLegacyRank(value);
  entity.setDynamicProperty("gravebound:battle_rank",value);entity.setDynamicProperty("gravebound:rank",legacy);
  if(entity.typeId==="gravebound:skeletal_thrall"){
    const names=["common","advanced","elite","champion","legendary"];
    entity.triggerEvent("gravebound:bone_guard_stage_"+names[value]);
    entity.setDynamicProperty("gravebound:bone_guard_visual_stage",value);
  }else if(legacy>0)entity.triggerEvent(legacy===1?"gravebound:set_elite":legacy===2?"gravebound:set_champion":"gravebound:set_legendary");
  return {battleRank:value,legacyRank:legacy};
}
const BONE_GUARD_STAGE_INFO=[
  {title:"Bone Guard",rank:"Common",ability:"Shield Brace",description:"Braces behind its shield, briefly reducing incoming damage and slowing the closest attacker."},
  {title:"Bone Captain",rank:"Advanced",ability:"Shield Bash",description:"Bashes one nearby enemy with its reinforced shield, dealing damage, knockback and a short slow."},
  {title:"Bone Knight",rank:"Elite",ability:"Phalanx Guard",description:"Projects a defensive ward that grants nearby allied undead temporary resistance."},
  {title:"Bone Champion",rank:"Champion",ability:"Soulflame Cleave",description:"Sweeps a short-range violet soulflame arc through several nearby enemies, damaging and weakening them."},
  {title:"Bone General",rank:"Legendary",ability:"General's Dominion",description:"Issues a battlefield command: nearby allied undead gain resistance, strength and absorption while nearby enemies are weakened and slowed."}
];
function boneGuardStageSummary(entity){
  if(entity?.typeId!=="gravebound:skeletal_thrall")return "";
  const info=BONE_GUARD_STAGE_INFO[graveboundBattleRank(entity)]||BONE_GUARD_STAGE_INFO[0];
  return info.title+" — "+info.rank;
}
function boneGuardAbilitySummary(entity){
  if(entity?.typeId!=="gravebound:skeletal_thrall")return "";
  const info=BONE_GUARD_STAGE_INFO[graveboundBattleRank(entity)]||BONE_GUARD_STAGE_INFO[0];
  return "\nSignature ability: "+info.ability+"\n"+info.description;
}
function applyDoctrineAppearance(entity,pathId,rank){
  const path=ASCENSION_PATHS.find(x=>x.id===String(pathId));
  if(!path||rank<2||rank>3||path.roleKey!==legionCombatRole(entity))return false;
  const stage=rank===3?"legendary":"champion";
  try{
    entity.triggerEvent(`gravebound:appearance_${stage}_${path.id}`);
    entity.setDynamicProperty("gravebound:appearance_path",path.id);
    entity.setDynamicProperty("gravebound:appearance_rank",rank);
    return true;
  }catch(e){console.warn(`[Gravebound] appearance ${path.id}: ${e}`);return false;}
}
function syncDoctrineAppearance(entity){
  try{
    if(!entity||!entity.isValid||entity.hasTag("gb_boss")||entity.hasTag("gb_temporary"))return;
    const rank=Math.max(0,Math.min(3,Number(entity.getDynamicProperty("gravebound:rank")||0)));
    if(rank<2)return;
    const pathId=String(entity.getDynamicProperty("gravebound:ascension_path")||"");
    const path=ASCENSION_PATHS.find(x=>x.id===pathId);
    if(!path||path.roleKey!==legionCombatRole(entity))return;
    const oldPath=String(entity.getDynamicProperty("gravebound:appearance_path")||"");
    const oldRank=Number(entity.getDynamicProperty("gravebound:appearance_rank")||0);
    if(oldPath===pathId&&oldRank===rank)return;
    applyDoctrineAppearance(entity,pathId,rank);
  }catch{}
}
const SOUL_MUTATIONS = [
 {id:"gravefire",name:"Gravefire",requires:{warrior:2,arcane:2},desc:"Warbound force and arcane essence ignite a necrotic flame.",passive:"Strength and fire resistance.",signature:"A close-range cinder pulse that burns and weakens nearby hostiles."},
 {id:"feral_blood",name:"Feral Blood",requires:{beast:2,warrior:2},desc:"Predatory instinct fuses with the memory of battle.",passive:"Greater movement speed and a predatory strength surge.",signature:"A rapid close-range strike driven by hunting instinct."},
 {id:"cryptsteel",name:"Cryptsteel",requires:{warrior:2,ancient:2},desc:"Ancient stone memory hardens a warrior soul into a living bulwark.",passive:"Heavy resistance and increased vitality.",signature:"Projects a protective ward over nearby legion allies."},
 {id:"voidglass",name:"Voidglass",requires:{arcane:2,void:2},desc:"Arcane precision is sharpened by the silence between worlds.",passive:"Spectral mobility, night sight and added resilience.",signature:"Lances the nearest hostile with a weakening veil hex."},
 {id:"sovereign_heart",name:"Sovereign Heart",requires:{ancient:2,sovereign:2},desc:"An ancestral core accepts the weight of sovereign command.",passive:"Greater vitality, resistance and regeneration.",signature:"Shares restorative command with nearby allied undead."},
 {id:"wraithsong",name:"Wraithsong",requires:{beast:2,void:2},desc:"Feral instinct learns to hunt from beyond the Veil.",passive:"Spectral speed, slow falling and night sight.",signature:"A veil-strike that slows and wounds a nearby target."},
 {id:"soulweft",name:"Soulweft",requires:{arcane:2,refined:2},desc:"Refined essence becomes a conduit for restorative soulcraft.",passive:"Powerful regeneration and an absorption reserve.",signature:"Weaves regeneration and a protective soul-shell through nearby allies."},
 {id:"hollow_crown",name:"Hollow Crown",requires:{void:2,sovereign:2},desc:"Sovereign will is enthroned in the abyss.",passive:"Sovereign resistance, strength and night sight.",signature:"An abyssal suppression pulse that damages and slows multiple hostiles."}
];
const MUTATION_FX = {gravefire:"blood_hex",feral_blood:"wraith_flame",cryptsteel:"bone_shard",voidglass:"void_rift",sovereign_heart:"lich_crown",wraithsong:"wraith_flame",soulweft:"soul_arc",hollow_crown:"abyssal_eye"};
const STRUCTURES = ["Bone Shrine","Crypt Gate","Wraith Obelisk","Soul Well","Lich Sanctum"];
const PROFILE_EPITHETS = [
 {id:"gravebound",name:"Gravebound Initiate",rank:0,desc:"The first oath beneath the earth."},
 {id:"bonebound",name:"Bonebound Adept",rank:1,desc:"The dead have begun to answer."},
 {id:"veilwalker",name:"Veilwalker",rank:2,desc:"One foot in the world, one beyond it."},
 {id:"soulreaper",name:"Soul Reaper",rank:3,desc:"A reaper whose harvest is remembered."},
 {id:"gravearchon",name:"Grave Archon",rank:4,desc:"The crypts recognise your authority."},
 {id:"deathheir",name:"Heir of the Last Throne",rank:5,desc:"The threshold of undeath is near."},
 {id:"undying",name:"The Undying Sovereign",rank:6,lich:true,desc:"Death itself has become a servant."},
 {id:"architect",name:"Architect of the Sepulchre",rank:0,structures:5,desc:"Five graveworks bear your mark."},
 {id:"soulforger",name:"Soulforger",rank:0,cores:5,desc:"You have forged five Soul Cores."},
 {id:"soulchimera",name:"The Soul-Chimera",rank:2,mutations:4,desc:"Four distinct soul mutations have been recorded in your legion."},
 {id:"warden_seals",name:"Warden of the Five Seals",rank:2,trials:5,desc:"Five gravework trials have been survived and sealed."},
 {id:"cryptbreaker",name:"Cryptbreaker",rank:2,crypts:5,desc:"Five natural crypt wardens have been defeated and their vaults sealed."}
];
const DIMENSIONS = ["minecraft:overworld","minecraft:nether","minecraft:the_end"];
const HOSTILES = ["gravebound:crypt_stalker","gravebound:soul_devourer","gravebound:void_revenant","gravebound:ashen_revenant"];
const EXOTIC_SUMMONS = new Set(["ashen_revenant","void_revenant","soul_devourer"]);
const EXOTIC_ENCOUNTER_RULES = {
  ashen_revenant:{siteStyle:2,roleTag:"gb_crypt_warden",message:"ASHEN REVENANT DISCOVERED — The Cinder Bastion binding is understood."},
  void_revenant:{siteStyle:1,roleTag:"gb_crypt_keybearer",message:"VOID REVENANT DISCOVERED — The Veilbound Curator rift-lore is yours to command."},
  soul_devourer:{siteStyle:3,roleTag:"gb_crypt_keybearer",message:"SOUL DEVOURER DISCOVERED — The Ashen Soulkeeper’s devouring rite is yours to command."}
};

function freshProfile(){ return {version:7,unitChronicle:[],unitEvolutionChronicle:[],fallenCount:0,xp:0,rank:0,mana:100,maxMana:100,schoolPoints:0,schools:{bonecraft:0,wraithcraft:0,bloodcraft:0,soulweaving:0},souls:{raw:3,beast:0,warrior:0,arcane:0,ancient:0,sovereign:0,void:0,refined:0},soulRecords:[{kind:"raw",quality:"Faint",potential:1,trait:"Faint Echo",stamp:Date.now()},{kind:"raw",quality:"Faint",potential:1,trait:"Unshaped Memory",stamp:Date.now()}],units:[],squads:[[],[],[],[]],generals:[null,null,null,null],squadFormations:["wedge","wedge","wedge","wedge"],squadDoctrines:["balanced","balanced","balanced","balanced"],squadManeuvers:["adaptive","adaptive","adaptive","adaptive"],squadRecovery:[null,null,null,null],squadIntel:[null,null,null,null],ritualTier:1,lichdom:false,structureCount:0,craftedCores:0,epithet:"gravebound",profileCreatedAt:Date.now(),mutationChronicle:[],mutationLegacy:[],guide:{introSeen:false,read:[]},graveworks:[],graveworkTrialsCleared:0,cryptDiscoveries:[],exoticDiscoveries:[],cryptsSealed:0,hunting:{active:false,squadIndex:0,prey:["minecraft:pig","minecraft:cow","minecraft:sheep","minecraft:chicken","minecraft:goat"],dimension:"",origin:null},huntingLoot:[]}; }
const PROFILE_LOAD_FAILURES=new Set();
const PROFILE_LOAD_WARNED=new Set();
function quarantineProfile(player,error){
  const id=String(player?.id||"unknown");
  PROFILE_LOAD_FAILURES.add(id);
  if(!PROFILE_LOAD_WARNED.has(id)){
    PROFILE_LOAD_WARNED.add(id);
    console.warn("[Gravebound] profile quarantined for "+id+": "+error);
    say(player,"Your saved Soul Ledger could not be read safely. It has been preserved and will not be overwritten. Ask the world owner to repair or explicitly reset this profile.");
  }
  return freshProfile();
}
function getProfile(player){
  const id=String(player?.id||"unknown");let p,raw;
  try{raw=player.getDynamicProperty(PROFILE_KEY);}catch(e){return quarantineProfile(player,e);}
  if(raw===undefined){p=freshProfile();}
  else if(typeof raw==="string"){
    try{
      p=JSON.parse(raw);
      if(!p||typeof p!=="object"||Array.isArray(p))throw new Error("profile root must be a JSON object");
    }catch(e){return quarantineProfile(player,e);}
  }else return quarantineProfile(player,"profile dynamic property is not a string");
  PROFILE_LOAD_FAILURES.delete(id);PROFILE_LOAD_WARNED.delete(id);
  const base=freshProfile();
  p={...base,...p,souls:{...base.souls,...(p.souls||{})},schools:{...base.schools,...(p.schools||{})}};
  for(const kind of SOUL_KEYS){const count=Number(p.souls[kind]);p.souls[kind]=Number.isFinite(count)?Math.max(0,Math.min(Number.MAX_SAFE_INTEGER,Math.floor(count))):0;}
  for(const school of Object.keys(base.schools)){const level=Number(p.schools[school]);p.schools[school]=Number.isFinite(level)?Math.max(0,Math.min(5,Math.floor(level))):0;}
  const schoolPoints=Number(p.schoolPoints);p.schoolPoints=Number.isFinite(schoolPoints)?Math.max(0,Math.min(6,Math.floor(schoolPoints))):0;
  if(!Array.isArray(p.soulRecords))p.soulRecords=[];p.soulRecords=p.soulRecords.filter(x=>x&&typeof x==="object"&&SOUL_KEYS.includes(String(x.kind))).slice(-120); if(!Array.isArray(p.units))p.units=[]; if(!Array.isArray(p.unitChronicle))p.unitChronicle=[]; if(!Array.isArray(p.unitEvolutionChronicle))p.unitEvolutionChronicle=[]; if(!Array.isArray(p.mutationChronicle))p.mutationChronicle=[]; if(!Array.isArray(p.mutationLegacy))p.mutationLegacy=Array.from(new Set(p.mutationChronicle.map(x=>x.id).filter(Boolean)));
  p.unitChronicle=p.unitChronicle.filter(x=>x&&typeof x==="object"&&typeof x.key==="string").slice(-30);p.unitEvolutionChronicle=p.unitEvolutionChronicle.filter(x=>x&&typeof x==="object"&&typeof x.key==="string").slice(-40);p.fallenCount=Math.max(p.unitChronicle.length,Math.max(0,Number(p.fallenCount)||0));
  p.version=7;if(!Array.isArray(p.graveworks))p.graveworks=[];p.graveworks=p.graveworks.slice(-12);p.graveworkTrialsCleared=Math.max(0,Number(p.graveworkTrialsCleared)||0);
  if(!Array.isArray(p.cryptDiscoveries))p.cryptDiscoveries=[];p.cryptDiscoveries=p.cryptDiscoveries.slice(-80);if(!Array.isArray(p.exoticDiscoveries))p.exoticDiscoveries=[];p.exoticDiscoveries=Array.from(new Set(p.exoticDiscoveries.filter(x=>EXOTIC_SUMMONS.has(String(x)))));
  if(!p.guide||typeof p.guide!=="object")p.guide={introSeen:false,read:[]};if(!Array.isArray(p.guide.read))p.guide.read=[];p.guide.read=p.guide.read.filter(x=>HANDBOOK_CHAPTERS.some(c=>c.id===x)).slice(0,HANDBOOK_CHAPTERS.length);p.guide.introSeen=p.guide.introSeen===true;p.cryptsSealed=Math.max(0,Number(p.cryptsSealed)||0);
  if(!Array.isArray(p.squads)||p.squads.length!==4)p.squads=[[],[],[],[]];
  if(!Array.isArray(p.generals)||p.generals.length!==4)p.generals=[null,null,null,null];
  if(!Array.isArray(p.squadFormations)||p.squadFormations.length!==4)p.squadFormations=["wedge","wedge","wedge","wedge"];
  if(!Array.isArray(p.squadDoctrines)||p.squadDoctrines.length!==4)p.squadDoctrines=["balanced","balanced","balanced","balanced"];
  if(!Array.isArray(p.squadManeuvers)||p.squadManeuvers.length!==4)p.squadManeuvers=["adaptive","adaptive","adaptive","adaptive"];
  const validFormations=new Set(["wedge","line","column","circle"]);
  const validDoctrines=new Set(["balanced","aggressive","defensive","pursuit"]);
  const validManeuvers=new Set(["adaptive","advance","flank","encircle","withdraw"]);
  p.squadFormations=p.squadFormations.map(x=>validFormations.has(x)?x:"wedge");
  p.squadDoctrines=p.squadDoctrines.map(x=>validDoctrines.has(x)?x:"balanced");
  p.squadManeuvers=p.squadManeuvers.map(x=>validManeuvers.has(x)?x:"adaptive");
  if(!Array.isArray(p.squadRecovery)||p.squadRecovery.length!==4)p.squadRecovery=[null,null,null,null];
  p.squadRecovery=p.squadRecovery.map(x=>x&&typeof x==="object"?{
    active:x.active===true,dimension:typeof x.dimension==="string"?x.dimension:"",
    point:x.point&&Number.isFinite(x.point.x)&&Number.isFinite(x.point.y)&&Number.isFinite(x.point.z)?{x:Number(x.point.x),y:Number(x.point.y),z:Number(x.point.z)}:null,
    startedAt:Math.max(0,Number(x.startedAt)||0),until:Math.max(0,Number(x.until)||0),nextAt:Math.max(0,Number(x.nextAt)||0),stalledCount:Math.max(0,Math.min(20,Number(x.stalledCount)||0))
  }:null);
  if(!Array.isArray(p.squadIntel)||p.squadIntel.length!==4)p.squadIntel=[null,null,null,null];
  p.squadIntel=p.squadIntel.map(x=>x&&typeof x==="object"?{
    targetId:typeof x.targetId==="string"?x.targetId.slice(0,96):"",
    targetType:typeof x.targetType==="string"?x.targetType.slice(0,96):"",
    dimension:typeof x.dimension==="string"?x.dimension.slice(0,48):"",
    position:x.position&&Number.isFinite(x.position.x)&&Number.isFinite(x.position.y)&&Number.isFinite(x.position.z)?{x:Number(x.position.x),y:Number(x.position.y),z:Number(x.position.z)}:null,
    confidence:Math.max(0,Math.min(100,Number(x.confidence)||0)),threat:Math.max(0,Math.min(160,Number(x.threat)||0)),
    reporter:typeof x.reporter==="string"?x.reporter.slice(0,64):"",reason:typeof x.reason==="string"?x.reason.slice(0,24):"observed",
    seenAt:Math.max(0,Number(x.seenAt)||0),expiresAt:Math.max(0,Number(x.expiresAt)||0)
  }:null);
  if(!p.hunting||typeof p.hunting!=="object")p.hunting={active:false,squadIndex:0,prey:["minecraft:pig","minecraft:cow","minecraft:sheep","minecraft:chicken","minecraft:goat"],dimension:"",origin:null};
  p.hunting={active:p.hunting.active===true,squadIndex:Math.max(0,Math.min(3,Number(p.hunting.squadIndex)||0)),prey:Array.isArray(p.hunting.prey)?p.hunting.prey.filter(x=>typeof x==="string"&&x.startsWith("minecraft:")).slice(0,16):["minecraft:pig","minecraft:cow","minecraft:sheep","minecraft:chicken","minecraft:goat"],dimension:typeof p.hunting.dimension==="string"?p.hunting.dimension:"",origin:p.hunting.origin&&Number.isFinite(p.hunting.origin.x)&&Number.isFinite(p.hunting.origin.z)?{x:Number(p.hunting.origin.x),y:Number(p.hunting.origin.y)||0,z:Number(p.hunting.origin.z)}:null};
  if(!Array.isArray(p.huntingLoot))p.huntingLoot=[];p.huntingLoot=p.huntingLoot.filter(x=>x&&typeof x.typeId==="string"&&x.typeId.startsWith("minecraft:")&&Number(x.count)>0).slice(0,80).map(x=>({typeId:x.typeId.slice(0,96),count:Math.max(1,Math.min(9999,Math.floor(Number(x.count)||1)))}));
  if(typeof p.epithet!=="string")p.epithet="gravebound"; if(!Number.isFinite(Number(p.profileCreatedAt)))p.profileCreatedAt=Date.now();
  p.ritualTier=Math.max(1,Math.min(4,Number(p.ritualTier)||1));
  p.rank=Math.max(0,Math.min(6,Math.floor(Number(p.rank)||0))); const xp=Number(p.xp);p.xp=Number.isFinite(xp)?Math.max(0,Math.min(Number.MAX_SAFE_INTEGER,Math.floor(xp))):0;
  p.maxMana=RANKS[p.rank].mana+p.schools.soulweaving*22;const mana=Number(p.mana);p.mana=Number.isFinite(mana)?Math.max(0,Math.min(p.maxMana,Math.floor(mana))):0;
  const structureCount=Number(p.structureCount);p.structureCount=Number.isFinite(structureCount)?Math.max(0,Math.min(Number.MAX_SAFE_INTEGER,Math.floor(structureCount))):0;
  const craftedCores=Number(p.craftedCores);p.craftedCores=Number.isFinite(craftedCores)?Math.max(0,Math.min(Number.MAX_SAFE_INTEGER,Math.floor(craftedCores))):0;
  return p;
}
function saveProfile(player,p){
  if(PROFILE_LOAD_FAILURES.has(String(player?.id||"unknown"))){
    console.warn("[Gravebound] profile save blocked because the stored profile is quarantined.");
    return false;
  }
  try{
    while(p.soulRecords.length>120)p.soulRecords.shift();
    if(!Array.isArray(p.unitChronicle))p.unitChronicle=[];
    p.unitChronicle=p.unitChronicle.slice(-30);
    if(!Array.isArray(p.unitEvolutionChronicle))p.unitEvolutionChronicle=[];
    p.unitEvolutionChronicle=p.unitEvolutionChronicle.slice(-40);
    const encoded=JSON.stringify(p);
    player.setDynamicProperty(PROFILE_KEY,encoded);
    if(player.getDynamicProperty(PROFILE_KEY)!==encoded)throw new Error("profile read-back did not match the committed value");
    return true;
  }catch(e){
    // A setter may report an error after the underlying write. Read back before
    // declaring failure so callers never refund a reward that actually committed.
    try{if(player.getDynamicProperty(PROFILE_KEY)===JSON.stringify(p))return true;}catch{}
    console.warn(`[Gravebound] profile save error: ${e}`);
    return false;
  }
}
function snapshotProfileState(profile){return JSON.parse(JSON.stringify(profile));}
function restoreProfileState(profile,snapshot){
  for(const key of Object.keys(profile))delete profile[key];
  Object.assign(profile,snapshot);
}
function safeTag(s){return String(s).replace(/[^A-Za-z0-9_]/g,"_").slice(0,45);}
function ownerTag(player){return OWNER_PREFIX+safeTag(player.id);}
function unitTag(key){return "gb_unit_"+key;}
function siteTag(id){return "gb_site_"+safeTag(id);}
function keygen(){return `${system.currentTick.toString(36)}_${Math.floor(Math.random()*0xffffff).toString(36)}`;}

// Each permanent legion unit receives a stable callsign and a small, persistent service record.
// The existing unit_key remains the canonical identity so squads, Generals and old saves stay linked.
const UNIT_NAME_PREFIXES=["Ashen","Hollow","Pale","Silent","Dread","Veiled","Iron","Forgotten","Cinder","Graven","Waking","Dusken","Oathbound","Last","Sable","Mournful"];
const UNIT_NAME_SUFFIXES=["Vigil","Oath","Requiem","Warden","Witness","Penance","Sentinel","Gravetide","Dirge","Reliquary","Vow","Epitaph","Watch","Harrow","Mantle","Nocturne"];

// Learned instincts are earned from service, stored separately from inherited soul-imprint traits,
// and capped at two per permanent unit. Their effects are tactical rather than raw stat inflation.
const PERSONAL_EVOLUTION_STAGES=[
  {stage:1,name:"Awakened",xp:60,kills:5,battles:3,desc:"The bound soul develops a memory of service beyond its original imprint."},
  {stage:2,name:"Ascendant",xp:180,kills:18,battles:8,desc:"The unit chooses a permanent personal legacy that shapes its battlefield role."},
  {stage:3,name:"Exalted",xp:380,kills:40,battles:18,desc:"The personal legacy reaches its final expression."}
];
const PERSONAL_EVOLUTION_PATHS=[
  {id:"reaver",name:"Reaver Legacy",title:"The Soul Reaver",description:"An aggressive combat legacy. Strengthens the unit's own assault; its chosen targets and orders remain unchanged. Its visual legacy becomes a Corrupted form.",visual:"Corrupted",fx:"blood_hex",ascendant:"Strength I while in service",exalted:"Strength II and increased speed",ascendantCost:{warrior:4,beast:3,refined:1},exaltedCost:{warrior:7,beast:4,void:2,sovereign:1}},
  {id:"bastion",name:"Bastion Legacy",title:"The Grave Bastion",description:"A defensive legacy. Hardens the bearer under pressure and grants a measured regenerative reserve. Its visual legacy becomes a Royal form.",visual:"Royal",fx:"bone_ward",ascendant:"Resistance I while in service",exalted:"Resistance II and regeneration",ascendantCost:{ancient:4,warrior:3,refined:1},exaltedCost:{ancient:7,warrior:4,sovereign:2}},
  {id:"soulweaver",name:"Soulweaver Legacy",title:"The Soulweft Keeper",description:"A support legacy. Periodically restores the most wounded nearby member of its owner's legion. Its visual legacy becomes a Spectral form.",visual:"Spectral",fx:"soulstorm_vortex",ascendant:"Restores one nearby ally periodically",exalted:"Stronger restoration shared with two nearby allies",ascendantCost:{arcane:4,refined:2},exaltedCost:{arcane:6,refined:4,void:2,sovereign:1}}
];
const PERSONAL_EVOLUTION_MANA={1:35,2:90,3:165};
const LEARNED_UNIT_TRAITS=[
  {id:"predator",name:"Predator",description:"Selects weakened prey more readily.",unlock:"8 kills and 28 service XP"},
  {id:"vengeful",name:"Vengeful",description:"Remembers and prioritises its most recent hostile attacker when higher orders allow.",unlock:"8 hostile hits endured and 60 damage endured"},
  {id:"guardian",name:"Guardian",description:"Prioritises enemies threatening the most wounded nearby ally.",unlock:"6 engagements and 90 damage endured"},
  {id:"keen_sighted",name:"Keen-Sighted",description:"Detects hostile targets from farther away.",unlock:"8 engagements and 150 damage dealt"},
  {id:"unbreakable",name:"Unbreakable",description:"Holds the line under pressure and braces when badly wounded.",unlock:"180 damage endured and 55 service XP"}
];
function readUnitTraits(entity){
  try{const raw=entity.getDynamicProperty("gravebound:unit_traits");const parsed=typeof raw==="string"?JSON.parse(raw):[];return Array.isArray(parsed)?parsed.filter(id=>LEARNED_UNIT_TRAITS.some(t=>t.id===id)).slice(0,2):[];}catch{return [];}
}
function unitHasLearnedTrait(entity,id){return readUnitTraits(entity).includes(id);}
function learnedUnitTraitNames(entity){return readUnitTraits(entity).map(id=>LEARNED_UNIT_TRAITS.find(t=>t.id===id)?.name||id);}
function unitDetectionRange(entity,rank){const growth=Math.max(0,Math.min(3,Number(entity.getDynamicProperty("gravebound:unit_evolution_stage")||0)));return (rank>=3?29:rank>=2?24:18)+(unitHasLearnedTrait(entity,"keen_sighted")?5:0)+(growth>0?2+growth:0);}
function unitShouldBrace(entity,healthRatio,now){return unitHasLearnedTrait(entity,"unbreakable")&&Number(healthRatio)<0.45&&Number(now)>=Number(entity.getDynamicProperty("gravebound:unit_unbreakable_next")||0);}
function evaluateUnitTraitGrowth(entity){
  try{
    if(!isPermanentLegionEntity(entity))return null;
    const traits=readUnitTraits(entity);if(traits.length>=2)return null;
    const xp=Math.max(0,Number(entity.getDynamicProperty("gravebound:unit_xp")||0));
    const kills=Math.max(0,Number(entity.getDynamicProperty("gravebound:unit_kills")||0));
    const hits=Math.max(0,Number(entity.getDynamicProperty("gravebound:unit_hostile_hits_taken")||0));
    const battles=Math.max(0,Number(entity.getDynamicProperty("gravebound:unit_battles")||0));
    const dealt=Math.max(0,Number(entity.getDynamicProperty("gravebound:unit_damage_dealt")||0));
    const taken=Math.max(0,Number(entity.getDynamicProperty("gravebound:unit_damage_taken")||0));
    const requirements={
      predator:kills>=8&&xp>=28,
      vengeful:hits>=8&&taken>=60&&xp>=28,
      guardian:battles>=6&&taken>=90&&xp>=35,
      keen_sighted:battles>=8&&dealt>=150&&xp>=40,
      unbreakable:taken>=180&&xp>=55
    };
    const learned=LEARNED_UNIT_TRAITS.find(t=>!traits.includes(t.id)&&requirements[t.id]);
    if(!learned)return null;
    traits.push(learned.id);entity.setDynamicProperty("gravebound:unit_traits",JSON.stringify(traits));
    entity.setDynamicProperty("gravebound:unit_trait_learned_at",world.getAbsoluteTime());
    return learned;
  }catch(e){console.warn(`[Gravebound] learned instinct growth: ${e}`);return null;}
}
function unitTraitTargetBias(entity,target,allies=[]){
  let bias=0;
  if(unitHasLearnedTrait(entity,"predator"))bias-=Math.max(0,1-legionHealthRatio(target))*22;
  if(unitHasLearnedTrait(entity,"guardian")){
    const wounded=(allies||[]).filter(a=>a.id!==entity.id).map(a=>({a,hp:legionHealthRatio(a)})).filter(x=>x.hp<0.9).sort((a,b)=>a.hp-b.hp)[0];
    if(wounded){const gap=distance(target.location,wounded.a.location);bias-=Math.max(0,18-gap)*1.15;}
  }
  return bias;
}
function unitNameHash(value){let h=2166136261;for(const ch of String(value)){h^=ch.charCodeAt(0);h=Math.imul(h,16777619)>>>0;}return h>>>0;}
function createUnitCallsign(key,usedNames=[]){
  const seed=unitNameHash(key),base=`The ${UNIT_NAME_PREFIXES[seed%UNIT_NAME_PREFIXES.length]} ${UNIT_NAME_SUFFIXES[Math.floor(seed/UNIT_NAME_PREFIXES.length)%UNIT_NAME_SUFFIXES.length]}`;
  const used=new Set(usedNames.filter(Boolean).map(x=>String(x).toLowerCase()));if(!used.has(base.toLowerCase()))return base;
  const suffixes=["II","III","IV","V","VI","VII","VIII","IX","X"];
  for(const suffix of suffixes){const candidate=`${base} ${suffix}`;if(!used.has(candidate.toLowerCase()))return candidate;}
  return `${base} ${String(key).slice(-5)}`;
}
function ensureUnitIdentity(entity,profile,record){
  try{
    const key=String(entity.getDynamicProperty("gravebound:unit_key")||record?.key||"");if(!key)return false;
    const used=[...(profile?.units||[]).filter(x=>x?.key!==key).map(x=>x?.name),...(profile?.unitChronicle||[]).map(x=>x?.name)];
    let changed=false;
    let name=entity.getDynamicProperty("gravebound:unit_name");
    if(typeof name!=="string"||!name){name=typeof record?.name==="string"&&record.name?record.name:createUnitCallsign(key,used);entity.setDynamicProperty("gravebound:unit_name",name);changed=true;}
    let created=Number(entity.getDynamicProperty("gravebound:unit_created_at")||record?.created||Date.now());if(!Number.isFinite(created)||created<=0)created=Date.now();
    if(Number(entity.getDynamicProperty("gravebound:unit_created_at")||0)!==created){entity.setDynamicProperty("gravebound:unit_created_at",created);changed=true;}
    if(Number(entity.getDynamicProperty("gravebound:unit_identity_version")||0)!==1){entity.setDynamicProperty("gravebound:unit_identity_version",1);changed=true;}
    const defaults={
      "gravebound:unit_xp":Number(record?.xp)||0,
      "gravebound:unit_xp_combat":Number(record?.combatXp)||0,
      "gravebound:unit_xp_battle":Number(record?.battleXp)||0,
      "gravebound:unit_kills":Number(record?.kills)||0,
      "gravebound:unit_battles":Number(record?.battles)||0,
      "gravebound:unit_battle_ticks":Number(record?.battleTicks)||0,
      "gravebound:unit_damage_dealt":Number(record?.damageDealt)||0,
      "gravebound:unit_damage_taken":Number(record?.damageTaken)||0,
      "gravebound:unit_battle_active":false,
      "gravebound:unit_xp_combat_window_start":0,
      "gravebound:unit_xp_combat_window_total":0,
      "gravebound:unit_xp_last_combat_tick":-9999,
      "gravebound:unit_last_combat_at":-9999,
      "gravebound:unit_xp_last_battle_tick":0,
      "gravebound:unit_traits":"[]",
      "gravebound:unit_hostile_hits_taken":0,
      "gravebound:unit_last_attacker":"",
      "gravebound:unit_last_attacker_until":0,
      "gravebound:unit_unbreakable_next":0,
      "gravebound:unit_evolution_stage":Number(record?.evolutionStage)||0,
      "gravebound:unit_evolution_path":String(record?.evolutionPath||""),
      "gravebound:unit_evolution_history":"[]",
      "gravebound:unit_evolution_last_pulse":0,
      "gravebound:unit_evolution_next_support":0,
      "gravebound:unit_evolution_visual_next":0
    };
    for(const [id,value] of Object.entries(defaults)){if(entity.getDynamicProperty(id)===undefined){entity.setDynamicProperty(id,value);changed=true;}}
    if(record){if(record.name!==name){record.name=name;changed=true;}if(Number(record.created||0)!==created){record.created=created;changed=true;}if(record.identityVersion!==1){record.identityVersion=1;changed=true;}if(record.evolutionStage===undefined){record.evolutionStage=Number(entity.getDynamicProperty("gravebound:unit_evolution_stage")||0);changed=true;}if(record.evolutionPath===undefined){record.evolutionPath=String(entity.getDynamicProperty("gravebound:unit_evolution_path")||"");changed=true;}}
    return changed;
  }catch(e){console.warn(`[Gravebound] unit identity migration failed: ${e}`);return false;}
}
function isPermanentLegionEntity(entity){
  try{return !!entity&&entity.hasTag("gb_owned")&&!entity.hasTag("gb_temporary")&&!entity.hasTag("gb_boss")&&!!entity.getDynamicProperty("gravebound:owner")&&!!entity.getDynamicProperty("gravebound:unit_key");}catch{return false;}
}
function grantUnitExperience(entity,category,amount){
  try{
    const field=category==="battle"?"gravebound:unit_xp_battle":"gravebound:unit_xp_combat";
    const award=Math.max(0,Math.min(5,Number(amount)||0));if(!award)return 0;
    const previous=Math.max(0,Number(entity.getDynamicProperty(field)||0));
    entity.setDynamicProperty(field,previous+award);
    entity.setDynamicProperty("gravebound:unit_xp",Math.max(0,Number(entity.getDynamicProperty("gravebound:unit_xp")||0))+award);
    return award;
  }catch{return 0;}
}
function recordUnitCombatContribution(event){
  try{
    const hurt=event.hurtEntity,attacker=resolveDamageSourceEntity(event.damageSource?.damagingEntity,event.damageSource?.damagingProjectile),damage=Math.max(0,Number(event.damage)||0),now=world.getAbsoluteTime();
    if(isPermanentLegionEntity(attacker)&&hurt&&isHostileEntity(hurt)){
      attacker.setDynamicProperty("gravebound:unit_last_combat_at",now);
      attacker.setDynamicProperty("gravebound:unit_damage_dealt",Math.max(0,Number(attacker.getDynamicProperty("gravebound:unit_damage_dealt")||0))+damage);
      let start=Number(attacker.getDynamicProperty("gravebound:unit_xp_combat_window_start")||0),spent=Number(attacker.getDynamicProperty("gravebound:unit_xp_combat_window_total")||0);
      if(!start||now-start>=600){start=now;spent=0;attacker.setDynamicProperty("gravebound:unit_xp_combat_window_start",start);attacker.setDynamicProperty("gravebound:unit_xp_combat_window_total",0);}
      const last=Number(attacker.getDynamicProperty("gravebound:unit_xp_last_combat_tick")||-9999);
      if(now-last>=8&&spent<12){const award=Math.min(12-spent,Math.max(1,Math.min(3,Math.ceil(damage*0.2))));grantUnitExperience(attacker,"combat",award);attacker.setDynamicProperty("gravebound:unit_xp_combat_window_total",spent+award);attacker.setDynamicProperty("gravebound:unit_xp_last_combat_tick",now);}
    }
    if(isPermanentLegionEntity(hurt)&&attacker&&isHostileEntity(attacker)){
      hurt.setDynamicProperty("gravebound:unit_last_combat_at",now);
      hurt.setDynamicProperty("gravebound:unit_damage_taken",Math.max(0,Number(hurt.getDynamicProperty("gravebound:unit_damage_taken")||0))+damage);
      hurt.setDynamicProperty("gravebound:unit_hostile_hits_taken",Math.max(0,Number(hurt.getDynamicProperty("gravebound:unit_hostile_hits_taken")||0))+1);
      hurt.setDynamicProperty("gravebound:unit_last_attacker",String(attacker.id||""));
      hurt.setDynamicProperty("gravebound:unit_last_attacker_type",String(attacker.typeId||"unknown").slice(0,96));
      hurt.setDynamicProperty("gravebound:unit_last_attacker_until",now+300);
    }
  }catch(e){console.warn(`[Gravebound] individual combat record: ${e}`);}
}
function isUnitActivelyEngaged(entity,now,nearbyHostiles){
  if(!Array.isArray(nearbyHostiles)||nearbyHostiles.length===0)return false;
  const last=Number(entity.getDynamicProperty("gravebound:unit_last_combat_at")||-9999);
  return Number(now)-last<=160;
}
function pendingExoticDiscoveryProperty(owner){return `gravebound:exotic_discovery_${safeTag(owner)}`;}
function queueOfflineExoticDiscovery(owner,id){
  try{
    if(!owner||!EXOTIC_SUMMONS.has(id))return false;
    const property=pendingExoticDiscoveryProperty(owner);let pending=[];
    try{const raw=world.getDynamicProperty(property);if(typeof raw==="string")pending=JSON.parse(raw)||[];}catch{}
    if(!Array.isArray(pending))pending=[];
    if(!pending.includes(id))pending.push(id);
    world.setDynamicProperty(property,JSON.stringify(pending.slice(-16)));return true;
  }catch(e){console.warn(`[Gravebound] offline exotic discovery queue failed: ${e}`);return false;}
}
function applyOfflineExoticDiscoveries(player,profile){
  try{
    const property=pendingExoticDiscoveryProperty(player.id),raw=world.getDynamicProperty(property);
    if(typeof raw!=="string")return 0;
    const pending=JSON.parse(raw);if(!Array.isArray(pending))return 0;
    const profileBefore=snapshotProfileState(profile);
    if(!Array.isArray(profile.exoticDiscoveries))profile.exoticDiscoveries=[];
    const added=[];
    for(const id of pending)if(EXOTIC_SUMMONS.has(id)&&!profile.exoticDiscoveries.includes(id)){profile.exoticDiscoveries.push(id);added.push(id);}
    if(added.length&&!saveProfile(player,profile)){
      restoreProfileState(profile,profileBefore);
      return 0;
    }
    world.setDynamicProperty(property,undefined);
    for(const id of added){const rule=EXOTIC_ENCOUNTER_RULES[id];if(rule)say(player,rule.message+" Its form is now available in the Grimoire.");}
    return added.length;
  }catch(e){console.warn(`[Gravebound] offline exotic discovery restore failed: ${e}`);return 0;}
}
function recordExoticEncounterDiscovery(dead,killer){
  try{
    if(!dead)return false;
    const id=String(dead.typeId||"").split(":").pop();const rule=EXOTIC_ENCOUNTER_RULES[id];if(!rule||!dead.hasTag(rule.roleTag))return false;
    const siteId=String(dead.getDynamicProperty("gravebound:crypt_site_id")||"");if(!siteId)return false;
    const ledger=getCryptLedger();if(!ledger)return false;const site=ledger.sites.find(x=>x.id===siteId);if(!site||site.style!==rule.siteStyle)return false;
    const source=resolveDamageSourceEntity(killer);let ownerId="";
    if(source?.typeId==="minecraft:player")ownerId=String(source.id);
    else if(source?.hasTag?.("gb_owned"))ownerId=String(source.getDynamicProperty("gravebound:owner")||"");
    if(!ownerId)return false;
    const player=world.getAllPlayers().find(p=>String(p.id)===ownerId);
    if(!player)return queueOfflineExoticDiscovery(ownerId,id);
    const profile=getProfile(player);let profileBefore;
    try{profileBefore=snapshotProfileState(profile);}catch{return queueOfflineExoticDiscovery(ownerId,id);}
    if(!Array.isArray(profile.exoticDiscoveries))profile.exoticDiscoveries=[];
    if(profile.exoticDiscoveries.includes(id))return false;
    profile.exoticDiscoveries.push(id);
    if(!saveProfile(player,profile)){
      restoreProfileState(profile,profileBefore);
      queueOfflineExoticDiscovery(ownerId,id);
      return false;
    }
    say(player,rule.message+" Its form is now available in the Grimoire.");
    try{ringFX(dead.dimension,dead.location,5,28);burstFX(dead.dimension,dead.location,4);particle(dead.dimension,id==="void_revenant"?"void_rift":id==="soul_devourer"?"soul_burst":"necrotic_ash",{x:dead.location.x,y:dead.location.y+1,z:dead.location.z});particle(dead.dimension,"soul_arc",{x:dead.location.x,y:dead.location.y+1.4,z:dead.location.z});soundFX(dead.dimension,"ritual_bind",dead.location,0.9,id==="void_revenant"?0.72:0.58);}catch{}
    return true;
  }catch(e){console.warn("[Gravebound] exotic discovery: "+e);return false;}
}
function resolveDamageSourceEntity(source,projectile){
  // Depending on the damage path, Bedrock may expose the shooter as
  // damagingEntity, the projectile as damagingEntity, or only damagingProjectile.
  for(const candidate of [source,projectile]){
    try{const component=candidate?.getComponent("minecraft:projectile");if(component?.owner?.isValid)return component.owner;}catch{}
  }
  try{if(source?.isValid)return source;}catch{}
  try{if(projectile?.isValid)return projectile;}catch{}
  return null;
}
function buildNecromancerKillCredit(dead){
  if(!dead||dead.typeId==="minecraft:player"||dead.hasTag("gb_owned")||!isHostileEntity(dead))return null;
  const kind=classifySoul(dead);
  const amount=(kind==="sovereign"||kind==="ancient")?1:(Math.random()<0.22?2:1);
  return {kind,amount,source:String(dead.typeId||"unknown").slice(0,64),origin:{x:dead.location.x,y:dead.location.y,z:dead.location.z},dimension:dead.dimension};
}
function grantNecromancerKillProgress(player,credit){
  try{
    if(!player||!credit||!SOUL_KEYS.includes(credit.kind))return false;
    // Read profile-dependent follow-up state before committing the reward.
    // A post-commit lookup failure must never queue the same reward a second time.
    const profile=getProfile(player);
    const bloodcraftLevel=Math.max(0,Math.min(3,Number(profile.schools.bloodcraft)||0));
    // Freeze Siphon's multiplier at the time of the kill so offline retries
    // receive the same effective amount instead of reevaluating a temporary buff.
    const siphonActive=Number(player.getDynamicProperty("gravebound:siphon_until")||0)>Date.now();
    const rewardAmount=Math.max(1,Math.floor(Number(credit.amount)||1))*(siphonActive?2:1);
    const saved=addSoul(player,credit.kind,rewardAmount,credit.source,credit.origin,credit.dimension,null,true);
    if(!saved){credit.amount=rewardAmount;return false;}
    if(bloodcraftLevel>0){try{player.addEffect("regeneration",60,{amplifier:Math.min(2,bloodcraftLevel-1),showParticles:false});}catch(e){console.warn("[Gravebound] bloodcraft reward effect failed after commit: "+e);}}
    return true;
  }catch(e){console.warn("[Gravebound] necromancer kill progress: "+e);return false;}
}
function recordUnitKill(killer,dead){
  try{
    if(!killer?.hasTag?.("gb_owned")||!dead||dead.hasTag("gb_owned")||!isHostileEntity(dead))return;
    const ownerId=String(killer.getDynamicProperty("gravebound:owner")||"");if(!ownerId)return;
    const credit=buildNecromancerKillCredit(dead);
    if(credit){
      const ownerPlayer=world.getAllPlayers().find(player=>String(player.id)===ownerId);
      if(!ownerPlayer||!grantNecromancerKillProgress(ownerPlayer,credit))queueOfflineNecromancerKillCredit(ownerId,credit);
    }
    if(!isPermanentLegionEntity(killer))return;
    killer.setDynamicProperty("gravebound:unit_last_combat_at",world.getAbsoluteTime());
    killer.setDynamicProperty("gravebound:unit_kills",Math.max(0,Number(killer.getDynamicProperty("gravebound:unit_kills")||0))+1);
    killer.setDynamicProperty("gravebound:unit_last_kill_type",String(dead.typeId||"unknown").slice(0,96));
    const now=world.getAbsoluteTime();let start=Number(killer.getDynamicProperty("gravebound:unit_xp_combat_window_start")||0),spent=Number(killer.getDynamicProperty("gravebound:unit_xp_combat_window_total")||0);
    if(!start||now-start>=600){start=now;spent=0;killer.setDynamicProperty("gravebound:unit_xp_combat_window_start",start);killer.setDynamicProperty("gravebound:unit_xp_combat_window_total",0);}
    if(spent<12){const award=Math.min(4,12-spent);grantUnitExperience(killer,"combat",award);killer.setDynamicProperty("gravebound:unit_xp_combat_window_total",spent+award);}
  }catch(e){console.warn(`[Gravebound] individual kill record: ${e}`);}
}
function createUnitChronicleEntry(entity,record,damageSource){
  const read=(id,fallback=0)=>{try{const v=entity.getDynamicProperty(`gravebound:${id}`);return v===undefined?fallback:v;}catch{return fallback;}};
  let imprint={};try{imprint=JSON.parse(read("imprint","{}")||"{}");}catch{}
  return {
    key:String(read("unit_key",record?.key||"")),name:String(read("unit_name",record?.name||entity.typeId.split(":").pop())),
    entity:String(entity.typeId||record?.id||"unknown"),rank:Math.max(0,Math.min(3,Number(read("rank",record?.rank||0))||0)),
    created:Number(read("unit_created_at",record?.created||Date.now()))||Date.now(),fallenAt:Date.now(),
    xp:Math.max(0,Number(read("unit_xp",0))||0),combatXp:Math.max(0,Number(read("unit_xp_combat",0))||0),battleXp:Math.max(0,Number(read("unit_xp_battle",0))||0),
    kills:Math.max(0,Number(read("unit_kills",0))||0),battles:Math.max(0,Number(read("unit_battles",0))||0),battleTicks:Math.max(0,Number(read("unit_battle_ticks",0))||0),
    damageDealt:Math.max(0,Number(read("unit_damage_dealt",0))||0),damageTaken:Math.max(0,Number(read("unit_damage_taken",0))||0),
    lineage:String(read("lineage",record?.lineage||"raw")),doctrine:String(read("ascension_path",record?.ascensionPath||"")),
    temperament:String(read("legendary_temperament","")),traits:Array.isArray(imprint.traits)?imprint.traits.slice(0,4).map(x=>String(x).slice(0,36)):[],
    learnedTraits:readUnitTraits(entity),
    evolutionStage:unitEvolutionStage(entity),evolutionPath:unitEvolutionPath(entity)?.id||"",evolutionHistory:readUnitEvolutionHistory(entity),
    deathCause:String(damageSource?.cause||"unknown").slice(0,40),killerType:String(damageSource?.damagingEntity?.typeId||damageSource?.damagingProjectile?.typeId||"unknown").slice(0,96)
  };
}
function appendUnitChronicle(profile,entry){
  if(!profile||!entry?.key)return false;if(!Array.isArray(profile.unitChronicle))profile.unitChronicle=[];
  const index=profile.unitChronicle.findIndex(x=>x?.key===entry.key);if(index>=0){profile.unitChronicle[index]={...profile.unitChronicle[index],...entry};return false;}
  profile.unitChronicle.push(entry);profile.unitChronicle=profile.unitChronicle.slice(-30);profile.fallenCount=Math.max(0,Number(profile.fallenCount)||0)+1;return true;
}
function say(player,text){try{player.sendMessage(`§5[Gravebound]§r ${text}`);}catch{}}
function inv(player){return player.getComponent("minecraft:inventory")?.container;}
function give(player,id,count=1){
 const requested=Math.max(1,Math.floor(Number(count)||1));let before=0;
 try{before=countItem(player,id);}catch{}
 try{
  const c=inv(player);if(!c)return false;
  const rest=c.addItem(new ItemStack(id,requested));
  if(rest){
   try{
    const dropped=player.dimension.spawnItem(rest,player.location);
    if(!dropped)throw new Error("overflow drop was not created");
   }catch(e){
    let delivered=0;try{delivered=Math.max(0,countItem(player,id)-before);}catch{}
    if(delivered>0){say(player,"Only "+delivered+"/"+requested+" item(s) could be delivered; the undelivered remainder was not charged back.");console.warn("[Gravebound] partial item delivery for "+id+": "+e);return true;}
    console.warn("[Gravebound] item delivery failed for "+id+": "+e);return false;
   }
  }
  return true;
 }catch(e){
  let delivered=0;try{delivered=Math.max(0,countItem(player,id)-before);}catch{}
  if(delivered>0){say(player,"Only "+delivered+"/"+requested+" item(s) could be delivered; no resource refund was issued for an item already placed in your inventory.");console.warn("[Gravebound] partial item delivery for "+id+": "+e);return true;}
  say(player,"Inventory operation failed.");console.warn("[Gravebound] item delivery failed for "+id+": "+e);return false;
 }
}
function countItem(player,id){const c=inv(player);if(!c)return 0;let n=0;for(let i=0;i<c.size;i++){const s=c.getItem(i);if(s?.typeId===id)n+=s.amount;}return n;}
function takeItem(player,id,amount=1){
 const requested=Math.floor(Number(amount));
 if(!Number.isFinite(requested)||requested<=0||typeof id!=="string"||!id)return false;
 let container;try{container=inv(player);}catch{return false;}
 if(!container)return false;
 const before=[];let available=0;
 try{
  for(let slot=0;slot<container.size;slot++){
   const stack=container.getItem(slot);before.push(stack);
   if(stack?.typeId===id)available+=stack.amount;
  }
 }catch(e){console.warn("[Gravebound] inventory preflight failed for "+id+": "+e);return false;}
 if(available<requested)return false;
 let left=requested;
 try{
  for(let slot=0;slot<before.length&&left>0;slot++){
   const stack=before[slot];if(stack?.typeId!==id)continue;
   const take=Math.min(left,stack.amount);
   if(take<stack.amount){const remainder=stack.clone();remainder.amount=stack.amount-take;container.setItem(slot,remainder);}else container.setItem(slot,undefined);
   left-=take;
  }
  if(left!==0)throw new Error("inventory removal did not consume the requested amount");
  let after=0;for(let slot=0;slot<container.size;slot++){const stack=container.getItem(slot);if(stack?.typeId===id)after+=stack.amount;}
  if(after!==available-requested)throw new Error("inventory removal read-back mismatch");
  return true;
 }catch(e){
  let restored=true;
  for(let slot=0;slot<before.length;slot++)try{container.setItem(slot,before[slot]);}catch{restored=false;}
  try{
   for(let slot=0;slot<before.length;slot++){
    const actual=container.getItem(slot),expected=before[slot];
    if((actual?.typeId||null)!==(expected?.typeId||null)||(actual?.amount||0)!==(expected?.amount||0))restored=false;
   }
  }catch{restored=false;}
  console.warn("[Gravebound] inventory removal failed for "+id+"; rollback "+(restored?"verified":"could not be verified")+": "+e);
  return false;
 }
}
function distance(a,b){const x=a.x-b.x,y=a.y-b.y,z=a.z-b.z;return Math.sqrt(x*x+y*y+z*z);}
function findNearbyBlock(player,typeId,radius=6){
  const base=player.location,dim=player.dimension;let best=null,bestDistance=Infinity;
  for(let x=-radius;x<=radius;x++)for(let z=-radius;z<=radius;z++)for(let y=-2;y<=2;y++){
    try{
      const b=dim.getBlock({x:Math.floor(base.x)+x,y:Math.floor(base.y)+y,z:Math.floor(base.z)+z});
      if(b?.typeId!==typeId)continue;
      const loc={x:b.location.x+0.5,y:b.location.y+0.5,z:b.location.z+0.5};const d=distance(loc,base);
      if(d<bestDistance){best=loc;bestDistance=d;}
    }catch{}
  }
  return best;
}
function nearbyBlock(player,typeId,radius=6){return !!findNearbyBlock(player,typeId,radius);}
function allDimensions(){return DIMENSIONS.map(id=>{try{return world.getDimension(id);}catch{return null;}}).filter(Boolean);}
function ownedUnits(player){const out=[];for(const d of allDimensions()){try{out.push(...d.getEntities({tags:[ownerTag(player)]}));}catch{}}return out;}
function currentRank(p){let r=0;for(let i=0;i<RANKS.length;i++)if(p.xp>=RANKS[i].xp)r=i;return p.lichdom?6:Math.min(r,5);}
function updateRank(player,p){
  const old=Math.max(0,Math.min(6,Number(p.rank)||0));
  const next=currentRank(p);const gained=Math.max(0,next-old);p.rank=next;
  p.maxMana=RANKS[p.rank].mana+(p.schools.soulweaving||0)*22;p.mana=Math.min(p.maxMana,p.mana);
  if(gained>0)p.schoolPoints=Math.min(6,Math.max(0,Number(p.schoolPoints)||0)+gained);
  const saved=saveProfile(player,p);
  if(saved&&gained>0){try{say(player,`Rank advanced to §d${RANKS[p.rank].name}§r. You gained ${gained} School Point${gained===1?"":"s"}.`);}catch(e){console.warn(`[Gravebound] rank-up notification failed after commit: ${e}`);}}
  return saved;
}
function qualityFor(kind){return QUALITY[kind]||QUALITY.raw;}
function lineageFromWeights(weights,fallback="raw"){
  const entries=Object.entries(weights||{}).filter(([k,v])=>BLOODLINES[k]&&Number(v)>0).sort((a,b)=>b[1]-a[1]||a[0].localeCompare(b[0]));
  return entries[0]?.[0]||fallback||"raw";
}
function lineageName(kind){return BLOODLINES[kind]||BLOODLINES.raw;}
function deriveSoulMutations(weights,inherited=[]){
  const existing=Array.isArray(inherited)?inherited.filter(id=>SOUL_MUTATIONS.some(m=>m.id===id)):[];
  const matches=SOUL_MUTATIONS.filter(m=>Object.entries(m.requires).every(([kind,needed])=>(Number(weights?.[kind])||0)>=needed)).map(m=>m.id);
  return Array.from(new Set([...existing,...matches])).slice(0,2);
}
function mutationNames(ids){return (Array.isArray(ids)?ids:[]).map(id=>SOUL_MUTATIONS.find(m=>m.id===id)?.name||id);}
function mutationSummary(entity){
  try{const imprint=JSON.parse(entity.getDynamicProperty("gravebound:imprint")||"{}");return mutationNames(imprint.mutations).join(" + ")||"Unmutated";}catch{return "Unmutated";}
}
function recordSoulMutations(p,e,mutations,prior){
  const old=new Set(Array.isArray(prior?.mutations)?prior.mutations:[]);const fresh=(Array.isArray(mutations)?mutations:[]).filter(id=>!old.has(id));
  if(!Array.isArray(p.mutationChronicle))p.mutationChronicle=[];if(!Array.isArray(p.mutationLegacy))p.mutationLegacy=[];
  const key=String(e.getDynamicProperty("gravebound:unit_key")||"");const species=e.typeId.split(":").pop();
  for(const id of fresh){
    if(!p.mutationLegacy.includes(id))p.mutationLegacy.push(id);
    const uniqueKey=`${key}:${id}`;if(!p.mutationChronicle.some(x=>x.key===uniqueKey))p.mutationChronicle.push({key:uniqueKey,id,unit:key,species,stamp:Date.now()});
  }
  while(p.mutationChronicle.length>100)p.mutationChronicle.shift();
  return fresh;
}
function playMutationAwakening(e,mutations){
  if(!mutations?.length)return;
  try{
    ringFX(e.dimension,e.location,3.4,20);burstFX(e.dimension,{x:e.location.x,y:e.location.y+0.8,z:e.location.z},3);
    for(const id of mutations){const fx=MUTATION_FX[id];if(fx)particle(e.dimension,fx,{x:e.location.x,y:e.location.y+1.2,z:e.location.z});}
    particle(e.dimension,"ritual_ring",{x:e.location.x,y:e.location.y+0.1,z:e.location.z});soundFX(e.dimension,"ritual_bind",e.location,0.9,0.62);
  }catch{}
}
function playDoctrineAwakening(e,pathId,rank=2){
  const fx={
    ravager:"blood_hex",oathbreaker:"bone_splinter",bastion:"bone_shard",grave_sentinel:"grave_rune",
    veil_stalker:"wraith_flame",riftblade:"void_rift",soul_sniper:"soul_arc",bone_ballista:"bone_splinter",
    grave_cantor:"soul_mote",soul_shepherd:"lich_crown",harbinger:"soul_arc",plague_oracle:"necrotic_ash"
  }[pathId]||"grave_rune";
  try{
    ringFX(e.dimension,e.location,rank>=3?5.1:3.8,rank>=3?30:22);
    burstFX(e.dimension,{x:e.location.x,y:e.location.y+0.9,z:e.location.z},rank>=3?5:3);
    particle(e.dimension,fx,{x:e.location.x,y:e.location.y+1.25,z:e.location.z});
    if(pathId==="riftblade"||pathId==="veil_stalker")particle(e.dimension,"void_rift",{x:e.location.x,y:e.location.y+0.35,z:e.location.z});
    if(pathId==="grave_cantor"||pathId==="soul_shepherd")particle(e.dimension,"soulstorm_vortex",{x:e.location.x,y:e.location.y+1.7,z:e.location.z});
    if(pathId==="soul_sniper"||pathId==="bone_ballista")lineFX(e.dimension,{x:e.location.x,y:e.location.y+1.1,z:e.location.z},{x:e.location.x+1.2,y:e.location.y+1.1,z:e.location.z},7);
    soundFX(e.dimension,"ritual_bind",e.location,0.95,pathId==="ravager"||pathId==="oathbreaker"?0.72:pathId==="bastion"||pathId==="grave_sentinel"?0.88:1.08);
  }catch{}
}
function imprintFromRecords(records){
  if(!records.length)return {quality:"Faint",potential:1,traits:["Faint Echo"],lineage:"raw",lineageWeights:{raw:1}};
  const score=records.reduce((n,r)=>n+(Number(r.potential)||1),0)/records.length;
  const traitCounts={},lineageWeights={};
  for(const r of records){if(r.trait)traitCounts[r.trait]=(traitCounts[r.trait]||0)+1;const k=BLOODLINES[r.kind]?r.kind:"raw";lineageWeights[k]=(lineageWeights[k]||0)+1;}
  const traits=Object.entries(traitCounts).sort((a,b)=>b[1]-a[1]).slice(0,3).map(x=>x[0]);
  const q=score>=4.7?"Legendary":score>=4?"Epic":score>=3?"Rare":score>=2?"Common":"Faint";
  return {quality:q,potential:Math.round(score*10)/10,traits,lineage:lineageFromWeights(lineageWeights),lineageWeights,mutations:deriveSoulMutations(lineageWeights)};
}
function mergeImprint(prior,records){
  const fresh=imprintFromRecords(records||[]);const weights={...(prior?.lineageWeights||{})};
  if(!Object.keys(weights).length&&BLOODLINES[prior?.lineage])weights[prior.lineage]=1;
  for(const [k,v] of Object.entries(fresh.lineageWeights||{}))weights[k]=(weights[k]||0)+v;
  const potential=Math.min(5,Math.max(Number(prior?.potential)||1,Number(fresh.potential)||1));
  const traits=Array.from(new Set([...(prior?.traits||[]),...(fresh.traits||[])])).slice(0,6);
  const mutations=deriveSoulMutations(weights,prior?.mutations||[]);
  const quality=potential>=4.7?"Legendary":potential>=4?"Epic":potential>=3?"Rare":potential>=2?"Common":"Faint";
  return {...prior,...fresh,quality,potential,traits,mutations,lineage:lineageFromWeights(weights,prior?.lineage||"raw"),lineageWeights:weights};
}
function collectSoulRecords(p,costs){
  const used=[];
  for(const [kind,amount] of Object.entries(costs||{})){
    p.souls[kind]=(p.souls[kind]||0)-amount;
    for(let i=0;i<amount;i++){
      let at=-1;for(let j=p.soulRecords.length-1;j>=0;j--)if(p.soulRecords[j].kind===kind){at=j;break;}
      if(at>=0)used.push(p.soulRecords.splice(at,1)[0]);
      else {const q=qualityFor(kind);used.push({kind,quality:q[0],potential:q[1],trait:(TRAITS[kind]||TRAITS.raw)[0],stamp:Date.now()});}
    }
  }
  return used;
}
function canPay(p,mana,costs){if(p.mana<mana)return "Not enough mana.";for(const [k,v] of Object.entries(costs||{}))if((p.souls[k]||0)<v)return `Insufficient ${k} souls: ${p.souls[k]||0}/${v}.`;return null;}
function transaction(p,mana,costs){const error=canPay(p,mana,costs);if(error)return {error};p.mana-=mana;const used=collectSoulRecords(p,costs);return {used,imprint:imprintFromRecords(used),mana,costs:{...costs}};}
function refund(p,tx){p.mana+=tx.mana;for(const [k,v] of Object.entries(tx.costs))p.souls[k]=(p.souls[k]||0)+v;p.soulRecords.push(...tx.used);}
function addSoul(player,kind,amount=1,source="unknown",origin=null,originDimension=null,offlineReceipt=null,skipSiphon=false){
  const requestedAmount=Math.floor(Number(amount));
  // Offline kill queues are capped at 100,000 per soul kind. Reject malformed
  // or out-of-contract amounts before allocating journal entries or mutating a profile.
  if(!SOUL_KEYS.includes(kind)||!Number.isSafeInteger(requestedAmount)||requestedAmount<1||requestedAmount>100000){
    console.warn("[Gravebound] soul reward cancelled: invalid reward amount or soul kind.");
    return false;
  }
  const p=getProfile(player);let profileBefore;
  try{profileBefore=snapshotProfileState(p);}catch{console.warn("[Gravebound] soul reward cancelled: profile snapshot failed.");return false;}
  const active=Number(player.getDynamicProperty("gravebound:siphon_until")||0)>Date.now();
  const rewardCount=requestedAmount*(active&&!skipSiphon?2:1);
  const traits=TRAITS[kind]||TRAITS.raw;const q=qualityFor(kind);
  // The persisted journal is capped at 120. For a batch of 120+ new souls,
  // the final journal contains only this batch, so do not allocate discarded history.
  const recordCount=Math.min(120,rewardCount);
  if(rewardCount>=120)p.soulRecords=[];
  p.souls[kind]=Math.min(Number.MAX_SAFE_INTEGER,(Number(p.souls[kind])||0)+rewardCount);
  p.xp=Math.min(Number.MAX_SAFE_INTEGER,(Number(p.xp)||0)+rewardCount*(kind==="sovereign"?30:kind==="ancient"?16:kind==="void"?14:9));
  for(let i=0;i<recordCount;i++){
    const potential=Math.min(5,Math.max(1,q[1]+(Math.random()<0.2?1:0)));
    p.soulRecords.push({kind,quality:q[0],potential,trait:traits[Math.floor(Math.random()*traits.length)],source:String(source).slice(0,64),stamp:Date.now()});
  }
  while(p.soulRecords.length>120)p.soulRecords.shift();
  if(offlineReceipt&&offlineReceipt.kind===kind&&Number.isSafeInteger(offlineReceipt.total)&&offlineReceipt.total>=0){
    if(!p.offlineKillCreditAck||typeof p.offlineKillCreditAck!=="object"||Array.isArray(p.offlineKillCreditAck))p.offlineKillCreditAck={};
    p.offlineKillCreditAck[kind]=Math.max(0,offlineReceipt.total);
  }
  const saved=updateRank(player,p);
  if(!saved){
    restoreProfileState(p,profileBefore);
    console.warn("[Gravebound] soul reward was not committed; profile state rolled back for safe retry.");
    return false;
  }
  try{
    const effectDim=originDimension||player.dimension;const effectLoc=origin||player.location;
    particle(effectDim,"soul_mote",{x:effectLoc.x,y:effectLoc.y+0.7,z:effectLoc.z});
    particle(effectDim,"grave_rune",{x:effectLoc.x+0.35,y:effectLoc.y+0.8,z:effectLoc.z});
    particle(effectDim,"necrotic_ash",{x:effectLoc.x,y:effectLoc.y+0.35,z:effectLoc.z});
    say(player,`Captured ${rewardCount} ${kind} soul${rewardCount===1?"":"s"}.`);
  }catch(e){console.warn(`[Gravebound] soul reward effects failed after commit: ${e}`);}
  return true;
}
function classifySoul(entity){
  const id=entity.typeId||"";
  if(id.includes("ender_dragon")||id.includes("wither")||id.includes("warden")||id.includes("elder_guardian")||id.includes("abyssal_colossus")||id.includes("grave_seraph"))return "sovereign";
  if(id.includes("enderman")||id.includes("shulker")||id.includes("phantom")||id.includes("void_revenant")||id.includes("hollow_king")||id.includes("eclipse_abomination"))return "void";
  if(id.includes("archlich")||id.includes("plague_hierophant")||id.includes("witch")||id.includes("evoker")||id.includes("blaze")||id.includes("ghast")||id.includes("grave_arcanist")||id.includes("soulweaver"))return "arcane";
  if(id.includes("ancient")||id.includes("guardian")||id.includes("ravager")||id.includes("golem")||id.includes("ashen_revenant")||id.includes("soul_colossus"))return "ancient";
  if(id.includes("skeleton")||id.includes("zombie")||id.includes("pillager")||id.includes("vindicator")||id.includes("crypt_king")||id.includes("grave_knight")||id.includes("death_knight")||id.includes("bone_archer")||id.includes("skeletal_thrall")||id.includes("soul_reaver")||id.includes("crypt_chariot"))return "warrior";
  if(id.includes("crypt_stalker")||id.includes("soul_devourer")||id.includes("dread_cavalier")||id.includes("grave_lancer")||id.startsWith("minecraft:")&&["cow","pig","sheep","wolf","fox","rabbit","horse","goat","camel","llama","bee","spider","creeper"].some(x=>id.includes(x)))return "beast";
  return "raw";
}
function isHostileEntity(e){
  const id=e.typeId||"";
  if(e.hasTag("gb_owned"))return false;
  if(id.startsWith("gravebound:"))return true;
  if(HOSTILES.includes(id))return true;
  if(!id.startsWith("minecraft:"))return false;
  const hostile=["zombie","skeleton","creeper","spider","cave_spider","slime","witch","pillager","vindicator","ravager","guardian","elder_guardian","drowned","husk","stray","phantom","blaze","ghast","magma_cube","hoglin","piglin_brute","enderman","shulker","silverfish","vex","evoker","warden","wither","breeze","bogged","zoglin","zombified_piglin"];
  return hostile.some(x=>id===`minecraft:${x}`);
}
const GRAVEBOUND_DESPAWNABLE_OWNER_TYPES=new Set([
  "gravebound:ashen_revenant","gravebound:crypt_stalker","gravebound:soul_devourer","gravebound:void_revenant"
]);
const GRAVEBOUND_OWNABLE_ENTITY_IDS=new Set([
  "gravebound:skeletal_thrall","gravebound:bone_archer","gravebound:grave_knight","gravebound:wraith",
  "gravebound:crypt_guardian","gravebound:death_knight","gravebound:soul_colossus","gravebound:eclipse_abomination",
  "gravebound:grave_seraph","gravebound:crypt_king","gravebound:hollow_king","gravebound:abyssal_colossus",
  "gravebound:ashen_revenant","gravebound:crypt_stalker","gravebound:soul_devourer","gravebound:void_revenant",
  "gravebound:dread_cavalier","gravebound:grave_lancer","gravebound:grave_arcanist","gravebound:soulweaver",
  "gravebound:soul_reaver","gravebound:crypt_chariot","gravebound:plague_hierophant","gravebound:archlich"
]);
function syncOwnedUnitFollowBehavior(entity,player,command){
  if(!entity||!player||!GRAVEBOUND_OWNABLE_ENTITY_IDS.has(String(entity.typeId||"")))return false;
  try{
    const tameable=entity.getComponent("minecraft:tameable");
    if(!tameable)return false;
    const ownerId=String(player.id);
    if(!tameable.isTamed||String(tameable.tamedToPlayerId||"")!==ownerId){
      if(!tameable.tame(player))return false;
    }
    const shouldFollow=String(command||"follow")==="follow";
    const wasEnabled=entity.getDynamicProperty("gravebound:follow_ai_enabled");
    if(wasEnabled!==shouldFollow){
      entity.triggerEvent(shouldFollow?"gravebound:enable_follow_owner":"gravebound:disable_follow_owner");
      entity.setDynamicProperty("gravebound:follow_ai_enabled",shouldFollow);
    }
    return true;
  }catch{return false;}
}
function findLegionSpawnPosition(player,id){
  const typeId=`gravebound:${id}`,template={typeId},origin=player.location,dimension=player.dimension;
  const width=legionBodyWidth(template),playerClearance=Math.max(2.6,width*0.9+0.65);
  // Keep ordinary summons close to the player. Large bodies receive only
  // the extra clearance their collision width physically requires.
  const rings=[
    Math.max(2.7,playerClearance+0.1),
    Math.max(3.1,playerClearance+0.35),
    Math.max(3.5,playerClearance+0.55)
  ];
  let best=null,bestScore=Infinity;
  for(const radius of rings){
    const count=radius<3.6?16:18;
    for(let i=0;i<count;i++){
      const angle=(Math.PI*2*i/count)+(radius%2?0.11:0);
      const point=findLegionNavigationPoint(dimension,origin.x+Math.cos(angle)*radius,
        origin.z+Math.sin(angle)*radius,origin.y,template);
      if(!point||Math.abs(point.y-origin.y)>1.25)continue;
      const playerGap=Math.hypot(point.x-origin.x,point.z-origin.z);
      if(playerGap<playerClearance)continue;
      let nearest=Infinity,blocked=false;
      try{
        const neighbours=dimension.getEntities({location:point,maxDistance:Math.max(8,width+3)});
        for(const other of neighbours){
          if(!other||other.id===player.id||other.typeId==="minecraft:player")continue;
          const otherType=String(other.typeId||"");
          if(otherType==="minecraft:item"||otherType==="minecraft:xp_orb"||otherType==="minecraft:area_effect_cloud")continue;
          // Summoning is a combat action: nearby hostiles must never veto it.
          if(isHostileEntity(other))continue;
          const gap=distance(point,other.location);
          const otherWidth=legionBodyWidth(other);
          const required=Math.max(1.9,(width+otherWidth)*0.62);
          nearest=Math.min(nearest,gap);
          if(gap<required){blocked=true;break;}
        }
      }catch{blocked=true;}
      if(blocked)continue;
      const score=Math.abs(playerGap-3.2)+Math.abs(point.y-origin.y)*1.8+(Number.isFinite(nearest)?Math.max(0,10-nearest)*0.035:0);
      if(score<bestScore){bestScore=score;best=point;}
    }
    // Prefer the closest open ring; only expand the search when it is crowded.
    if(best&&radius>=rings[1])break;
  }
  return best;
}
function addOwnerData(e,player,key,kind,temporary,boss,imprint){
  e.addTag(ownerTag(player));e.addTag(unitTag(key));e.addTag(temporary?"gb_temporary":boss?"gb_boss":"gb_legion");e.addTag("gb_owned");
  e.setDynamicProperty("gravebound:owner",player.id);e.setDynamicProperty("gravebound:unit_key",key);e.setDynamicProperty("gravebound:unit_type",kind);
  e.setDynamicProperty("gravebound:rank",0);e.setDynamicProperty("gravebound:command","follow");e.setDynamicProperty("gravebound:squad",0);
  e.setDynamicProperty("gravebound:imprint",JSON.stringify(imprint||{quality:"Faint",potential:1,traits:["Faint Echo"]}));
  if(temporary)e.setDynamicProperty("gravebound:temp_until",Date.now()+90000);
  if(boss)e.setDynamicProperty("gravebound:boss_phase",1);
  if(["gravebound:void_revenant","gravebound:soul_devourer"].includes(String(e.typeId||"")))e.triggerEvent("gravebound:make_boss_ally");
  if(GRAVEBOUND_DESPAWNABLE_OWNER_TYPES.has(String(e.typeId||"")))e.triggerEvent("gravebound:enable_owner_persistence");
  if(!syncOwnedUnitFollowBehavior(e,player,"follow"))throw new Error("Could not bind the undead to its summoner for follow navigation.");
}
function spawnUnit(player,id,opts={}){
  const p=getProfile(player);let profileBefore;
  try{profileBefore=snapshotProfileState(p);}catch{say(player,"The Soul Ledger could not be read safely. Summoning was cancelled.");return false;}
  const def=[...SUMMONS,...UNIQUE,...BOSSES].find(x=>x.id===id);if(!def)return false;
  const temp=!!opts.temp,boss=!!opts.boss;
  if(EXOTIC_SUMMONS.has(id)&&!(p.exoticDiscoveries||[]).includes(id)){const encounter=id==="void_revenant"?"the Veilbound Reliquary Curator":id==="soul_devourer"?"the Ashen Soulkeeper at the Soulfall Site":"the Ashen Sepulchre warden";say(player,def.name+" knowledge is sealed. Defeat "+encounter+" with your own strength or your owned legion to learn its binding.");return false;}
  if(temp&&EXOTIC_SUMMONS.has(id)){say(player,"Exotic encounter undead cannot be called as temporary reinforcements.");return false;}
  if(def.rank>p.rank){say(player,`Requires ${RANKS[def.rank].name} rank.`);return false;}
  if(def.ritual>p.ritualTier){say(player,`Requires Ritual Tier ${def.ritual}. Upgrade the Soul Altar.`);return false;}
  const altarRite=UNIQUE.some(x=>x.id===id)||BOSSES.some(x=>x.id===id);
  if(UNIQUE.some(x=>x.id===id)&&!opts.ritual){say(player,"This fusion only answers a full ritual at the Soul Altar.");return false;}
  if(BOSSES.some(x=>x.id===id)&&!boss){say(player,"Boss entities require a boss ritual.");return false;}
  if(altarRite&&!nearbyBlock(player,"gravebound:soul_altar",6)){say(player,"A Soul Altar must be within six blocks to bind a unique undead or ritual boss.");return false;}
  if(temp&&(!SUMMONS.some(x=>x.id===id)||id==="soul_colossus")){say(player,"This unit cannot be summoned as a temporary reinforcement.");return false;}
  const regular=p.units.filter(x=>!x.temp&&!x.boss).length;const bosses=p.units.filter(x=>x.boss).length;const temps=p.units.filter(x=>x.temp).length;
  if(temp&&temps>=4){say(player,"All four reinforcement slots are occupied.");return false;}
  if(boss&&bosses>=1){say(player,"You may bind only one ritual boss at a time.");return false;}
  if(!temp&&!boss&&regular>=20){say(player,"Legion capacity reached: 20 permanent undead.");return false;}
  const discount=Math.min(0.25,(p.schools.bonecraft||0)*0.035);const mana=Math.max(1,Math.round(def.mana*(1-discount)))*(temp?1.6:1);
  const souls=temp?{}:def.souls;
  const requiredCores=temp?0:(def.cores||0),requiredHearts=temp?0:(def.hearts||0);
  if(requiredCores&&countItem(player,"gravebound:soul_core")<requiredCores){say(player,`${def.name} requires ${requiredCores} physical Soul Core catalyst(s). Forge them at the Soul Crucible.`);return false;}
  if(requiredHearts&&countItem(player,"gravebound:eclipse_heart")<requiredHearts){say(player,`${def.name} requires ${requiredHearts} Eclipse Heart trophy/trophies from ritual bosses.`);return false;}
  const tx=transaction(p,Math.ceil(mana),souls);if(tx.error){say(player,tx.error);return false;}
  if(requiredCores&&!takeItem(player,"gravebound:soul_core",requiredCores)){refund(p,tx);saveProfile(player,p);say(player,"Could not secure the Soul Core catalysts; the soul cost was refunded.");return false;}
  if(requiredHearts&&!takeItem(player,"gravebound:eclipse_heart",requiredHearts)){if(requiredCores)give(player,"gravebound:soul_core",requiredCores);refund(p,tx);saveProfile(player,p);say(player,"Could not secure the Eclipse Heart catalysts; all costs were refunded.");return false;}
  let e;const key=keygen();
  try{
    const pos=findLegionSpawnPosition(player,id);
    if(!pos)throw new Error("No safe, unoccupied space nearby. Move into a clearer area and summon again.");
    // Spell-driven temporary summons commit their cooldown after all spawn
    // preflight checks but before the entity can enter the world.
    if(opts.cooldownSpell&&!spellCooldownReady(player,opts.cooldownSpell,true))throw new Error("The spell cooldown could not be secured; the summon was cancelled.");
    e=player.dimension.spawnEntity(`gravebound:${id}`,pos);
    addOwnerData(e,player,key,id,temp,boss,tx.imprint);
    const roster={key,id,boss,temp,rank:0,created:Date.now(),mutations:tx.imprint?.mutations||[]};if(!temp&&!boss)ensureUnitIdentity(e,p,roster);p.units.push(roster);
    if(!p.squads[0].includes(key))p.squads[0].push(key);
    applyImprint(e,tx.imprint,p);
    const awakened=recordSoulMutations(p,e,tx.imprint?.mutations,{});playMutationAwakening(e,awakened);
    if(!saveProfile(player,p))throw new Error("The Soul Ledger could not save the binding.");
    ringFX(player.dimension,pos,opts.ritual?3.0:1.8,opts.ritual?18:12);burstFX(player.dimension,pos,opts.ritual?3:2);soundFX(player.dimension,opts.ritual?"ritual_bind":"spell_impact",pos,opts.ritual?1:0.7,opts.ritual?0.72:1.0);
    say(player,`${def.name} bound. ${temp?`Temporary reinforcement: ${temps+1}/4.`:boss?"Ritual boss bound.":`Legion strength: ${regular+1}/20.`}`);
    return true;
  }catch(err){
    try{e?.remove();}catch{}
    if(requiredCores)give(player,"gravebound:soul_core",requiredCores);
    if(requiredHearts)give(player,"gravebound:eclipse_heart",requiredHearts);
    restoreProfileState(p,profileBefore);saveProfile(player,p);
    say(player,`Summoning failed and its cost was refunded: ${String(err).slice(0,120)}`);return false;
  }
}
function applyImprint(e,imprint,p){
  // Imprint effects use a long lease and are refreshed while the bound entity is loaded.
  // This makes soul traits persistent without reapplying effects every two-second legion tick.
  const traits=imprint?.traits||[];const potential=Number(imprint?.potential)||1;const duration=4800;
  const lineage=BLOODLINES[imprint?.lineage]?imprint.lineage:"raw";
  try{e.setDynamicProperty("gravebound:lineage",lineage);}catch{}
  if(lineage==="beast")e.addEffect("speed",duration,{amplifier:0,showParticles:false});
  else if(lineage==="warrior")e.addEffect("resistance",duration,{amplifier:0,showParticles:false});
  else if(lineage==="arcane")e.addEffect("regeneration",duration,{amplifier:0,showParticles:false});
  else if(lineage==="ancient")e.addEffect("health_boost",duration,{amplifier:0,showParticles:false});
  else if(lineage==="sovereign"){e.addEffect("strength",duration,{amplifier:1,showParticles:false});e.addEffect("resistance",duration,{amplifier:1,showParticles:false});}
  else if(lineage==="void"){e.addEffect("slow_falling",duration,{amplifier:0,showParticles:false});e.addEffect("night_vision",duration,{amplifier:0,showParticles:false});}
  else if(lineage==="refined")e.addEffect("regeneration",duration,{amplifier:1,showParticles:false});
  else e.addEffect("absorption",duration,{amplifier:0,showParticles:false});
  if(traits.some(t=>["Feral Instinct","Predator's Patience","Night Hunger"].includes(t)))e.addEffect("speed",duration,{amplifier:traits.includes("Predator's Patience")?2:1,showParticles:false});
  if(traits.includes("Keen Senses")||traits.includes("Veil Sight")||traits.includes("Night Hunger"))e.addEffect("night_vision",duration,{amplifier:0,showParticles:false});
  if(traits.some(t=>["Iron Will","Stone Resolve","Sovereign Resolve","Unbroken Will","Vanguard's Oath","Harmonic Core"].includes(t)))e.addEffect("resistance",duration,{amplifier:traits.includes("Unbroken Will")||traits.includes("Sovereign Resolve")?2:1,showParticles:false});
  if(traits.some(t=>["Battle Memory","Vanguard's Oath","Dominion","Spell Hunger"].includes(t)))e.addEffect("strength",duration,{amplifier:traits.includes("Dominion")||traits.includes("Spell Hunger")?2:0,showParticles:false});
  if(traits.some(t=>["Arcane Echo","Harmonic Core","Transmuted"].includes(t)))e.addEffect("regeneration",duration,{amplifier:traits.includes("Harmonic Core")||traits.includes("Transmuted")?1:0,showParticles:false});
  if(traits.includes("Abyss-Touched"))e.addEffect("fire_resistance",duration,{amplifier:0,showParticles:false});
  if(traits.includes("Unquiet"))e.addEffect("slow_falling",duration,{amplifier:0,showParticles:false});
  if(traits.includes("Grave Wisdom")||traits.includes("Unshaped Memory"))e.addEffect("absorption",duration,{amplifier:traits.includes("Grave Wisdom")?1:0,showParticles:false});
  if(traits.includes("Ancient Memory"))e.addEffect("health_boost",duration,{amplifier:0,showParticles:false});
  if(traits.includes("Faint Echo"))e.addEffect("regeneration",duration,{amplifier:0,showParticles:false});
  if(traits.includes("Feral Ascendance")||traits.includes("Predatory Memory")){e.addEffect("speed",duration,{amplifier:2,showParticles:false});e.addEffect("strength",duration,{amplifier:0,showParticles:false});}
  if(traits.includes("Graveplate")){e.addEffect("resistance",duration,{amplifier:2,showParticles:false});e.addEffect("health_boost",duration,{amplifier:1,showParticles:false});}
  if(traits.includes("Soul Conduit")){e.addEffect("regeneration",duration,{amplifier:1,showParticles:false});e.addEffect("night_vision",duration,{amplifier:0,showParticles:false});}
  if(traits.includes("Sovereign Mantle")){e.addEffect("health_boost",duration,{amplifier:2,showParticles:false});e.addEffect("resistance",duration,{amplifier:2,showParticles:false});e.addEffect("strength",duration,{amplifier:1,showParticles:false});e.addEffect("absorption",duration,{amplifier:2,showParticles:false});}
  const mutations=Array.isArray(imprint?.mutations)?imprint.mutations:[];
  if(mutations.includes("gravefire")){e.addEffect("fire_resistance",duration,{amplifier:0,showParticles:false});e.addEffect("strength",duration,{amplifier:1,showParticles:false});}
  if(mutations.includes("feral_blood")){e.addEffect("speed",duration,{amplifier:2,showParticles:false});e.addEffect("strength",duration,{amplifier:0,showParticles:false});}
  if(mutations.includes("cryptsteel")){e.addEffect("resistance",duration,{amplifier:2,showParticles:false});e.addEffect("health_boost",duration,{amplifier:1,showParticles:false});}
  if(mutations.includes("voidglass")){e.addEffect("slow_falling",duration,{amplifier:0,showParticles:false});e.addEffect("night_vision",duration,{amplifier:0,showParticles:false});e.addEffect("resistance",duration,{amplifier:0,showParticles:false});}
  if(mutations.includes("sovereign_heart")){e.addEffect("health_boost",duration,{amplifier:2,showParticles:false});e.addEffect("regeneration",duration,{amplifier:1,showParticles:false});e.addEffect("resistance",duration,{amplifier:1,showParticles:false});}
  if(mutations.includes("wraithsong")){e.addEffect("speed",duration,{amplifier:1,showParticles:false});e.addEffect("slow_falling",duration,{amplifier:0,showParticles:false});e.addEffect("night_vision",duration,{amplifier:0,showParticles:false});}
  if(mutations.includes("soulweft")){e.addEffect("regeneration",duration,{amplifier:2,showParticles:false});e.addEffect("absorption",duration,{amplifier:1,showParticles:false});}
  if(mutations.includes("hollow_crown")){e.addEffect("resistance",duration,{amplifier:2,showParticles:false});e.addEffect("strength",duration,{amplifier:1,showParticles:false});e.addEffect("night_vision",duration,{amplifier:0,showParticles:false});}
  if(potential>=4.5){e.addEffect("resistance",duration,{amplifier:1,showParticles:false});e.addEffect("strength",duration,{amplifier:0,showParticles:false});}
  if((p.schools.wraithcraft||0)>0&&["wraith","void_revenant","grave_seraph","hollow_king"].includes(e.typeId.split(":").pop()))e.addEffect("speed",duration,{amplifier:Math.min(3,p.schools.wraithcraft-1),showParticles:false});
  try{e.setDynamicProperty("gravebound:imprint_quality",String(imprint?.quality||"Faint"));e.setDynamicProperty("gravebound:imprint_refresh_at",world.getAbsoluteTime()+1200);}catch{}
}
function maxRefinementBatch(p){
  const raw=Math.max(0,Math.floor(Number(p?.souls?.raw)||0));
  const arcane=Math.max(0,Math.floor(Number(p?.souls?.arcane)||0));
  const mana=Math.max(0,Math.floor(Number(p?.mana)||0));
  return Math.max(0,Math.min(64,Math.floor(raw/3),arcane,Math.floor(mana/20)));
}
function refineSouls(player,amount=1){
  const batch=Math.max(1,Math.min(64,Math.floor(Number(amount)||1)));
  const p=getProfile(player),costs={raw:3*batch,arcane:batch},tx=transaction(p,20*batch,costs);
  if(tx.error){say(player,tx.error);return false;}
  const previous=Number(p.souls.refined)||0,oldRecords=p.soulRecords.slice();
  p.souls.refined=previous+batch;
  for(let i=0;i<batch;i++)p.soulRecords.push({kind:"refined",quality:"Refined",potential:4,trait:"Transmuted",stamp:Date.now()});
  if(!saveProfile(player,p)){
    p.souls.refined=previous;p.soulRecords=oldRecords;refund(p,tx);
    say(player,"The Soul Ledger could not save the refinement. All ingredients were restored; try again.");
    return false;
  }
  say(player,`Refined ${3*batch} Raw + ${batch} Arcane into ${batch} Refined Soul${batch===1?"":"s"}. The results are recorded in your ledger.`);
  return true;
}
function forgeSoulCore(player){
  const p=getProfile(player),tx=transaction(p,60,{beast:4,warrior:4,arcane:2});
  if(tx.error){say(player,tx.error);return false;}
  p.craftedCores=Math.max(0,Number(p.craftedCores)||0)+1;
  // Commit the soul debit before creating the physical item. A failed ledger
  // write must never mint a free Soul Core.
  if(!saveProfile(player,p)){
    p.craftedCores=Math.max(0,p.craftedCores-1);refund(p,tx);saveProfile(player,p);
    say(player,"Soul Core forging was cancelled because the Soul Ledger could not save. All costs were restored.");
    return false;
  }
  if(!give(player,"gravebound:soul_core",1)){
    p.craftedCores=Math.max(0,p.craftedCores-1);refund(p,tx);saveProfile(player,p);
    say(player,"The Soul Core could not be delivered; all costs were restored.");
    return false;
  }
  say(player,"Soul Core forged. This is a physical crafting catalyst; the Soul Ledger remains authoritative.");
  return true;
}
function unitEvolutionStage(entity){
  try{return Math.max(0,Math.min(3,Number(entity.getDynamicProperty("gravebound:unit_evolution_stage")||0)));}catch{return 0;}
}
function unitEvolutionPath(entity){
  try{const id=String(entity.getDynamicProperty("gravebound:unit_evolution_path")||"");return PERSONAL_EVOLUTION_PATHS.find(x=>x.id===id)||null;}catch{return null;}
}
const PERSONAL_EVOLUTION_VISUAL_MARKS={
  reaver:{style:"corrupted",ascendant:3,exalted:6},
  bastion:{style:"royal",ascendant:2,exalted:5},
  soulweaver:{style:"spectral",ascendant:1,exalted:4}
};
function personalEvolutionVisualMark(stage,path){
  if(stage<2||!path)return 0;
  const v=PERSONAL_EVOLUTION_VISUAL_MARKS[path.id];return v?(stage>=3?v.exalted:v.ascendant):0;
}
function personalEvolutionVisualEvent(mark){
  for(const v of Object.values(PERSONAL_EVOLUTION_VISUAL_MARKS)){
    if(mark===v.ascendant)return `gravebound:set_visual_${v.style}_ascendant`;
    if(mark===v.exalted)return `gravebound:set_visual_${v.style}_exalted`;
  }
  return "gravebound:visual_standard";
}
function syncPersonalEvolutionAppearance(entity){
  try{
    if(!entity||!entity.isValid||entity.hasTag("gb_temporary")||entity.hasTag("gb_boss"))return false;
    const stage=unitEvolutionStage(entity),path=unitEvolutionPath(entity),mark=personalEvolutionVisualMark(stage,path);
    const stored=Number(entity.getDynamicProperty("gravebound:visual_evolution_mark")??-1);
    const now=world.getAbsoluteTime(),next=Number(entity.getDynamicProperty("gravebound:visual_evolution_sync_next")||0);
    if(stored===mark&&now<next)return true;
    let current=0;try{current=Number(entity.getComponent("minecraft:mark_variant")?.value??0);}catch{}
    if(current!==mark)entity.triggerEvent(personalEvolutionVisualEvent(mark));
    entity.setDynamicProperty("gravebound:visual_evolution_mark",mark);
    entity.setDynamicProperty("gravebound:visual_evolution_sync_next",now+200);
    return true;
  }catch(e){
    try{entity.setDynamicProperty("gravebound:visual_evolution_sync_next",world.getAbsoluteTime()+200);}catch{}
    console.warn(`[Gravebound] personal appearance sync failed: ${e}`);return false;
  }
}
function readUnitEvolutionHistory(entity){
  try{const raw=entity.getDynamicProperty("gravebound:unit_evolution_history");const data=typeof raw==="string"?JSON.parse(raw):[];return Array.isArray(data)?data.slice(-4):[];}catch{return [];}
}
function personalEvolutionEligibility(entity,nextStage){
  const req=PERSONAL_EVOLUTION_STAGES.find(x=>x.stage===nextStage);if(!req)return {ready:false,missing:["No further personal evolution is available."],req:null};
  const xp=Math.max(0,Number(entity.getDynamicProperty("gravebound:unit_xp")||0));
  const kills=Math.max(0,Number(entity.getDynamicProperty("gravebound:unit_kills")||0));
  const battles=Math.max(0,Number(entity.getDynamicProperty("gravebound:unit_battles")||0));
  const missing=[];if(xp<req.xp)missing.push(`${req.xp-xp} more service XP`);if(kills<req.kills)missing.push(`${req.kills-kills} more kills`);if(battles<req.battles)missing.push(`${req.battles-battles} more engagements`);
  return {ready:missing.length===0,missing,req,xp,kills,battles};
}
function personalEvolutionCost(nextStage,path){
  const mana=PERSONAL_EVOLUTION_MANA[nextStage]||0;
  const souls=nextStage===1?{raw:3,warrior:2}:nextStage===2?{...(path?.ascendantCost||{})}:{...(path?.exaltedCost||{})};
  if(nextStage===3)souls.ancient=(souls.ancient||0)+4;
  return {mana,souls};
}
function personalEvolutionCostText(cost){return `${cost.mana} mana • ${soulCostText(cost.souls)}`;}
function playPersonalEvolutionAwakening(entity,stage,path){
  try{
    const pos={x:entity.location.x,y:entity.location.y+0.8,z:entity.location.z};
    ringFX(entity.dimension,entity.location,stage===3?5.8:stage===2?4.4:3.0,stage===3?34:stage===2?26:18);
    burstFX(entity.dimension,pos,stage===3?6:stage===2?4:2);
    particle(entity.dimension,stage===1?"grave_rune":(path?.fx||"soul_mote"),{x:pos.x,y:pos.y+0.35,z:pos.z});
    if(stage===3){particle(entity.dimension,"lich_crown",{x:pos.x,y:pos.y+0.8,z:pos.z});particle(entity.dimension,"soul_burst",pos);}
    if(path?.id==="reaver")particle(entity.dimension,"blood_hex",pos);
    else if(path?.id==="bastion")particle(entity.dimension,"bone_ward",pos);
    else if(path?.id==="soulweaver")particle(entity.dimension,"soulstorm_vortex",{x:pos.x,y:pos.y+0.6,z:pos.z});
    soundFX(entity.dimension,"ritual_bind",entity.location,1,stage===3?0.55:stage===2?0.78:1.0);
  }catch{}
}
function evolvePersonalUnit(player,entity,nextStage,pathId=null){
  const profile=getProfile(player);
  try{if(!entity||!entity.isValid)throw new Error("The selected undead is no longer loaded.");}catch(err){say(player,String(err).slice(0,100));return false;}
  if(entity.getDynamicProperty("gravebound:owner")!==player.id||!isPermanentLegionEntity(entity)){say(player,"Only your permanent, individually bound legion undead can undergo personal evolution.");return false;}
  if(distance(entity.location,player.location)>16){say(player,"Bring the selected undead within 16 blocks of the Bone Forge or Soul Crucible.");return false;}
  const current=unitEvolutionStage(entity);if(nextStage!==current+1||nextStage<1||nextStage>3){say(player,"That personal evolution stage is no longer available. Refresh the Unit Forge.");return false;}
  const eligibility=personalEvolutionEligibility(entity,nextStage);if(!eligibility.ready){say(player,`This soul is not ready: ${eligibility.missing.join(" • ")}.`);return false;}
  const existingPath=unitEvolutionPath(entity);let path=existingPath;
  if(nextStage===2){path=PERSONAL_EVOLUTION_PATHS.find(x=>x.id===pathId)||null;if(!path){say(player,"Choose one permanent personal legacy before Ascendant evolution.");return false;}}
  else if(nextStage===3&&!path){say(player,"This soul has no recorded legacy. Its Ascendant rite must be completed first.");return false;}
  const cost=personalEvolutionCost(nextStage,path),tx=transaction(profile,cost.mana,cost.souls);if(tx.error){say(player,tx.error);return false;}
  const oldStage=entity.getDynamicProperty("gravebound:unit_evolution_stage"),oldPath=entity.getDynamicProperty("gravebound:unit_evolution_path"),oldHistory=entity.getDynamicProperty("gravebound:unit_evolution_history");
  const key=String(entity.getDynamicProperty("gravebound:unit_key")||""),name=String(entity.getDynamicProperty("gravebound:unit_name")||entity.typeId.split(":").pop());
  const history=readUnitEvolutionHistory(entity);
  const entry={stage:nextStage,name:PERSONAL_EVOLUTION_STAGES[nextStage-1].name,path:path?.id||"",stamp:Date.now(),xp:eligibility.xp,kills:eligibility.kills,battles:eligibility.battles,mana:cost.mana,souls:{...cost.souls}};
  try{
    entity.setDynamicProperty("gravebound:unit_evolution_stage",nextStage);
    if(path)entity.setDynamicProperty("gravebound:unit_evolution_path",path.id);
    history.push(entry);entity.setDynamicProperty("gravebound:unit_evolution_history",JSON.stringify(history.slice(-4)));
    const record=profile.units.find(x=>x.key===key);if(record){record.evolutionStage=nextStage;record.evolutionPath=path?.id||"";}
    if(!Array.isArray(profile.unitEvolutionChronicle))profile.unitEvolutionChronicle=[];
    profile.unitEvolutionChronicle.push({key,name,species:entity.typeId,stage:nextStage,path:path?.id||"",stamp:entry.stamp,xp:entry.xp,kills:entry.kills,battles:entry.battles,mana:entry.mana,souls:{...entry.souls}});
    profile.unitEvolutionChronicle=profile.unitEvolutionChronicle.slice(-40);
    if(!saveProfile(player,profile))throw new Error("The Soul Ledger could not be saved.");
    if(!syncPersonalEvolutionAppearance(entity))throw new Error("The evolved armour could not be applied; the rite has been reversed.");
    playPersonalEvolutionAwakening(entity,nextStage,path);
    say(player,`${name} has become ${PERSONAL_EVOLUTION_STAGES[nextStage-1].name}${path?` — ${path.title}`:""}. Its personal evolution is permanently recorded in the Soul Ledger.`);
    return true;
  }catch(err){
    try{entity.setDynamicProperty("gravebound:unit_evolution_stage",oldStage===undefined?0:oldStage);entity.setDynamicProperty("gravebound:unit_evolution_path",oldPath===undefined?"":oldPath);entity.setDynamicProperty("gravebound:unit_evolution_history",oldHistory===undefined?"[]":oldHistory);}catch{}
    try{syncPersonalEvolutionAppearance(entity);}catch{}
    const record=profile.units.find(x=>x.key===key);if(record){record.evolutionStage=current;record.evolutionPath=existingPath?.id||"";}
    profile.unitEvolutionChronicle=(profile.unitEvolutionChronicle||[]).filter(x=>!(x.key===key&&Number(x.stamp)===entry.stamp));
    refund(profile,tx);saveProfile(player,profile);say(player,`Personal evolution failed; resources were refunded. ${String(err).slice(0,100)}`);return false;
  }
}
function applyPersonalEvolutionPassives(entity,now){
  try{
    const stage=unitEvolutionStage(entity);if(stage<=0||entity.hasTag("gb_temporary")||entity.hasTag("gb_boss"))return;
    const path=unitEvolutionPath(entity);if(!path)return;
    // A personal legacy should be recognisable at a glance, not only in a dossier.
    // These restrained signatures use existing authored particles and a per-unit cooldown.
    if(stage>=2&&now>=Number(entity.getDynamicProperty("gravebound:unit_evolution_visual_next")||0)){
      const pos={x:entity.location.x,y:entity.location.y+0.95,z:entity.location.z};
      const signature=path.id==="reaver"?"blood_hex":path.id==="bastion"?"bone_ward":"soul_mote";
      particle(entity.dimension,signature,pos);
      if(stage>=3){
        const crest=path.id==="reaver"?"wraith_afterimage":path.id==="bastion"?"grave_sigil":"soul_arc";
        particle(entity.dimension,crest,{x:pos.x,y:pos.y+0.35,z:pos.z});
      }
      entity.setDynamicProperty("gravebound:unit_evolution_visual_next",now+(stage>=3?120:160));
    }
    if(now<Number(entity.getDynamicProperty("gravebound:unit_evolution_last_pulse")||0))return;
    entity.setDynamicProperty("gravebound:unit_evolution_last_pulse",now+40);
    if(path.id==="reaver"){
      entity.addEffect("strength",65,{amplifier:stage>=3?1:0,showParticles:false});
      if(stage>=3)entity.addEffect("speed",65,{amplifier:1,showParticles:false});
    }else if(path.id==="bastion"){
      entity.addEffect("resistance",65,{amplifier:stage>=3?1:0,showParticles:false});
      if(stage>=3)entity.addEffect("regeneration",65,{amplifier:0,showParticles:false});
    }else if(path.id==="soulweaver"){
      const next=Number(entity.getDynamicProperty("gravebound:unit_evolution_next_support")||0);if(now<next)return;
      const members=alliesNear(entity,stage>=3?10:7).map(a=>({entity:a,ratio:legionHealthRatio(a)})).filter(x=>x.ratio<0.92).sort((a,b)=>a.ratio-b.ratio).slice(0,stage>=3?2:1);
      for(const member of members)member.entity.addEffect("regeneration",stage>=3?70:55,{amplifier:stage>=3?1:0,showParticles:false});
      if(members.length)entity.setDynamicProperty("gravebound:unit_evolution_next_support",now+(stage>=3?80:100));
    }
  }catch(e){console.warn(`[Gravebound] personal evolution pulse: ${e}`);}
}
function personalEvolutionSummary(entity){
  const stage=unitEvolutionStage(entity),path=unitEvolutionPath(entity);
  return `${PERSONAL_EVOLUTION_STAGES[stage-1]?.name||"Unawakened"}${path?` • ${path.name} • ${path.visual} Form`:" • Standard Form"}`;
}
function openPersonalEvolutionRite(player,entity){
  try{if(!entity||!entity.isValid)throw new Error("The selected undead is no longer loaded.");}catch(err){say(player,String(err));return openEvolution(player);}
  const stage=unitEvolutionStage(entity),next=stage+1,path=unitEvolutionPath(entity),name=String(entity.getDynamicProperty("gravebound:unit_name")||entity.typeId.split(":").pop());
  if(stage>=3){say(player,`${name} has already reached Exalted personal evolution.`);return openEvolutionHub(player,entity);}
  const eligibility=personalEvolutionEligibility(entity,next),cost=personalEvolutionCost(next,path);
  const xp=Number(entity.getDynamicProperty("gravebound:unit_xp")||0),kills=Number(entity.getDynamicProperty("gravebound:unit_kills")||0),battles=Number(entity.getDynamicProperty("gravebound:unit_battles")||0);
  const riteCost=next===2?"90 mana • soul cost depends on the selected legacy (shown with each path)":personalEvolutionCostText(cost);
  const body=`${name}\n${personalEvolutionSummary(entity)}\n\n§fPERSONAL SERVICE§r\nService XP: ${xp}/${eligibility.req.xp}\nKills: ${kills}/${eligibility.req.kills}\nEngagements: ${battles}/${eligibility.req.battles}\n\n§fNEXT AWAKENING§r\n${eligibility.req.name}: ${eligibility.req.desc}\nRequirements: ${eligibility.missing.length?eligibility.missing.join(" • "):"§aAll service requirements met§r"}\nRite cost: ${riteCost}\n\n§8This evolution is separate from Base/Elite/Champion/Legendary ascension. It does not replace the unit's doctrine, imprint, learned instincts, squad or player-issued command. The legacy choice is permanent.§r`;
  if(next===2){
    const labels=PERSONAL_EVOLUTION_PATHS.map(x=>`${x.name}\n§7${x.description}\n§bVisual form: ${x.visual} Ascendant → Exalted§r\n§d${x.ascendant} • ${x.exalted}§r\n§8Ascendant cost: ${personalEvolutionCostText({mana:cost.mana,souls:x.ascendantCost})}§r`);labels.push("Back to Unit Forge");
    openForm(player,"UNIT FORGE — CHOOSE A PERSONAL LEGACY",body,labels,i=>{if(i===labels.length-1)return openEvolutionHub(player,entity);evolvePersonalUnit(player,entity,2,PERSONAL_EVOLUTION_PATHS[i].id);},["textures/items/bone_blade","textures/items/grave_helm","textures/items/soul_staff",DOSSIER_ICONS.back]);
  }else{
    openForm(player,"UNIT FORGE — PERSONAL EVOLUTION",body,[`Perform ${eligibility.req.name} Rite`,`Back to Unit Forge`],i=>{if(i===1)return openEvolutionHub(player,entity);if(!eligibility.ready){say(player,`This soul is not ready: ${eligibility.missing.join(" • ")}.`);return;}evolvePersonalUnit(player,entity,next,path?.id||null);},["textures/items/soul_core",DOSSIER_ICONS.back]);
  }
}
function openEvolutionHub(player,entity){
  const rank=graveboundBattleRank(entity),stage=unitEvolutionStage(entity),name=String(entity.getDynamicProperty("gravebound:unit_name")||entity.typeId.split(":").pop());
  const body=`${name}\nPhysical ascension: ${boneGuardStageSummary(entity)||["Common","Advanced","Elite","Champion","Legendary"][rank]}\nPersonal evolution: ${personalEvolutionSummary(entity)}\n\nChoose which independent progression to inspect. Physical ascension changes rank, form and doctrine. Personal evolution records the unit's own service-earned legacy and unlocks a specialised passive. Neither resets the other.`;
  openForm(player,"BONE FORGE — UNIT PROGRESSION",body,["Physical Ascension (Common → Legendary)",`Personal Evolution (${stage>=3?"Exalted":"Awakened → Exalted"})`,"Inspect Unit Dossier","Back to Unit Selection"],i=>{
    if(i===0)evolveUnit(player,entity);else if(i===1)openPersonalEvolutionRite(player,entity);else if(i===2)openDossierUnit(player,entity);else openEvolution(player);
  },["textures/items/soul_core","textures/items/soul_staff",DOSSIER_ICONS.registry,DOSSIER_ICONS.back]);
}
function openPersonalEvolutionChronicle(player){
  const profile=getProfile(player),entries=(profile.unitEvolutionChronicle||[]).slice().reverse();
  if(!entries.length){say(player,"No personal evolution has been recorded yet. Mature permanent undead at the Bone Forge to begin the Individual Evolution System.");return openDossierLegacy(player);}
  const labels=entries.slice(0,30).map((x,i)=>`${i+1}. ${x.name||x.species||"Unknown undead"} • ${PERSONAL_EVOLUTION_STAGES[(Number(x.stage)||1)-1]?.name||"Awakened"}\n§7${PERSONAL_EVOLUTION_PATHS.find(q=>q.id===x.path)?.name||"No legacy selected"} • ${Number(x.kills)||0} kills • ${Number(x.xp)||0} XP§r`);labels.push("Back to Soul Legacy");
  openForm(player,"SOUL LEDGER — EVOLUTION CHRONICLE",`Personal evolution rites recorded: ${entries.length}\nEach rite preserves its unit key, milestone, chosen legacy, service record and consumed soul resources. Fallen units retain their evolution history in the Unit Chronicle.`,labels,i=>{if(i===labels.length-1)return openDossierLegacy(player);const x=entries[i],path=PERSONAL_EVOLUTION_PATHS.find(q=>q.id===x.path);say(player,`${x.name||"Undead"} • ${PERSONAL_EVOLUTION_STAGES[(Number(x.stage)||1)-1]?.name||"Awakened"}${path?` — ${path.name}`:""}\nRite: ${new Date(Number(x.stamp)||Date.now()).toLocaleString()}\nService: ${Number(x.xp)||0} XP, ${Number(x.kills)||0} kills, ${Number(x.battles)||0} engagements\nCost: ${Number(x.mana)||0} mana • ${soulCostText(x.souls||{})}`);});
}
function openAscensionPath(player,e,forEvolution=false){
  const roleKey=legionCombatRole(e);const available=doctrineForRole(roleKey);
  if(!available.length){say(player,"This undead has no recognised ascension discipline.");return;}
  const labels=available.map(x=>`${x.name} — ${x.role}\n§7${x.desc}§r`);labels.push("Back");
  const body=forEvolution
    ? `Your Elite is ready to become a Champion. Its innate combat role is ${roleKey.toUpperCase()}. Choose one of its two compatible doctrines; the choice is permanent. No resources are consumed until the rite succeeds.`
    : `This Champion/Legendary has no recorded doctrine (usually from an older save). Its innate role is ${roleKey.toUpperCase()}. Assign one of its compatible doctrines without paying evolution costs. The choice is permanent.`;
  openForm(player,"CHAMPION ASCENSION — CHOOSE A DOCTRINE",body,labels,i=>{
    if(i===labels.length-1)return openEvolution(player);
    const path=available[i];
    if(forEvolution)evolveUnit(player,e,path.id);else assignAscensionPath(player,e,path.id);
  });
}
function assignAscensionPath(player,e,pathId){
  const path=ASCENSION_PATHS.find(x=>x.id===pathId);if(!path){say(player,"Unknown ascension doctrine.");return;}
  try{if(!e||!e.isValid)throw new Error("The selected undead is no longer loaded.");}catch(err){say(player,String(err).slice(0,100));return;}
  if(e.getDynamicProperty("gravebound:owner")!==player.id||e.hasTag("gb_temporary")||e.hasTag("gb_boss")){say(player,"Only your permanent legion undead can receive an ascension doctrine.");return;}
  if(distance(e.location,player.location)>16){say(player,"Keep the selected Champion within 16 blocks while assigning its doctrine.");return;}
  if(graveboundBattleRank(e)<3){say(player,"A doctrine awakens when an undead reaches Champion.");return;}
  if(path.roleKey!==legionCombatRole(e)){say(player,`The ${path.name} doctrine is incompatible with this undead's ${legionCombatRole(e)} role.`);return;}
  const existing=String(e.getDynamicProperty("gravebound:ascension_path")||"");if(existing){say(player,`This undead is already bound to ${ASCENSION_PATHS.find(x=>x.id===existing)?.name||existing}. Its doctrine cannot be rewritten.`);return;}
  const p=getProfile(player);const prior=e.getDynamicProperty("gravebound:imprint");
  try{
    e.setDynamicProperty("gravebound:ascension_path",path.id);
    const appearanceRank=graveboundLegacyRank(graveboundBattleRank(e));
    applyDoctrineAppearance(e,path.id,appearanceRank);
    const imprint=JSON.parse(prior||"{}");imprint.ascensionPath=path.id;e.setDynamicProperty("gravebound:imprint",JSON.stringify(imprint));
    const rec=p.units.find(x=>x.key===e.getDynamicProperty("gravebound:unit_key"));if(rec)rec.ascensionPath=path.id;
    saveProfile(player,p);
    playDoctrineAwakening(e,path.id,Number(e.getDynamicProperty("gravebound:rank")||2));
    say(player,`${e.typeId.split(":").pop()} has sworn the ${path.name} doctrine. The choice is permanent.`);
  }catch(err){try{e.setDynamicProperty("gravebound:ascension_path",undefined);e.setDynamicProperty("gravebound:imprint",prior);}catch{}say(player,`Doctrine assignment failed: ${String(err).slice(0,100)}`);}
}
function evolveUnit(player,e,chosenPathId=null){
  const p=getProfile(player);let profileBefore;
  try{profileBefore=snapshotProfileState(p);}catch{say(player,"The Soul Ledger could not be read safely. Evolution was cancelled.");return false;}
  try{if(!e||!e.isValid)throw new Error("The selected undead is no longer loaded.");}catch(err){say(player,String(err).slice(0,100));return;}
  if(e.getDynamicProperty("gravebound:owner")!==player.id){say(player,"That undead is not bound to your legion.");return;}
  if(e.hasTag("gb_temporary")||e.hasTag("gb_boss")){say(player,"Temporary reinforcements and ritual bosses cannot be evolved through the Legion Forge.");return;}
  if(distance(e.location,player.location)>16){say(player,"Bring the selected undead within 16 blocks of the Soul Crucible.");return;}
  const oldBattleValue=e.getDynamicProperty("gravebound:battle_rank"),oldLegacyRank=Math.max(0,Math.min(3,Number(e.getDynamicProperty("gravebound:rank")||0)));
  const old=graveboundBattleRank(e),existingPath=String(e.getDynamicProperty("gravebound:ascension_path")||"");
  if(old>=3&&!existingPath){openAscensionPath(player,e,false);return;}
  if(old>=4){say(player,"This undead is already Legendary.");return;}
  if(old===2&&!chosenPathId){openAscensionPath(player,e,true);return;}
  const chosenPath=old===2?ASCENSION_PATHS.find(x=>x.id===chosenPathId):null;
  if(old===2&&!chosenPath){say(player,"Choose a valid Champion doctrine before performing this ascension.");return;}
  if(old===2&&chosenPath.roleKey!==legionCombatRole(e)){say(player,"That doctrine does not match this undead's innate combat role. Choose one of its compatible specialisations.");return;}
  const costs=[{mana:45,souls:{warrior:3,raw:2}},{mana:70,souls:{warrior:4,raw:3}},{mana:110,souls:{warrior:7,ancient:4}},{mana:190,souls:{ancient:9,sovereign:2,void:3}}];
  const c=costs[old];if(!c){say(player,"This undead has an invalid battle-evolution stage.");return;}
  const tx=transaction(p,c.mana,c.souls);if(tx.error){say(player,tx.error);return;}
  const oldImprint=e.getDynamicProperty("gravebound:imprint"),oldPath=e.getDynamicProperty("gravebound:ascension_path");
  try{
    const next=old+1,prior=JSON.parse(oldImprint||"{}"),combined=mergeImprint(prior,tx.used);combined.evolutionStage=next;
    if(next===3){combined.ascensionPath=chosenPath.id;e.setDynamicProperty("gravebound:ascension_path",chosenPath.id);}
    const mapped=setGraveboundBattleRank(e,next);e.setDynamicProperty("gravebound:imprint",JSON.stringify(combined));applyImprint(e,combined,p);
    if(next>=3)applyDoctrineAppearance(e,String(e.getDynamicProperty("gravebound:ascension_path")||""),mapped.legacyRank);
    const rec=p.units.find(x=>x.key===e.getDynamicProperty("gravebound:unit_key"));
    if(rec){rec.rank=mapped.legacyRank;rec.battleRank=next;if(next===3)rec.ascensionPath=chosenPath.id;rec.mutations=combined.mutations||[];}
    const awakened=recordSoulMutations(p,e,combined.mutations,prior);
    if(!saveProfile(player,p))throw new Error("The Soul Ledger could not save this ascension.");
    ringFX(e.dimension,e.location,2.3+next*0.35,14+next*2);burstFX(e.dimension,e.location,3);soundFX(e.dimension,"ritual_bind",e.location,1,0.78-next*0.06);playMutationAwakening(e,awakened);
    if(next>=3)playDoctrineAwakening(e,String(e.getDynamicProperty("gravebound:ascension_path")||""),mapped.legacyRank);
    const names=["Common","Advanced","Elite","Champion","Legendary"];
    const doctrine=next>=3?` Doctrine: ${ASCENSION_PATHS.find(x=>x.id===String(e.getDynamicProperty("gravebound:ascension_path")))?.name||"Unbound"}.`:"";
    const mutationText=awakened.length?` New soul mutation: ${mutationNames(awakened).join(", ")}.`:"";
    say(player,`${e.typeId.split(":").pop()} evolved to ${names[next]}. Its soul imprint was reforged from the sacrificed traits.${doctrine}${mutationText}`);
  }catch(err){
    try{
      e.setDynamicProperty("gravebound:imprint",oldImprint);e.setDynamicProperty("gravebound:rank",oldLegacyRank);
      if(oldBattleValue===undefined)e.setDynamicProperty("gravebound:battle_rank",undefined);else e.setDynamicProperty("gravebound:battle_rank",oldBattleValue);
      if(oldPath===undefined)e.setDynamicProperty("gravebound:ascension_path",undefined);else e.setDynamicProperty("gravebound:ascension_path",oldPath);
      if(e.typeId==="gravebound:skeletal_thrall"){const names=["common","advanced","elite","champion","legendary"];e.triggerEvent("gravebound:bone_guard_stage_"+names[old]);e.setDynamicProperty("gravebound:bone_guard_visual_stage",old);}
    }catch{}
    try{applyImprint(e,JSON.parse(oldImprint||"{}"),p);}catch{}
    restoreProfileState(p,profileBefore);saveProfile(player,p);say(player,`Evolution failed; resources refunded. ${String(err).slice(0,100)}`);
  }
}
function evolveNearest(player){
  const units=ownedUnits(player).filter(e=>!e.hasTag("gb_temporary")&&!e.hasTag("gb_boss"));
  units.sort((a,b)=>distance(a.location,player.location)-distance(b.location,player.location));
  const e=units[0];if(!e||distance(e.location,player.location)>16){say(player,"No permanent legion unit is close enough to evolve.");return;}
  evolveUnit(player,e);
}
function openEvolution(player){
  const units=ownedUnits(player).filter(e=>!e.hasTag("gb_temporary")&&!e.hasTag("gb_boss"));
  if(!units.length){say(player,"Your loaded legion has no permanent undead to evolve.");return;}
  units.sort((a,b)=>distance(a.location,player.location)-distance(b.location,player.location));
  const labels=units.slice(0,20).map(e=>{
    const tier=["Common","Advanced","Elite","Champion","Legendary"][graveboundBattleRank(e)];
    const resonance=String(e.getDynamicProperty("gravebound:resonance")||"Unfused");
    const path=ASCENSION_PATHS.find(x=>x.id===String(e.getDynamicProperty("gravebound:ascension_path")||""));
    return `${e.typeId.split(":").pop()} • ${tier} • ${personalEvolutionSummary(e)} • ${lineageName(String(e.getDynamicProperty("gravebound:lineage")||"raw"))} Bloodline • ${path?path.name:"Doctrine unbound"} • ${resonance} • ${mutationSummary(e)} • ${Math.floor(distance(e.location,player.location))} blocks`;
  });labels.push("Back to Legion Command");
  openForm(player,"LEGION FORGE — SELECT AN UNDEAD",`Select a permanent undead to inspect its physical ascension or personal evolution. Keep it within 16 blocks of you while a rite is performed. Only loaded permanent units are listed.`,labels,i=>{
    if(i===labels.length-1)return openCommands(player);
    const e=units[i];openEvolutionHub(player,e);
  });
}
const DOSSIER_ICONS = {
  profile:"textures/items/lich_crown",
  legion:"textures/items/warrior_soul",
  vault:"textures/items/sovereign_soul",
  mastery:"textures/items/arcane_soul",
  rituals:"textures/items/soul_crucible",
  spells:"textures/items/soul_staff",
  lichdom:"textures/items/lich_crown",
  admin:"textures/items/architects_sigil",
  identity:"textures/items/lich_crown",
  registry:"textures/items/warrior_soul",
  legacy:"textures/items/ancient_soul",
  deeds:"textures/items/grave_key",
  epithet:"textures/items/lich_crown",
  forge:"textures/items/soul_core",
  back:"textures/items/necromancers_grimoire"
};
// A single presentation layer keeps every native Bedrock form inside the same
// Gravebound visual language.  Explicit per-screen icons still take precedence.
const GRAVEBOUND_UI_SEALS = {
  grimoire:"textures/items/necromancers_grimoire",
  identity:"textures/items/lich_crown",
  legion:"textures/items/warrior_soul",
  vault:"textures/items/sovereign_soul",
  rites:"textures/items/soul_crucible",
  arcana:"textures/items/arcane_soul",
  forge:"textures/items/bone_forge",
  authority:"textures/items/architects_sigil",
  crypt:"textures/items/grave_key"
};
function graveboundMenuTheme(title){
  const t=String(title||"").toLowerCase();
  if(/admin|architect|target decree|authority/.test(t))return {name:"THE VEIL",subtitle:"AUTHORITY • STEWARDSHIP • DECREE",motto:"Power is measured by the oaths it keeps.",icon:GRAVEBOUND_UI_SEALS.authority};
  if(/dossier|profile|identity|epitaph|unit record|deeds/.test(t))return {name:"THE DOSSIER",subtitle:"IDENTITY • ASCENSION • LEGACY",motto:"The Veil remembers every name.",icon:GRAVEBOUND_UI_SEALS.identity};
  if(/legion|squad|general|formation|manoeuvre|orders|command|roster|reinforcement|promote/.test(t))return {name:"THE WAR TABLE",subtitle:"LEGION • COHORTS • BATTLEFIELD ORDERS",motto:"The dead march where their master wills.",icon:GRAVEBOUND_UI_SEALS.legion};
  if(/altar|ritual|crucible|resonance|summon|conjur|rite/.test(t))return {name:"THE RITUAL CHAMBER",subtitle:"SUMMONING • BINDING • SOULCRAFT",motto:"Every rite has a price. Read it before you bind.",icon:GRAVEBOUND_UI_SEALS.rites};
  if(/spell|school|arcana|mastery|magic/.test(t))return {name:"THE ARCANUM",subtitle:"SCHOOLS • SPELLS • FORBIDDEN ARTS",motto:"Knowledge is the first instrument of power.",icon:GRAVEBOUND_UI_SEALS.arcana};
  if(/forge|evolution|evolve|ascension|bone forge/.test(t))return {name:"THE BONE FORGE",subtitle:"EVOLUTION • DOCTRINE • PERSONAL LEGACY",motto:"What survives the rite is never unchanged.",icon:GRAVEBOUND_UI_SEALS.forge};
  if(/soul|vault|ledger|mutation|imprint|bloodline|refin/.test(t))return {name:"THE SOUL VAULT",subtitle:"ESSENCE • IMPRINTS • MEMORY",motto:"No soul is spent without leaving a trace.",icon:GRAVEBOUND_UI_SEALS.vault};
  if(/crypt|grave|trial|structure|spire/.test(t))return {name:"THE SEPULCHRE",subtitle:"CRYPTS • GRAVEWORKS • RELICS",motto:"The ancient places are not empty.",icon:GRAVEBOUND_UI_SEALS.crypt};
  return {name:"THE GRIMOIRE",subtitle:"THE NECROMANCER'S FIELD BOOK",motto:"Written in bone. Bound by the Veil.",icon:GRAVEBOUND_UI_SEALS.grimoire};
}
function graveboundButtonSeal(label,theme){
  const t=String(label||"").toLowerCase();
  if(/back|return|previous|handbook|guide|codex|grimoire/.test(t))return GRAVEBOUND_UI_SEALS.grimoire;
  if(/admin|architect|decree|authority|grant|revoke/.test(t))return GRAVEBOUND_UI_SEALS.authority;
  if(/lich|epithet|identity|profile|rank|ascension|title/.test(t))return GRAVEBOUND_UI_SEALS.identity;
  if(/squad|general|legion|undead|thrall|summon|formation|manoeuvre|orders|roster|reinforcement|promote|target/.test(t))return GRAVEBOUND_UI_SEALS.legion;
  if(/spell|school|arcane|mastery|magic/.test(t))return /spell|staff/.test(t)?"textures/items/soul_staff":GRAVEBOUND_UI_SEALS.arcana;
  if(/ritual|altar|crucible|resonance|bind|refine/.test(t))return /altar/.test(t)?"textures/items/soul_altar":GRAVEBOUND_UI_SEALS.rites;
  if(/forge|evolv|doctrine|mutation|legacy|imprint|strain/.test(t))return /mutation|imprint|strain|legacy/.test(t)?"textures/items/ancient_soul":GRAVEBOUND_UI_SEALS.forge;
  if(/void/.test(t))return "textures/items/void_soul";
  if(/beast/.test(t))return "textures/items/beast_soul";
  if(/warrior|battle|combat|attack/.test(t))return "textures/items/warrior_soul";
  if(/raw soul|raw/.test(t))return "textures/items/raw_soul";
  if(/refined/.test(t))return "textures/items/refined_soul";
  if(/soul|vault|ledger|record/.test(t))return GRAVEBOUND_UI_SEALS.vault;
  if(/crypt|grave|key|relic|structure/.test(t))return GRAVEBOUND_UI_SEALS.crypt;
  return theme.icon;
}
function graveboundMenuTitle(title){
  const value=String(title||"GRAVEBOUND");
  return value.includes("✦")?value:`§5✦ §r${value} §5✦§r`;
}
function graveboundMenuBody(body,theme){
  const content=String(body??"");
  return `§8✦ §5${theme.name} §8· §7${theme.subtitle} §8✦§r\n${content}\n§8§o${theme.motto}§r`;
}
function openForm(player,title,body,buttons,handler,icons=null){
  const theme=graveboundMenuTheme(title);
  const displayTitle=graveboundMenuTitle(title);
  const displayBody=graveboundMenuBody(body,theme);
  const f=new ActionFormData().title(displayTitle).body(displayBody);
  for(let i=0;i<buttons.length;i++){
    const explicit=Array.isArray(icons)?icons[i]:undefined;
    const icon=explicit||graveboundButtonSeal(buttons[i],theme);
    if(icon)f.button(buttons[i],icon);else f.button(buttons[i]);
  }
  f.show(player).then(r=>{if(r.canceled||r.selection===undefined)return;try{handler(r.selection);}catch(e){say(player,`Menu action failed: ${String(e).slice(0,100)}`);}}).catch(e=>{try{console.warn(`[Gravebound] form '${title}' could not be shown: ${e}`);}catch{}});
}
function unlockedEpithets(p){return PROFILE_EPITHETS.filter(x=>(p.rank>=x.rank)&&(!x.lich||p.lichdom)&&(!x.structures||p.structureCount>=x.structures)&&(!x.cores||p.craftedCores>=x.cores)&&(!x.mutations||(p.mutationLegacy||[]).length>=x.mutations)&&(!x.trials||(p.graveworkTrialsCleared||0)>=x.trials)&&(!x.crypts||(p.cryptsSealed||0)>=x.crypts));}
function dossierBar(value,max=10,width=12,color="§a"){
  const ratio=max>0?Math.max(0,Math.min(1,(Number(value)||0)/max)):0;
  const filled=Math.round(ratio*width);
  return `${color}${"■".repeat(filled)}§8${"□".repeat(width-filled)}§r ${Math.round(ratio*100)}%`;
}
function dossierAge(createdAt){
  const days=Math.max(0,Math.floor((Date.now()-Number(createdAt||Date.now()))/86400000));
  if(days===0)return "Bound today";
  if(days===1)return "Bound one day ago";
  return `Bound ${days} days ago`;
}
function openProfile(player){
  const p=getProfile(player),unlocked=unlockedEpithets(p);
  const title=unlocked.find(x=>x.id===p.epithet)||unlocked[0];
  const units=ownedUnits(player).filter(e=>!e.hasTag("gb_temporary")&&!e.hasTag("gb_boss"));
  const counts=[0,0,0,0,0];const doctrineCounts={};
  for(const e of units){
    const tier=graveboundBattleRank(e);counts[tier]++;
    const id=String(e.getDynamicProperty("gravebound:ascension_path")||"");if(id)doctrineCounts[id]=(doctrineCounts[id]||0)+1;
  }
  const permanentRecord=(p.units||[]).filter(x=>!x.temp&&!x.boss).length;
  const souls=SOUL_KEYS.reduce((n,k)=>n+(Number(p.souls[k])||0),0);
  const body=`§5✦ THE NECROMANCER'S DOSSIER ✦§r\n§d${player.name}§r  •  ${title.name}\n${RANKS[p.rank].name}  •  ${p.lichdom?"§5Phylactery Bound":"Mortal Vessel"}\n\n§8━━━━━━━━━━━━━━━━━━━━§r\n§fCURRENT ASCENSION§r\nXP ${p.xp.toLocaleString()}  •  ${p.rank>=6?"MAXIMUM RANK":`${Math.max(0,RANKS[Math.min(6,p.rank+1)].xp-p.xp)} XP to ${RANKS[Math.min(6,p.rank+1)].name}`}\n${dossierBar(p.rank>=6?1:p.xp-(RANKS[p.rank]?.xp||0),p.rank>=6?1:Math.max(1,(RANKS[Math.min(6,p.rank+1)]?.xp||0)-(RANKS[p.rank]?.xp||0)),14,"§d")}\nMana ${Math.floor(p.mana)}/${p.maxMana}  •  Rite ${p.ritualTier}/4\n\n§fLEGION IN SERVICE§r\n${units.length}/20 permanent undead currently loaded\n${counts.map((n,i)=>`${["Common","Advanced","Elite","Champion","Legendary"][i]} ${n}`).join("  •  ")}\n${permanentRecord} permanent roster records  •  ${p.generals.filter(Boolean).length}/4 Generals\n\n§fTHE VAULT§r\n${souls} stored souls  •  ${p.soulRecords.length} imprints recorded\n${(p.mutationLegacy||[]).length} mutation strains mastered\n\n§8${dossierAge(p.profileCreatedAt)}. The Veil remembers every oath.§r`;
  openForm(player,"✦ NECROMANCER PROFILE ✦",body,["Identity & Ascension","Legion Registry","Soul Legacy","Deeds & Crypts","Choose Epithet","Return to Grimoire"],i=>{
    if(i===0)openDossierIdentity(player);else if(i===1)openDossierLegion(player);else if(i===2)openDossierLegacy(player);else if(i===3)openDossierDeeds(player);else if(i===4)openEpithetSelection(player);else openGrimoire(player);
  },[DOSSIER_ICONS.identity,DOSSIER_ICONS.registry,DOSSIER_ICONS.legacy,DOSSIER_ICONS.deeds,DOSSIER_ICONS.epithet,DOSSIER_ICONS.back]);
}
function openDossierIdentity(player){
  const p=getProfile(player),current=RANKS[p.rank],next=RANKS[Math.min(6,p.rank+1)];
  const xpStart=current.xp,xpEnd=next.xp,xpProgress=p.rank>=6?1:Math.max(0,p.xp-xpStart),xpRange=p.rank>=6?1:Math.max(1,xpEnd-xpStart);
  const schoolLines=Object.entries(SCHOOLS).map(([key,name])=>`${name.padEnd(13)} ${p.schools[key]||0}/5  ${dossierBar(p.schools[key]||0,5,8,"§b")}`).join("\n");
  const schoolPoints=Number(p.schoolPoints)||0;
  const body=`§fIDENTITY & ASCENSION§r\n${player.name}\n${unlockedEpithets(p).find(x=>x.id===p.epithet)?.name||"Gravebound Initiate"}\n\n§fNECROMANTIC RANK§r\n${current.name}\n${p.rank>=6?"The final mantle has been claimed.":`${p.xp.toLocaleString()} / ${xpEnd.toLocaleString()} XP to ${next.name}`}\n${dossierBar(xpProgress,xpRange,16,"§d")}\n\n§fPHYLACTERY & MANA§r\nState: ${p.lichdom?"§5Lichdom established":"Mortal vessel"}\nMana: ${Math.floor(p.mana)} / ${p.maxMana}\n${dossierBar(p.mana,p.maxMana,16,"§b")}\n\n§fSCHOOL MASTERY§r\nSchool Points unspent: ${schoolPoints}\n${schoolLines}\nTotal mastery: ${Object.values(p.schools).reduce((a,b)=>a+(Number(b)||0),0)}/20\n\n§8${dossierAge(p.profileCreatedAt)}.§r`;
  openForm(player,"DOSSIER — IDENTITY",body,["Open School Mastery","Review Lichdom Rite","Back to Dossier"],i=>{if(i===0)openSchools(player);else if(i===1)openLichdom(player);else openProfile(player);},[DOSSIER_ICONS.mastery,DOSSIER_ICONS.lichdom,DOSSIER_ICONS.back]);
}
function openDossierLegion(player){
  const p=getProfile(player),all=ownedUnits(player),units=all.filter(e=>!e.hasTag("gb_temporary")&&!e.hasTag("gb_boss"));
  const tiers=[0,0,0,0,0];const roles={};const doctrines={};
  for(const e of units){const tier=graveboundBattleRank(e);tiers[tier]++;}const role=legionCombatRole(e);roles[role]=(roles[role]||0)+1;const path=String(e.getDynamicProperty("gravebound:ascension_path")||"");if(path)doctrines[path]=(doctrines[path]||0)+1;}
  const squads=(p.squads||[[],[],[],[]]).map((a,i)=>`Squad ${i+1}: ${(a||[]).length} assigned`);
  const doctrineText=Object.entries(doctrines).map(([id,n])=>`${ASCENSION_PATHS.find(x=>x.id===id)?.name||id} ×${n}`).join("\n")||"No ascension doctrines recorded on loaded units.";
  const roleText=Object.entries(roles).map(([id,n])=>`${id[0].toUpperCase()+id.slice(1)} ${n}`).join("  •  ")||"None loaded";
  const body=`§fLEGION REGISTRY§r\nLoaded permanent: ${units.length}/20\nTemporary reinforcements: ${all.filter(e=>e.hasTag("gb_temporary")).length}/4\nBound bosses loaded: ${all.filter(e=>e.hasTag("gb_boss")).length}\nPermanent roster records: ${(p.units||[]).filter(x=>!x.temp&&!x.boss).length}\n\n§fASCENSION DISTRIBUTION§r\n${tiers.map((n,i)=>`${["Common","Advanced","Elite","Champion","Legendary"][i]} ${n}`).join("  •  ")}\n\n§fCOMBAT ROLES§r\n${roleText}\n\n§fASCENSION DOCTRINES§r\n${doctrineText}\n\n§fCOMMAND STRUCTURE§r\n${squads.join("\n")}\nGenerals appointed: ${p.generals.filter(Boolean).length}/4\n\n§8The registry lists currently loaded permanent units across accessible dimensions. Unloaded entities cannot be inspected until their chunks are loaded.§r`;
  const squadDetails=(p.squads||[[],[],[],[]]).map((a,i)=>{
    const formation=SQUAD_FORMATIONS.find(x=>x.id===p.squadFormations?.[i])?.name||"Vanguard Wedge";
    const doctrine=SQUAD_DOCTRINES.find(x=>x.id===p.squadDoctrines?.[i])?.name||"Balanced Cohort";
    return `Squad ${i+1}: ${(a||[]).length} assigned • ${formation} • ${doctrine} • ${p.generals[i]?"General appointed":"No General"}`;
  });
  const updatedBody=body.replace(squads.join("\n"),squadDetails.join("\n"));
  openForm(player,"DOSSIER — LEGION REGISTRY",updatedBody,["Inspect a Loaded Undead","Open Legion Command","Back to Dossier"],i=>{if(i===0)openDossierRoster(player);else if(i===1)openCommands(player);else openProfile(player);},[DOSSIER_ICONS.registry,DOSSIER_ICONS.legion,DOSSIER_ICONS.back]);
}
function openDossierRoster(player){
  const p=getProfile(player),units=ownedUnits(player).filter(e=>!e.hasTag("gb_temporary")&&!e.hasTag("gb_boss"));
  units.sort((a,b)=>graveboundBattleRank(b)-graveboundBattleRank(a)||distance(a.location,player.location)-distance(b.location,player.location));
  if(!units.length){say(player,"No permanent Gravebound undead are currently loaded. Load the chunk containing a legion unit and reopen the registry.");return openDossierLegion(player);}
  let identityDirty=false;
  const labels=units.slice(0,20).map((e,i)=>{
    const rank=graveboundBattleRank(e);
    const key=String(e.getDynamicProperty("gravebound:unit_key")||""),record=p.units.find(x=>x.key===key);
    if(ensureUnitIdentity(e,p,record))identityDirty=true;
    const path=ASCENSION_PATHS.find(x=>x.id===String(e.getDynamicProperty("gravebound:ascension_path")||""));
    const callsign=String(e.getDynamicProperty("gravebound:unit_name")||e.nameTag||e.typeId.split(":").pop()).replace(/§./g,"");
    const xp=Math.max(0,Number(e.getDynamicProperty("gravebound:unit_xp")||0));
    return `${i+1}. ${callsign} • ${["Common","Advanced","Elite","Champion","Legendary"][rank]}\n§7${xp} unit XP • ${path?path.name:legionCombatRole(e)} • ${lineageName(String(e.getDynamicProperty("gravebound:lineage")||"raw"))} Bloodline§r`;
  });
  if(identityDirty)saveProfile(player,p);
  labels.push("Back to Legion Registry");
  openForm(player,"DOSSIER — UNIT INDEX","Select a unit to inspect its bound identity, soul imprint, doctrine, command and current condition. Only currently loaded permanent undead are shown.",labels,i=>{if(i===labels.length-1)return openDossierLegion(player);const e=units[i];if(!e||!e.isValid){say(player,"That unit is no longer loaded. The registry has been refreshed.");return openDossierRoster(player);}openDossierUnit(player,e);});
}
function openDossierUnit(player,e){
  try{if(!e||!e.isValid)throw new Error("The selected undead is no longer loaded.");}catch(err){say(player,String(err));return openDossierRoster(player);}
  const p=getProfile(player),key=String(e.getDynamicProperty("gravebound:unit_key")||""),rank=graveboundBattleRank(e);const rosterRecord=p.units.find(x=>x.key===key);if(ensureUnitIdentity(e,p,rosterRecord))saveProfile(player,p);
  const imprint=(()=>{try{return JSON.parse(e.getDynamicProperty("gravebound:imprint")||"{}");}catch{return {};}})();
  const path=ASCENSION_PATHS.find(x=>x.id===String(e.getDynamicProperty("gravebound:ascension_path")||""));
  const health=e.getComponent("minecraft:health"),hp=health?`${Math.ceil(health.currentValue)} / ${Math.ceil(health.effectiveMax)}`:"Unknown";
  const command=String(e.getDynamicProperty("gravebound:command")||"follow");
  const commandName={follow:"Follow",guard:"Guard Position",assault:"Assault"}[command]||command;
  const squad=(p.squads||[]).findIndex(a=>(a||[]).includes(key));const general=p.generals.indexOf(key);
  const pos=`${Math.floor(e.location.x)}, ${Math.floor(e.location.y)}, ${Math.floor(e.location.z)}`;
  const guard=e.getDynamicProperty("gravebound:guard_pos");
  const name=String(e.getDynamicProperty("gravebound:unit_name")||e.nameTag||e.typeId.split(":").pop()).replace(/§./g,"");
  const unitXP=Math.max(0,Number(e.getDynamicProperty("gravebound:unit_xp")||0)),combatXP=Math.max(0,Number(e.getDynamicProperty("gravebound:unit_xp_combat")||0)),battleXP=Math.max(0,Number(e.getDynamicProperty("gravebound:unit_xp_battle")||0));
  const unitKills=Math.max(0,Number(e.getDynamicProperty("gravebound:unit_kills")||0)),unitBattles=Math.max(0,Number(e.getDynamicProperty("gravebound:unit_battles")||0)),unitBattleSeconds=Math.floor(Math.max(0,Number(e.getDynamicProperty("gravebound:unit_battle_ticks")||0))/20);
  const damageDealt=Math.round(Number(e.getDynamicProperty("gravebound:unit_damage_dealt")||0)),damageTaken=Math.round(Number(e.getDynamicProperty("gravebound:unit_damage_taken")||0));
  const unitTraitText=Array.isArray(imprint.traits)&&imprint.traits.length?imprint.traits.slice(0,5).join(", "):"No awakened trait recorded";
  const learnedTraitText=readUnitTraits(e).map(id=>{const trait=LEARNED_UNIT_TRAITS.find(t=>t.id===id);return trait?`${trait.name}: ${trait.description}`:id;}).join("\n")||"No learned battlefield instincts yet";
  const formation=squad>=0?(SQUAD_FORMATIONS.find(x=>x.id===p.squadFormations?.[squad])?.name||"Vanguard Wedge"):"None";
  const battleDoctrine=squad>=0?(SQUAD_DOCTRINES.find(x=>x.id===p.squadDoctrines?.[squad])?.name||"Balanced Cohort"):"Independent";
  const battlefieldManeuver=squad>=0?(SQUAD_MANEUVERS.find(x=>x.id===p.squadManeuvers?.[squad])?.name||"Adaptive Formation"):"Independent";
  const intel=squad>=0?p.squadIntel?.[squad]:null;
  const intelLabel=intel&&intel.expiresAt>world.getAbsoluteTime()&&intel.dimension===e.dimension.id?`${intel.targetType.split(":").pop()} • ${intel.confidence}% shared confidence`:"No current squad contact";
  const adaptiveUntil=Number(e.getDynamicProperty("gravebound:elite_adapt_until")||0);
  const adaptiveKind=String(e.getDynamicProperty("gravebound:elite_adapt_kind")||"");
  const adaptiveCount=Math.max(0,Number(e.getDynamicProperty("gravebound:elite_adapt_count")||0));
  const adaptiveLabel=adaptiveUntil>world.getAbsoluteTime()?`${adaptiveKind} • ${adaptiveCount} recent read${adaptiveCount===1?"":"s"}`:"No active threat pattern";
  const retreatLabel=Number(e.getDynamicProperty("gravebound:elite_retreat_until")||0)>world.getAbsoluteTime()?"Tactical withdrawal":"Holding position";
  const persona=rank>=4?legendaryTemperament(e,graveboundLegacyRank(rank)):null;
  const doctrineMood=String(e.getDynamicProperty("gravebound:doctrine_stance")||path?.stance||"Doctrine inactive");
  const doctrineTarget=String(e.getDynamicProperty("gravebound:doctrine_target_type")||"").split(":").pop();
  const personalPath=unitEvolutionPath(e),personalHistory=readUnitEvolutionHistory(e);
  const personalRecord=`\n§fPERSONAL EVOLUTION§r\n${personalEvolutionSummary(e)}${personalPath?`\nLegacy: ${personalPath.title} — ${personalPath.description}`:"\nA personal legacy awakens through service, kills and engagements."}\nRites recorded: ${personalHistory.length}`;
  const personalityRecord=path?`\nInstinct: ${path.instinct||doctrinePersonality(path.id)?.instinct||path.desc}\nDoctrine stance: ${doctrineMood}\n${persona?`Legendary personality: ${persona.name}\nTemperament: ${persona.description}`:`Personality imprint: Awakens at Legendary`}\nDoctrine target: ${doctrineTarget||"None recorded"}\nDoctrine decisions: ${Number(e.getDynamicProperty("gravebound:doctrine_decisions")||0)}`:"";
  const body=`§f${name.toUpperCase()}§r\n${e.typeId}\n\n§fASCENDED FORM§r\n${boneGuardStageSummary(e)||["Common","Advanced","Elite","Champion","Legendary"][rank]}${boneGuardAbilitySummary(e)}${path?` • ${path.name}`:" • Doctrine unbound"}\nCombat role: ${legionCombatRole(e)}\nHealth: ${hp}  ${dossierBar(legionHealthRatio(e),1,10,"§c")}${personalityRecord}${personalRecord}\n\n§fINDIVIDUAL SERVICE RECORD§r\nCallsign: ${name}\nBound: ${dossierAge(Number(e.getDynamicProperty("gravebound:unit_created_at")||Date.now()))}\nExperience: ${unitXP} total  •  Combat ${combatXP}  •  Battle ${battleXP}\nKills: ${unitKills}  •  Engagements entered: ${unitBattles}\nActive battle time: ${unitBattleSeconds}s\nDamage dealt / endured: ${damageDealt} / ${damageTaken}\n\n§fSOUL IMPRINT§r\nBloodline: ${lineageName(String(e.getDynamicProperty("gravebound:lineage")||"raw"))}\nResonance: ${String(e.getDynamicProperty("gravebound:resonance")||"Unfused")}\nMutations: ${mutationSummary(e)}\nQuality: ${String(imprint.quality||"Unrecorded")}  •  Potential: ${Number(imprint.potential||0).toFixed(1)}/5\nTrait: ${String(imprint.trait||"No singular trait recorded")}\nImprint traits: ${unitTraitText}\nLearned instincts: ${learnedTraitText}\n\n§fCOMMAND & FORMATION§r\nDirective: ${commandName}${command==="guard"&&guard?` (${Math.floor(guard.x)}, ${Math.floor(guard.y)}, ${Math.floor(guard.z)})`:""}\nSquad: ${squad>=0?`Squad ${squad+1}`:"Unassigned"}\nFormation: ${formation}\nBattle doctrine: ${battleDoctrine}\nBattlefield manoeuvre: ${battlefieldManeuver}\nGeneral: ${general>=0?`Appointed — Squad ${general+1}`:"No appointment"}\nTactical memory: ${e.getDynamicProperty("gravebound:brain_target")?"Target retained":"No remembered target"}\nSquad threat intel: ${intelLabel}\nAdaptive reading: ${adaptiveLabel}\nBattle stance: ${retreatLabel}\nNavigation memory: ${(()=>{const m=readLegionNavigationMemory(e);return m.phase==="detour_cached"||m.phase==="detour_planned"?"Detour retained":m.stuckCount>=4||m.blockedCount>=2?"Awaiting squad recovery":"Stable / no obstruction";})()}\n\n§fCURRENT LOCATION§r\n${e.dimension.id}\n${pos}  •  ${Math.floor(distance(e.location,player.location))} blocks from you\n§8Entity key: ${key||"Unavailable"}§r`;
  openForm(player,"DOSSIER — UNIT RECORD",body,["Personal Evolution","Back to Unit Index","Back to Legion Registry"],i=>{if(i===0)openPersonalEvolutionRite(player,e);else if(i===1)openDossierRoster(player);else openDossierLegion(player);},["textures/items/soul_staff",DOSSIER_ICONS.back,DOSSIER_ICONS.registry]);
}
function openDossierLegacy(player){
  const p=getProfile(player),total=SOUL_KEYS.reduce((n,k)=>n+(Number(p.souls[k])||0),0);
  const soulLines=SOUL_KEYS.map(k=>`${lineageName(k).padEnd(13)} ${Number(p.souls[k])||0}`).join("\n");
  const mutations=(p.mutationLegacy||[]).map(id=>SOUL_MUTATIONS.find(x=>x.id===id)?.name||id).join(", ")||"No mutation strains mastered.";
  const recent=(p.soulRecords||[]).slice(-5).reverse().map(x=>`${x.quality||"Unknown"} ${x.kind||"soul"} • ${x.trait||"Unshaped"} • potential ${Number(x.potential||0).toFixed(1)}/5`).join("\n")||"No soul imprints recorded.";
  const fallen=(p.unitChronicle||[]).slice(-3).reverse().map(x=>`${x.name||x.entity} • ${["Base","Elite","Champion","Legendary"][Math.max(0,Math.min(3,Number(x.rank)||0))]} • ${Number(x.kills)||0} kills`).join("\n")||"No permanent legion unit has fallen yet.";
  const evolutionSummary=(p.unitEvolutionChronicle||[]).slice(-4).reverse().map(x=>`${x.name||x.species} • ${PERSONAL_EVOLUTION_STAGES[(Number(x.stage)||1)-1]?.name||"Awakened"} • ${PERSONAL_EVOLUTION_PATHS.find(q=>q.id===x.path)?.name||"No legacy"}`).join("\n")||"No personal evolution rites recorded.";
  const body=`§fSOUL LEGACY§r\n${total} souls held in the persistent ledger\n\n${soulLines}\n\n§fRECENT IMPRINTS§r\n${recent}\n\n§fMUTATION LEGACY§r\n${mutations}\n\nDistinct mutations mastered: ${(p.mutationLegacy||[]).length}\nChronicle entries: ${(p.mutationChronicle||[]).length}\nPersonal evolution rites: ${(p.unitEvolutionChronicle||[]).length}\n${evolutionSummary}\nCores forged: ${p.craftedCores}\n\n§fFALLEN LEGION§r\n${Number(p.fallenCount)||0} permanent undead fallen; ${(p.unitChronicle||[]).length} service records retained\n${fallen}\n\n§8Soul and service records are saved to this player's Gravebound profile.§r`;
  openForm(player,"DOSSIER — SOUL LEGACY",body,["Review Unit Chronicle","Review Evolution Chronicle","Open Soul Vault & Refinement","Back to Dossier"],i=>{if(i===0)openUnitChronicle(player);else if(i===1)openPersonalEvolutionChronicle(player);else if(i===2)openVault(player);else openProfile(player);},[DOSSIER_ICONS.legacy,"textures/items/soul_staff",DOSSIER_ICONS.vault,DOSSIER_ICONS.back]);
}
function openUnitChronicle(player){
  const p=getProfile(player),entries=(p.unitChronicle||[]).slice().reverse();
  if(!entries.length){say(player,"The Unit Chronicle is empty. Permanent undead will be remembered here if they fall in service.");return openDossierLegacy(player);}
  const labels=entries.slice(0,30).map((x,i)=>`${i+1}. ${x.name||x.entity} • ${["Base","Elite","Champion","Legendary"][Math.max(0,Math.min(3,Number(x.rank)||0))]}\n§7${Number(x.xp)||0} XP • ${Number(x.kills)||0} kills • ${x.entity||"unknown"}§r`);labels.push("Back to Soul Legacy");
  openForm(player,"SOUL LEDGER — UNIT CHRONICLE",`Permanent undead fallen: ${Number(p.fallenCount)||entries.length}\nRetained service records: ${entries.length}/30\n\nEach entry preserves the unit's callsign, ascension, experience, kills, traits and final cause.`,labels,i=>{if(i===labels.length-1)return openDossierLegacy(player);openUnitChronicleEntry(player,entries[i]);});
}
function openUnitChronicleEntry(player,entry){
  const tier=["Base","Elite","Champion","Legendary"][Math.max(0,Math.min(3,Number(entry.rank)||0))];
  const traits=Array.isArray(entry.traits)&&entry.traits.length?entry.traits.join(", "):"No imprint traits recorded";
  const learned=(Array.isArray(entry.learnedTraits)?entry.learnedTraits:[]).map(id=>LEARNED_UNIT_TRAITS.find(t=>t.id===id)?.name||id).join(", ")||"None learned";
  const evolutionPath=PERSONAL_EVOLUTION_PATHS.find(x=>x.id===entry.evolutionPath);
  const evolutionHistory=(Array.isArray(entry.evolutionHistory)?entry.evolutionHistory:[]).map(x=>`${PERSONAL_EVOLUTION_STAGES[(Number(x.stage)||1)-1]?.name||"Awakened"}${x.path?` • ${PERSONAL_EVOLUTION_PATHS.find(q=>q.id===x.path)?.name||x.path}`:""}`).join("\n")||"No personal evolution rites recorded";
  const body=`§f${entry.name||entry.entity||"Unknown Undead"}§r\n${entry.entity||"Unknown entity"} • ${tier}\n\n§fPERSONAL EVOLUTION§r\n${PERSONAL_EVOLUTION_STAGES[(Number(entry.evolutionStage)||0)-1]?.name||"Unawakened"}${evolutionPath?` • ${evolutionPath.name}`:""}\n${evolutionHistory}\n\n§fSERVICE & EXPERIENCE§r\nBound: ${dossierAge(entry.created)}\nFallen: ${new Date(Number(entry.fallenAt)||Date.now()).toLocaleString()}\nLifetime experience: ${Number(entry.xp)||0}\nCombat / battle XP: ${Number(entry.combatXp)||0} / ${Number(entry.battleXp)||0}\nKills: ${Number(entry.kills)||0} • Engagements: ${Number(entry.battles)||0}\nActive battle time: ${Math.floor((Number(entry.battleTicks)||0)/20)}s\nDamage dealt / endured: ${Math.round(Number(entry.damageDealt)||0)} / ${Math.round(Number(entry.damageTaken)||0)}\n\n§fSOUL & DOCTRINE§r\nBloodline: ${lineageName(entry.lineage||"raw")}\nDoctrine: ${entry.doctrine||"None"}\nLegendary temperament: ${entry.temperament||"Not awakened"}\nInherited traits: ${traits}\nLearned instincts: ${learned}\n\n§fFINAL ENTRY§r\nCause: ${entry.deathCause||"Unknown"}\nKiller: ${entry.killerType||"Unknown"}\n\n§8The Ledger preserves the name; the soul is not automatically restored.§r`;
  openForm(player,"SOUL LEDGER — FALLEN RECORD",body,["Back to Unit Chronicle","Back to Soul Legacy"],i=>{if(i===0)openUnitChronicle(player);else openDossierLegacy(player);});
}
function openDossierDeeds(player){
  const p=getProfile(player),sites=(p.graveworks||[]).slice(-5).reverse();
  const siteLines=sites.map(x=>`${STRUCTURES[x.structure]||"Gravework"} • ${x.cleared?"§aSealed":"§eWave "+Math.max(1,Number(x.wave)||1)+"/3"}§r`).join("\n")||"No graveworks raised.";
  const body=`§fDEEDS & SEPULCHRES§r\nStructures raised: ${p.structureCount}\nSoul Cores forged: ${p.craftedCores}\nGravework trials sealed: ${p.graveworkTrialsCleared||0}\nCrypt discoveries: ${(p.cryptDiscoveries||[]).length}\nCrypts sealed: ${p.cryptsSealed||0}\n\n§fRECENT GRAVEWORKS§r\n${siteLines}\n\n§fTITLE PROGRESS§r\n${unlockedEpithets(p).length}/${PROFILE_EPITHETS.length} epithets currently earned\n${unlockedEpithets(p).map(x=>x.name).join("\n")}\n\n§8Records describe deeds that have been written into this player profile; they are not a global leaderboard.§r`;
  openForm(player,"DOSSIER — DEEDS & CRYPTS",body,["Discoveries & Crypt Records","Choose Epithet","Back to Dossier"],i=>{if(i===0)openCryptRecords(player);else if(i===1)openEpithetSelection(player);else openProfile(player);},[DOSSIER_ICONS.deeds,DOSSIER_ICONS.epithet,DOSSIER_ICONS.back]);
}
function openCryptRecords(player){
  const p=getProfile(player),known=new Set(p.cryptDiscoveries||[]),ledger=getCryptLedger();
  if(!ledger){say(player,"Crypt records are unavailable because the world ledger is quarantined. No crypt progress was changed.");return;}
  const sites=ledger.sites.filter(site=>known.has(site.id)).sort((a,b)=>(Number(b.createdAt)||0)-(Number(a.createdAt)||0));
  if(!sites.length){say(player,"No natural crypt has been entered into your personal discovery record yet. Explore the Overworld and approach a crypt entrance to record it.");return openDossierDeeds(player);}
  const labels=sites.slice(0,30).map((site,i)=>`${i+1}. ${site.name||CRYPT_STYLES[site.style]?.name||"Unknown Crypt"}\n§7${site.cleared?"§aWarden defeated / vault sealed":"§eUnsealed / threat remains"}§7 • ${site.dimension.replace("minecraft:","")}§r`);
  labels.push("Back to Deeds & Crypts");
  openForm(player,"DOSSIER — CRYPT REGISTER",`Discovered crypts: ${sites.length}\nWardens defeated: ${p.cryptsSealed||0}\n\nSelect a recorded site to inspect its last known state and coordinates.`,labels,i=>{if(i===labels.length-1)return openDossierDeeds(player);openCryptRecordDetail(player,sites[i]);},[...sites.slice(0,30).map(()=>DOSSIER_ICONS.deeds),DOSSIER_ICONS.back]);
}
function openCryptRecordDetail(player,site){
  const status=site.cleared?"§aSealed — warden defeated":"§eUnsealed — danger remains";
  const state=site.vaultUnlocked?"Vault opened":"Vault sealed";
  const warden=site.wardenSpawned?"Warden awakened":"Warden not yet awakened";
  const body=`§f${site.name||CRYPT_STYLES[site.style]?.name||"Unknown Crypt"}§r\n${status}\n\nDimension: ${site.dimension}\nEntrance: ${Math.floor(site.entrance?.x??site.x)}, ${Math.floor(site.entrance?.y??site.surfaceY)}, ${Math.floor(site.entrance?.z??site.z)}\nCrypt centre: ${Math.floor(site.x)}, ${Math.floor(site.floorY||0)}, ${Math.floor(site.z)}\n\n${state}\n${warden}\n\n§8The register records known sites. Coordinates are last known construction coordinates; a sealed crypt's structure remains in the world.§r`;
  openForm(player,"DOSSIER — CRYPT RECORD",body,["Back to Crypt Register","Back to Deeds & Crypts"],i=>{if(i===0)openCryptRecords(player);else openDossierDeeds(player);},[DOSSIER_ICONS.back,DOSSIER_ICONS.deeds]);
}
function openEpithetSelection(player){
  const p=getProfile(player);const list=unlockedEpithets(p);const labels=list.map(x=>`${x.name}${x.id===p.epithet?"  §a[CURRENT]§r":""}\n§7${x.desc}§r`);labels.push("Back to Dossier");
  openForm(player,"THE EPITAPH — TITLE RITES",`Your epithet is displayed on your personal dossier. Titles are earned through rank, Lichdom and deeds; selecting one has no gameplay cost.\n\nEarned: ${list.length}/${PROFILE_EPITHETS.length}`,labels,i=>{if(i===list.length)return openProfile(player);p.epithet=list[i].id;saveProfile(player,p);say(player,`Your epitaph is now ${list[i].name}.`);openProfile(player);},[...list.map(()=>DOSSIER_ICONS.epithet),DOSSIER_ICONS.back]);
}
// ─────────────────────────────────────────────────────────────────────────────
// GRAVEBOUND ADMINISTRATION — operator-only control centre
// ─────────────────────────────────────────────────────────────────────────────
const ADMIN_SETTINGS_KEY = "gravebound:admin_settings";
const ADMIN_SETTINGS_DEFAULT = { naturalHunts:true, naturalCrypts:true, graveworkTrials:true, bossSignatures:true, naturalDensity:1, cryptDensity:1 };
let ADMIN_SETTINGS_CACHE = null;
function isGraveboundOperator(player){
  try{return player.playerPermissionLevel===PlayerPermissionLevel.Operator;}catch{return false;}
}
function requireGraveboundOperator(player){
  if(isGraveboundOperator(player))return true;
  say(player,"The Gravebound Administration Console requires Operator permission in this world.");
  return false;
}
function adminForm(player,title,body,buttons,handler,icons=null){
  if(!requireGraveboundOperator(player))return;
  openForm(player,title,body,buttons,i=>{
    if(!requireGraveboundOperator(player))return;
    handler(i);
  },icons);
}
function getAdminSettings(){
  if(ADMIN_SETTINGS_CACHE)return ADMIN_SETTINGS_CACHE;
  let saved={};
  try{const raw=world.getDynamicProperty(ADMIN_SETTINGS_KEY);if(typeof raw==="string")saved=JSON.parse(raw)||{};}catch{}
  const density=[0.5,1,1.5,2].includes(Number(saved.naturalDensity))?Number(saved.naturalDensity):1;
  const cryptDensity=[0.5,1,1.5,2].includes(Number(saved.cryptDensity))?Number(saved.cryptDensity):1;
  ADMIN_SETTINGS_CACHE={...ADMIN_SETTINGS_DEFAULT,...saved,naturalDensity:density,cryptDensity};
  return ADMIN_SETTINGS_CACHE;
}
function saveAdminSettings(next){
  const density=[0.5,1,1.5,2].includes(Number(next.naturalDensity))?Number(next.naturalDensity):1;
  const cryptDensity=[0.5,1,1.5,2].includes(Number(next.cryptDensity))?Number(next.cryptDensity):1;
  ADMIN_SETTINGS_CACHE={...ADMIN_SETTINGS_DEFAULT,...next,naturalDensity:density,cryptDensity};
  try{world.setDynamicProperty(ADMIN_SETTINGS_KEY,JSON.stringify(ADMIN_SETTINGS_CACHE));return true;}
  catch(e){console.warn(`[Gravebound] admin settings save: ${e}`);return false;}
}
function adminPlayerLabel(target){
  const p=getProfile(target);const roster=ownedUnits(target);
  return `${target.name}  •  ${RANKS[p.rank].name}  •  ${roster.length} loaded undead`;
}
function openAdminConsole(player){
  const s=getAdminSettings();
  adminForm(player,"✦ GRAVEBOUND ADMINISTRATION ✦",
    `§cOPERATOR ACCESS GRANTED§r\nThe Veil's administrative layer. Changes apply to this world and persist where noted.\n\n§fWORLD SYSTEMS§r\nWild hunting parties: ${s.naturalHunts?"§aEnabled":"§cDisabled"}§r • Density ${s.naturalDensity}x\nNatural crypts: ${s.naturalCrypts?"§aEnabled":"§cDisabled"}§r • Density ${s.cryptDensity}x\nGravework trials: ${s.graveworkTrials?"§aEnabled":"§cPaused"}§r\nBoss signatures: ${s.bossSignatures?"§aEnabled":"§cDisabled"}§r\n\n§fONLINE OPERATORS / PLAYERS§r\n${world.getAllPlayers().length} player(s) currently online.`,
    ["Player Administration","Legion & Undead Control","Encounter Director","World Systems & Settings","Diagnostics & Maintenance","Return to Grimoire"],i=>{
      if(i===0)openAdminPlayerSelect(player);
      else if(i===1)openAdminLegionTarget(player);
      else if(i===2)openAdminEncounterTarget(player);
      else if(i===3)openAdminSettings(player);
      else if(i===4)openAdminDiagnostics(player);
      else openGrimoire(player);
    },["textures/items/necromancers_grimoire","textures/items/warrior_soul","textures/items/grave_key","textures/items/soul_crucible","textures/items/architects_sigil","textures/items/necromancers_grimoire"]);
}
function openAdminPlayerSelect(player){
  const targets=world.getAllPlayers();
  if(!targets.length){say(player,"No online players are available to administer.");return openAdminConsole(player);}
  const labels=targets.map(adminPlayerLabel);labels.push("Back to Administration");
  adminForm(player,"ADMINISTRATION — SELECT PLAYER","Select the player profile to inspect or modify. Offline profiles are not directly editable from this panel.",labels,i=>{
    if(i===targets.length)return openAdminConsole(player);
    openAdminPlayerTools(player,targets[i]);
  });
}
function openAdminPlayerTools(admin,target){
  if(!requireGraveboundOperator(admin))return;
  const p=getProfile(target);
  const body=`§f${target.name}§r\nRank ${RANKS[p.rank].name} • ${p.xp} XP\nMana ${Math.floor(p.mana)}/${p.maxMana} • Ritual Tier ${p.ritualTier}/4\nLichdom: ${p.lichdom?"Bound":"Not attained"}\nSchools: ${Object.entries(p.schools).map(([k,v])=>`${k} ${v}/5`).join(" • ")}\nSoul Ledger: ${SOUL_KEYS.reduce((n,k)=>n+(Number(p.souls[k])||0),0)} stored\nLoaded owned undead: ${ownedUnits(target).length}\n\nChanges are applied directly to this player's persistent Gravebound profile.
`;
  adminForm(admin,"ADMINISTRATION — PLAYER DOSSIER",body,["Set Necromancer Rank","Grant XP","Grant Soul Reserves","Max All Schools","Set Ritual Tier IV","Toggle Lichdom","Grant Relics & Catalysts","Manage This Player's Legion","Reset Player Profile","Back to Player List"],i=>{
    if(i===0)openAdminRankMenu(admin,target);
    else if(i===1)openAdminXpMenu(admin,target);
    else if(i===2)openAdminSoulMenu(admin,target);
    else if(i===3){const q=getProfile(target);for(const k of Object.keys(SCHOOLS))q.schools[k]=5;q.maxMana=RANKS[q.rank].mana+110;q.mana=q.maxMana;saveProfile(target,q);say(admin,`All necromantic schools are now Level V for ${target.name}.`);openAdminPlayerTools(admin,target);}
    else if(i===4){const q=getProfile(target);q.ritualTier=4;saveProfile(target,q);say(admin,`${target.name}'s Ritual Tier is now IV.`);openAdminPlayerTools(admin,target);}
    else if(i===5){const q=getProfile(target);q.lichdom=!q.lichdom;if(q.lichdom){q.xp=Math.max(5000,q.xp);q.rank=6;}else q.rank=Math.min(5,q.rank);q.maxMana=RANKS[q.rank].mana+(q.schools.soulweaving||0)*22;q.mana=q.maxMana;saveProfile(target,q);say(admin,`${target.name}: Lichdom ${q.lichdom?"enabled":"disabled"}.`);openAdminPlayerTools(admin,target);}
    else if(i===6)openAdminRelicMenu(admin,target);
    else if(i===7)openAdminLegionTools(admin,target);
    else if(i===8)confirmAdminProfileReset(admin,target);
    else openAdminPlayerSelect(admin);
  });
}
function openAdminRankMenu(admin,target){
  const labels=RANKS.map((r,i)=>`${i===6?"Lich — Lichdom":"Rank "+(i+1)+" — "+r.name}\n§7Minimum ${r.xp.toLocaleString()} XP§r`);labels.push("Back");
  adminForm(admin,"ADMINISTRATION — SET RANK",`Set ${target.name}'s rank directly. School points already earned are preserved; mana is restored to the new maximum. Selecting Lich automatically binds Lichdom.`,labels,i=>{
    if(i===RANKS.length)return openAdminPlayerTools(admin,target);
    const p=getProfile(target),old=p.rank;p.xp=RANKS[i].xp;p.rank=i;p.lichdom=i===6;p.maxMana=RANKS[i].mana+(p.schools.soulweaving||0)*22;p.mana=p.maxMana;
    if(i>old)p.schoolPoints+=i-old;
    saveProfile(target,p);say(admin,`${target.name}'s rank set to ${RANKS[i].name}.`);openAdminPlayerTools(admin,target);
  });
}
function openAdminXpMenu(admin,target){
  adminForm(admin,"ADMINISTRATION — GRANT EXPERIENCE",`Select an XP grant for ${target.name}. Rank advancement and school-point rewards are processed normally.`,["+250 XP","+1,000 XP","+2,500 XP","+5,000 XP","Back"],i=>{
    const amounts=[250,1000,2500,5000];if(i===4)return openAdminPlayerTools(admin,target);
    const p=getProfile(target);p.xp+=amounts[i];updateRank(target,p);say(admin,`Granted ${amounts[i].toLocaleString()} XP to ${target.name}.`);openAdminPlayerTools(admin,target);
  });
}
function openAdminSoulMenu(admin,target){
  const labels=SOUL_KEYS.map(k=>`${lineageName(k)} Soul  •  Current ${getProfile(target).souls[k]||0}`);labels.push("Grant 16 of Every Soul Type","Back");
  adminForm(admin,"ADMINISTRATION — SOUL LEDGER",`Add souls directly to ${target.name}'s persistent reserve. This does not create Soul Imprint records.`,labels,i=>{
    if(i===SOUL_KEYS.length+1)return openAdminPlayerTools(admin,target);
    const p=getProfile(target);
    if(i===SOUL_KEYS.length){for(const k of SOUL_KEYS)p.souls[k]=(Number(p.souls[k])||0)+16;saveProfile(target,p);say(admin,`Granted 16 of every soul type to ${target.name}.`);return openAdminPlayerTools(admin,target);}
    openAdminSoulAmount(admin,target,SOUL_KEYS[i]);
  });
}
function openAdminSoulAmount(admin,target,key){
  const amounts=[1,16,64];
  adminForm(admin,"ADMINISTRATION — SOUL QUANTITY",`Grant ${lineageName(key)} Soul to ${target.name}. Current reserve: ${getProfile(target).souls[key]||0}.`,["+1","+16","+64","Back"],i=>{
    if(i===3)return openAdminSoulMenu(admin,target);
    const p=getProfile(target);p.souls[key]=(Number(p.souls[key])||0)+amounts[i];saveProfile(target,p);say(admin,`Granted ${amounts[i]} ${lineageName(key)} Soul(s) to ${target.name}.`);openAdminSoulMenu(admin,target);
  });
}
function openAdminRelicMenu(admin,target){
  const relics=[
    {id:"gravebound:soul_core",name:"Soul Core"},
    {id:"gravebound:eclipse_heart",name:"Eclipse Heart"},
    {id:"gravebound:lich_crown",name:"Crown of the Undying"},
    {id:"gravebound:raw_soul",name:"Raw Soul"},
    {id:"gravebound:ancient_soul",name:"Ancient Soul"},
    {id:"gravebound:sovereign_soul",name:"Sovereign Soul"}
  ];const labels=relics.map(x=>`Grant ${x.name}`);labels.push("Back");
  adminForm(admin,"ADMINISTRATION — RELICS & CATALYSTS",`Grant a physical item directly to ${target.name}'s inventory. Overflow drops at their feet.`,labels,i=>{
    if(i===relics.length)return openAdminPlayerTools(admin,target);
    give(target,relics[i].id,1);say(admin,`${relics[i].name} granted to ${target.name}.`);openAdminRelicMenu(admin,target);
  });
}
function confirmAdminProfileReset(admin,target){
  adminForm(admin,"CONFIRM PROFILE RESET",`§cDESTRUCTIVE ACTION§r\nThis removes ${target.name}'s loaded owned undead and resets their Gravebound progression, soul reserves, schools, Lichdom, trials and epithet. Their ordinary Minecraft inventory and world builds are not touched.`,["Confirm Full Gravebound Reset","Cancel"],i=>{
    if(i!==0)return openAdminPlayerTools(admin,target);
    const oldProfile=getProfile(target);const loadedUnits=ownedUnits(target);
    const loadedKeys=new Set(loadedUnits.map(e=>e.getDynamicProperty("gravebound:unit_key")).filter(Boolean));
    const purgeKeys=Array.from(new Set(oldProfile.units.map(x=>x.key).filter(key=>key&&!loadedKeys.has(key))));
    queueOwnerEntityPurge(target.id,purgeKeys);
    for(const e of loadedUnits){try{e.remove();}catch{}}
    const fresh=freshProfile();const resetId=String(target.id),wasQuarantined=PROFILE_LOAD_FAILURES.has(resetId);PROFILE_LOAD_FAILURES.delete(resetId);if(!saveProfile(target,fresh)){if(wasQuarantined)PROFILE_LOAD_FAILURES.add(resetId);say(admin,`Could not save the reset profile for ${target.name}; the previous saved data was left untouched.`);return openAdminPlayerTools(admin,target);}PROFILE_LOAD_WARNED.delete(resetId);say(admin,`${target.name}'s Gravebound profile was reset. Loaded undead were removed; unloaded bound units are marked for removal when their chunks load.`);say(target,"Your Gravebound profile was reset by a world operator.");openAdminPlayerTools(admin,target);
  });
}
function openAdminLegionTarget(admin){
  const targets=world.getAllPlayers();const labels=targets.map(adminPlayerLabel);labels.push("Back");
  adminForm(admin,"ADMINISTRATION — LEGION TARGET","Choose whose undead you want to manage.",labels,i=>{if(i===targets.length)return openAdminConsole(admin);openAdminLegionTools(admin,targets[i]);});
}
function openAdminLegionTools(admin,target){
  const units=ownedUnits(target);
  adminForm(admin,"ADMINISTRATION — LEGION CONTROL",`Bound undead for ${target.name}: ${units.length} currently loaded across accessible dimensions.\n\nAdministrative summoning bypasses rank, ritual and soul costs, but keeps normal owner tags, dynamic properties and roster tracking. A player can still have only one bound ritual boss at a time.`,["Summon Any Gravebound Undead","Manage Loaded Undead","Return to Administration"],i=>{
    if(i===0)openAdminSummonMenu(admin,target);
    else if(i===1)openAdminUnitSelect(admin,target);
    else openAdminConsole(admin);
  });
}
function adminSpawnUnit(admin,target,id){
  if(!requireGraveboundOperator(admin))return false;
  const def=[...SUMMONS,...UNIQUE,...BOSSES].find(x=>x.id===id);if(!def){say(admin,"Unknown Gravebound entity.");return false;}
  const boss=BOSSES.some(x=>x.id===id);const p=getProfile(target);
  if(boss&&ownedUnits(target).some(e=>e.hasTag("gb_boss"))){say(admin,`${target.name} already has a loaded bound boss. Remove it before summoning another.`);return false;}
  if(!boss&&p.units.filter(x=>!x.temp&&!x.boss).length>=20){say(admin,`${target.name} has reached the 20-unit permanent legion cap. Dismiss an existing unit before summoning another.`);return false;}
  const key=keygen();let entity,pos;
  const imprint={quality:"Legendary",potential:5,traits:["Sovereign Resolve","Dominion"],lineage:"sovereign",mutations:[]};
  try{
    pos=findLegionSpawnPosition(target,id);
    if(!pos)throw new Error("No safe, unoccupied space nearby. Move into a clearer area and summon again.");
    entity=target.dimension.spawnEntity(`gravebound:${id}`,pos);
    addOwnerData(entity,target,key,id,false,boss,imprint);
    entity.setDynamicProperty("gravebound:admin_spawned",true);
    const record={key,id,boss,temp:false,rank:0,created:Date.now(),mutations:[],adminGranted:true};if(!boss)ensureUnitIdentity(entity,p,record);
    p.units.push(record);if(!p.squads[0].includes(key))p.squads[0].push(key);
    applyImprint(entity,imprint,p);saveProfile(target,p);
    ringFX(target.dimension,pos,2.8,18);burstFX(target.dimension,pos,3);particle(target.dimension,"lich_crown",{x:pos.x,y:pos.y+1.2,z:pos.z});soundFX(target.dimension,"ritual_bind",pos,1,0.68);
    say(admin,`${def.name} administratively bound to ${target.name}.`);say(target,`An administrator has bound ${def.name} to your legion.`);
    return true;
  }catch(e){try{entity?.remove();}catch{}say(admin,`Administrative summon failed: ${String(e).slice(0,120)}`);return false;}
}
function openAdminSummonMenu(admin,target){
  const defs=[...SUMMONS,...UNIQUE,...BOSSES];const labels=defs.map(x=>`${x.name}${BOSSES.some(b=>b.id===x.id)?"  §c[BOSS]§r":UNIQUE.some(u=>u.id===x.id)?"  §d[UNIQUE]§r":""}\n§7${x.desc}§r`);labels.push("Back");
  adminForm(admin,"ADMINISTRATION — SUMMON REGISTRY",`Choose any Gravebound entity to bind to ${target.name}. Bosses remain restricted to one active bound boss per player.`,labels,i=>{if(i===defs.length)return openAdminLegionTools(admin,target);adminSpawnUnit(admin,target,defs[i].id);openAdminLegionTools(admin,target);});
}
function openAdminUnitSelect(admin,target){
  const units=ownedUnits(target);
  if(!units.length){say(admin,`${target.name} has no loaded Gravebound undead to manage.`);return openAdminLegionTools(admin,target);}
  const labels=units.slice(0,40).map(e=>{
    const tier=["Common","Advanced","Elite","Champion","Legendary"][graveboundBattleRank(e)];
    const kind=e.typeId.split(":").pop().replaceAll("_"," ");
    return `${kind}  •  ${tier}${e.hasTag("gb_boss")?"  §c[BOSS]§r":e.hasTag("gb_temporary")?"  §e[TEMP]§r":""}\n§7${e.dimension.id} @ ${Math.floor(e.location.x)}, ${Math.floor(e.location.y)}, ${Math.floor(e.location.z)}§r`;
  });labels.push("Back");
  adminForm(admin,"ADMINISTRATION — SELECT UNDEAD",`Showing ${Math.min(units.length,40)} of ${units.length} loaded entities owned by ${target.name}.`,labels,i=>{if(i===labels.length-1)return openAdminLegionTools(admin,target);openAdminUnitActions(admin,target,units[i]);});
}
function setAdminUnitTier(admin,target,entity,tier){
  if(!requireGraveboundOperator(admin))return;
  try{if(!entity||!entity.isValid)throw new Error("The selected undead is no longer loaded.");}catch(e){say(admin,String(e));return;}
  if(entity.getDynamicProperty("gravebound:owner")!==target.id){say(admin,"Ownership verification failed; no changes were made.");return;}
  if(entity.hasTag("gb_boss")||entity.hasTag("gb_temporary")){say(admin,"Bosses and temporary reinforcements use encounter stages or timed lifespans, not legion ascension tiers.");return;}
  const old=graveboundBattleRank(entity);
  if(tier<=old||tier>4){say(admin,"Administrative tier control only ascends units. It does not downgrade or rewrite an existing soul form.");return;}
  try{
    const mapped=setGraveboundBattleRank(entity,tier);
    const key=entity.getDynamicProperty("gravebound:unit_key"),p=getProfile(target),record=p.units.find(x=>x.key===key);
    if(record){record.rank=mapped.legacyRank;record.battleRank=tier;}
    let imprint={};try{imprint=JSON.parse(entity.getDynamicProperty("gravebound:imprint")||"{}");}catch{}
    imprint.evolutionStage=tier;
    if(tier>=3&&!entity.getDynamicProperty("gravebound:ascension_path")){const path=defaultAscensionPath(legionCombatRole(entity));imprint.ascensionPath=path.id;entity.setDynamicProperty("gravebound:ascension_path",path.id);}
    entity.setDynamicProperty("gravebound:imprint",JSON.stringify(imprint));if(record&&imprint.ascensionPath)record.ascensionPath=imprint.ascensionPath;
    if(tier>=3&&imprint.ascensionPath)applyDoctrineAppearance(entity,String(imprint.ascensionPath),mapped.legacyRank);
    applyImprint(entity,imprint,p);saveProfile(target,p);
    burstFX(entity.dimension,entity.location,3);particle(entity.dimension,"lich_crown",{x:entity.location.x,y:entity.location.y+1,z:entity.location.z});
    say(admin,entity.typeId.split(":").pop()+" administratively ascended to "+["Common","Advanced","Elite","Champion","Legendary"][tier]+".");
  }catch(e){say(admin,"Ascension failed: "+String(e).slice(0,110));}
}
function openAdminUnitActions(admin,target,entity){
  if(!requireGraveboundOperator(admin))return;
  try{if(!entity||!entity.isValid)throw new Error("The selected undead is no longer loaded.");}catch(e){say(admin,String(e));return openAdminUnitSelect(admin,target);}
  const tier=graveboundBattleRank(entity),names=["Common","Advanced","Elite","Champion","Legendary"];
  const canAscend=!entity.hasTag("gb_boss")&&!entity.hasTag("gb_temporary");
  const ascensions=canAscend?[1,2,3,4].filter(stage=>stage>tier):[];
  const labels=["Restore Full Health",...ascensions.map(stage=>"Ascend to "+names[stage]),"Dismiss This Undead","Back to Legion"];
  const body=entity.typeId.split(":").pop()+"\nTier: "+names[tier]+"\nOwner: "+target.name+"\nLocation: "+entity.dimension.id+" "+Math.floor(entity.location.x)+", "+Math.floor(entity.location.y)+", "+Math.floor(entity.location.z)+"\nSoul lineage: "+lineageName(String(entity.getDynamicProperty("gravebound:lineage")||"raw"));
  adminForm(admin,"ADMINISTRATION — UNIT DIRECTIVES",body,labels,i=>{
    if(i===0){const h=entity.getComponent("minecraft:health");if(h)h.setCurrentValue(h.effectiveMax);say(admin,"Undead health restored.");openAdminUnitActions(admin,target,entity);}
    else if(canAscend&&i>=1&&i<=ascensions.length){setAdminUnitTier(admin,target,entity,ascensions[i-1]);openAdminUnitActions(admin,target,entity);}
    else if(i===ascensions.length+1){const key=entity.getDynamicProperty("gravebound:unit_key");removeRoster(target,key);try{entity.remove();}catch{}say(admin,"Selected undead dismissed and removed from its owner\u0027s roster.");openAdminUnitSelect(admin,target);}
    else openAdminUnitSelect(admin,target);
  });
}
function openAdminEncounterTarget(admin){
  const targets=world.getAllPlayers();const labels=targets.map(adminPlayerLabel);labels.push("Back");
  adminForm(admin,"ADMINISTRATION — ENCOUNTER DIRECTOR","Choose the player location around which an administrative encounter should be staged.",labels,i=>{if(i===targets.length)return openAdminConsole(admin);openAdminEncounterTools(admin,targets[i]);});
}
function openAdminEncounterTools(admin,target){
  adminForm(admin,"ADMINISTRATION — ENCOUNTER DIRECTOR",`Target: ${target.name}\nDimension: ${target.dimension.id}\nLocation: ${Math.floor(target.location.x)}, ${Math.floor(target.location.y)}, ${Math.floor(target.location.z)}\n\nBosses become bound to this player's legion and use the existing boss-stage and signature systems. Wild hunting parties remain hostile and are not owned by the target. A forced crypt uses the same terrain-safety scan as natural generation. It rejects caves, liquids, ore and non-natural block IDs, plus uneven surfaces; Minecraft does not expose a reliable way to distinguish player-placed stone from natural stone.`,["Summon a Ritual Boss","Call a Wild Hunting Party","Force Generate a Crypt","Manage Bound Bosses","Back to Administration"],i=>{
    if(i===0){const labels=BOSSES.map(x=>x.name);labels.push("Back");adminForm(admin,"ENCOUNTER DIRECTOR — BOSS REGISTRY","Select a boss to call at the target player's location.",labels,j=>{if(j===BOSSES.length)return openAdminEncounterTools(admin,target);adminSpawnUnit(admin,target,BOSSES[j].id);openAdminEncounterTools(admin,target);});}
    else if(i===1){const n=spawnHuntPack(target.dimension,target.location,target.dimension.id,null,0);say(admin,`Wild hunting party called near ${target.name}: ${n} hostiles spawned.`);openAdminEncounterTools(admin,target);}
    else if(i===2){const site=tryGenerateCryptNearPlayer(target,true);if(site)say(admin,`Generated ${site.name} near ${target.name}. Entrance: ${site.x}, ${site.surfaceY}, ${site.z}.`);else say(admin,"Crypt generation refused: no safe, solid Overworld site was found within the search area, or a crypt is already nearby.");openAdminEncounterTools(admin,target);}
    else if(i===3)openAdminBoundBosses(admin);
    else openAdminConsole(admin);
  });
}
function openAdminBoundBosses(admin){
  const bosses=[];for(const d of allDimensions()){try{bosses.push(...d.getEntities({tags:["gb_boss"]}));}catch{}}
  const labels=bosses.map(e=>`${e.typeId.split(":").pop()}  •  Phase ${Number(e.getDynamicProperty("gravebound:boss_phase")||1)}\n§7${e.dimension.id} @ ${Math.floor(e.location.x)}, ${Math.floor(e.location.y)}, ${Math.floor(e.location.z)}§r`);labels.push("Dismiss All Bound Bosses","Back");
  adminForm(admin,"ADMINISTRATION — BOUND BOSSES",`Loaded bound bosses: ${bosses.length}. Removing a boss also attempts to clear its owner roster entry when that owner is online.`,labels,i=>{
    if(i===bosses.length){confirmAdminClearBosses(admin);return;}
    if(i===bosses.length+1)return openAdminConsole(admin);
    const e=bosses[i];const ownerId=e.getDynamicProperty("gravebound:owner"),key=e.getDynamicProperty("gravebound:unit_key");const owner=world.getAllPlayers().find(p=>p.id===ownerId);if(owner)removeRoster(owner,key);try{e.remove();}catch{}say(admin,"Bound boss dismissed.");openAdminBoundBosses(admin);
  });
}
function confirmAdminClearBosses(admin){
  adminForm(admin,"CONFIRM BOSS PURGE","§cThis removes every currently loaded entity tagged as a bound Gravebound boss across all dimensions.§r This action cannot be undone.",["Confirm — Dismiss Every Bound Boss","Cancel"],i=>{
    if(i!==0)return openAdminBoundBosses(admin);
    let removed=0;for(const d of allDimensions()){try{for(const e of d.getEntities({tags:["gb_boss"]})){const owner=world.getAllPlayers().find(p=>p.id===e.getDynamicProperty("gravebound:owner"));if(owner)removeRoster(owner,e.getDynamicProperty("gravebound:unit_key"));try{e.remove();removed++;}catch{}}}catch{}}
    say(admin,`${removed} loaded bound boss(es) dismissed.`);openAdminConsole(admin);
  });
}
function openAdminSettings(admin){
  const s=getAdminSettings();const labels=[
    `Wild Hunting Party Generation: ${s.naturalHunts?"ON":"OFF"}`,
    `Natural Crypt Generation: ${s.naturalCrypts?"ON":"OFF"}`,
    `Gravework Trial Progression: ${s.graveworkTrials?"ON":"PAUSED"}`,
    `Boss Signature Abilities: ${s.bossSignatures?"ON":"OFF"}`,
    `Natural Hunting Party Density: ${s.naturalDensity}x`,
    `Natural Crypt Discovery Density: ${s.cryptDensity}x`,
    "Restore Default World Settings",
    "Back to Administration"
  ];
  adminForm(admin,"ADMINISTRATION — WORLD SYSTEMS",`These settings are saved as world-level Gravebound data and apply to all players.\n\nNatural crypts are persistent underground structures placed only after a terrain safety scan finds a suitable, solid Overworld site. Caves, liquids, ores and non-natural block IDs are rejected; identical player-placed natural stone cannot always be distinguished from terrain. Turning generation off preserves existing crypts and their progress. Density changes generation chance and spacing; it does not change crypt difficulty.\n\nWild party generation affects newly spawned natural packs; existing wild packs continue their current behaviour until defeated or cleared. Pausing gravework trials preserves their current wave and pending timer. Disabling boss signatures stops scripted boss attacks but not ordinary entity attacks or stage transitions.`,labels,i=>{
    const q={...getAdminSettings()};const choices=[0.5,1,1.5,2];
    if(i===0){q.naturalHunts=!q.naturalHunts;saveAdminSettings(q);openAdminSettings(admin);}
    else if(i===1){q.naturalCrypts=!q.naturalCrypts;saveAdminSettings(q);openAdminSettings(admin);}
    else if(i===2){q.graveworkTrials=!q.graveworkTrials;saveAdminSettings(q);openAdminSettings(admin);}
    else if(i===3){q.bossSignatures=!q.bossSignatures;saveAdminSettings(q);openAdminSettings(admin);}
    else if(i===4){const idx=choices.indexOf(q.naturalDensity);q.naturalDensity=choices[(idx+1)%choices.length];saveAdminSettings(q);openAdminSettings(admin);}
    else if(i===5){const idx=choices.indexOf(q.cryptDensity);q.cryptDensity=choices[(idx+1)%choices.length];saveAdminSettings(q);openAdminSettings(admin);}
    else if(i===6){saveAdminSettings({...ADMIN_SETTINGS_DEFAULT});say(admin,"Gravebound world settings restored to defaults.");openAdminSettings(admin);}
    else openAdminConsole(admin);
  });
}
function openAdminDiagnostics(admin){
  let total=0,owned=0,bosses=0,wild=0,trial=0;const lines=[];
  for(const d of allDimensions()){
    let entities=[];try{entities=d.getEntities().filter(e=>String(e.typeId||"").startsWith("gravebound:"));}catch{}
    const nOwned=entities.filter(e=>e.hasTag("gb_owned")).length;
    const nBoss=entities.filter(e=>e.hasTag("gb_boss")).length;
    const nWild=entities.filter(e=>e.hasTag("gb_hunt_member")&&!e.hasTag("gb_site_encounter")).length;
    const nTrial=entities.filter(e=>e.hasTag("gb_site_encounter")).length;
    total+=entities.length;owned+=nOwned;bosses+=nBoss;wild+=nWild;trial+=nTrial;
    lines.push(`${d.id}: ${entities.length} Gravebound entities • ${nOwned} owned • ${nWild} wild • ${nTrial} trial guards`);
  }
  const s=getAdminSettings();const cryptLedger=getCryptLedger();if(!cryptLedger){say(admin,"Crypt records are quarantined. World diagnostics cannot safely read them.");return openAdminConsole(admin);}const cryptSites=cryptLedger.sites;const cryptActive=cryptSites.filter(x=>!x.cleared).length;const cryptCleared=cryptSites.length-cryptActive;
  adminForm(admin,"ADMINISTRATION — WORLD DIAGNOSTICS",`§fLOADED ENTITY TOTALS§r\n${total} Gravebound entities\n${owned} owned legion entities • ${bosses} bound bosses\n${wild} wild hunting-party members • ${trial} gravework trial guards\n\n§fPERSISTENT WORLD SITES§r\n${cryptSites.length} natural crypt records • ${cryptActive} active • ${cryptCleared} sealed\n\n§fDIMENSION BREAKDOWN§r\n${lines.join("\n")}\n\n§fWORLD SETTINGS§r\nNatural parties ${s.naturalHunts?"ON":"OFF"} • Density ${s.naturalDensity}x\nNatural crypts ${s.naturalCrypts?"ON":"OFF"} • Density ${s.cryptDensity}x\nGravework trials ${s.graveworkTrials?"ON":"PAUSED"}\nBoss signatures ${s.bossSignatures?"ON":"OFF"}\n\n§8Entity counts include loaded entities only. Site records persist even when their chunks are unloaded.§r`,["Clear Wild Hunting Parties","Back to Administration"],i=>{
    if(i===0)confirmAdminClearWild(admin);else openAdminConsole(admin);
  });
}
function confirmAdminClearWild(admin){
  adminForm(admin,"CONFIRM WILD ENCOUNTER CLEANUP","This removes currently loaded natural hunting-party members. Gravework trial guards and owned legion undead are excluded.",["Confirm — Clear Wild Hunting Parties","Cancel"],i=>{
    if(i!==0)return openAdminDiagnostics(admin);
    let removed=0;for(const d of allDimensions()){try{for(const e of d.getEntities({tags:["gb_hunt_member"]})){if(e.hasTag("gb_site_encounter")||e.hasTag("gb_owned"))continue;try{e.remove();removed++;}catch{}}}catch{}}
    say(admin,`${removed} wild hunting-party member(s) removed.`);openAdminDiagnostics(admin);
  });
}
// ─────────────────────────────────────────────────────────────────────────────

const HANDBOOK_CHAPTERS = [
  {id:"begin",title:"I. The First Awakening",icon:"textures/items/necromancers_grimoire",body:`§5THE FIRST AWAKENING§r

You are a Gravebound Necromancer. Your Grimoire is the entrance to your powers and records. Your Soul Lantern opens your stored soul ledger.

Your first supplies are placed in your inventory when you enter the world for the first time: a Grimoire, Soul Lantern, Bound Bone and Raw Souls.

§dBEGIN HERE§r
1. Keep the Necromancer's Grimoire in your inventory.
2. Use it to open your central menu.
3. Read the Summoning and Soul Ledger chapters before attempting advanced rites.
4. Use the Grimoire again whenever you need to return.`},
  {id:"summon",title:"II. Calling the Legion",icon:"textures/items/warrior_soul",body:`§5CALLING THE LEGION§r

Open the Grimoire and choose §dSummon Legion§r. The list shows the undead currently available to your rank and Ritual Tier. Select an entry to attempt its summoning rite.

Every summon has requirements. The menu displays its mana cost, required souls, and any additional Soul Cores or Eclipse Hearts. The rite consumes the listed resources.

Your current rank, mana and Ritual Tier are shown in the Grimoire. If a unit is not listed, you have not met its unlock requirements yet.

§7First available rite§r
The Bone Guard is the first standard summon. It requires 32 mana, Warrior Souls ×2 and Raw Soul ×1, with Rank Initiate and Ritual Tier 1.`},
  {id:"souls",title:"III. Souls & the Ledger",icon:"textures/items/sovereign_soul",body:`§5SOULS & THE LEDGER§r

Your Soul Lantern opens the Soul Vault & Ledger. It displays your persistent reserves and recorded soul imprints. The Grimoire also contains the same vault.

Souls are not interchangeable: each summon lists the exact soul types it consumes. The ledger records Raw, Beast, Warrior, Arcane, Ancient, Sovereign, Void and Refined Souls.

The vault contains rites for refining souls, forging Soul Cores, and working with soul resonance and mutation records. Read each rite's displayed cost before confirming it.

§7Remember§r: a soul reserve is a resource ledger, not a general currency. Check the exact recipe before spending.`},
  {id:"growth",title:"IV. Rank, Mana & Mastery",icon:"textures/items/arcane_soul",body:`§5RANK & MASTERY§r

Your profile records XP, rank, mana, maximum mana, school mastery and Ritual Tier. Rank rises as you earn XP through gameplay. Higher ranks unlock stronger summons and further powers.

The four schools are Bonecraft, Wraithcraft, Bloodcraft and Soulweaving. Open School Mastery from the Grimoire to inspect your current levels and available progression.

Ritual Tier is a separate progression gate. A high rank alone does not satisfy a summon that requires a higher Ritual Tier.

Open Necromancer Profile to inspect your ascension progress and remaining XP to the next rank.`},
  {id:"rites",title:"V. Altars, Rites & Spells",icon:"textures/items/soul_crucible",body:`§5ALTARS & RITES§r

The world contains dedicated Gravebound workstations. Interacting with a Soul Altar opens the Ritual Codex; a Bone Forge opens the evolution rites; a Soul Crucible opens the Soul Vault; and a Grave Spire opens Legion Command.

The Soul Staff opens the Spell Codex. The staff channels the rite you select. The spell list shows its mana cost and description; spells are unlocked through necromancer rank.

If a workstation does not respond, make sure you are interacting with the actual Gravebound block and that the required pack scripts are enabled.`},
  {id:"legion",title:"VI. Commanding the Dead",icon:"textures/items/warrior_soul",body:`§5COMMANDING THE DEAD§r

Legion Command is where you manage your bound undead, squads, formations, doctrines and Generals. Your profile records permanent roster entries; temporary reinforcements and bosses are tracked separately.

Individual undead can develop identities, ascension paths, learned instincts and personal evolution. Keep permanent units alive: fallen units are recorded in the Unit Chronicle, but a chronicle entry does not mean the unit remains in your active legion.

Use the Legion Registry in your Necromancer Profile to inspect your roster and the available command systems.`},
  {id:"advanced",title:"VII. Beyond the First Grave",icon:"textures/items/lich_crown",body:`§5ADVANCED NECROMANCY§r

As your rank and Ritual Tier rise, the Grimoire reveals more advanced summons, spellwork, soul crafting, graveworks, crypt encounters and Lichdom. These systems have their own requirements and risks.

The handbook is an introduction, not a substitute for the exact costs and conditions shown by each rite. Always inspect a menu's description before committing scarce resources.

§8The Veil remembers every oath. Your dossier remembers every ascent.§r`}
];
function markHandbookRead(player,id){const p=getProfile(player);if(!p.guide||typeof p.guide!=="object")p.guide={};if(!Array.isArray(p.guide.read))p.guide.read=[];if(!p.guide.read.includes(id))p.guide.read.push(id);saveProfile(player,p);}
function openHandbookChapter(player,index){const chapter=HANDBOOK_CHAPTERS[index];if(!chapter)return openHandbook(player);markHandbookRead(player,chapter.id);openForm(player,chapter.title,`§8╔════════ THE GRIMOIRE ════════╗§r

${chapter.body}

§8╚══════════════════════════════╝§r`,["Previous Chapter","Return to Handbook","Next Chapter","Return to Grimoire"],i=>{if(i===0)openHandbookChapter(player,Math.max(0,index-1));else if(i===1)openHandbook(player);else if(i===2)openHandbookChapter(player,Math.min(HANDBOOK_CHAPTERS.length-1,index+1));else openGrimoire(player);},["textures/items/ancient_soul","textures/items/necromancers_grimoire","textures/items/ancient_soul","textures/items/necromancers_grimoire"]);}
function openHandbook(player){const p=getProfile(player);const read=new Set(p.guide?.read||[]);const labels=HANDBOOK_CHAPTERS.map(x=>`${read.has(x.id)?"§a✓§r":"§8○§r"} ${x.title}`);labels.push("First Summoning — Guided Steps","Return to Grimoire");openForm(player,"✦ THE NECROMANCER'S HANDBOOK ✦",`§5A FIELD GUIDE TO THE GRAVEBOUND ARTS§r
§8━━━━━━━━━━━━━━━━━━━━━━━━━━§r
This is your living reference. Begin with the First Awakening, then consult each chapter as your knowledge grows. Read chapters at your own pace; you can return here at any time.

§dChapters studied: ${read.size}/${HANDBOOK_CHAPTERS.length}§r
§8━━━━━━━━━━━━━━━━━━━━━━━━━━§r`,labels,i=>{if(i< HANDBOOK_CHAPTERS.length)openHandbookChapter(player,i);else if(i===HANDBOOK_CHAPTERS.length)openFirstSummoningGuide(player);else openGrimoire(player);},HANDBOOK_CHAPTERS.map(x=>x.icon).concat(["textures/items/warrior_soul","textures/items/necromancers_grimoire"]));}
function openFirstSummoningGuide(player){const p=getProfile(player);const first=SUMMONS.find(x=>x.id==="skeletal_thrall");const haveMana=Math.floor(p.mana)>=first.mana;const haveWarrior=(p.souls.warrior||0)>=2;const haveRaw=(p.souls.raw||0)>=1;openForm(player,"✦ THE FIRST SUMMONING ✦",`§5A guided field instruction§r

§fSTEP 1 — OPEN THE GRIMOIRE§r
Use the Necromancer's Grimoire and select Summon Legion.

§fSTEP 2 — FIND THE SKELETAL THRALL§r
It is the first standard summon and should be available at Initiate rank, Ritual Tier 1.

§fSTEP 3 — CHECK THE OFFERING§r
Required: 32 mana, Warrior Souls ×2, Raw Soul ×1.

§fYOUR CURRENT RESERVES§r
Mana: ${Math.floor(p.mana)}/${p.maxMana} ${haveMana?"§a✓":"§c✗"}
Warrior Souls: ${p.souls.warrior||0}/2 ${haveWarrior?"§a✓":"§c✗"}
Raw Souls: ${p.souls.raw||0}/1 ${haveRaw?"§a✓":"§c✗"}

${haveMana&&haveWarrior&&haveRaw?"§aYou currently meet the listed resource costs. Open Summon Legion to perform the rite.":"§eYou do not yet hold every required resource. Gather what is missing, then return here."}`, ["Open Summon Legion","Read Summoning Chapter","Return to Handbook"],i=>{if(i===0)openSummons(player);else if(i===1)openHandbookChapter(player,1);else openHandbook(player);},["textures/items/warrior_soul","textures/items/necromancers_grimoire","textures/items/necromancers_grimoire"]);}
function openFirstAwakening(player){const p=getProfile(player);if(!p.guide||typeof p.guide!=="object")p.guide={};p.guide.introSeen=true;saveProfile(player,p);openForm(player,"✦ THE VEIL HAS CHOSEN ✦",`§5GRAVEBOUND: RISE OF THE NECROMANCER§r
§8━━━━━━━━━━━━━━━━━━━━━━━━━━§r
You have crossed the threshold. The Grimoire is your command centre; the Soul Lantern keeps your soul ledger. Your first supplies have been placed in your inventory.

You are not expected to know these arts already. The Necromancer's Handbook explains the essentials and can be reopened whenever you need it.

§dYour first task§r
Read The First Awakening, then follow the First Summoning guide. Do not spend rare souls before checking a rite's costs.

§8The dead will answer. Learn first how to command them.§r`,["Open the Handbook","Enter the Grimoire","Later"],i=>{if(i===0)openHandbook(player);else if(i===1)openGrimoire(player);},["textures/items/necromancers_grimoire","textures/items/lich_crown","textures/items/ancient_soul"]);}
function openGrimoire(player){
  const p=getProfile(player),loaded=ownedUnits(player);
  const permanent=loaded.filter(x=>!x.hasTag("gb_temporary")&&!x.hasTag("gb_boss")).length;
  const temporary=loaded.filter(x=>x.hasTag("gb_temporary")).length;
  const options=["Getting Started — guided path","Legion — summon, command & evolve","Soulcraft — souls, refining & fusion","Rituals — altar, unique undead & bosses","Character — profile, schools & spells","Handbook — learn the systems"];
  const icons=["textures/items/necromancers_grimoire",DOSSIER_ICONS.legion,DOSSIER_ICONS.vault,DOSSIER_ICONS.rituals,DOSSIER_ICONS.profile,"textures/items/necromancers_grimoire"];
  if(isGraveboundOperator(player)){options.push("§cAdministration§r");icons.push(DOSSIER_ICONS.admin);}
  options.push("Close the Grimoire");icons.push("textures/items/necromancers_grimoire");
  const body=`§d${player.name}§r • ${unlockedEpithets(p).find(x=>x.id===p.epithet)?.name||"Gravebound Initiate"}
${RANKS[p.rank].name} • ${p.xp.toLocaleString()} XP
Mana ${Math.floor(p.mana)}/${p.maxMana} • Ritual Tier ${p.ritualTier}/4
Legion ${permanent}/20 • Reinforcements ${temporary}/4

§fWHERE TO GO§r
New player? Start with Getting Started.
Need undead? Open Legion.
Working with souls? Open Soulcraft.
Special summons? Visit the Ritual Chamber.

§8Each section groups related actions. Costly or permanent rites show a review screen before resources are spent.§r`;
  const open=i=>{
    if(i===0)openGettingStarted(player);
    else if(i===1)openLegionHub(player);
    else if(i===2)openVault(player);
    else if(i===3)openRitualHub(player);
    else if(i===4)openCharacterHub(player);
    else if(i===5)openHandbook(player);
    else if(i===6&&isGraveboundOperator(player))openAdminConsole(player);
  };
  const form=new ActionFormData().title("✦ GRIMOIRE OF THE GRAVE ✦").body(body);
  for(let i=0;i<options.length;i++)form.button(options[i],icons[i]);
  form.show(player).then(response=>{
    if(response.canceled||response.selection===undefined||response.selection===options.length-1)return;
    open(response.selection);
  }).catch(error=>{
    try{console.warn(`[Gravebound] custom Grimoire form unavailable; using native fallback: ${error}`);}catch{}
    openForm(player,"✦ GRIMOIRE OF THE GRAVE ✦",body,options,i=>{if(i===options.length-1)return;open(i);},icons);
  });
}
function openGettingStarted(player){
  const p=getProfile(player);
  const body=`A simple route through the first hours. You can return here at any time.

§f1 • LEARN§r
Read the Handbook for controls, souls, ranks and survival.

§f2 • GATHER§r
Defeat hostile creatures. Your kills and your owned undead's kills both feed your Soul Ledger.

§f3 • BIND§r
Open Legion → Summon. Check the mana, soul costs and rank requirement before binding.

§f4 • COMMAND§r
Open Legion → Commands to order your undead to Follow, Guard or Assault.

§f5 • GROW§r
Earn XP to raise your rank. Use Soulcraft to refine souls and the Ritual Chamber to improve altar rites.

§fYOUR CURRENT POSITION§r
${RANKS[p.rank].name} • ${p.xp} XP • ${Math.floor(p.mana)}/${p.maxMana} mana • Ritual Tier ${p.ritualTier}/4

§8Tip: do not spend rare souls just because a recipe is available. Read the review screen first.§r`;
  openForm(player,"GETTING STARTED — FIELD GUIDE",body,["Open Handbook","Summon your first legion","Learn Legion Commands","Return to Grimoire"],i=>{if(i===0)openHandbook(player);else if(i===1)openSummons(player);else if(i===2)openCommands(player);else openGrimoire(player);},["textures/items/necromancers_grimoire","textures/items/warrior_soul",DOSSIER_ICONS.legion,DOSSIER_ICONS.back]);
}
function openLegionHub(player){
  const p=getProfile(player),loaded=ownedUnits(player);
  const permanent=loaded.filter(e=>!e.hasTag("gb_temporary")&&!e.hasTag("gb_boss")).length;
  const body=`Your army, its orders and its growth live here.

Permanent legion: ${permanent}/20
Temporary reinforcements: ${loaded.filter(e=>e.hasTag("gb_temporary")).length}/4
Bound bosses: ${loaded.filter(e=>e.hasTag("gb_boss")).length}/1
Saved roster entries: ${p.units.length}

§8Choose Summon to bind a permanent unit. Use Commands to direct the army. Use Unit Forge to evolve a nearby permanent undead.§r`;
  openForm(player,"LEGION — COMMAND & GROWTH",body,["Summon permanent undead","Command the legion","Unit Forge — ascension & evolution","Legion registry & unit records","Temporary reinforcements","Back to Grimoire"],i=>{if(i===0)openSummons(player);else if(i===1)openCommands(player);else if(i===2)openEvolution(player);else if(i===3)openDossierLegion(player);else if(i===4)openTemporary(player);else openGrimoire(player);},["textures/items/warrior_soul",DOSSIER_ICONS.legion,"textures/items/soul_core",DOSSIER_ICONS.registry,"textures/items/raw_soul",DOSSIER_ICONS.back]);
}
function openRitualHub(player){
  const p=getProfile(player);
  const body=`Ritual Tier ${p.ritualTier}/4 • Rank ${RANKS[p.rank].name}

§fSUMMONING§r
Ordinary undead are bound from the Legion menu.

§fALTAR RITES§r
Unique undead and ritual bosses require a nearby Soul Altar. Some also require physical catalysts.

§fSOUL CRUCIBLE§r
Resonance fusion and personal soulcraft use a Soul Crucible. Read each cost before confirming.

§8The review screen explains required station, rank, ritual tier, mana, souls and catalysts before a rite is attempted.§r`;
  openForm(player,"RITUAL CHAMBER — CHOOSE A RITE",body,["Unique undead & ritual bosses","Upgrade Ritual Tier","Soul Resonance fusion","Back to Grimoire"],i=>{if(i===0)openRituals(player);else if(i===1)openRitualUpgradeReview(player);else if(i===2)openSoulFusion(player);else openGrimoire(player);},[DOSSIER_ICONS.rituals,"textures/items/soul_altar","textures/items/sovereign_soul",DOSSIER_ICONS.back]);
}
function openCharacterHub(player){
  const p=getProfile(player);
  const body=`Necromancer rank: ${RANKS[p.rank].name}
Mana: ${Math.floor(p.mana)}/${p.maxMana}
School Points: ${p.schoolPoints}
Ritual Tier: ${p.ritualTier}/4
Lichdom: ${p.lichdom?"Attained":"Not yet attained"}

§8Profile and records are read-only. School Mastery spends School Points. Spells and Lichdom have their own requirements and costs.§r`;
  openForm(player,"CHARACTER — PROFILE & ARCANA",body,["Necromancer profile & records","School Mastery","Spell Codex","Lichdom Ascension","Back to Grimoire"],i=>{if(i===0)openProfile(player);else if(i===1)openSchools(player);else if(i===2)openSpellCodex(player);else if(i===3)openLichdom(player);else openGrimoire(player);},[DOSSIER_ICONS.profile,DOSSIER_ICONS.mastery,DOSSIER_ICONS.spells,DOSSIER_ICONS.lichdom,DOSSIER_ICONS.back]);
}
function soulCostText(costs){return Object.entries(costs||{}).map(([k,v])=>`${k} ${v}`).join(", ")||"none";}
function openSummons(player){
  const p=getProfile(player),list=SUMMONS.filter(x=>x.rank<=p.rank&&x.ritual<=p.ritualTier&&(!EXOTIC_SUMMONS.has(x.id)||(p.exoticDiscoveries||[]).includes(x.id)));
  const labels=list.map(x=>`${x.name}\n§7${x.desc}\n§d${x.mana} mana • ${soulCostText(x.souls)}${x.cores?` • ${x.cores} Soul Core`:``}${x.hearts?` • ${x.hearts} Eclipse Heart`:``}§r`);labels.push("Back to Legion");
  openForm(player,"LEGION — SUMMON REGISTRY",`Choose an undead to review its exact cost and requirements. Nothing is spent until you confirm.\n\nRank ${RANKS[p.rank].name} • Mana ${Math.floor(p.mana)}/${p.maxMana} • Ritual Tier ${p.ritualTier}/4\nPermanent legion: ${p.units.filter(x=>!x.temp&&!x.boss).length}/20`,labels,i=>{if(i===list.length)return openLegionHub(player);openSummonReview(player,list[i]);});
}
function openSummonReview(player,def,opts={}){
  if(!def){say(player,"That summon is no longer available.");return openLegionHub(player);}
  const p=getProfile(player),temp=!!opts.temp,boss=!!opts.boss||BOSSES.some(x=>x.id===def.id),unique=UNIQUE.some(x=>x.id===def.id)||boss;
  const mana=temp?Math.ceil(def.mana*1.6):def.mana,souls=temp?{}:(def.souls||{});
  const missing=[];
  if(p.rank<def.rank)missing.push(`Necromancer rank ${RANKS[def.rank].name}`);
  if(p.ritualTier<def.ritual)missing.push(`Ritual Tier ${def.ritual}`);
  if(EXOTIC_SUMMONS.has(def.id)&&!(p.exoticDiscoveries||[]).includes(def.id))missing.push("discover this exotic encounter first");
  if(p.mana<mana)missing.push(`${mana} mana`);
  for(const [k,v] of Object.entries(souls))if((Number(p.souls[k])||0)<v)missing.push(`${v} ${lineageName(k)} Souls`);
  if(!temp&&def.cores&&countItem(player,"gravebound:soul_core")<def.cores)missing.push(`${def.cores} Soul Core catalyst(s)`);
  if(!temp&&def.hearts&&countItem(player,"gravebound:eclipse_heart")<def.hearts)missing.push(`${def.hearts} Eclipse Heart catalyst(s)`);
  if(unique&&!nearbyBlock(player,"gravebound:soul_altar",6))missing.push("Soul Altar within 6 blocks");
  const loaded=ownedUnits(player);
  if(temp&&loaded.filter(e=>e.hasTag("gb_temporary")).length>=4)missing.push("free temporary reinforcement slot");
  if(boss&&loaded.some(e=>e.hasTag("gb_boss")))missing.push("free bound boss slot");
  if(!temp&&!boss&&p.units.filter(x=>!x.temp&&!x.boss).length>=20)missing.push("free permanent legion slot");
  const ready=missing.length===0;
  const costLines=Object.entries(souls).map(([k,v])=>`${v} ${lineageName(k)} Soul(s)`).join("\n")||"No soul cost";
  const catalysts=[def.cores?`${def.cores} Soul Core(s)`:null,def.hearts?`${def.hearts} Eclipse Heart(s)`:null].filter(Boolean).join("\n")||"None";
  const body=`§fSUMMON REVIEW§r\n${def.name}\n${def.desc}\n\n§fREQUIREMENTS§r\nRank: ${RANKS[def.rank].name}\nRitual Tier: ${def.ritual}/4${unique?"\nStation: Soul Altar within 6 blocks":""}\n\n§fCOST ON CONFIRMATION§r\nMana: ${mana}${temp?" (temporary reinforcement)":""}\n${costLines}\nPhysical catalysts: ${catalysts}\n\n${ready?"§aAll requirements are met.§r":`§cStill required: ${missing.join(", ")}§r`}\n\n§8You can cancel safely. Costs are only attempted after confirmation and are rechecked by the summoning system.§r`;
  openForm(player,"LEGION — CONFIRM SUMMON",body,[ready?"Confirm summon":"Requirements not met","Cancel — return to Legion"],i=>{if(i===1)return temp?openTemporary(player):unique?openRituals(player):openSummons(player);if(ready)spawnUnit(player,def.id,{...opts,temp,ritual:unique,boss});},["textures/items/warrior_soul",DOSSIER_ICONS.back]);
}
function openVault(player){
  const p=getProfile(player),total=SOUL_KEYS.reduce((n,k)=>n+(Number(p.souls[k])||0),0);
  const lines=SOUL_KEYS.map(k=>`${lineageName(k)}: ${Number(p.souls[k])||0}`).join("\n");
  const recent=(p.soulRecords||[]).slice(-4).reverse().map(x=>`${x.quality||"Unknown"} ${lineageName(x.kind)} • ${x.trait||"Unshaped"} • ${Number(x.potential||0).toFixed(1)}/5`).join("\n")||"No recorded imprints yet.";
  const body=`Soul reserves: ${total}\n\n${lines}\n\n§fRECENT IMPRINTS§r\n${recent}\n\n§fWHAT THESE ACTIONS DO§r\nRefining: converts 3 Raw + 1 Arcane + 20 mana into 1 Refined Soul.\nSoul Core: forges a physical catalyst.\nResonance: permanently fuses one archetype into one eligible undead.\nMutation Chronicle: reviews unlocked mutation strains.\n\n§8No resources are spent by opening this ledger.§r`;
  openForm(player,"SOUL VAULT — RESERVES & SOULCRAFT",body,["Refine Raw Souls","Forge a Soul Core","Soul Resonance — permanent fusion","Mutation Chronicle","Back to Grimoire"],i=>{if(i===0)openSoulRefining(player);else if(i===1)openSoulCoreReview(player);else if(i===2)openSoulFusion(player);else if(i===3)openMutationChronicle(player);else openGrimoire(player);},["textures/items/refined_soul",DOSSIER_ICONS.forge,"textures/items/sovereign_soul","textures/items/ancient_soul",DOSSIER_ICONS.back]);
}
function openSoulRefining(player){
  const p=getProfile(player),max=maxRefinementBatch(p),choices=[];
  if(max>=1)choices.push({amount:1,label:"Refine 1 Soul"});
  if(max>=5)choices.push({amount:5,label:"Refine 5 Souls"});
  if(max>1&&max!==5)choices.push({amount:max,label:`Refine maximum (${max})`});
  const labels=choices.map(x=>x.label);labels.push("Back to Soul Vault");
  const body=`§fRECIPE PER SOUL§r\n3 Raw Souls + 1 Arcane Soul + 20 Mana → 1 Refined Soul\n\n§fAVAILABLE BATCH§r\nYou can currently refine up to ${max} soul${max===1?"":"s"}. Choose a small batch or refine the maximum affordable amount (up to 64 at once).\n\n§fYOUR RESERVES§r\nRaw: ${p.souls.raw||0} • Arcane: ${p.souls.arcane||0} • Mana: ${Math.floor(p.mana)} • Refined: ${p.souls.refined||0}\n\n§8Choosing a batch only opens a review. Nothing is spent until you confirm.§r`;
  openForm(player,"SOUL REFINERY — CHOOSE BATCH",body,labels,i=>{if(i===choices.length)return openVault(player);openSoulRefinementReview(player,choices[i].amount);},choices.map(()=> "textures/items/refined_soul").concat([DOSSIER_ICONS.back]));
}
function openSoulRefinementReview(player,amount){
  const p=getProfile(player),batch=Math.max(1,Math.min(64,Math.floor(Number(amount)||1)));
  const max=maxRefinementBatch(p),ready=batch<=max;
  const raw=Number(p.souls.raw)||0,arcane=Number(p.souls.arcane)||0,mana=Math.floor(p.mana),refined=Number(p.souls.refined)||0;
  const body=`§cFINAL RECIPE REVIEW§r\nRefine ${batch} Refined Soul${batch===1?"":"s"}\n\n§fINPUTS TO CONSUME§r\nRaw Souls: ${batch*3}\nArcane Souls: ${batch}\nMana: ${batch*20}\n\n§fPROJECTED RESERVES§r\nRaw: ${raw-batch*3} • Arcane: ${arcane-batch} • Mana: ${mana-batch*20}\nRefined Souls: ${refined} → ${refined+batch}\n\n${ready?"§aAll requirements are met.§r":"§cYour reserves changed. Choose a smaller batch.§r"}\n§8The transaction is rechecked at confirmation. If the profile cannot save, the ingredients are restored.§r`;
  openForm(player,"SOUL REFINERY — CONFIRM",body,[ready?`Confirm: refine ${batch}`:"Requirements not met","Cancel — keep my souls"],i=>{if(i===1)return openVault(player);if(!ready)return openSoulRefining(player);refineSouls(player,batch);openVault(player);},["textures/items/refined_soul",DOSSIER_ICONS.back]);
}
function openSoulCoreReview(player){
  const p=getProfile(player),cost={beast:4,warrior:4,arcane:2},ready=p.mana>=60&&Object.entries(cost).every(([k,v])=>(Number(p.souls[k])||0)>=v);
  const body=`§fRECIPE§r\n60 Mana + 4 Beast + 4 Warrior + 2 Arcane Souls\n\n§fOUTPUT§r\n1 physical Soul Core catalyst\n\n§fYOUR RESERVES§r\nMana: ${Math.floor(p.mana)}/60\nBeast: ${p.souls.beast||0}/4 • Warrior: ${p.souls.warrior||0}/4 • Arcane: ${p.souls.arcane||0}/2\n\n${ready?"§aAll requirements met.§r":"§cRequirements not met. No resources will be spent.§r"}\n§8A Soul Core is an inventory item used by certain advanced rites.§r`;
  openForm(player,"SOUL FORGE — REVIEW RECIPE",body,[ready?"Confirm: forge Soul Core":"Requirements not met","Back to Soul Vault"],i=>{if(i===1)return openVault(player);if(ready)forgeSoulCore(player);openVault(player);},["textures/items/soul_core",DOSSIER_ICONS.back]);
}
function openMutationChronicle(player){
  const p=getProfile(player);const known=new Set(p.mutationLegacy||[]);const recent=(p.mutationChronicle||[]).slice(-5).reverse();
  const labels=SOUL_MUTATIONS.map(m=>`${m.name}  •  ${known.has(m.id)?"§a[AWAKENED]§r":"§8[UNAWAKENED]§r"}\n§7${m.desc}§r`);labels.push("Return to Soul Vault");
  const recentText=recent.map(x=>`${SOUL_MUTATIONS.find(m=>m.id===x.id)?.name||x.id} — ${x.species||"Unknown bearer"}`).join("\n")||"No awakenings recorded yet.";
  openForm(player,"THE SOUL CHRONICLE — MUTATION REGISTER",`§5A permanent record of hybrid soul strains awakened within your legion.§r\n\nDistinct strains mastered: ${(p.mutationLegacy||[]).length}/8 • Chronicle entries retained: ${(p.mutationChronicle||[]).length}\n\nRecent awakenings\n${recentText}\n\nSelect a strain to inspect its bloodline requirements and combat identity.`,labels,i=>{if(i===SOUL_MUTATIONS.length)return openVault(player);openMutationRecord(player,SOUL_MUTATIONS[i].id);});
}
function openMutationRecord(player,id){
  const p=getProfile(player);const m=SOUL_MUTATIONS.find(x=>x.id===id);if(!m)return openMutationChronicle(player);
  const awakened=(p.mutationLegacy||[]).includes(id);const requirements=Object.entries(m.requires).map(([kind,amount])=>`${lineageName(kind)} × ${amount}`).join(" + ");
  const body=`§5${m.name.toUpperCase()}§r\n${m.desc}\n\n§fLINEAGE REQUIREMENT§r\n${requirements}\n\n§fINHERITED PASSIVE§r\n${m.passive}\n\n§fSIGNATURE POWER§r\n${m.signature}\n\n§fCHRONICLE STATUS§r\n${awakened?"§aThis strain has been recorded in your necromantic legacy.":"§8This strain has not yet been awakened."}\n\n§8A bearer can preserve at most two mutation strains.§r`;
  openForm(player,"SOUL MUTATION — STRAIN RECORD",body,["Return to Mutation Chronicle"],()=>openMutationChronicle(player));
}
function openSoulFusion(player){
  const p=getProfile(player);
  const labels=SOUL_RESONANCES.map(x=>`${x.name} — Rank ${RANKS[x.rank].name} / Rite ${x.ritual}\n§7${x.desc}\n§d${x.mana} mana • ${soulCostText(x.souls)}§r`);labels.push("Back to Soul Vault");
  openForm(player,"SOUL CRUCIBLE — RESONANCE FUSION",`Select a permanent soul archetype, then choose the exact legion bearer. The fusion is irreversible and each undead can carry only one Resonance.\n\nCurrent rank: ${RANKS[p.rank].name} • Ritual Tier ${p.ritualTier}/4`,labels,i=>{if(i===labels.length-1)return openVault(player);openResonanceBearer(player,SOUL_RESONANCES[i]);});
}
function openResonanceBearer(player,path){
  const crucible=findNearbyBlock(player,"gravebound:soul_crucible",6);
  if(!crucible){say(player,"Soul Resonance must be forged beside a Soul Crucible within six blocks.");return;}
  const units=ownedUnits(player).filter(e=>!e.hasTag("gb_temporary")&&!e.hasTag("gb_boss")&&!String(e.getDynamicProperty("gravebound:resonance")||""));
  units.sort((a,b)=>distance(a.location,crucible)-distance(b.location,crucible));
  const eligible=units.filter(e=>distance(e.location,crucible)<=12).slice(0,20);
  if(!eligible.length){say(player,"No unawakened permanent legion unit is within 12 blocks of the Soul Crucible. No resources were spent.");return openSoulFusion(player);}
  const labels=eligible.map(e=>`${e.typeId.split(":").pop()} • ${["Common","Advanced","Elite","Champion","Legendary"][graveboundBattleRank(e)]} • ${Math.floor(distance(e.location,crucible))} blocks from Crucible`);
  labels.push("Back to Resonance Paths");
  openForm(player,"SOUL RESONANCE — SELECT BEARER",`${path.name}\n${path.desc}\nCost: ${path.mana} mana • ${soulCostText(path.souls)}\n\nChoose the exact permanent legion undead to receive this resonance. The next screen reviews the permanent choice before anything is spent.`,labels,i=>{if(i===labels.length-1)return openSoulFusion(player);openResonanceReview(player,path,eligible[i]);});
}
function openResonanceReview(player,path,e){
  if(!path||!e){say(player,"The selected resonance or bearer is no longer available.");return openSoulFusion(player);}
  const p=getProfile(player);
  let name="Unknown undead",rank="Unknown",valid=false;
  try{valid=!!e.isValid&&e.getDynamicProperty("gravebound:owner")===player.id&&!e.hasTag("gb_temporary")&&!e.hasTag("gb_boss")&&!String(e.getDynamicProperty("gravebound:resonance")||"");name=String(e.getDynamicProperty("gravebound:unit_name")||e.typeId.split(":").pop());rank=["Common","Advanced","Elite","Champion","Legendary"][graveboundBattleRank(e)];}catch{}
  const crucible=findNearbyBlock(player,"gravebound:soul_crucible",6);
  const ready=valid&&!!crucible&&distance(e.location,crucible)<=12&&p.rank>=path.rank&&p.ritualTier>=path.ritual&&p.mana>=path.mana&&Object.entries(path.souls||{}).every(([k,v])=>(Number(p.souls[k])||0)>=v);
  const missing=[];
  if(!crucible)missing.push("Soul Crucible within 6 blocks");
  if(p.rank<path.rank)missing.push(`Necromancer rank ${RANKS[path.rank].name}`);
  if(p.ritualTier<path.ritual)missing.push(`Ritual Tier ${path.ritual}`);
  if(p.mana<path.mana)missing.push(`${path.mana} mana`);
  for(const [k,v] of Object.entries(path.souls||{}))if((Number(p.souls[k])||0)<v)missing.push(`${v} ${lineageName(k)} Souls`);
  if(!valid)missing.push("Eligible permanent bearer (not already fused)");
  if(crucible&&valid&&distance(e.location,crucible)>12)missing.push("Bearer within 12 blocks of Crucible");
  const body=`§fPERMANENT RESONANCE REVIEW§r\nBearer: ${name} • ${rank}\nArchetype: ${path.name}\n${path.desc}\n\n§fREQUIREMENTS§r\nRank: ${RANKS[path.rank].name}\nRitual Tier: ${path.ritual}\nStation: Soul Crucible\n\n§fCOST — ONLY ON CONFIRMATION§r\n${path.mana} Mana\n${soulCostText(path.souls)}\n\n${ready?"§aAll requirements are met.§r":`§cStill required: ${missing.join(", ")}§r`}\n\n§cWARNING: Resonance is permanent and cannot be moved to another undead or undone.§r`;
  openForm(player,"SOUL RESONANCE — FINAL CONFIRMATION",body,[ready?"Confirm permanent fusion":"Cannot fuse yet","Cancel — return to Soulcraft"],i=>{if(i===1)return openSoulFusion(player);if(!ready)return openResonanceReview(player,path,e);forgeResonance(player,path,e);openVault(player);},["textures/items/sovereign_soul",DOSSIER_ICONS.back]);
}
function forgeResonance(player,path,e){
  if(!path)return;
  const p=getProfile(player);let profileBefore;
  try{profileBefore=snapshotProfileState(p);}catch{say(player,"The Soul Ledger could not be read safely. Soul Resonance was cancelled.");return false;}
  if(p.rank<path.rank){say(player,`${path.name} requires ${RANKS[path.rank].name} rank.`);return;}
  if(p.ritualTier<path.ritual){say(player,`${path.name} requires Ritual Tier ${path.ritual}.`);return;}
  const crucible=findNearbyBlock(player,"gravebound:soul_crucible",6);
  if(!crucible){say(player,"Soul Resonance must be forged beside a Soul Crucible.");return;}
  if(!e){say(player,"Choose a permanent legion bearer before fusion.");return;}
  try{if(!e.isValid)throw new Error("The selected bearer is no longer loaded.");}catch(err){say(player,String(err).slice(0,100));return;}
  if(e.getDynamicProperty("gravebound:owner")!==player.id||e.hasTag("gb_temporary")||e.hasTag("gb_boss")){say(player,"The selected bearer is not an eligible permanent member of your legion.");return;}
  if(distance(e.location,crucible)>12){say(player,"The selected bearer moved too far away. Bring it within 12 blocks of the Soul Crucible.");return;}
  const existing=String(e.getDynamicProperty("gravebound:resonance")||"");
  if(existing){say(player,`${e.typeId.split(":").pop()} already carries ${existing} resonance. Soul fusion is irreversible.`);return;}
  const tx=transaction(p,path.mana,path.souls);if(tx.error){say(player,tx.error);return;}
  const previousImprint=e.getDynamicProperty("gravebound:imprint");const previousResonance=e.getDynamicProperty("gravebound:resonance");
  try{
    const prior=JSON.parse(previousImprint||"{}");
    const inherited=mergeImprint(prior,tx.used||[]);
    const traits=Array.from(new Set([...(path.traits||[]),...(inherited.traits||[])])).slice(0,6);
    const potential=Math.min(5,Math.max(Number(inherited.potential)||1,path.potential||1));
    const quality=potential>=4.7?"Legendary":potential>=4?"Epic":potential>=3?"Rare":"Common";
    const fused={...inherited,quality,potential,traits,resonance:path.id};
    e.setDynamicProperty("gravebound:imprint",JSON.stringify(fused));e.setDynamicProperty("gravebound:resonance",path.id);
    applyImprint(e,fused,p);const rec=p.units.find(x=>x.key===e.getDynamicProperty("gravebound:unit_key"));if(rec)rec.mutations=fused.mutations||[];const awakened=recordSoulMutations(p,e,fused.mutations,prior);playMutationAwakening(e,awakened);if(!saveProfile(player,p))throw new Error("The Soul Ledger could not save this resonance.");
    const pos=e.location;ringFX(e.dimension,pos,2.6,20);ringFX(e.dimension,pos,1.6,12);burstFX(e.dimension,{x:pos.x,y:pos.y+0.8,z:pos.z},3);
    const fx=path.id==="feral"?"wraith_flame":path.id==="bastion"?"bone_shard":path.id==="arcanist"?"soul_arc":"void_rift";
    particle(e.dimension,fx,{x:pos.x,y:pos.y+1.1,z:pos.z});particle(e.dimension,"lich_crown",{x:pos.x,y:pos.y+2,z:pos.z});
    soundFX(e.dimension,"ritual_bind",pos,1,path.id==="sovereign"?0.58:0.88);
    const mutationText=awakened.length?` New soul mutation: ${mutationNames(awakened).join(", ")}.`:"";
    say(player,`${e.typeId.split(":").pop()} awakened with ${path.name}. Its fused imprint is permanent.${mutationText}`);
  }catch(err){
    try{e.setDynamicProperty("gravebound:imprint",previousImprint);e.setDynamicProperty("gravebound:resonance",previousResonance);}catch{}
    try{applyImprint(e,JSON.parse(previousImprint||"{}"),p);}catch{}
    restoreProfileState(p,profileBefore);saveProfile(player,p);
    say(player,`Soul fusion failed; resources were refunded. ${String(err).slice(0,100)}`);
  }
}
function openSchools(player){
  const p=getProfile(player);const names=Object.keys(SCHOOLS);const labels=names.map(k=>`${SCHOOLS[k]} ${p.schools[k]}/5`);labels.push("Back");
  openForm(player,"SCHOOL MASTERY",`School Points: ${p.schoolPoints}\\nBonecraft: lower summon costs\\nWraithcraft: spectral speed and mobility\\nBloodcraft: recover vitality from captured souls\\nSoulweaving: greater mana reserves and regeneration.`,labels,i=>{
    if(i===4)return openGrimoire(player);const key=names[i];const q=getProfile(player);let profileBefore;
    try{profileBefore=snapshotProfileState(q);}catch{say(player,"The Soul Ledger could not be read safely. No School Point was spent.");return;}
    if(q.schoolPoints<1){say(player,"You need a School Point from rank advancement.");return;}if(q.schools[key]>=5){say(player,"That school is already at level 5.");return;}
    q.schoolPoints--;q.schools[key]++;q.maxMana=RANKS[q.rank].mana+q.schools.soulweaving*22;q.mana=Math.min(q.maxMana,q.mana+10);
    if(!saveProfile(player,q)){restoreProfileState(q,profileBefore);say(player,"The Soul Ledger could not save this mastery. Your School Point was restored.");return;}
    say(player,`${SCHOOLS[key]} mastery is now ${q.schools[key]}.`);
  },["textures/items/bone_blade","textures/items/void_soul","textures/items/beast_soul","textures/items/arcane_soul",DOSSIER_ICONS.back]);
}

function openRitualUpgradeReview(player){
  const p=getProfile(player);
  if(p.ritualTier>=4){say(player,"Your rites are already at the fourth and final tier.");return openRitualHub(player);}
  const costs=[{mana:80,souls:{raw:8,warrior:4}},{mana:150,souls:{arcane:8,ancient:5}},{mana:280,souls:{ancient:10,void:8,sovereign:3}}],c=costs[p.ritualTier-1];
  const altar=nearbyBlock(player,"gravebound:soul_altar",6),ready=!!altar&&p.mana>=c.mana&&Object.entries(c.souls).every(([k,v])=>(Number(p.souls[k])||0)>=v);
  const missing=[];if(!altar)missing.push("Soul Altar within 6 blocks");if(p.mana<c.mana)missing.push(`${c.mana} mana`);for(const [k,v] of Object.entries(c.souls))if((Number(p.souls[k])||0)<v)missing.push(`${v} ${lineageName(k)} Souls`);
  const body=`Upgrade Ritual Tier ${p.ritualTier} → ${p.ritualTier+1}\n\n§fREQUIREMENTS§r\nSoul Altar within 6 blocks\n\n§fCOST ON CONFIRMATION§r\n${c.mana} Mana\n${soulCostText(c.souls)}\n\n${ready?"§aAll requirements are met.§r":`§cStill required: ${missing.join(", ")}§r`}\n\n§8This permanently unlocks higher-tier altar rites. Review the cost before proceeding.§r`;
  openForm(player,"RITUAL CHAMBER — TIER UPGRADE REVIEW",body,[ready?"Confirm Ritual Tier Upgrade":"Requirements not met","Cancel"],i=>{if(i===1)return openRitualHub(player);if(ready)upgradeRitualTier(player);},["textures/items/soul_altar",DOSSIER_ICONS.back]);
}
function upgradeRitualTier(player){
  const p=getProfile(player);if(p.ritualTier>=4){say(player,"Your rites are already at the fourth and final tier.");return;}
  if(!nearbyBlock(player,"gravebound:soul_altar",6)){say(player,"Ritual Tier upgrades must be performed beside a Soul Altar.");return;}
  const costs=[{mana:80,souls:{raw:8,warrior:4}},{mana:150,souls:{arcane:8,ancient:5}},{mana:280,souls:{ancient:10,void:8,sovereign:3}}];const c=costs[p.ritualTier-1];const tx=transaction(p,c.mana,c.souls);if(tx.error){say(player,tx.error);return;}
  const previousTier=p.ritualTier;p.ritualTier++;
  if(!saveProfile(player,p)){p.ritualTier=previousTier;refund(p,tx);say(player,"The profile could not save the tier upgrade. All soul and mana costs were restored.");return false;}
  say(player,`Ritual Tier ${p.ritualTier} unlocked. New rites are available at the Soul Altar.`);return true;
}
function openRituals(player){
  const p=getProfile(player);const list=[...UNIQUE.filter(x=>x.rank<=p.rank&&x.ritual<=p.ritualTier),...BOSSES.filter(x=>x.rank<=p.rank&&x.ritual<=p.ritualTier)];
  const labels=list.map(x=>`${x.name}\n§7${x.desc}\n§d${x.mana} mana • ${soulCostText(x.souls)}${x.cores?` • ${x.cores} Soul Core`:``}${x.hearts?` • ${x.hearts} Eclipse Heart`:``}§r`);labels.unshift(`Upgrade Ritual Tier (${p.ritualTier}/4)`);labels.push("Back to Grimoire");
  openForm(player,"SOUL ALTAR — RITUAL CODEX",`Current ritual tier: ${p.ritualTier}/4\nStand within six blocks of a Soul Altar to upgrade tiers or bind unique undead/bosses.\nTier I: foundational binding\nTier II: advanced forms\nTier III: champion rites and Crypt King\nTier IV: unique soul fusions and sovereign rites.`,labels,i=>{
    if(i===0)return openRitualUpgradeReview(player);if(i===labels.length-1)return openRitualHub(player);const def=list[i-1];openSummonReview(player,def,{ritual:true,boss:BOSSES.some(x=>x.id===def.id)});
  });
}
const HUNT_PREY_PRESETS=[
{id:"livestock",name:"Livestock",types:["minecraft:pig","minecraft:cow","minecraft:sheep","minecraft:chicken","minecraft:goat"],desc:"Pigs, cows, sheep, chickens and goats."},
{id:"pigs",name:"Pigs",types:["minecraft:pig"],desc:"Pigs only."},{id:"cows",name:"Cows",types:["minecraft:cow"],desc:"Cows only."},
{id:"sheep",name:"Sheep",types:["minecraft:sheep"],desc:"Sheep only."},{id:"chickens",name:"Chickens",types:["minecraft:chicken"],desc:"Chickens only."},
{id:"all",name:"All livestock",types:["minecraft:pig","minecraft:cow","minecraft:sheep","minecraft:chicken","minecraft:goat","minecraft:rabbit"],desc:"All common farm animals and rabbits."}
];
function openHuntingCommand(player){
 const p=getProfile(player),loaded=ownedUnits(player),h=p.hunting;
 const labels=SQUAD_NAMES.map((name,i)=>`${name} • ${squadMembers(player,p,i,loaded).length} loaded${h.active&&h.squadIndex===i?" • §aHUNTING§r":""}`);
 labels.push("Stop Hunting Order","Open Army Loot Chest","Back");
 openForm(player,"HUNTING COMMAND","Assign one squad as a hunting party. It searches loaded terrain within 56 blocks, hunts selected prey and transfers verified drops to the Army Loot Chest. It never force-loads chunks.",labels,i=>{if(i<4)return openHuntingPrey(player,i);if(i===4)return stopHunting(player);if(i===5)return openArmyLootChest(player);openCommands(player);},["textures/items/bone_blade","textures/items/warrior_soul","textures/items/grave_helm","textures/items/ancient_soul","textures/items/void_soul","textures/items/soul_core",DOSSIER_ICONS.back]);
}
function openHuntingPrey(player,slot){
 const labels=HUNT_PREY_PRESETS.map(x=>`${x.name}\n§7${x.desc}§r`);labels.push("Back");
 openForm(player,"HUNTING PARTY — SELECT PREY",`Assign ${SQUAD_NAMES[slot]} to hunt. Loot is deposited automatically in the Army Loot Chest.`,labels,i=>{if(i===HUNT_PREY_PRESETS.length)return openHuntingCommand(player);startHunting(player,slot,HUNT_PREY_PRESETS[i].types);},["textures/items/raw_soul","textures/items/beast_soul","textures/items/warrior_soul","textures/items/ancient_soul","textures/items/bone_shard","textures/items/soul_core",DOSSIER_ICONS.back]);
}
function startHunting(player,slot,prey){
 const p=getProfile(player),members=squadMembers(player,p,slot);
 if(!members.length){say(player,`${SQUAD_NAMES[slot]} has no loaded members. Assign undead to it first.`);return;}
 for(const e of ownedUnits(player)){try{if(String(e.getDynamicProperty("gravebound:command")||"")==="hunt")applyCommand(e,player,"follow");}catch{}}
 p.hunting={active:true,squadIndex:slot,prey:[...prey],dimension:player.dimension.id,origin:{x:player.location.x,y:player.location.y,z:player.location.z}};
 for(const e of members){try{e.setDynamicProperty("gravebound:command","hunt");e.setDynamicProperty("gravebound:hunting_active",true);e.addTag("gb_hunting_member");syncOwnedUnitFollowBehavior(e,player,"hunt");if(e.typeId!=="gravebound:soulweaver")e.triggerEvent("gravebound:enable_hunting");}catch{}}
 saveProfile(player,p);say(player,`${SQUAD_NAMES[slot]} deployed. Hunting: ${prey.map(x=>x.split(":").pop()).join(", ")}. Loot is sent to the Army Loot Chest.`);
}
function stopHunting(player){
 const p=getProfile(player),slot=p.hunting.squadIndex,members=squadMembers(player,p,slot);
 for(const e of members){try{if(e.getDynamicProperty("gravebound:hunting_active")===true)applyCommand(e,player,"follow");}catch{}}
 p.hunting.active=false;saveProfile(player,p);say(player,"Hunting party recalled. Its members are back on Follow.");openHuntingCommand(player);
}
function openArmyLootChest(player){
 const p=getProfile(player),loot=p.huntingLoot;
 if(!loot.length){openForm(player,"ARMY LOOT CHEST","The chest is empty. Hunting parties automatically deposit animal drops here after verified kills.",["Back to Hunting Command","Back to Legion Command"],i=>i===0?openHuntingCommand(player):openCommands(player));return;}
 const labels=loot.map(x=>`${x.typeId.split(":").pop().replace(/_/g," ")} × ${x.count}`);labels.push("Collect All","Back");
 openForm(player,"ARMY LOOT CHEST",`Stored supplies: ${loot.reduce((n,x)=>n+x.count,0)} items. Select a stack or collect all. Overflow remains stored.`,labels,i=>{if(i===loot.length)return collectArmyLoot(player,-1);if(i===loot.length+1)return openHuntingCommand(player);collectArmyLoot(player,i);},loot.map(()=>"textures/items/raw_soul").concat(["textures/items/soul_core",DOSSIER_ICONS.back]));
}
function collectArmyLoot(player,index){
 const p=getProfile(player),inventory=player.getComponent("minecraft:inventory")?.container;
 if(!inventory){say(player,"Inventory unavailable; loot remains stored.");return openArmyLootChest(player);}
 let profileBefore;
 try{profileBefore=snapshotProfileState(p);}catch{say(player,"The Soul Ledger could not be read safely; no loot was withdrawn.");return openArmyLootChest(player);}
 const indices=(index<0?p.huntingLoot.map((_,i)=>i):[index]).sort((a,b)=>b-a);
 const slots=[];
 try{
  for(let slot=0;slot<inventory.size;slot++){
   const stack=inventory.getItem(slot);
   slots.push(stack?{typeId:stack.typeId,amount:stack.amount,maxAmount:stack.maxAmount,stackable:stack.isStackable}:null);
  }
 }catch(e){say(player,"Inventory could not be checked safely; loot remains stored.");return openArmyLootChest(player);}
 const planned=[];
 for(const i of indices){
  const entry=p.huntingLoot[i];if(!entry)continue;
  const total=Math.max(0,Math.min(9999,Math.floor(Number(entry.count)||0)));
  if(!total||typeof entry.typeId!=="string"||!entry.typeId.startsWith("minecraft:"))continue;
  let maxAmount=64,stackable=true;
  try{const sample=new ItemStack(entry.typeId,1);maxAmount=sample.maxAmount;stackable=sample.isStackable;}catch(e){console.warn("[Gravebound] skipped invalid stored hunting item "+entry.typeId+": "+e);continue;}
  let remaining=total;
  if(stackable){
   for(const slot of slots){
    if(!slot||!slot.stackable||slot.typeId!==entry.typeId||remaining<=0)continue;
    const capacity=Math.max(0,slot.maxAmount-slot.amount),moved=Math.min(capacity,remaining);
    slot.amount+=moved;remaining-=moved;
   }
  }
  while(remaining>0){
   const empty=slots.findIndex(slot=>slot===null);if(empty<0)break;
   const moved=Math.min(maxAmount,remaining);slots[empty]={typeId:entry.typeId,amount:moved,maxAmount,stackable};remaining-=moved;
  }
  const accepted=total-remaining;
  if(accepted>0){
   entry.count=total-accepted;
   planned.push({typeId:entry.typeId,amount:accepted});
  }
 }
 p.huntingLoot=p.huntingLoot.filter(x=>Number(x.count)>0);
 if(!planned.length){say(player,"Your inventory has no suitable free space. All hunting loot remains stored.");return openArmyLootChest(player);}
 // Commit the balance reduction before any item reaches the inventory. A failed
 // profile write therefore leaves the original stored balance untouched.
 if(!saveProfile(player,p)){
  restoreProfileState(p,profileBefore);
  say(player,"The Soul Ledger could not commit this withdrawal. No hunting loot was delivered.");
  return openArmyLootChest(player);
 }
 let delivered=0;const undeliveredByType=new Map();
 for(const item of planned){
  let remaining=item.amount;
  while(remaining>0){
   const amount=Math.min(255,remaining);let beforeCount;
   try{beforeCount=countItem(player,item.typeId);}catch(e){console.warn("[Gravebound] could not verify inventory before loot delivery: "+e);break;}
   let overflow;
   try{overflow=inventory.addItem(new ItemStack(item.typeId,amount));}
   catch(e){
    try{const afterCount=countItem(player,item.typeId);const inserted=Math.max(0,afterCount-beforeCount);delivered+=inserted;remaining=Math.max(0,remaining-inserted);}catch{remaining=0;console.warn("[Gravebound] inventory mutation after exception could not be measured; no duplicate chest credit was restored.");}
    console.warn("[Gravebound] committed loot inventory delivery failed: "+e);break;
   }
   const overflowAmount=Math.max(0,Number(overflow?.amount)||0);
   delivered+=Math.max(0,amount-overflowAmount);remaining=overflowAmount;
   if(overflow){
    try{
     const dropped=player.dimension.spawnItem(overflow,player.location);
     if(!dropped)throw new Error("overflow drop was not created");
     delivered+=overflowAmount;remaining=0;
    }catch(e){console.warn("[Gravebound] committed loot overflow could not be dropped: "+e);break;}
   }
  }
  if(remaining>0)undeliveredByType.set(item.typeId,(undeliveredByType.get(item.typeId)||0)+remaining);
 }
 let restoredToChest=0,restoreFailed=0;
 for(const [typeId,total] of undeliveredByType){
  let remaining=total;
  while(remaining>0){
   let stored=p.huntingLoot.find(x=>x.typeId===typeId&&Number(x.count)<9999);
   if(!stored){if(p.huntingLoot.length>=80)break;stored={typeId,count:0};p.huntingLoot.push(stored);}
   const current=Math.max(0,Math.min(9999,Math.floor(Number(stored.count)||0)));
   const moved=Math.min(9999-current,remaining);stored.count=current+moved;remaining-=moved;restoredToChest+=moved;
  }
  restoreFailed+=remaining;
 }
 if(restoredToChest>0&&!saveProfile(player,p)){
  restoreFailed+=restoredToChest;restoredToChest=0;
  console.warn("[Gravebound] undelivered loot could not be re-credited to the Army Loot Chest.");
 }
 say(player,"Army loot withdrawn. "+delivered+" item(s) delivered; "+restoredToChest+" undelivered item(s) returned to the chest."+(restoreFailed?" "+restoreFailed+" item(s) could not be safely returned; no duplicate credit was issued.":""));
 openArmyLootChest(player);
}
function updateHuntingSquads(){
 const now=world.getAbsoluteTime();
 for(const player of world.getAllPlayers()){
  let p;try{p=getProfile(player);}catch{continue;}const hunt=p.hunting;if(!hunt?.active)continue;
  const members=squadMembers(player,p,hunt.squadIndex).filter(e=>e.dimension.id===player.dimension.id);
  for(const e of members){try{e.setDynamicProperty("gravebound:hunting_active",true);e.addTag("gb_hunting_member");}catch{}}
  if(!members.length)continue;
  let targets=[];try{targets=player.dimension.getEntities({location:player.location,maxDistance:56});}catch{continue;}
  const prey=new Set(hunt.prey||[]);
  for(const target of targets){try{if(!target.isValid||target.typeId==="minecraft:player"||target.hasTag("gb_owned")||!prey.has(target.typeId)||!target.getComponent("minecraft:health"))continue;
   const claimOwner=String(target.getDynamicProperty("gravebound:hunt_owner")||""),claimUntil=Number(target.getDynamicProperty("gravebound:hunt_prey_until")||0);
   if(target.hasTag("gb_hunt_prey")&&claimOwner&&claimOwner!==String(player.id)&&claimUntil>now)continue;
   if(!snapshotHuntDrops(target)){try{target.removeTag("gb_hunt_prey");target.setDynamicProperty("gravebound:hunt_owner",undefined);}catch{}continue;}
   target.setDynamicProperty(focusUntilProperty(String(player.id)),now+100);target.setDynamicProperty(focusManualProperty(String(player.id)),now+100);
   target.setDynamicProperty("gravebound:hunt_owner",String(player.id));target.setDynamicProperty("gravebound:hunt_prey_until",now+100);target.addTag("gb_hunt_prey");
  }catch{}}
  for(const e of members){try{const nearest=targets.filter(t=>prey.has(t.typeId)&&t.isValid&&!t.hasTag("gb_owned")).sort((a,b)=>distance(a.location,e.location)-distance(b.location,e.location))[0];
   if(!nearest&&distance(e.location,player.location)>10){const dx=player.location.x-e.location.x,dz=player.location.z-e.location.z,len=Math.max(0.01,Math.hypot(dx,dz));e.applyImpulse({x:dx/len*0.045,y:0.01,z:dz/len*0.045});}
  }catch{}}
 }
 for(const dim of allDimensions()){let marked=[];try{marked=dim.getEntities({tags:["gb_hunt_prey"]});}catch{continue;}for(const target of marked){try{if(Number(target.getDynamicProperty("gravebound:hunt_prey_until")||0)<=now){target.removeTag("gb_hunt_prey");target.setDynamicProperty("gravebound:hunt_owner",undefined);}}catch{}}}
}
const HUNT_DROP_SNAPSHOTS=new Map();
function snapshotHuntDrops(target){
 const id=String(target.id);
 try{
  const items=target.dimension.getEntities({location:target.location,maxDistance:4}).filter(e=>e.typeId==="minecraft:item"),amounts=new Map();
  for(const item of items){const stack=item.getComponent("minecraft:item")?.itemStack;if(stack)amounts.set(String(item.id),Number(stack.amount)||0);}
  HUNT_DROP_SNAPSHOTS.delete(id);HUNT_DROP_SNAPSHOTS.set(id,amounts);
  while(HUNT_DROP_SNAPSHOTS.size>256){const oldest=HUNT_DROP_SNAPSHOTS.keys().next().value;if(oldest===undefined)break;HUNT_DROP_SNAPSHOTS.delete(oldest);}
  return true;
 }catch{HUNT_DROP_SNAPSHOTS.delete(id);return false;}
}

function depositHuntDrops(dimension,location,ownerId,snapshot){
 const player=world.getAllPlayers().find(p=>String(p.id)===String(ownerId));if(!player)return;
 const p=getProfile(player),consumed=[];let added=0,profileBefore;
 try{profileBefore=snapshotProfileState(p);}catch(e){console.warn("[Gravebound] hunting loot profile snapshot failed: "+e);return;}
 // Build the transfer plan without crediting the ledger or mutating item entities.
 try{
  for(const item of dimension.getEntities({location,maxDistance:4})){
   if(item.typeId!=="minecraft:item")continue;
   const component=item.getComponent("minecraft:item"),stack=component?.itemStack;
   if(!stack||!String(stack.typeId).startsWith("minecraft:"))continue;
   const amount=Math.max(1,Number(stack.amount)||1);
   const delta=Math.max(0,amount-(snapshot.get(String(item.id))||0));if(delta<=0)continue;
   const entry=p.huntingLoot.find(x=>x.typeId===stack.typeId);
   const stored=Number(entry?.count)||0;
   const room=entry?Math.max(0,9999-stored):(p.huntingLoot.length<80?9999:0);
   const accepted=Math.min(delta,room);if(accepted<=0)continue;
   consumed.push({item,component,stack,typeId:stack.typeId,accepted,originalAmount:amount});
  }
 }catch(e){console.warn("[Gravebound] hunting loot transfer preflight: "+e);}
 if(!consumed.length)return;
 // Remove or reduce the physical drops first. The Army Loot Chest is credited
 // only after every corresponding world-item change has been verified. This
 // deliberately fails closed: a cleanup failure can never leave both copies.
 const restorePhysical=entry=>{
  try{
   if(entry.item.isValid){
    const component=entry.item.getComponent("minecraft:item"),stack=component?.itemStack;
    if(!stack)throw new Error("item stack unavailable during rollback");
    if(Number(stack.amount)!==entry.originalAmount){stack.amount=entry.originalAmount;component.itemStack=stack;}
    const check=component.itemStack;
    if(!check||Number(check.amount)!==entry.originalAmount)throw new Error("item stack rollback did not persist");
    return true;
   }
  }catch(e){console.warn("[Gravebound] hunting item stack restore failed: "+e);}
  try{
   const restored=dimension.spawnItem(new ItemStack(entry.typeId,entry.originalAmount),location);
   if(!restored)throw new Error("spawnItem returned no restored entity");
   return true;
  }catch(e){console.warn("[Gravebound] removed hunting drop could not be restored: "+e);return false;}
 };
 for(const entry of consumed){
  try{
   if(entry.accepted===entry.originalAmount){
    entry.item.remove();
    if(entry.item.isValid)throw new Error("item entity remained valid after removal");
   }else{
    const remaining=entry.originalAmount-entry.accepted;
    entry.stack.amount=remaining;entry.component.itemStack=entry.stack;
    const after=entry.component.itemStack;
    if(!after||Number(after.amount)!==remaining)throw new Error("item stack reduction did not persist");
   }
   added+=entry.accepted;
  }catch(e){
   console.warn("[Gravebound] hunting drop cleanup failed for "+entry.typeId+": "+e);
   for(const restore of consumed)restorePhysical(restore);
   say(player,"The hunting drops could not be secured safely. No Army Loot Chest credit was created.");
   return;
  }
 }
 // Commit the chest balance only after all physical item changes succeeded.
 for(const entry of consumed){
  let stored=p.huntingLoot.find(x=>x.typeId===entry.typeId);
  if(!stored){stored={typeId:entry.typeId,count:0};p.huntingLoot.push(stored);}
  stored.count=Math.min(9999,Number(stored.count||0)+entry.accepted);
 }
 if(!saveProfile(player,p)){
  restoreProfileState(p,profileBefore);
  let restored=true;
  for(const entry of consumed)if(!restorePhysical(entry))restored=false;
  say(player,restored
   ?"The Army Loot Chest could not save. The physical hunting drops were restored."
   :"The Army Loot Chest could not save and some physical drops could not be restored. No chest credit was retained.");
  return;
 }
 say(player,"Hunting party delivered "+added+" item(s) to the Army Loot Chest.");
}
function openCommands(player){
  const p=getProfile(player);const units=ownedUnits(player);const body=`Loaded legion nearby: ${units.length}\nRoster entries: ${p.units.length}\nPermanent cap 20 • Reinforcements 4 • Bound boss 1\nSquad commands apply to loaded units; use the Target Decree to focus signature attacks on one hostile. Soul bloodlines persist through evolution.`;
  openForm(player,"LEGION COMMAND",body,["Follow","Guard this position","Assault","Mark a Priority Target","Command a Squad","Hunting Squad","Army Loot Chest","Promote a General","Temporary Reinforcements","Evolve nearest undead","Disband nearest undead","Back"],i=>{
    if(i===0)commandAll(player,"follow");else if(i===1)commandAll(player,"guard");else if(i===2)commandAll(player,"assault");else if(i===3)openFocusMark(player);else if(i===4)openSquadCommands(player);else if(i===5)openHuntingCommand(player);else if(i===6)openArmyLootChest(player);else if(i===7)openGeneral(player);else if(i===8)openTemporary(player);else if(i===9)openEvolution(player);else if(i===10)disbandNearest(player);else openGrimoire(player);
  },["textures/items/warrior_soul","textures/items/grave_helm","textures/items/bone_blade","textures/items/grave_key","textures/items/warrior_soul","textures/items/beast_soul","textures/items/soul_core","textures/items/lich_crown","textures/items/raw_soul","textures/items/soul_core","textures/items/void_soul",DOSSIER_ICONS.back]);
}
function applyCommand(entity,player,command){
  entity.setDynamicProperty("gravebound:command",command);
  syncOwnedUnitFollowBehavior(entity,player,command);
  try{if(command==="hunt"&&entity.typeId!=="gravebound:soulweaver")entity.triggerEvent("gravebound:enable_hunting");else entity.triggerEvent("gravebound:disable_hunting");}catch{}
  if(command==="guard")entity.setDynamicProperty("gravebound:guard_pos",player.location);
  else entity.setDynamicProperty("gravebound:guard_pos",undefined);
  if(command!=="hunt"){entity.setDynamicProperty("gravebound:hunting_active",false);try{entity.removeTag("gb_hunting_member");}catch{}}
}
const SQUAD_NAMES=["Squad I","Squad II","Squad III","Squad IV"];
const SQUAD_FORMATIONS=[
  {id:"wedge",name:"Vanguard Wedge",desc:"A pointed advance with the first rank centred and following ranks fanning outward."},
  {id:"line",name:"Battle Line",desc:"A broad front that spreads the squad horizontally."},
  {id:"column",name:"Marching Column",desc:"A compact file for corridors, travel and narrow approaches."},
  {id:"circle",name:"Grave Circle",desc:"A defensive ring around the command anchor; especially useful while guarding."}
];
const SQUAD_DOCTRINES=[
  {id:"balanced",name:"Balanced Cohort",desc:"Preserves each undead's innate combat judgement and role."},
  {id:"aggressive",name:"Ravaging Advance",desc:"Prioritises dangerous foes and wounded enemies; the General rallies the squad for offence."},
  {id:"defensive",name:"Lasting Vigil",desc:"Prioritises enemies threatening wounded allies; the General strengthens the squad's defence."},
  {id:"pursuit",name:"Relentless Pursuit",desc:"Prioritises marked and isolated threats; the General accelerates the squad's advance."}
];
const SQUAD_MANEUVERS=[
  {id:"adaptive",name:"Adaptive Formation",desc:"Role-aware positioning gives the frontline room to engage while skirmishers, hexers, artillery and support seek useful angles."},
  {id:"advance",name:"Grave Advance",desc:"Frontline units take the approach while ranged and support units maintain a rear line."},
  {id:"flank",name:"Twin-Scythe Flank",desc:"Alternating wings seek opposing angles around the selected target without dragging units already in melee."},
  {id:"encircle",name:"Sepulchral Encirclement",desc:"The cohort spreads around its target; ranged and support roles retain a wider perimeter."},
  {id:"withdraw",name:"Ordered Withdrawal",desc:"The cohort falls back toward its command anchor and regains its configured formation."}
];
function squadMembers(player,p,squadIndex,loaded=ownedUnits(player)){
  const membership=Array.isArray(p.squads?.[squadIndex])?p.squads[squadIndex]:[];
  const keys=new Set(membership);
  const generalKey=p.generals?.[squadIndex];if(generalKey)keys.add(generalKey);
  const order=new Map(membership.map((key,index)=>[String(key),index]));
  return loaded.filter(e=>{
    try{return keys.has(String(e.getDynamicProperty("gravebound:unit_key")||""))&&!e.hasTag("gb_temporary")&&!e.hasTag("gb_boss");}
    catch{return false;}
  }).sort((a,b)=>{
    const ka=String(a.getDynamicProperty("gravebound:unit_key")||""),kb=String(b.getDynamicProperty("gravebound:unit_key")||"");
    return (order.get(ka)??Number.MAX_SAFE_INTEGER)-(order.get(kb)??Number.MAX_SAFE_INTEGER);
  });
}
function moveNearestToSquad(player,squadIndex,remove=false){
  const p=getProfile(player),keys=new Set(p.squads[squadIndex]||[]);
  const units=ownedUnits(player).filter(e=>!e.hasTag("gb_temporary")&&!e.hasTag("gb_boss")&&(!remove||keys.has(String(e.getDynamicProperty("gravebound:unit_key")||""))));
  units.sort((a,b)=>distance(a.location,player.location)-distance(b.location,player.location));
  const e=units[0];if(!e||distance(e.location,player.location)>16){say(player,remove?"No member of this squad is close enough to remove.":"No unassigned or reassigned permanent undead is close enough to organize.");return;}
  const key=String(e.getDynamicProperty("gravebound:unit_key")||"");if(!key){say(player,"The selected undead has no persistent roster identity.");return;}
  const wasGeneral=p.generals.indexOf(key);
  for(const arr of p.squads){const at=arr.indexOf(key);if(at>=0)arr.splice(at,1);}
  if(!remove)p.squads[squadIndex].push(key);
  if(wasGeneral>=0){
    if(remove){p.generals[wasGeneral]=null;try{e.removeTag("gb_general");e.setDynamicProperty("gravebound:general_squad",0);}catch{}}
    else if(wasGeneral!==squadIndex){
      const displacedKey=p.generals[squadIndex];
      if(displacedKey&&displacedKey!==key){
        const displaced=units.find(x=>String(x.getDynamicProperty("gravebound:unit_key")||"")===displacedKey);
        try{displaced?.removeTag("gb_general");displaced?.setDynamicProperty("gravebound:general_squad",0);}catch{}
      }
      p.generals[wasGeneral]=null;p.generals[squadIndex]=key;
      try{e.addTag("gb_general");e.setDynamicProperty("gravebound:general_squad",squadIndex+1);}catch{}
    }
  }
  saveProfile(player,p);
  say(player,`${e.typeId.split(":").pop()} ${remove?`removed from ${SQUAD_NAMES[squadIndex]}`:`assigned to ${SQUAD_NAMES[squadIndex]}`}.`);
}
function commandAll(player,command){
  const units=ownedUnits(player);for(const e of units){try{applyCommand(e,player,command);}catch{}}
  say(player,`${units.length} loaded undead received the ${command.toUpperCase()} command.`);
}
function setSquadOrder(player,squadIndex,command){
  const p=getProfile(player),units=squadMembers(player,p,squadIndex);
  for(const e of units){try{applyCommand(e,player,command);}catch{}}
  say(player,`${SQUAD_NAMES[squadIndex]}: ${units.length} loaded members received ${command.toUpperCase()}.`);
}
function openSquadFormation(player,squadIndex){
  const p=getProfile(player),current=p.squadFormations[squadIndex]||"wedge";
  const labels=SQUAD_FORMATIONS.map(x=>`${x.name}${x.id===current?"  §a[CURRENT]§r":""}\n§7${x.desc}§r`);labels.push("Back");
  openForm(player,`${SQUAD_NAMES[squadIndex]} — FORMATION`,`Choose how this squad arranges itself around its General or guard position. Formations use gentle movement impulses and are suppressed when nearby combat would make regrouping disruptive.`,labels,i=>{
    if(i===SQUAD_FORMATIONS.length)return openSquadDetail(player,squadIndex);
    p.squadFormations[squadIndex]=SQUAD_FORMATIONS[i].id;saveProfile(player,p);
    say(player,`${SQUAD_NAMES[squadIndex]} formation set to ${SQUAD_FORMATIONS[i].name}.`);openSquadDetail(player,squadIndex);
  },["textures/items/grave_helm","textures/items/bone_blade","textures/items/bound_bone","textures/items/soul_lantern",DOSSIER_ICONS.back]);
}
function openSquadDoctrine(player,squadIndex){
  const p=getProfile(player),current=p.squadDoctrines[squadIndex]||"balanced";
  const labels=SQUAD_DOCTRINES.map(x=>`${x.name}${x.id===current?"  §a[CURRENT]§r":""}\n§7${x.desc}§r`);labels.push("Back");
  openForm(player,`${SQUAD_NAMES[squadIndex]} — BATTLE DOCTRINE`,`A squad doctrine modifies target selection and its General's rally. Each undead retains its own role and ascension doctrine; this is an additional squad-level command philosophy.`,labels,i=>{
    if(i===SQUAD_DOCTRINES.length)return openSquadDetail(player,squadIndex);
    p.squadDoctrines[squadIndex]=SQUAD_DOCTRINES[i].id;saveProfile(player,p);
    say(player,`${SQUAD_NAMES[squadIndex]} doctrine set to ${SQUAD_DOCTRINES[i].name}.`);openSquadDetail(player,squadIndex);
  },["textures/items/warrior_soul","textures/items/bone_blade","textures/items/grave_helm","textures/items/void_soul",DOSSIER_ICONS.back]);
}
function openSquadManeuver(player,squadIndex){
  const p=getProfile(player),current=p.squadManeuvers[squadIndex]||"adaptive";
  const labels=SQUAD_MANEUVERS.map(x=>`${x.name}${x.id===current?"  §a[CURRENT]§r":""}\n§7${x.desc}§r`);labels.push("Back");
  openForm(player,`${SQUAD_NAMES[squadIndex]} — BATTLEFIELD MANOEUVRE`,"Choose how this squad positions itself after a threat is identified. The player’s Target Decree overrides autonomous target selection. During advance, flank and encirclement, close-range fighters are left to native combat AI; Ordered Withdrawal deliberately pulls the cohort back. Movement remains a low-force steering bias rather than teleportation.",labels,i=>{
    if(i===SQUAD_MANEUVERS.length)return openSquadDetail(player,squadIndex);
    p.squadManeuvers[squadIndex]=SQUAD_MANEUVERS[i].id;saveProfile(player,p);
    say(player,`${SQUAD_NAMES[squadIndex]} manoeuvre set to ${SQUAD_MANEUVERS[i].name}.`);openSquadDetail(player,squadIndex);
  },["textures/items/warrior_soul","textures/items/bone_blade","textures/items/soul_lantern","textures/items/void_soul","textures/items/grave_helm",DOSSIER_ICONS.back]);
}
function openSquadDetail(player,squadIndex){
  const p=getProfile(player),loaded=ownedUnits(player),members=squadMembers(player,p,squadIndex,loaded);
  const formation=SQUAD_FORMATIONS.find(x=>x.id===p.squadFormations[squadIndex])||SQUAD_FORMATIONS[0];
  const doctrine=SQUAD_DOCTRINES.find(x=>x.id===p.squadDoctrines[squadIndex])||SQUAD_DOCTRINES[0];
  const maneuver=SQUAD_MANEUVERS.find(x=>x.id===p.squadManeuvers[squadIndex])||SQUAD_MANEUVERS[0];
  const generalKey=p.generals[squadIndex],general=members.find(e=>String(e.getDynamicProperty("gravebound:unit_key")||"")===generalKey);
  const generalName=general?`${general.typeId.split(":").pop()} • ${["Common","Advanced","Elite","Champion","Legendary"][graveboundBattleRank(general)]}`:generalKey?"Appointed; not currently loaded":"No General appointed";
  const recoveryState=p.squadRecovery?.[squadIndex];const recoveryLabel=recoveryState?.active?"§eRegrouping at a remembered rally point§r":"Ready / no recovery active";
  const intel=p.squadIntel?.[squadIndex],intelFresh=!!(intel&&intel.expiresAt>world.getAbsoluteTime()&&intel.dimension===player.dimension.id&&intel.position);
  const intelLabel=intelFresh?`${intel.targetType.split(":").pop()} • ${intel.reason.replace(/_/g," ")} • ${intel.confidence}% confidence • ${Math.max(0,Math.floor((world.getAbsoluteTime()-intel.seenAt)/20))}s ago`:(intel?"Last contact expired / outside this dimension":"No shared threat contact");
  const body=`§f${SQUAD_NAMES[squadIndex].toUpperCase()}§r\n${members.length} loaded members • ${(p.squads[squadIndex]||[]).length} saved assignments\nGeneral: ${generalName}\nNavigation recovery: ${recoveryLabel}\nShared threat intelligence: ${intelLabel}\n\n§fFORMATION§r\n${formation.name}\n${formation.desc}\n\n§fBATTLE DOCTRINE§r\n${doctrine.name}\n${doctrine.desc}\n\n§fBATTLEFIELD MANOEUVRE§r\n${maneuver.name}\n${maneuver.desc}\n\n§fCOMMAND AUTHORITY§r\nA loaded General rallies only this squad. The player retains override authority through direct squad orders and the Grave Marshal's Target Decree.`;
  const actions=["Issue Squad Order","Change Formation","Change Battle Doctrine","Change Battlefield Manoeuvre","Assign Nearest Undead","Remove Nearest Squad Member","General Appointment","Back"];
  openForm(player,`${SQUAD_NAMES[squadIndex]} — FIELD COMMAND`,body,actions,i=>{
    if(i===0){const orders=["Follow","Guard this position","Assault","Back"];openForm(player,`${SQUAD_NAMES[squadIndex]} — ORDERS`,`Orders override the current directive for all loaded members of this squad.`,orders,j=>{if(j===3)return openSquadDetail(player,squadIndex);setSquadOrder(player,squadIndex,["follow","guard","assault"][j]);openSquadDetail(player,squadIndex);},["textures/items/warrior_soul","textures/items/grave_helm","textures/items/bone_blade",DOSSIER_ICONS.back]);}
    else if(i===1)openSquadFormation(player,squadIndex);
    else if(i===2)openSquadDoctrine(player,squadIndex);
    else if(i===3)openSquadManeuver(player,squadIndex);
    else if(i===4)moveNearestToSquad(player,squadIndex,false);
    else if(i===5)moveNearestToSquad(player,squadIndex,true);
    else if(i===6)openGeneral(player,squadIndex);
    else openSquadCommands(player);
  },["textures/items/bone_blade","textures/items/grave_helm","textures/items/ancient_soul","textures/items/warrior_soul","textures/items/soul_lantern","textures/items/bound_bone","textures/items/lich_crown",DOSSIER_ICONS.back]);
}
function openSquadCommands(player){
  const p=getProfile(player),loaded=ownedUnits(player);
  const labels=SQUAD_NAMES.map((name,i)=>{
    const members=squadMembers(player,p,i,loaded),formation=SQUAD_FORMATIONS.find(x=>x.id===p.squadFormations[i])?.name||"Wedge",doctrine=SQUAD_DOCTRINES.find(x=>x.id===p.squadDoctrines[i])?.name||"Balanced",maneuver=SQUAD_MANEUVERS.find(x=>x.id===p.squadManeuvers[i])?.name||"Adaptive";
    const general=p.generals[i]?"General appointed":"No General";
    return `${name} • ${members.length} loaded\n§7${formation} • ${doctrine} • ${maneuver} • ${general}§r`;
  });labels.push("Back to Legion Command");
  openForm(player,"LEGION — SQUAD ROSTER","Four persistent cohorts. Configure their formation, tactical doctrine and orders independently. A General's rally affects only the squad to which that General is appointed.",labels,i=>{if(i===4)return openCommands(player);openSquadDetail(player,i);},["textures/items/warrior_soul","textures/items/grave_helm","textures/items/bone_blade","textures/items/ancient_soul",DOSSIER_ICONS.back]);
}
function openGeneral(player,returnSquad=-1){
  const p=getProfile(player);const units=ownedUnits(player).filter(e=>!e.hasTag("gb_temporary")&&!e.hasTag("gb_boss"));if(!units.length){say(player,"No loaded legion unit can be promoted.");return;}
  const labels=units.slice(0,20).map(e=>`${e.typeId.split(":").pop()} • ${["Common","Advanced","Elite","Champion","Legendary"][graveboundBattleRank(e)]} • ${e.getDynamicProperty("gravebound:resonance")||"Unfused"} • ${e.getDynamicProperty("gravebound:unit_key")}`);labels.push("Back");
  openForm(player,"PROMOTE A GENERAL","Choose one undead. It will command the selected squad and gain a permanent leadership mark. Generals remain part of the permanent legion and can be reassigned at any time.",labels,i=>{
    if(i===labels.length-1)return returnSquad>=0?openSquadDetail(player,returnSquad):openCommands(player);const e=units[i];const key=e.getDynamicProperty("gravebound:unit_key");const squads=["Squad I","Squad II","Squad III","Squad IV","Cancel"];
    openForm(player,"GENERAL ASSIGNMENT",`Promote ${e.typeId.split(":").pop()} to command a squad?`,squads,j=>{
      if(j===4)return returnSquad>=0?openSquadDetail(player,returnSquad):openCommands(player);const q=getProfile(player);const old=q.generals[j];if(old&&old!==key){const prev=units.find(x=>x.getDynamicProperty("gravebound:unit_key")===old);try{prev?.removeTag("gb_general");prev?.setDynamicProperty("gravebound:general_squad",0);}catch{}}
      // A single undead may command only one squad. Remove any previous assignment first.
      for(let slot=0;slot<q.generals.length;slot++)if(q.generals[slot]===key)q.generals[slot]=null;
      q.generals[j]=key;for(const arr of q.squads)for(let n=arr.length-1;n>=0;n--)if(arr[n]===key)arr.splice(n,1);q.squads[j].push(key);e.addTag("gb_general");e.setDynamicProperty("gravebound:general_squad",j+1);saveProfile(player,q);say(player,`${e.typeId.split(":").pop()} is now General of ${squads[j]}.`);openSquadDetail(player,j);
    });
  });
}
function openTemporary(player){
  const p=getProfile(player),list=SUMMONS.filter(x=>x.rank<=p.rank&&x.id!=="soul_colossus"&&!EXOTIC_SUMMONS.has(x.id));const labels=list.map(x=>`${x.name} — ${Math.ceil(x.mana*1.6)} mana / 90 seconds`);labels.push("Back");
  openForm(player,"TEMPORARY REINFORCEMENTS",`Four temporary slots. These summons expire after 90 seconds, including after chunk reloads. Select a unit to review its temporary cost before confirming.\n\nActive: ${ownedUnits(player).filter(e=>e.hasTag("gb_temporary")).length}/4`,labels,i=>{if(i===list.length)return openCommands(player);openSummonReview(player,list[i],{temp:true});});
}
function disbandNearest(player){const p=getProfile(player);const units=ownedUnits(player).filter(e=>!e.hasTag("gb_temporary")&&!e.hasTag("gb_boss"));units.sort((a,b)=>distance(a.location,player.location)-distance(b.location,player.location));const e=units[0];if(!e||distance(e.location,player.location)>12){say(player,"No legion unit is close enough.");return;}const key=e.getDynamicProperty("gravebound:unit_key");removeRoster(player,key);try{e.kill();}catch{try{e.remove();}catch{}}say(player,"Nearest undead dismissed. Soul costs are not refunded.");}
function removeRosterFromProfile(p,key){
  if(!key)return;
  p.units=p.units.filter(x=>x.key!==key);
  for(const arr of p.squads)for(let i=arr.length-1;i>=0;i--)if(arr[i]===key)arr.splice(i,1);
  for(let i=0;i<4;i++)if(p.generals[i]===key)p.generals[i]=null;
}
function removeRoster(player,key){const p=getProfile(player);removeRosterFromProfile(p,key);saveProfile(player,p);}
function pendingRosterProperty(owner){return `gravebound:pending_${safeTag(owner)}`;}
function pendingFallenProperty(owner){return `gravebound:fallen_${safeTag(owner)}`;}
function queueOfflineFallenArchive(owner,entry){
  try{if(!owner||!entry?.key)return;const id=pendingFallenProperty(owner);let pending=[];try{const raw=world.getDynamicProperty(id);if(typeof raw==="string")pending=JSON.parse(raw)||[];}catch{}if(!Array.isArray(pending))pending=[];if(!pending.some(x=>x?.key===entry.key))pending.push(entry);world.setDynamicProperty(id,JSON.stringify(pending.slice(-20)));}catch(e){console.warn(`[Gravebound] offline fallen archive queue failed: ${e}`);}
}
function ownerEntityPurgeProperty(owner){return `gravebound:purge_${safeTag(owner)}`;}
function queueOwnerEntityPurge(owner,keys){
  try{
    if(!owner||!Array.isArray(keys)||!keys.length)return;
    const id=ownerEntityPurgeProperty(owner);let pending=[];
    try{const raw=world.getDynamicProperty(id);if(typeof raw==="string")pending=JSON.parse(raw)||[];}catch{}
    if(!Array.isArray(pending))pending=[];
    for(const key of keys)if(key&&!pending.includes(key))pending.push(key);
    world.setDynamicProperty(id,JSON.stringify(pending.slice(-128)));
  }catch(e){console.warn(`[Gravebound] owner purge queue failed: ${e}`);}
}
function consumeOwnerEntityPurge(entity){
  try{
    const owner=entity.getDynamicProperty("gravebound:owner"),key=entity.getDynamicProperty("gravebound:unit_key");
    if(!owner||!key)return false;
    const id=ownerEntityPurgeProperty(String(owner));const raw=world.getDynamicProperty(id);
    if(typeof raw!=="string")return false;
    const pending=JSON.parse(raw);if(!Array.isArray(pending)||!pending.includes(key))return false;
    try{entity.remove();}catch{return false;}
    const remaining=pending.filter(x=>x!==key);
    world.setDynamicProperty(id,remaining.length?JSON.stringify(remaining):undefined);
    return true;
  }catch(e){console.warn(`[Gravebound] owner purge consume failed: ${e}`);return false;}
}
function queueOfflineRosterRemoval(owner,key){
  try{
    if(!owner||!key)return;
    const id=pendingRosterProperty(owner);
    let pending=[];try{const raw=world.getDynamicProperty(id);if(typeof raw==="string")pending=JSON.parse(raw)||[];}catch{}
    if(!Array.isArray(pending))pending=[];
    if(!pending.includes(key))pending.push(key);
    world.setDynamicProperty(id,JSON.stringify(pending.slice(-64)));
  }catch(e){console.warn(`[Gravebound] offline roster cleanup queue failed: ${e}`);}
}
function pendingNecromancerKillCreditProperty(owner){return `gravebound:kill_credit_${safeTag(owner)}`;}
function queueOfflineNecromancerKillCredit(owner,credit){
  try{
    if(!owner||!credit||!SOUL_KEYS.includes(credit.kind))return false;
    const id=pendingNecromancerKillCreditProperty(owner);let pending={};
    try{const raw=world.getDynamicProperty(id);if(typeof raw==="string")pending=JSON.parse(raw)||{};}catch{}
    if(!pending||typeof pending!=="object"||Array.isArray(pending))pending={};
    pending[credit.kind]=Math.min(100000,Math.max(0,Number(pending[credit.kind])||0)+Math.max(1,Math.floor(Number(credit.amount)||1)));
    world.setDynamicProperty(id,JSON.stringify(pending));return true;
  }catch(e){console.warn(`[Gravebound] offline necromancer kill credit queue failed: ${e}`);return false;}
}
function applyOfflineNecromancerKillCredits(player){
  try{
    const id=pendingNecromancerKillCreditProperty(player.id),raw=world.getDynamicProperty(id);if(typeof raw!=="string")return 0;
    const pending=JSON.parse(raw);if(!pending||typeof pending!=="object"||Array.isArray(pending))return 0;
    const profile=getProfile(player);
    if(!profile.offlineKillCreditAck||typeof profile.offlineKillCreditAck!=="object"||Array.isArray(profile.offlineKillCreditAck))profile.offlineKillCreditAck={};
    let applied=0;
    for(const kind of SOUL_KEYS){
      const total=Math.max(0,Math.min(100000,Math.floor(Number(pending[kind])||0)));
      const acknowledged=Math.max(0,Math.min(100000,Math.floor(Number(profile.offlineKillCreditAck[kind])||0)));
      const amount=Math.max(0,total-acknowledged);
      if(!amount)continue;
      // The profile reward and its monotonic acknowledgement are committed in
      // the same dynamic-property write. A failed queue cleanup can never pay
      // an already-committed reward twice on the next spawn.
      if(!addSoul(player,kind,amount,"owned_undead:offline",null,null,{kind,total},true))return applied;
      applied+=amount;
    }
    // Keep a compact high-water mark instead of deleting the queue. If this
    // write fails, the profile acknowledgement still prevents duplicate pay.
    world.setDynamicProperty(id,JSON.stringify(profile.offlineKillCreditAck));
    return applied;
  }catch(e){console.warn(`[Gravebound] offline necromancer kill credit restore failed: ${e}`);return 0;}
}
function applyOfflineRosterRemovals(player,p){
  try{
    const id=pendingRosterProperty(player.id),raw=world.getDynamicProperty(id);let pending=[],hadRosterQueue=typeof raw==="string";
    if(hadRosterQueue){pending=JSON.parse(raw)||[];if(!Array.isArray(pending))pending=[];for(const key of pending)removeRosterFromProfile(p,key);}
    const fallenId=pendingFallenProperty(player.id),fallenRaw=world.getDynamicProperty(fallenId);let fallen=[],hadFallenQueue=typeof fallenRaw==="string";
    if(hadFallenQueue){fallen=JSON.parse(fallenRaw)||[];if(!Array.isArray(fallen))fallen=[];for(const entry of fallen)appendUnitChronicle(p,entry);}
    if(pending.length||fallen.length){
      if(!saveProfile(player,p)){console.warn("[Gravebound] offline roster reconciliation deferred; queued records were retained for retry.");return;}
      say(player,`${pending.length} roster removal(s) reconciled; ${fallen.length} fallen unit record(s) added to the Soul Ledger.`);
    }
    if(hadRosterQueue)world.setDynamicProperty(id,undefined);
    if(hadFallenQueue)world.setDynamicProperty(fallenId,undefined);
    applyOfflineExoticDiscoveries(player,p);
    applyOfflineNecromancerKillCredits(player);
  }catch(e){console.warn(`[Gravebound] offline roster cleanup failed: ${e}`);}
}
function openLichdom(player){
  const p=getProfile(player);let profileBefore;
  try{profileBefore=snapshotProfileState(p);}catch{say(player,"The Soul Ledger could not be read safely. Lichdom was cancelled.");return false;}
  if(p.lichdom){say(player,"You have already attained Lichdom. Your phylactery is bound.");return;}
  if(p.xp<5000||p.rank<5){say(player,`Lichdom requires at least ${RANKS[5].name} and 5,000 XP. Current XP: ${p.xp}.`);return;}
  if(countItem(player,"gravebound:lich_crown")<1){say(player,"Lichdom requires the Crown of the Undying, forged from an Eclipse Heart and Soul Core at a crafting table.");return;}
  const tx=transaction(p,500,{sovereign:12,void:16,ancient:12,refined:4});if(tx.error){say(player,tx.error);return;}
  if(!takeItem(player,"gravebound:lich_crown",1)){refund(p,tx);saveProfile(player,p);say(player,"The Crown could not be secured; all soul costs were refunded.");return;}
  p.lichdom=true;p.rank=6;p.maxMana=RANKS[6].mana+p.schools.soulweaving*22;p.mana=p.maxMana;
  if(!saveProfile(player,p)){
    restoreProfileState(p,profileBefore);give(player,"gravebound:lich_crown",1);saveProfile(player,p);
    say(player,"Lichdom was cancelled because the Soul Ledger could not save. The Crown and all soul costs were restored.");
    return false;
  }
  player.addEffect("resistance",2400,{amplifier:0,showParticles:false});player.addEffect("night_vision",2400,{amplifier:0,showParticles:false});
  player.setDynamicProperty("gravebound:lich_aura_refresh_at",world.getAbsoluteTime()+1200);
  say(player,"§dLichdom achieved. Your phylactery now anchors a permanent necromantic ward.");
}
function buildStructure(player,index){
  if(!Number.isInteger(index)||index<0||index>=STRUCTURES.length){say(player,"Unknown gravework design.");return;}
  const p=getProfile(player);let profileBefore;
  try{profileBefore=snapshotProfileState(p);}catch{say(player,"The Soul Ledger could not be read safely. Construction was cancelled.");return false;}
  if((p.graveworks||[]).length>=12){const archive=p.graveworks.findIndex(x=>x.cleared);if(archive>=0)p.graveworks.splice(archive,1);else{say(player,"Your Grave Ledger already holds twelve active trials. Complete a site before founding another.");return;}}
  const d=player.dimension;const cx=Math.floor(player.location.x)+5,cy=Math.floor(player.location.y)-1,cz=Math.floor(player.location.z)+5;const placed=[],spawned=[];
  const set=(x,y,z,t)=>{const b=d.getBlock({x,y,z});if(!b)throw new Error("A required block position is not loaded.");placed.push({x,y,z,typeId:b.typeId});b.setType(t);};
  const ring=(r,y,t)=>{for(let x=-r;x<=r;x++)for(let z=-r;z<=r;z++)if(Math.max(Math.abs(x),Math.abs(z))===r)set(cx+x,cy+y,cz+z,t);};
  const radius=index===4?6:index===1?6:index===2?4:index===3?5:4;
  const height=[6,8,11,3,11][index];
  // Preflight the full footprint and height. Never overwrite an existing build or cave ceiling.
  try{
    for(let x=-radius;x<=radius;x++)for(let z=-radius;z<=radius;z++){
      const ground=d.getBlock({x:cx+x,y:cy,z:cz+z});if(!ground||ground.isAir||ground.isLiquid){say(player,"This gravework needs loaded, solid, non-liquid ground. Choose another site.");return;}
      for(let y=1;y<=height+1;y++){const b=d.getBlock({x:cx+x,y:cy+y,z:cz+z});if(!b||!b.isAir){say(player,"The gravework footprint is obstructed. Clear the full area above ground first.");return;}}
    }
  }catch(err){say(player,`The site could not be checked safely: ${String(err).slice(0,90)}`);return;}
  const costs=[
    {mana:25,souls:{raw:8,beast:3}},
    {mana:55,souls:{warrior:8,ancient:3}},
    {mana:70,souls:{arcane:8,void:5}},
    {mana:60,souls:{raw:10,arcane:6}},
    {mana:180,souls:{ancient:12,void:12,sovereign:5}}
  ][index];
  const tx=transaction(p,costs.mana,costs.souls);if(tx.error){say(player,tx.error);return;}
  const siteId=keygen();const siteMark=siteTag(siteId);
  const r=radius;
  try{
    ring(r,0,"minecraft:polished_blackstone_bricks");
    if(index===0){
      // Bone Shrine: raised ossuary dais, four ribbed pylons and a central soul reliquary.
      ring(3,1,"minecraft:bone_block");ring(2,1,"minecraft:chiseled_polished_blackstone");
      for(const [x,z] of [[-3,-3],[3,-3],[-3,3],[3,3]]){
        for(let y=1;y<=5;y++)set(cx+x,cy+y,cz+z,y===1?"minecraft:chiseled_polished_blackstone":"minecraft:bone_block");
        set(cx+x,cy+6,cz+z,"minecraft:soul_lantern");
      }
      for(const [x,z] of [[-2,0],[2,0],[0,-2],[0,2]])set(cx+x,cy+2,cz+z,"minecraft:bone_block");
      set(cx,cy+1,cz,"gravebound:soul_altar");set(cx,cy+2,cz,"minecraft:soul_lantern");
      for(let x=-1;x<=1;x++)for(let z=-1;z<=1;z++)if(Math.abs(x)+Math.abs(z)===2)set(cx+x,cy+1,cz+z,"minecraft:polished_blackstone");
    }else if(index===1){
      // Crypt Gate: a walk-through fortified arch, flanking towers, side ramparts and lantern chains.
      for(let z=-5;z<=5;z++)for(let y=1;y<=6;y++)for(const x of [-6,6])set(cx+x,cy+y,cz+z,"minecraft:polished_blackstone_bricks");
      for(const x of [-5,-2,2,5]){
        for(let y=1;y<=7;y++)set(cx+x,cy+y,cz-5,"minecraft:obsidian");
        set(cx+x,cy+8,cz-5,"minecraft:soul_lantern");
      }
      for(let x=-6;x<=6;x++)if(Math.abs(x)>=2){set(cx+x,cy+7,cz-5,"minecraft:polished_blackstone_bricks");set(cx+x,cy+8,cz-5,"minecraft:bone_block");}
      for(let y=1;y<=5;y++)for(let x=-5;x<=5;x++)if(Math.abs(x)>=2)set(cx+x,cy+y,cz-5,"minecraft:polished_blackstone_bricks");
      // Keep the central three-wide, four-high doorway entirely open.
      for(const x of [-2,2])for(let y=1;y<=5;y++)set(cx+x,cy+y,cz-5,"minecraft:chiseled_polished_blackstone");
      for(const z of [-3,0,3])for(const x of [-6,6]){set(cx+x,cy+6,cz+z,"minecraft:bone_block");set(cx+x,cy+7,cz+z,"minecraft:soul_lantern");}
      for(let x=-3;x<=3;x++)for(let z=-3;z<=3;z++)if(Math.abs(x)===3||Math.abs(z)===3)set(cx+x,cy+1,cz+z,"minecraft:bone_block");
      set(cx,cy+1,cz+2,"gravebound:bone_forge");set(cx,cy+2,cz+2,"gravebound:soul_crucible");
      for(const x of [-1,1])set(cx+x,cy+2,cz-5,"minecraft:chain");
    }else if(index===2){
      // Wraith Obelisk: stepped four-sided plinth, a tall segmented spire and suspended chains.
      ring(4,1,"minecraft:crying_obsidian");ring(3,1,"minecraft:polished_blackstone_bricks");ring(2,2,"minecraft:chiseled_polished_blackstone");
      for(let y=1;y<=10;y++){
        set(cx,cy+y,cz,"gravebound:grave_spire");
        if(y%2===0){set(cx-1,cy+y,cz,"minecraft:polished_blackstone_bricks");set(cx+1,cy+y,cz,"minecraft:polished_blackstone_bricks");}
      }
      for(const [x,z] of [[-3,0],[3,0],[0,-3],[0,3]]){
        for(let y=1;y<=5;y++)set(cx+x,cy+y,cz+z,"minecraft:crying_obsidian");
        set(cx+x,cy+6,cz+z,"minecraft:soul_lantern");
        for(let y=7;y<=9;y++)set(cx+Math.sign(x),cy+y,cz+Math.sign(z),"minecraft:chain");
      }
      set(cx,cy+11,cz,"minecraft:soul_lantern");
    }else if(index===3){
      // Soul Well: recessed water basin, octagonal rim, eight reliquary posts and suspended chains.
      for(let x=-3;x<=3;x++)for(let z=-3;z<=3;z++)if(x*x+z*z<=10)set(cx+x,cy+1,cz+z,"minecraft:water");
      for(let x=-5;x<=5;x++)for(let z=-5;z<=5;z++)if(Math.abs(x*x+z*z-25)<8)set(cx+x,cy+1,cz+z,"minecraft:polished_blackstone_bricks");
      for(let i=0;i<8;i++){
        const a=i*Math.PI/4,x=Math.round(Math.cos(a)*5),z=Math.round(Math.sin(a)*5);
        set(cx+x,cy+1,cz+z,"gravebound:soul_altar");set(cx+x,cy+2,cz+z,"minecraft:soul_lantern");
        if(i%2===0){set(cx+x,cy+3,cz+z,"minecraft:chain");set(cx+Math.round(Math.cos(a)*4),cy+3,cz+Math.round(Math.sin(a)*4),"minecraft:chain");}
      }
      set(cx,cy+1,cz,"gravebound:soul_crucible");set(cx,cy+2,cz,"minecraft:soul_lantern");
      ring(5,0,"minecraft:crying_obsidian");
    }else{
      // Lich Sanctum: 13x13 enclosed keep with a three-wide entrance, four towers,
      // crenellated parapets, inner chapel pillars and a raised central ritual dais.
      for(let y=1;y<=5;y++)for(let v=-6;v<=6;v++){
        for(const x of [-6,6])set(cx+x,cy+y,cz+v,"minecraft:polished_blackstone_bricks");
        for(const z of [-6,6])if(!(z===6&&Math.abs(v)<=1&&y<=3))set(cx+v,cy+y,cz+z,"minecraft:polished_blackstone_bricks");
      }
      for(const [x,z] of [[-5,-5],[5,-5],[-5,5],[5,5]]){
        for(let y=1;y<=9;y++){set(cx+x,cy+y,cz+z,"minecraft:obsidian");if(Math.abs(x)===5&&y%3===0)set(cx+x+Math.sign(x),cy+y,cz+z,"minecraft:bone_block");}
        set(cx+x,cy+10,cz+z,"minecraft:soul_lantern");
      }
      // Gatehouse piers and lintel frame the open entrance without sealing it.
      for(const x of [-2,2])for(let y=1;y<=5;y++)set(cx+x,cy+y,cz+6,"minecraft:chiseled_polished_blackstone");
      for(let x=-2;x<=2;x++)set(cx+x,cy+4,cz+6,"minecraft:bone_block");
      for(let v=-6;v<=6;v+=2){
        if(Math.abs(v)>=2){set(cx+v,cy+6,cz-6,"minecraft:polished_blackstone_bricks");set(cx+v,cy+6,cz+6,"minecraft:polished_blackstone_bricks");}
        set(cx-6,cy+6,cz+v,"minecraft:polished_blackstone_bricks");set(cx+6,cy+6,cz+v,"minecraft:polished_blackstone_bricks");
      }
      for(const [x,z] of [[-3,-3],[3,-3],[-3,3],[3,3]]){
        for(let y=1;y<=4;y++)set(cx+x,cy+y,cz+z,"minecraft:bone_block");
        set(cx+x,cy+5,cz+z,"minecraft:soul_lantern");
      }
      ring(4,1,"minecraft:bone_block");ring(3,2,"minecraft:chiseled_polished_blackstone");
      set(cx,cy+1,cz,"gravebound:soul_altar");set(cx,cy+2,cz,"gravebound:soul_crucible");
      set(cx,cy+4,cz,"gravebound:grave_spire");set(cx,cy+7,cz,"minecraft:soul_lantern");
      for(const x of [-1,1])for(const z of [-1,1])set(cx+x,cy+3,cz+z,"minecraft:crying_obsidian");
    }
    const guardian=["gravebound:crypt_stalker","gravebound:ashen_revenant","gravebound:void_revenant","gravebound:soul_devourer","gravebound:void_revenant"][index];
    const guardianCount=index===4?3:index===1?2:1;
    for(let i=0;i<guardianCount;i++){
      try{
        const angle=(Math.PI*2*i)/guardianCount;const rSpawn=index===4?8:radius+1;
        const e=d.spawnEntity(guardian,{x:cx+Math.cos(angle)*rSpawn,y:cy+1,z:cz+Math.sin(angle)*rSpawn});
        spawned.push(e);
        e.addTag("gb_structure_guardian");e.addTag("gb_site_encounter");e.addTag(siteMark);e.addTag("gb_hunt_member");
        e.setDynamicProperty("gravebound:site_id",siteId);e.setDynamicProperty("gravebound:site_owner",player.id);
        e.setDynamicProperty("gravebound:hunt_pack",`site_${siteId}`);e.setDynamicProperty("gravebound:hunt_role",huntRoleForType(e.typeId));
        e.setDynamicProperty("gravebound:hunt_next",0);
        if(i===0){e.addTag("gb_hunt_leader");try{e.triggerEvent("gravebound:set_elite");e.setDynamicProperty("gravebound:rank",1);}catch{}}
      }catch{}
    }
    p.graveworks.push({id:siteId,structure:index,dimension:d.id,x:cx+0.5,y:cy+1,z:cz+0.5,wave:1,pendingAt:0,cleared:false,createdAt:world.getAbsoluteTime()});
    p.structureCount++;
    if(!saveProfile(player,p))throw new Error("The Soul Ledger could not save this gravework.");
    say(player,`${STRUCTURES[index]} raised. Its first wardens have awakened. Three escalating trials now guard the site.`);
  }catch(e){
    for(const entity of spawned){try{entity.remove();}catch{}}
    for(let i=placed.length-1;i>=0;i--){const old=placed[i];try{d.getBlock({x:old.x,y:old.y,z:old.z})?.setType(old.typeId);}catch{}}
    restoreProfileState(p,profileBefore);saveProfile(player,p);
    say(player,`Construction failed; placed blocks and guardians were removed and mana/souls were refunded. ${String(e).slice(0,100)}`);
  }
}
function openStructures(player){
  const costs=["25 mana • 8 raw • 3 beast","55 mana • 8 warrior • 3 ancient","70 mana • 8 arcane • 5 void","60 mana • 10 raw • 6 arcane","180 mana • 12 ancient • 12 void • 5 sovereign"];
  const lore=["A ribbed ossuary dais watched by four lantern pylons.","A fortified, walk-through arch with flanking ramparts and a guarded reliquary.","A segmented soul-spire bound by hanging chains and a stepped plinth.","A recessed basin surrounded by eight lantern altars and chainwork.","A full 13×13 keep with towers, battlements, an open gatehouse and a ritual chapel."];
  const labels=STRUCTURES.map((name,i)=>`${name}\n§7${lore[i]}\n${costs[i]}§r`);labels.push("Back");
  const profile=getProfile(player);const active=(profile.graveworks||[]).filter(x=>!x.cleared);const progress=active.length?active.map(x=>`${STRUCTURES[x.structure]||"Gravework"}: Wave ${Math.max(1,Number(x.wave)||1)}/3`).join("\n"): "No active sites. Raise a gravework to begin its trial.";
  openForm(player,"ARCHITECT'S SIGIL",`Five permanent graveworks now anchor persistent, three-wave trials with escalating elite wardens and completion rewards.\n\n§fACTIVE GRAVEWORK TRIALS§r\n${progress}\n\nSites need loaded, solid, non-liquid ground and a clear build volume above. The foundation replaces perimeter ground blocks; choose an open natural site.`,labels,i=>{if(i===5)return openGrimoire(player);buildStructure(player,i);});
}
const NECRO_SPELLS = [
  {id:"veil_lance",name:"Veil Lance",rank:0,mana:24,cooldown:1100,desc:"A focused spear of condensed soul-force."},
  {id:"grave_chains",name:"Grave Chains",rank:1,mana:34,cooldown:5200,desc:"Spectral chains bind and weaken a foe."},
  {id:"bone_aegis",name:"Bone Aegis",rank:1,mana:32,cooldown:12000,desc:"Raise a protective ward of spectral bone."},
  {id:"wraith_step",name:"Wraith Step",rank:2,mana:42,cooldown:8000,desc:"Slip through the veil and reappear ahead."},
  {id:"raise_fallen",name:"Raise the Fallen",rank:2,mana:52,cooldown:11000,desc:"Call a temporary thrall from the grave."},
  {id:"soul_rend",name:"Soul Rend",rank:3,mana:56,cooldown:7000,desc:"Tear at a target's essence and restore vitality."},
  {id:"soul_nova",name:"Soul Nova",rank:4,mana:88,cooldown:14000,desc:"Detonate a soul-well in a wide radius."},
  {id:"phylactery_ward",name:"Phylactery Ward",rank:6,mana:96,cooldown:30000,desc:"Link your nearby legion to your phylactery, granting a powerful temporary ward."},
  {id:"soulstorm",name:"Soulstorm",rank:6,mana:128,cooldown:28000,desc:"Call a storm of void-souls down upon a hostile target and its surrounding enemies."}
];
// All custom spell and combat particle identifiers are defined in the paired Resource Pack.
// Log an unresolved identifier once instead of silently substituting an unrelated visual.
const PARTICLE_FAILURES_REPORTED=new Set();
function particle(dim,id,loc){try{dim.spawnParticle(`gravebound:${id}`,loc);}catch(e){if(!PARTICLE_FAILURES_REPORTED.has(id)){PARTICLE_FAILURES_REPORTED.add(id);console.warn(`[Gravebound] Particle gravebound:${id} could not be spawned: ${e}`);}}}
function burstFX(dim,loc,intensity=1){
  particle(dim,"soul_burst",{x:loc.x,y:loc.y+0.72,z:loc.z});
  particle(dim,"soul_mote",{x:loc.x,y:loc.y+0.9,z:loc.z});
  particle(dim,"wraith_flame",{x:loc.x,y:loc.y+0.48,z:loc.z});
  if(intensity>1){
    const shards=Math.min(6,2+intensity);
    for(let i=0;i<shards;i++){const a=i*Math.PI*2/shards;particle(dim,i%2===0?"bone_splinter":"soul_mote",{x:loc.x+Math.cos(a)*0.52,y:loc.y+0.65+(i%3)*0.16,z:loc.z+Math.sin(a)*0.52});}
  }
}
function ringFX(dim,loc,radius=2,points=12){
  particle(dim,"grave_sigil",{x:loc.x,y:loc.y+0.06,z:loc.z});
  const glyphs=Math.max(6,Math.min(12,Math.round(points/2)));
  for(let i=0;i<glyphs;i++){const a=i*Math.PI*2/glyphs;particle(dim,"grave_rune",{x:loc.x+Math.cos(a)*radius,y:loc.y+0.12,z:loc.z+Math.sin(a)*radius});}
}
function lineFX(dim,a,b,steps=9){
  const count=Math.max(3,Math.min(16,steps));
  for(let i=0;i<=count;i++){const t=i/count;const loc={x:a.x+(b.x-a.x)*t,y:a.y+(b.y-a.y)*t,z:a.z+(b.z-a.z)*t};particle(dim,"soul_lance",loc);if(i%3===0)particle(dim,"soul_mote",{x:loc.x,y:loc.y+0.08,z:loc.z});}
}
function soundFX(dim,sound,loc,volume=0.8,pitch=1){try{dim.playSound(`gravebound.${sound}`,loc,{volume,pitch});}catch{}}
function findSpellTarget(player,range=24){
  // The entity raycast follows the player's actual view and stops at solid blocks.
  // Unlike the old dot-product cone, this cannot silently select an enemy through a wall.
  try{
    const hits=player.getEntitiesFromViewDirection({maxDistance:range});
    hits.sort((a,b)=>a.distance-b.distance);
    for(const hit of hits){
      const e=hit.entity;
      if(!e||e.id===player.id||e.typeId==="minecraft:player"||e.hasTag("gb_owned"))continue;
      if(!isHostileEntity(e))continue;
      try{if(!e.isValid)continue;}catch{}
      return e;
    }
  }catch(e){
    console.warn(`[Gravebound] spell raycast unavailable: ${e}`);
  }
  return null;
}
function spellCooldownReady(player,spell,commit=true){
  let raw,timers={};
  try{raw=player.getDynamicProperty("gravebound:spell_timers");}catch(e){say(player,"The spell ledger could not be read. No spell was cast.");return false;}
  if(raw!==undefined){
    try{
      if(typeof raw!=="string")throw new Error("spell timer property is not a string");
      timers=JSON.parse(raw);
      if(!timers||typeof timers!=="object"||Array.isArray(timers))throw new Error("spell timer data must be an object");
      for(const [key,value] of Object.entries(timers)){
        if(!key||typeof value!=="number"||!Number.isFinite(value)||value<0)throw new Error("spell timer entry is invalid: "+key);
      }
    }catch(e){console.warn("[Gravebound] spell timer data is invalid: "+e);say(player,"The spell ledger is damaged. No spell was cast, and the saved timer data was not overwritten.");return false;}
  }
  const now=Date.now();if(Number(timers[spell.id]||0)>now){say(player,spell.name+" is recharging.");return false;}
  if(commit){
    timers[spell.id]=now+spell.cooldown;
    try{
      const encoded=JSON.stringify(timers);player.setDynamicProperty("gravebound:spell_timers",encoded);
      if(player.getDynamicProperty("gravebound:spell_timers")!==encoded)throw new Error("spell cooldown read-back mismatch");
    }catch(e){console.warn("[Gravebound] spell cooldown commit failed: "+e);say(player,"The spell cooldown could not be secured. The cast was cancelled.");return false;}
  }
  return true;
}
function castSpell(player,id){
  const spell=NECRO_SPELLS.find(x=>x.id===id);if(!spell)return;
  const p=getProfile(player);if(p.rank<spell.rank){say(player,`${spell.name} requires ${RANKS[spell.rank].name} rank.`);return;}
  if(id==="raise_fallen"){
    if(!spellCooldownReady(player,spell,false))return;
    if(spawnUnit(player,"skeletal_thrall",{temp:true,cooldownSpell:spell})){particle(player.dimension,"wraith_afterimage",{x:player.location.x,y:player.location.y+0.9,z:player.location.z});burstFX(player.dimension,player.location,2);ringFX(player.dimension,player.location,1.7,10);soundFX(player.dimension,"ritual_bind",player.location,0.75,0.9);}
    return;
  }
  const targeted=["veil_lance","grave_chains","soul_rend","soul_nova","soulstorm"].includes(id);
  const target=targeted?findSpellTarget(player,(id==="soul_nova"||id==="soulstorm")?28:24):null;
  if(targeted&&!target){say(player,"No hostile target is in the spell's line of sight.");return;}
  if(p.mana<spell.mana){say(player,`${spell.name} requires ${spell.mana} mana.`);return;}
  // Validate a safe destination before consuming resources for Wraith Step.
  let stepDest=null;
  if(id==="wraith_step"){
    let dir=player.getViewDirection();const dim=player.dimension;const by=Math.floor(player.location.y);
    if(Math.hypot(dir.x,dir.z)<0.22){const rot=player.getRotation();const yaw=rot.y*Math.PI/180;dir={x:-Math.sin(yaw),y:0,z:Math.cos(yaw)};}
    for(let n=8;n>=2;n--){const x=Math.floor(player.location.x+dir.x*n),z=Math.floor(player.location.z+dir.z*n),y=by;
      try{const floor=dim.getBlock({x,y:y-1,z}),feet=dim.getBlock({x,y,z}),head=dim.getBlock({x,y:y+1,z});if(floor&&!floor.isAir&&feet?.isAir&&head?.isAir){stepDest={x:x+0.5,y,z:z+0.5};break;}}catch{}
    }
    if(!stepDest){say(player,"The veil is obstructed; no safe landing point was found.");return;}
  }
  if(!spellCooldownReady(player,spell,false))return;
  const manaBefore=p.mana;
  p.mana-=spell.mana;
  // Do not apply spell effects unless the mana debit is durable. Otherwise a
  // failed player-profile write would allow a free cast.
  if(!saveProfile(player,p)){
    p.mana=manaBefore;
    say(player,"The Soul Ledger could not save the mana cost. The spell was cancelled.");
    return;
  }
  // Secure the cooldown before any irreversible spell effect. If this commit
  // fails, restore the already-debited mana and abort the cast.
  if(!spellCooldownReady(player,spell,true)){
    p.mana=manaBefore;
    if(!saveProfile(player,p))say(player,"The cast was cancelled, but the mana refund could not be saved. No spell effects were applied.");
    return;
  }
  const dim=player.dimension,origin={x:player.location.x,y:player.location.y+1,z:player.location.z};
  try{
    soundFX(dim,"spell_cast",origin,0.75,1.0);
    if(id==="veil_lance"){
      const hit={x:target.location.x,y:target.location.y+0.8,z:target.location.z};lineFX(dim,origin,hit,11);particle(dim,"soul_burst",hit);particle(dim,"soul_arc",hit);burstFX(dim,hit,2);target.applyDamage(24,{cause:"magic",damagingEntity:player});target.addEffect("slowness",35,{amplifier:0,showParticles:false});soundFX(dim,"spell_impact",hit,0.9,1.15);
    }else if(id==="grave_chains"){
      const hit=target.location;burstFX(dim,{x:hit.x,y:hit.y+0.7,z:hit.z},2);for(let i=0;i<5;i++){const a=i*Math.PI*2/5;particle(dim,"spectral_chain",{x:hit.x+Math.cos(a)*0.8,y:hit.y+0.5+i*0.25,z:hit.z+Math.sin(a)*0.8});}
      ringFX(dim,hit,1.4,8);particle(dim,"grave_sigil",{x:hit.x,y:hit.y+0.08,z:hit.z});particle(dim,"blood_hex",{x:hit.x,y:hit.y+0.9,z:hit.z});target.applyDamage(12,{cause:"magic",damagingEntity:player});target.addEffect("slowness",140,{amplifier:2,showParticles:true});target.addEffect("weakness",100,{amplifier:1,showParticles:false});soundFX(dim,"spell_impact",hit,0.9,0.75);
    }else if(id==="bone_aegis"){
      player.addEffect("resistance",150,{amplifier:1,showParticles:false});player.addEffect("absorption",200,{amplifier:1,showParticles:false});particle(dim,"bone_ward",{x:player.location.x,y:player.location.y+1.05,z:player.location.z});ringFX(dim,player.location,2.1,14);burstFX(dim,origin,2);soundFX(dim,"ward",player.location,0.8,0.9);say(player,"Bone Aegis surrounds you. The ward will fade shortly.");
    }else if(id==="wraith_step"){
      particle(dim,"wraith_afterimage",{x:player.location.x,y:player.location.y+0.9,z:player.location.z});burstFX(dim,player.location,2);particle(dim,"wraith_flame",origin);player.teleport(stepDest,{checkForBlocks:true});particle(dim,"wraith_afterimage",{x:stepDest.x,y:stepDest.y+0.9,z:stepDest.z});burstFX(dim,stepDest,2);ringFX(dim,stepDest,1.6,10);player.addEffect("invisibility",35,{amplifier:0,showParticles:false});player.addEffect("speed",70,{amplifier:1,showParticles:false});soundFX(dim,"wraith_step",stepDest,0.9,1.1);
    }else if(id==="soul_rend"){
      const hit={x:target.location.x,y:target.location.y+0.8,z:target.location.z};lineFX(dim,origin,hit,12);particle(dim,"soul_arc",hit);particle(dim,"blood_hex",{x:hit.x,y:hit.y+0.9,z:hit.z});burstFX(dim,hit,2);target.applyDamage(38,{cause:"magic",damagingEntity:player});target.addEffect("weakness",80,{amplifier:1,showParticles:false});player.addEffect("regeneration",80,{amplifier:1,showParticles:false});soundFX(dim,"spell_impact",hit,1,0.72);
    }else if(id==="soul_nova"){
      const center=target.location;particle(dim,"void_collapse",{x:center.x,y:center.y+0.8,z:center.z});ringFX(dim,center,4.1,18);burstFX(dim,{x:center.x,y:center.y+1,z:center.z},3);particle(dim,"void_rift",{x:center.x,y:center.y+0.7,z:center.z});particle(dim,"necrotic_ash",{x:center.x,y:center.y+1,z:center.z});
      const victims=dim.getEntities({location:center,maxDistance:6}).filter(e=>e.id!==target.id&&e.typeId!=="minecraft:player"&&!e.hasTag("gb_owned")&&isHostileEntity(e));
      try{target.applyDamage(30,{cause:"magic",damagingEntity:player});}catch{}
      for(const victim of victims.slice(0,12)){try{victim.applyDamage(24,{cause:"magic",damagingEntity:player});victim.addEffect("weakness",60,{amplifier:0,showParticles:false});}catch{}}
      soundFX(dim,"spell_impact",center,1,0.62);say(player,`Soul Nova engulfed ${Math.min(victims.length+1,13)} enemies in a soul detonation.`);
    }else if(id==="phylactery_ward"){
      const center=player.location;const units=ownedUnits(player).filter(e=>e.dimension.id===dim.id&&distance(e.location,center)<=16&&!e.hasTag("gb_temporary"));
      player.addEffect("resistance",300,{amplifier:1,showParticles:false});player.addEffect("absorption",360,{amplifier:2,showParticles:false});
      for(const unit of units){try{unit.addEffect("resistance",360,{amplifier:1,showParticles:false});unit.addEffect("regeneration",240,{amplifier:1,showParticles:false});}catch{}}
      particle(dim,"bone_ward",{x:center.x,y:center.y+1.2,z:center.z});ringFX(dim,center,5.5,24);ringFX(dim,center,3.3,16);burstFX(dim,{x:center.x,y:center.y+1,z:center.z},3);particle(dim,"void_rift",{x:center.x,y:center.y+1.2,z:center.z});particle(dim,"lich_crown",{x:center.x,y:center.y+2.1,z:center.z});
      for(const unit of units.slice(0,12))particle(dim,"soul_mote",{x:unit.location.x,y:unit.location.y+1.15,z:unit.location.z});
      soundFX(dim,"ward",center,1,0.64);say(player,`Phylactery Ward embraced ${units.length} nearby legion units.`);
    }else if(id==="soulstorm"){
      const center=target.location;const victims=dim.getEntities({location:center,maxDistance:7.5}).filter(e=>e.id!==target.id&&e.typeId!=="minecraft:player"&&!e.hasTag("gb_owned")&&isHostileEntity(e));
      particle(dim,"soulstorm_vortex",{x:center.x,y:center.y+1.15,z:center.z});particle(dim,"void_collapse",{x:center.x,y:center.y+0.45,z:center.z});ringFX(dim,center,6.2,28);ringFX(dim,center,3.6,20);burstFX(dim,{x:center.x,y:center.y+1,z:center.z},4);particle(dim,"void_rift",{x:center.x,y:center.y+1,z:center.z});particle(dim,"abyssal_eye",{x:center.x,y:center.y+1.5,z:center.z});
      for(let i=0;i<8;i++){const a=i*Math.PI/4;const loc={x:center.x+Math.cos(a)*2.3,y:center.y+0.7+(i%3)*0.35,z:center.z+Math.sin(a)*2.3};particle(dim,"spectral_chain",loc);particle(dim,"soul_mote",{x:loc.x,y:loc.y+0.45,z:loc.z});}
      try{target.applyDamage(44,{cause:"magic",damagingEntity:player});target.addEffect("weakness",100,{amplifier:1,showParticles:false});}catch{}
      for(const victim of victims.slice(0,15)){try{victim.applyDamage(30,{cause:"magic",damagingEntity:player});victim.addEffect("slowness",90,{amplifier:1,showParticles:false});}catch{}}
      soundFX(dim,"spell_impact",center,1,0.48);say(player,`Soulstorm struck ${Math.min(victims.length+1,16)} hostiles.`);
    }
    // Mana and cooldown are already durable. Bedrock world effects cannot be
    // atomically rolled back if a later step throws, so the cost remains committed.
  }catch(e){
    say(player,"The spell was interrupted after its cost and cooldown were committed. No refund was issued because partial effects may already have occurred: "+String(e).slice(0,100)+".");
    console.warn("[Gravebound] spell "+id+": "+e);
  }
}
function openSpellCodex(player){
  const p=getProfile(player);const list=NECRO_SPELLS.filter(x=>x.rank<=p.rank);
  const labels=list.map(x=>`${x.name}  •  ${x.mana} mana\n§7${x.desc}§r`);labels.push("Back to Grimoire");
  openForm(player,"THE VEIL — NECROMANCY CODEX",`Necromancer rank: ${RANKS[p.rank].name}\nMana: ${Math.floor(p.mana)}/${p.maxMana}\nSpells are unlocked through rank advancement. The Soul Staff channels the selected rite.`,labels,i=>{if(i===list.length)return openGrimoire(player);castSpell(player,list[i].id);});
}
function useItem(player,id){
  if(id==="gravebound:necromancers_grimoire")openGrimoire(player);
  else if(id==="gravebound:soul_lantern")openVault(player);
  else if(id==="gravebound:soul_siphon"){player.setDynamicProperty("gravebound:siphon_until",Date.now()+30000);burstFX(player.dimension,player.location,2);particle(player.dimension,"void_rift",{x:player.location.x,y:player.location.y+1,z:player.location.z});soundFX(player.dimension,"spell_cast",player.location,0.8,0.72);say(player,"Soul Siphon active for 30 seconds. Captured souls are doubled.");}
  else if(id==="gravebound:architects_sigil")openStructures(player);
  else if(id==="gravebound:soul_staff")openSpellCodex(player);
}
const INTERACTIVE_COMPONENT={onUse(event){try{if(event.source?.typeId!=="minecraft:player")return;useItem(event.source,event.itemStack?.typeId||"");}catch(e){console.warn(`[Gravebound] item interaction: ${e}`);}}};
system.beforeEvents.startup.subscribe(({itemComponentRegistry})=>{itemComponentRegistry.registerCustomComponent("gravebound:interactive",INTERACTIVE_COMPONENT);});
function handleSoulfallAltarInteraction(player,block){
  try{
    if(!player||!block||block.typeId!=="gravebound:soul_altar")return false;
    const ledger=getCryptLedger();if(!ledger){say(player,"The Soulfall site ledger is unavailable. The altar was not activated.");return true;}
    const site=ledger.sites.find(x=>x.style===3&&!x.cleared&&!x.soulkeeperSummoned&&
      x.dimension===player.dimension.id&&block.location.x===x.x&&block.location.y===x.floorY+1&&block.location.z===x.z-1);
    if(!site)return false;
    const dimension=player.dimension;
    // The spawn can succeed even if the world-ledger write fails. Detect that
    // existing site-bound keybearer before creating another one on a later tap.
    let existing=null;
    try{
      existing=dimension.getEntities({tags:["gb_crypt_keybearer"],location:{x:site.x+0.5,y:site.floorY+1,z:site.z+2.5},maxDistance:16})
        .find(entity=>entity.typeId==="gravebound:soul_devourer"&&String(entity.getDynamicProperty("gravebound:crypt_site_id")||"")===site.id);
    }catch{}
    if(existing){
      site.soulkeeperSummoned=true;
      if(!saveCryptLedger(ledger))say(player,"The Soulkeeper is already awake, but its site record could not be saved. It will not be summoned twice.");
      return true;
    }
    const soulkeeper=spawnCryptEntity(dimension,site,"gravebound:soul_devourer",
      {x:site.x+0.5,y:site.floorY+1,z:site.z+2.5},"keybearer",2,"bruiser");
    if(!soulkeeper){say(player,"The corrupted altar shudders, but the soulkeeper does not answer. Try again.");return true;}
    site.soulkeeperSummoned=true;
    if(!saveCryptLedger(ledger))say(player,"The Soulkeeper has awakened, but the site record could not be saved. The existing guardian is protected against duplicate summoning.");
    ringFX(dimension,soulkeeper.location,5,24);burstFX(dimension,soulkeeper.location,3);
    particle(dimension,"soul_burst",{x:soulkeeper.location.x,y:soulkeeper.location.y+1,z:soulkeeper.location.z});
    soundFX(dimension,"ritual_bind",soulkeeper.location,0.9,0.48);
    say(player,"The corrupted altar answers. The Ashen Soulkeeper has awakened to defend the souls bound beneath this site.");
    return true;
  }catch(e){console.warn("[Gravebound] Soulfall altar: "+e);return false;}
}
world.afterEvents.playerInteractWithBlock.subscribe(event=>{try{const player=event.player,block=event.block;if(handleSoulfallAltarInteraction(player,block)||handleCryptGateInteraction(player,block))return;const id=block?.typeId;if(id==="gravebound:soul_altar")openRituals(player);else if(id==="gravebound:bone_forge")openEvolution(player);else if(id==="gravebound:soul_crucible")openVault(player);else if(id==="gravebound:grave_spire")openCommands(player);}catch(e){console.warn(`[Gravebound] workstation: ${e}`);}});

function handleOwnedUnitInteraction(event){
  try{
    const player=event.player,entity=event.target;
    if(!player||!entity||!entity.isValid||!GRAVEBOUND_OWNABLE_ENTITY_IDS.has(String(entity.typeId||"")))return;
    const ownerId=String(entity.getDynamicProperty("gravebound:owner")||"");
    if(!ownerId||ownerId!==String(player.id)||!entity.hasTag("gb_owned"))return;
    const current=String(entity.getDynamicProperty("gravebound:command")||"follow");
    const next=current==="follow"?"guard":"follow";
    applyCommand(entity,player,next);
    const name=String(entity.getDynamicProperty("gravebound:unit_name")||entity.typeId.split(":").pop().replace(/_/g," "));
    say(player,next==="guard"?`${name} is guarding this position. Tap again to resume following.`:`${name} is following you.`);
    try{soundFX(player.dimension,"ritual_bind",entity.location,0.32,next==="guard"?0.72:1.08);}catch{}
  }catch(e){console.warn(`[Gravebound] owned undead interaction: ${e}`);}
}
world.afterEvents.playerInteractWithEntity.subscribe(handleOwnedUnitInteraction);


world.afterEvents.entityDie.subscribe(event=>{
  try{
    const dead=event.deadEntity;if(!dead||dead.typeId==="minecraft:player")return;
    const killer=resolveDamageSourceEntity(event.damageSource?.damagingEntity,event.damageSource?.damagingProjectile);recordUnitKill(killer,dead);recordExoticEncounterDiscovery(dead,killer);
    const huntOwner=String(dead.getDynamicProperty("gravebound:hunt_owner")||"");
    const huntUntil=Number(dead.getDynamicProperty("gravebound:hunt_prey_until")||0),huntSnapshot=HUNT_DROP_SNAPSHOTS.get(String(dead.id));
    const killerOwner=String(killer?.getDynamicProperty?.("gravebound:owner")||"");
    HUNT_DROP_SNAPSHOTS.delete(String(dead.id));
    if(huntOwner&&killerOwner===huntOwner&&huntUntil>world.getAbsoluteTime()&&dead.hasTag("gb_hunt_prey")&&killer?.hasTag?.("gb_hunting_member")&&huntSnapshot){
      const dim=dead.dimension,loc={x:dead.location.x,y:dead.location.y,z:dead.location.z};
      system.runTimeout(()=>depositHuntDrops(dim,loc,huntOwner,huntSnapshot),6);
    }
    if(dead.hasTag("gb_crypt_keybearer"))dropCryptKey(dead,killer);
    if(dead.hasTag("gb_crypt_warden"))completeCryptSite(dead,killer);
    const owner=dead.getDynamicProperty("gravebound:owner");const key=dead.getDynamicProperty("gravebound:unit_key");
    if(owner&&key){
      const nearby=alliesNear(dead,10);
      for(const ally of nearby){
        try{ally.addEffect("strength",75,{amplifier:0,showParticles:false});ally.addEffect("speed",75,{amplifier:0,showParticles:false});
          if(dead.hasTag("gb_general"))ally.addEffect("resistance",65,{amplifier:0,showParticles:false});}catch{}
      }
      const player=world.getAllPlayers().find(p=>p.id===owner),permanent=!dead.hasTag("gb_temporary")&&!dead.hasTag("gb_boss");
      const profile=player?getProfile(player):null,rosterRecord=profile?.units.find(x=>x.key===key);
      if(permanent)ensureUnitIdentity(dead,profile,rosterRecord);
      const archive=permanent?createUnitChronicleEntry(dead,rosterRecord,event.damageSource):null;
      if(player){
        if(archive)appendUnitChronicle(profile,archive);
        removeRosterFromProfile(profile,key);
        if(!saveProfile(player,profile)){
          // The entity has already died. Persist a retry for both roster cleanup
          // and the idempotent fallen-unit archive instead of leaving a stale unit.
          queueOfflineRosterRemoval(owner,key);
          if(archive)queueOfflineFallenArchive(owner,archive);
        }else if(archive){
          say(player,archive.name+" has fallen. Its service and soul imprint are preserved in the Unit Chronicle.");
        }
      }else{
        queueOfflineRosterRemoval(owner,key);
        if(archive)queueOfflineFallenArchive(owner,archive);
      }
      burstFX(dead.dimension,dead.location,2);particle(dead.dimension,"soul_burst",{x:dead.location.x,y:dead.location.y+0.5,z:dead.location.z});particle(dead.dimension,"necrotic_ash",{x:dead.location.x,y:dead.location.y+0.4,z:dead.location.z});return;
    }
    if(!killer||killer.typeId!=="minecraft:player")return;
    const credit=buildNecromancerKillCredit(dead);
    if(!grantNecromancerKillProgress(killer,credit))queueOfflineNecromancerKillCredit(killer.id,credit);
  }catch(e){console.warn(`[Gravebound] death event: ${e}`);}
});

world.afterEvents.playerSpawn.subscribe(event=>{
  const player=event.player;
  // Every fresh spawn receives a short recovery window; natural hunts never appear at the spawn point.
  try{player.setDynamicProperty("gravebound:spawn_grace_until",Date.now()+300000);}catch{}
  system.runTimeout(()=>{try{
    const p=getProfile(player);applyOfflineRosterRemovals(player,p);processPendingCryptCompletionRewards(player);
    if(!player.getDynamicProperty("gravebound:starter_kit_v2")){
      give(player,"gravebound:necromancers_grimoire");give(player,"gravebound:soul_lantern");give(player,"gravebound:bound_bone",8);give(player,"gravebound:raw_soul",3);
      player.setDynamicProperty("gravebound:starter_kit_v2",true);saveProfile(player,p);
      say(player,"Your Grimoire, Soul Lantern and starter materials are ready. Use the Grimoire to begin.");
    }else if(!event.initialSpawn){
      let recovered=[];
      if(countItem(player,"gravebound:necromancers_grimoire")<1){give(player,"gravebound:necromancers_grimoire");recovered.push("Grimoire");}
      if(countItem(player,"gravebound:soul_lantern")<1){give(player,"gravebound:soul_lantern");recovered.push("Soul Lantern");}
      // One emergency top-up prevents a death from permanently blocking the first summon.
      // It is deliberately one-time per player so repeated deaths cannot farm supplies.
      if(!player.getDynamicProperty("gravebound:starter_supply_recovery_v1")){
        const bones=Math.max(0,8-countItem(player,"gravebound:bound_bone"));
        const souls=Math.max(0,3-countItem(player,"gravebound:raw_soul"));
        if(bones){give(player,"gravebound:bound_bone",bones);recovered.push(`${bones} Bound Bone${bones===1?"":"s"}`);}
        if(souls){give(player,"gravebound:raw_soul",souls);recovered.push(`${souls} Raw Soul${souls===1?"":"s"}`);}
        if(bones||souls)player.setDynamicProperty("gravebound:starter_supply_recovery_v1",true);
      }
      if(recovered.length)say(player,`Your essential kit has been restored after your death: ${recovered.join(", ")}.`);
      try{player.addEffect("resistance",160,{amplifier:3,showParticles:false});}catch{}
    }
    if(event.initialSpawn&&!p.guide?.introSeen)system.runTimeout(()=>{try{openFirstAwakening(player);}catch(e){console.warn(`[Gravebound] introduction: ${e}`);}},20);
  }catch(e){console.warn(`[Gravebound] spawn recovery: ${e}`);}},10);
});

function focusUntilProperty(owner){return `gravebound:focus_${safeTag(owner)}`;}
function focusManualProperty(owner){return `gravebound:focus_manual_${safeTag(owner)}`;}
function hostileFocusPriority(owner,target,now){
  if(!owner)return 0;
  const untilKey=focusUntilProperty(owner),manualKey=focusManualProperty(owner);
  const until=Number(target.getDynamicProperty(untilKey)||0);
  if(until<=now){
    if(until){try{target.setDynamicProperty(untilKey,undefined);target.setDynamicProperty(manualKey,undefined);}catch{}}
    return 0;
  }
  return Number(target.getDynamicProperty(manualKey)||0)>now?2:1;
}
function hostileNear(entity,radius){
  const owner=String(entity.getDynamicProperty("gravebound:owner")||"");
  const now=world.getAbsoluteTime();
  return entity.dimension.getEntities({location:entity.location,maxDistance:radius})
    .filter(t=>t.id!==entity.id&&t.typeId!=="minecraft:player"&&!t.hasTag("gb_owned")&&(isHostileEntity(t)||(t.hasTag("gb_player_marked_prey")&&hostileFocusPriority(owner,t,now)>0)||(entity.getDynamicProperty("gravebound:hunting_active")===true&&t.hasTag("gb_hunt_prey")&&hostileFocusPriority(owner,t,now)>0)))
    .sort((a,b)=>hostileFocusPriority(owner,b,now)-hostileFocusPriority(owner,a,now)||((String(b.id)===String(entity.getDynamicProperty("gravebound:brain_target")||""))?1:0)-((String(a.id)===String(entity.getDynamicProperty("gravebound:brain_target")||""))?1:0)||distance(a.location,entity.location)-distance(b.location,entity.location));
}
function markHostileForPlayer(player,target){
  try{
    if(!target||!target.isValid||target.dimension.id!==player.dimension.id||target.typeId==="minecraft:player"||target.hasTag("gb_owned")||!isHostileEntity(target))return false;
    const now=world.getAbsoluteTime(),until=now+600,owner=String(player.id);
    target.setDynamicProperty(focusUntilProperty(owner),until);
    target.setDynamicProperty(focusManualProperty(owner),until);
    const pos=target.location;
    ringFX(target.dimension,pos,2.2,16);
    particle(target.dimension,"grave_sigil",{x:pos.x,y:pos.y+1.0,z:pos.z});
    lineFX(target.dimension,{x:player.location.x,y:player.location.y+1.25,z:player.location.z},{x:pos.x,y:pos.y+1.0,z:pos.z},14);
    soundFX(target.dimension,"spell_cast",pos,0.55,0.72);
    const label=String(target.nameTag||target.typeId.split(":").pop()).slice(0,48);
    say(player,`Target marked: ${label}. Your legion's signature attacks will prioritise it for 30 seconds. Bedrock's native pursuit AI may still engage nearer threats.`);
    return true;
  }catch(e){console.warn(`[Gravebound] focus mark: ${e}`);return false;}
}
function openFocusMark(player){
  try{
    const targets=player.dimension.getEntities({location:player.location,maxDistance:32})
      .filter(e=>e.id!==player.id&&e.typeId!=="minecraft:player"&&!e.hasTag("gb_owned")&&isHostileEntity(e))
      .sort((a,b)=>distance(a.location,player.location)-distance(b.location,player.location)).slice(0,8);
    if(!targets.length){say(player,"No hostile target is close enough to mark. Move within 32 blocks of an enemy first.");return;}
    const labels=targets.map(e=>`${String(e.nameTag||e.typeId.split(":").pop()).slice(0,34)} • ${Math.floor(distance(e.location,player.location))}m`);
    labels.push("Back to Legion Command");
    openForm(player,"GRAVE MARSHAL — TARGET DECREE","Choose a hostile for the legion to prioritise. The mark lasts 30 seconds and is respected by scripted signature attacks.",labels,i=>{
      if(i===labels.length-1)return openCommands(player);
      const target=targets[i];
      if(!markHostileForPlayer(player,target))say(player,"The selected enemy is no longer a valid target. Open the decree again to refresh the list.");
    });
  }catch(e){say(player,`Target decree unavailable: ${String(e).slice(0,90)}`);}
}
function alliesNear(entity,radius){
  const owner=entity.getDynamicProperty("gravebound:owner");if(!owner)return [];
  const tag=OWNER_PREFIX+safeTag(String(owner));
  return entity.dimension.getEntities({location:entity.location,maxDistance:radius,tags:[tag]}).filter(a=>a.getDynamicProperty("gravebound:owner")===owner);
}
function legionCombatRole(entity){
  const id=entity.typeId.split(":").pop();
  if(["crypt_guardian","soul_colossus","crypt_king","ashen_revenant"].includes(id))return "bulwark";
  if(id==="soul_devourer")return "vanguard";
  if(id==="bone_archer")return "artillery";
  if(id==="grave_arcanist")return "hexer";
  if(id==="soulweaver")return "support";
  if(id==="grave_lancer"||id==="soul_reaver")return "skirmisher";
  if(id==="crypt_chariot")return "artillery";
  if(id==="plague_hierophant"||id==="archlich")return "hexer";
  if(id==="grave_seraph")return "support";
  if(id==="wraith")return "artillery";
  if(["crypt_stalker","void_revenant"].includes(id))return "skirmisher";
  if(["eclipse_abomination","hollow_king","abyssal_colossus"].includes(id))return "hexer";
  return "vanguard";
}
function legionHealthRatio(entity){
  try{const h=entity.getComponent("minecraft:health");return h?Math.max(0,Math.min(1,h.currentValue/Math.max(1,h.effectiveMax||h.currentValue||1))):1;}catch{return 1;}
}
function squadIntelThreatScore(target,nearestDistance,focusPriority,isBoss,attacked=false,reporterRank=0){
  const base=attacked?132:focusPriority===2?150:focusPriority===1?118:isBoss?96:54;
  return Math.max(0,Math.min(160,base+Math.max(0,18-Math.max(0,Number(nearestDistance)||0))*1.1+Math.max(0,Math.min(3,Number(reporterRank)||0))*2));
}
function squadIntelShouldReplace(current,candidate,now){
  if(!current||!Number(current.expiresAt)||Number(current.expiresAt)<=Number(now))return true;
  if(String(current.targetId||"")===String(candidate.targetId||""))return true;
  return Number(candidate.threat||0)>=Number(current.threat||0)+9;
}
function squadIntelIsFresh(intel,now,dimension){
  return !!(intel&&intel.position&&typeof intel.targetId==="string"&&intel.targetId.length>0&&
    String(intel.dimension||"")===String(dimension||"")&&Number(intel.expiresAt)>Number(now)&&Number(intel.confidence)>=25);
}
function stableTacticalFlankSide(entity,target){
  try{
    const targetId=String(target?.id||"");
    if(String(entity.getDynamicProperty("gravebound:brain_flank_target")||"")!==targetId){
      const key=String(entity.getDynamicProperty("gravebound:unit_key")||entity.id||"");
      let hash=0;for(let i=0;i<key.length;i++)hash=(hash*31+key.charCodeAt(i))|0;
      for(let i=0;i<targetId.length;i++)hash=(hash*17+targetId.charCodeAt(i))|0;
      entity.setDynamicProperty("gravebound:brain_flank_target",targetId);
      entity.setDynamicProperty("gravebound:brain_flank_side",(hash&1)?1:-1);
    }
    return Number(entity.getDynamicProperty("gravebound:brain_flank_side")||1)<0?-1:1;
  }catch{return 1;}
}
function createSquadIntelRecord(target,reporter,reason,threat,confidence,now,ttl){
  const pos=target?.location;
  if(!target||!pos||!Number.isFinite(pos.x)||!Number.isFinite(pos.y)||!Number.isFinite(pos.z))return null;
  return {targetId:String(target.id||"").slice(0,96),targetType:String(target.typeId||"unknown").slice(0,96),
    dimension:String(target.dimension?.id||"").slice(0,48),position:{x:pos.x,y:pos.y,z:pos.z},
    confidence:Math.max(0,Math.min(100,Number(confidence)||0)),threat:Math.max(0,Math.min(160,Number(threat)||0)),
    reporter:String(reporter||"unknown").slice(0,64),reason:String(reason||"observed").slice(0,24),seenAt:Number(now)||0,expiresAt:(Number(now)||0)+Math.max(20,Number(ttl)||80)};
}
function recordSquadThreat(player,profile,squadIndex,target,reporter,reason,now,attacked=false){
  if(squadIndex<0||squadIndex>3||!target||!target.isValid||!isHostileEntity(target))return false;
  try{
    const owner=String(player.id),rank=Math.max(0,Math.min(3,Number(reporter?.getDynamicProperty("gravebound:rank")||0)));
    const priority=hostileFocusPriority(owner,target,now),boss=target.hasTag("gb_boss")||/wither|ender_dragon|warden|crypt_king|hollow_king|abyssal_colossus|eclipse_abomination/.test(target.typeId);
    const score=squadIntelThreatScore(target,0,priority,boss,attacked,rank);
    const ttl=rank>=3?240:rank>=2?180:rank>=1?120:80;
    const candidate=createSquadIntelRecord(target,String(reporter?.getDynamicProperty("gravebound:unit_key")||reporter?.typeId||"unknown"),reason,score,rank>=3?96:rank>=2?86:rank>=1?72:58,now,ttl);
    if(!candidate)return false;
    const current=profile.squadIntel?.[squadIndex];
    if(!squadIntelShouldReplace(current,candidate,now))return false;
    if(current&&String(current.targetId)===candidate.targetId){candidate.seenAt=now;candidate.expiresAt=now+ttl;candidate.confidence=Math.max(candidate.confidence,Number(current.confidence)||0);}
    profile.squadIntel[squadIndex]=candidate;
    // The stored alert belongs to this squad only. Do not promote it to the owner's
    // global focus mark; the player's explicit Target Decree remains owner-wide.
    return true;
  }catch{return false;}
}
function updateSquadIntelligence(player,profile,loadedUnits,now){
  let dirty=false;
  if(!Array.isArray(profile.squadIntel)||profile.squadIntel.length!==4)profile.squadIntel=[null,null,null,null];
  for(let slot=0;slot<4;slot++){
    const members=squadMembers(player,profile,slot,loadedUnits).filter(e=>e.dimension.id===player.dimension.id);
    const current=profile.squadIntel[slot];
    if(!members.length){if(current&&Number(current.expiresAt)<=now){profile.squadIntel[slot]=null;dirty=true;}continue;}
    const highestRank=Math.max(0,...members.map(e=>Math.max(0,Math.min(3,Number(e.getDynamicProperty("gravebound:rank")||0)))));
    const radius=highestRank>=3?34:highestRank>=2?30:24;
    let best=null;
    const scouts=[...members].sort((a,b)=>Number(b.getDynamicProperty("gravebound:rank")||0)-Number(a.getDynamicProperty("gravebound:rank")||0)).slice(0,8);
    for(const member of scouts){
      if(Number(member.getDynamicProperty("gravebound:rank")||0)<1)continue;
      const local=hostileNear(member,radius).slice(0,8);
      for(const target of local){
        const nearest=Math.min(...members.map(a=>distance(a.location,target.location)));
        const priority=hostileFocusPriority(String(player.id),target,now);
        const boss=target.hasTag("gb_boss")||/wither|ender_dragon|warden|crypt_king|hollow_king|abyssal_colossus|eclipse_abomination/.test(target.typeId);
        const score=squadIntelThreatScore(target,nearest,priority,boss,false,Number(member.getDynamicProperty("gravebound:rank")||0));
        if(!best||score>best.score)best={target,member,score,nearest,priority,boss};
      }
    }
    if(best){
      const ttl=highestRank>=3?240:highestRank>=2?180:120;
      const reason=best.priority===2?"manual_decree":best.priority===1?"commander_mark":best.boss?"boss_sighting":"shared_sighting";
      const candidate=createSquadIntelRecord(best.target,String(best.member.getDynamicProperty("gravebound:unit_key")||"unknown"),reason,best.score,
        Math.min(100,(highestRank>=3?88:highestRank>=2?78:68)+Math.min(12,Math.max(0,members.length-1)*2)),now,ttl);
      const same=!!(candidate&&current&&String(current.targetId)===candidate.targetId);
      if(candidate&&same&&now-Number(current.seenAt||0)>=80){
        candidate.confidence=Math.max(candidate.confidence,Number(current.confidence)||0);
        profile.squadIntel[slot]=candidate;dirty=true;
      }else if(candidate&&!same&&squadIntelShouldReplace(current,candidate,now)){
        profile.squadIntel[slot]=candidate;dirty=true;
      }
    }else if(current&&Number(current.expiresAt)<=now){profile.squadIntel[slot]=null;dirty=true;}
  }
  return dirty;
}
function resolveSquadIntelTarget(entity,profile,squadIndex,foes,now){
  if(squadIndex<0||squadIndex>3)return undefined;
  const intel=profile?.squadIntel?.[squadIndex];
  if(!squadIntelIsFresh(intel,now,entity.dimension.id))return undefined;
  const exact=(foes||[]).find(t=>String(t.id)===String(intel.targetId));if(exact)return exact;
  const rank=Math.max(0,Math.min(3,Number(entity.getDynamicProperty("gravebound:rank")||0)));
  const range=rank>=3?38:rank>=2?33:26;
  if(distance(entity.location,intel.position)>range)return undefined;
  try{
    const local=entity.dimension.getEntities({location:entity.location,maxDistance:range})
      .filter(t=>t.id!==entity.id&&t.typeId!=="minecraft:player"&&!t.hasTag("gb_owned")&&isHostileEntity(t));
    const moving=local.find(t=>String(t.id)===String(intel.targetId));if(moving)return moving;
    const candidates=entity.dimension.getEntities({location:intel.position,maxDistance:rank>=3?11:8})
      .filter(t=>t.id!==entity.id&&t.typeId!=="minecraft:player"&&!t.hasTag("gb_owned")&&isHostileEntity(t));
    const sameType=candidates.filter(t=>t.typeId===intel.targetType&&distance(t.location,intel.position)<=5.5).sort((a,b)=>distance(a.location,intel.position)-distance(b.location,intel.position));
    return sameType[0];
  }catch{return undefined;}
}

function classifyEliteThreat(cause){
  const c=String(cause||"").toLowerCase();
  if(c.includes("projectile"))return "projectile";
  if(c.includes("sonicboom")||c.includes("explosion"))return "burst";
  if(c.includes("fire")||c.includes("lava")||c.includes("magma")||c.includes("hotfloor"))return "elemental";
  if(c.includes("magic")||c.includes("wither")||c.includes("poison")||c.includes("thorns"))return "arcane";
  if(c.includes("entityattack")||c.includes("contact"))return "melee";
  return "unknown";
}
function eliteRetreatThreshold(rank,role){
  const champion={vanguard:0.16,bulwark:0.12,skirmisher:0.28,artillery:0.30,support:0.25,hexer:0.20};
  const legendary={vanguard:0.22,bulwark:0.16,skirmisher:0.36,artillery:0.42,support:0.32,hexer:0.27};
  return (rank>=3?legendary:champion)[role]??(rank>=3?0.25:0.18);
}
function eliteShouldRetreat(rank,role,healthRatio,nearThreatCount,bossPressure,manualOrder,command,temperamentModifier=0){
  if(rank<2||manualOrder||String(command||"")==="assault")return false;
  const hp=Math.max(0,Math.min(1,Number(healthRatio)||0));
  const count=Math.max(0,Number(nearThreatCount)||0);
  const pressured=count>=2||bossPressure===true;
  const threshold=Math.max(0.08,Math.min(0.48,eliteRetreatThreshold(rank,role)+Number(temperamentModifier||0)));
  return pressured&&hp<=threshold;
}
function recordEliteAdaptivePattern(entity,attacker,kind,now){
  const targetId=String(attacker?.id||"environment");
  const priorKind=String(entity.getDynamicProperty("gravebound:elite_adapt_kind")||"");
  const priorTarget=String(entity.getDynamicProperty("gravebound:elite_adapt_target")||"");
  const priorAt=Number(entity.getDynamicProperty("gravebound:elite_adapt_last")||0);
  const priorCount=Math.max(0,Number(entity.getDynamicProperty("gravebound:elite_adapt_count")||0));
  const repeated=priorKind===kind&&priorTarget===targetId&&now-priorAt<=240;
  const count=repeated?Math.min(4,priorCount+1):1;
  entity.setDynamicProperty("gravebound:elite_adapt_kind",kind);
  entity.setDynamicProperty("gravebound:elite_adapt_target",targetId);
  entity.setDynamicProperty("gravebound:elite_adapt_count",count);
  entity.setDynamicProperty("gravebound:elite_adapt_last",now);
  entity.setDynamicProperty("gravebound:elite_adapt_until",now+(Number(entity.getDynamicProperty("gravebound:rank")||0)>=3?220:140));
  return {kind,count,repeated,targetId};
}
function eliteSquadmates(entity,radius){
  const slot=Number(entity.getDynamicProperty("gravebound:squad_slot")||0);
  if(slot<1||slot>4)return [];
  return alliesNear(entity,radius).filter(a=>a.id!==entity.id&&Number(a.getDynamicProperty("gravebound:squad_slot")||0)===slot);
}
function eliteRetreatVector(entity,player,allies,foes){
  const danger=(foes||[]).filter(t=>distance(t.location,entity.location)<=10).slice(0,4);
  let ax=0,az=0;
  for(const foe of danger){const dx=entity.location.x-foe.location.x,dz=entity.location.z-foe.location.z,len=Math.max(0.01,Math.hypot(dx,dz));ax+=dx/len;az+=dz/len;}
  const anchor=(allies||[]).filter(a=>legionHealthRatio(a)>legionHealthRatio(entity)+0.12).sort((a,b)=>distance(a.location,entity.location)-distance(b.location,entity.location))[0];
  const regroup=anchor||((player&&player.dimension.id===entity.dimension.id&&distance(player.location,entity.location)<24)?player:null);
  if(regroup){const dx=regroup.location.x-entity.location.x,dz=regroup.location.z-entity.location.z,len=Math.max(0.01,Math.hypot(dx,dz));ax+=dx/len*0.42;az+=dz/len*0.42;}
  const len=Math.max(0.01,Math.hypot(ax,az));return {x:ax/len,z:az/len};
}
function executeEliteRetreat(entity,player,allies,foes,now,rank,role){
  const vector=eliteRetreatVector(entity,player,allies,foes);
  const requested={x:entity.location.x+vector.x*6.5,y:entity.location.y,z:entity.location.z+vector.z*6.5};
  const safe=terrainAwareLegionTarget(entity,requested,now);
  if(safe){const dx=safe.x-entity.location.x,dz=safe.z-entity.location.z,len=Math.max(0.01,Math.hypot(dx,dz));
    entity.applyImpulse({x:dx/len*(rank>=3?0.145:0.105),y:0.012,z:dz/len*(rank>=3?0.145:0.105)});}
  entity.addEffect("resistance",rank>=3?75:55,{amplifier:rank>=3?1:0,showParticles:false});
  entity.addEffect("speed",rank>=3?65:45,{amplifier:rank>=3?1:0,showParticles:false});
  if(role==="support")for(const ally of allies.filter(a=>legionHealthRatio(a)<0.82).slice(0,2))ally.addEffect("regeneration",65,{amplifier:0,showParticles:false});
  entity.setDynamicProperty("gravebound:elite_retreat_until",now+75);
  entity.setDynamicProperty("gravebound:elite_retreat_next",now+45);
  particle(entity.dimension,role==="skirmisher"?"wraith_afterimage":"bone_ward",{x:entity.location.x,y:entity.location.y+0.8,z:entity.location.z});
  return !!safe;
}
function eliteBattlefieldAlert(entity,now,foes){
  const until=Number(entity.getDynamicProperty("gravebound:elite_alert_until")||0);
  if(until<=now)return null;
  const targetId=String(entity.getDynamicProperty("gravebound:elite_alert_target")||"");
  const target=(foes||[]).find(t=>String(t.id)===targetId&&isHostileEntity(t));
  return {kind:String(entity.getDynamicProperty("gravebound:elite_alert_kind")||"unknown"),target,
    victimId:String(entity.getDynamicProperty("gravebound:elite_alert_victim")||""),until};
}
function applyEliteBattlefieldAlert(entity,alert,role,rank,now){
  if(!alert||rank<2||now<Number(entity.getDynamicProperty("gravebound:elite_alert_next")||0))return false;
  entity.setDynamicProperty("gravebound:elite_alert_next",now+(rank>=3?42:62));
  const victim=eliteSquadmates(entity,16).find(a=>String(a.id)===alert.victimId);
  if(role==="bulwark"&&victim){
    victim.addEffect("resistance",rank>=3?75:50,{amplifier:rank>=3?1:0,showParticles:false});
    const dx=victim.location.x-entity.location.x,dz=victim.location.z-entity.location.z,len=Math.hypot(dx,dz);
    if(len>2.4&&len<15)entity.applyImpulse({x:dx/len*0.085,y:0.01,z:dz/len*0.085});
  }else if(role==="support"&&victim&&legionHealthRatio(victim)<0.92){
    victim.addEffect("regeneration",rank>=3?110:75,{amplifier:rank>=3?1:0,showParticles:false});
    victim.addEffect("absorption",rank>=3?80:55,{amplifier:0,showParticles:false});
  }else if(role==="skirmisher"&&alert.target){
    const dx=entity.location.x-alert.target.location.x,dz=entity.location.z-alert.target.location.z,len=Math.max(0.01,Math.hypot(dx,dz));
    if(len<10){const side=stableTacticalFlankSide(entity,alert.target);entity.applyImpulse({x:(dx/len*0.035)+(-dz/len*0.065*side),y:0.008,z:(dz/len*0.035)+(dx/len*0.065*side)});}
  }else if(role==="artillery"&&alert.target){
    const dx=entity.location.x-alert.target.location.x,dz=entity.location.z-alert.target.location.z,len=Math.max(0.01,Math.hypot(dx,dz));
    if(len<9)entity.applyImpulse({x:dx/len*0.09,y:0.008,z:dz/len*0.09});
  }
  if(alert.kind==="burst"||alert.kind==="projectile")entity.addEffect("resistance",rank>=3?45:30,{amplifier:0,showParticles:false});
  return true;
}
function broadcastEliteBattlefieldAlert(entity,attacker,kind,now){
  const slot=Number(entity.getDynamicProperty("gravebound:squad_slot")||0);
  if(slot<1||slot>4)return 0;
  const targetId=attacker&&attacker.isValid&&isHostileEntity(attacker)?String(attacker.id):"";
  let count=0;
  for(const ally of eliteSquadmates(entity,16)){
    const rank=Math.max(0,Math.min(3,Number(ally.getDynamicProperty("gravebound:rank")||0)));
    if(rank<2)continue;
    ally.setDynamicProperty("gravebound:elite_alert_kind",kind);
    ally.setDynamicProperty("gravebound:elite_alert_target",targetId);
    ally.setDynamicProperty("gravebound:elite_alert_victim",String(entity.id));
    ally.setDynamicProperty("gravebound:elite_alert_until",now+(rank>=3?150:95));
    count++;
  }
  entity.setDynamicProperty("gravebound:elite_alert_kind",kind);
  entity.setDynamicProperty("gravebound:elite_alert_target",targetId);
  entity.setDynamicProperty("gravebound:elite_alert_victim",String(entity.id));
  entity.setDynamicProperty("gravebound:elite_alert_until",now+150);
  return count;
}
function eliteThreatResponse(entity,attacker,cause,now,damage){
  const rank=Math.max(0,Math.min(3,Number(entity.getDynamicProperty("gravebound:rank")||0)));
  if(rank<2||entity.hasTag("gb_temporary"))return null;
  if(now<Number(entity.getDynamicProperty("gravebound:elite_response_next")||0))return null;
  entity.setDynamicProperty("gravebound:elite_response_next",now+(rank>=3?34:52));
  const kind=classifyEliteThreat(cause),pattern=recordEliteAdaptivePattern(entity,attacker,kind,now),role=legionCombatRole(entity);
  const repeated=rank>=3&&pattern.count>=2;
  const duration=(base)=>Math.min(160,base+(repeated?35:rank>=3?15:0));
  const hostile=attacker&&attacker.isValid&&!attacker.hasTag("gb_owned")&&isHostileEntity(attacker);
  if(kind==="elemental"){
    entity.addEffect("fire_resistance",duration(75),{amplifier:0,showParticles:false});
    entity.addEffect("resistance",duration(42),{amplifier:0,showParticles:false});
  }else if(kind==="projectile"){
    if(role==="bulwark"){
      entity.addEffect("resistance",duration(75),{amplifier:rank>=3?1:0,showParticles:false});
      for(const ally of eliteSquadmates(entity,6))ally.addEffect("resistance",45,{amplifier:0,showParticles:false});
    }else if(role==="skirmisher"||role==="artillery"){
      entity.addEffect("speed",duration(60),{amplifier:rank>=3?1:0,showParticles:false});
      if(hostile){const dx=entity.location.x-attacker.location.x,dz=entity.location.z-attacker.location.z,len=Math.max(0.01,Math.hypot(dx,dz));
        const side=stableTacticalFlankSide(entity,attacker);entity.applyImpulse({x:dx/len*0.07+(-dz/len)*0.055*side,y:0.01,z:dz/len*0.07+(dx/len)*0.055*side});}
    }else if(role==="support"){
      entity.addEffect("resistance",duration(50),{amplifier:0,showParticles:false});
      for(const ally of eliteSquadmates(entity,8).filter(a=>legionHealthRatio(a)<0.9).slice(0,2))ally.addEffect("regeneration",65,{amplifier:0,showParticles:false});
    }else entity.addEffect("resistance",duration(48),{amplifier:0,showParticles:false});
  }else if(kind==="burst"){
    entity.addEffect("resistance",duration(85),{amplifier:rank>=3?1:0,showParticles:false});
    entity.addEffect("absorption",duration(70),{amplifier:0,showParticles:false});
    if(hostile){const dx=entity.location.x-attacker.location.x,dz=entity.location.z-attacker.location.z,len=Math.max(0.01,Math.hypot(dx,dz));entity.applyImpulse({x:dx/len*0.09,y:0.02,z:dz/len*0.09});}
  }else if(kind==="arcane"){
    entity.addEffect("resistance",duration(72),{amplifier:0,showParticles:false});
    entity.addEffect("absorption",duration(55),{amplifier:0,showParticles:false});
    if(role==="hexer"&&hostile)attacker.addEffect("weakness",repeated?70:45,{amplifier:0,showParticles:false});
  }else if(kind==="melee"){
    if(role==="bulwark"){
      entity.addEffect("resistance",duration(80),{amplifier:rank>=3?1:0,showParticles:false});
      for(const ally of eliteSquadmates(entity,5))ally.addEffect("resistance",40,{amplifier:0,showParticles:false});
    }else if(role==="skirmisher"){
      entity.addEffect("speed",duration(62),{amplifier:rank>=3?1:0,showParticles:false});
      if(hostile){const dx=entity.location.x-attacker.location.x,dz=entity.location.z-attacker.location.z,len=Math.max(0.01,Math.hypot(dx,dz));entity.applyImpulse({x:dx/len*0.09,y:0.01,z:dz/len*0.09});}
    }else if(role==="support")entity.addEffect("regeneration",duration(72),{amplifier:0,showParticles:false});
    else entity.addEffect("strength",duration(58),{amplifier:rank>=3?1:0,showParticles:false});
  }else{
    entity.addEffect("resistance",duration(35),{amplifier:0,showParticles:false});
  }
  if(hostile&&rank>=3&&repeated&&(kind==="melee"||kind==="arcane"))attacker.addEffect("slowness",35,{amplifier:0,showParticles:false});
  broadcastEliteBattlefieldAlert(entity,hostile?attacker:null,kind,now);
  entity.setDynamicProperty("gravebound:elite_last_damage",Math.max(0,Number(damage)||0));
  return {...pattern,role,rank,hostile:!!hostile};
}

function doctrineIsBoss(target){
  try{return !!target.hasTag("gb_boss")||/wither|ender_dragon|warden|crypt_king|hollow_king|abyssal_colossus|eclipse_abomination/.test(String(target.typeId||""));}catch{return false;}
}
function doctrineMaxHealth(target){
  try{return Number(target.getComponent("minecraft:health")?.effectiveMax||0);}catch{return 0;}
}
function doctrineTargetScore(entity,target,doctrine,allies,foes,temperament=null){
  const d=distance(target.location,entity.location),hp=legionHealthRatio(target),boss=doctrineIsBoss(target);
  const maxHp=doctrineMaxHealth(target),nearby=(foes||[]).filter(x=>x.id!==target.id&&distance(x.location,target.location)<=6).length;
  const wounded=(allies||[]).filter(x=>x.id!==entity.id).map(a=>({a,hp:legionHealthRatio(a)})).filter(x=>x.hp<0.94).sort((a,b)=>a.hp-b.hp)[0];
  const woundedGap=wounded?distance(target.location,wounded.a.location):d;
  const cohort=(allies||[]).filter(x=>x.id!==entity.id);
  const cx=cohort.length?cohort.reduce((n,a)=>n+a.location.x,0)/cohort.length:entity.location.x;
  const cz=cohort.length?cohort.reduce((n,a)=>n+a.location.z,0)/cohort.length:entity.location.z;
  const cohortGap=Math.hypot(target.location.x-cx,target.location.z-cz);
  let score=d;
  switch(doctrine){
    case "ravager": score=hp*62+d*0.52-(boss?5:0)+(hp>0.58?8:0);break;
    case "oathbreaker": score=(boss?-125:0)-Math.min(260,maxHp)*0.18+d*0.12+hp*3;break;
    case "bastion": score=woundedGap*1.08+d*0.08-(boss?2.5:0);break;
    case "grave_sentinel": score=woundedGap*1.38+d*0.04-hp*1.5-(boss?1.5:0);break;
    case "veil_stalker": score=nearby*10+hp*13+d*0.19-(boss?1.2:0);break;
    case "riftblade": score=hp*38+d*0.27-(boss?3.5:0)+nearby*0.7;break;
    case "soul_sniper": score=(boss?-95:0)-Math.min(260,maxHp)*0.12+Math.abs(d-17)*0.72+hp*1.5;break;
    case "bone_ballista": score=-nearby*17+d*0.16-(boss?1.0:0);break;
    case "grave_cantor": score=woundedGap*0.88+d*0.05-(boss?3.0:0);break;
    case "soul_shepherd": score=cohortGap*1.0+d*0.06-(boss?2.0:0);break;
    case "harbinger": score=(boss?-112:0)-Math.min(260,maxHp)*0.20+d*0.17+hp*1.2;break;
    case "plague_oracle": score=-nearby*20+d*0.13-(boss?0.5:0);break;
  }
  // A Legendary temperament is a small, stable bias—not a replacement for the doctrine.
  const attackerMemoryUntil=Number(entity.getDynamicProperty("gravebound:elite_adapt_until")||0);
  if(temperament?.priority==="attacker"&&attackerMemoryUntil>world.getAbsoluteTime()&&String(target.id)===String(entity.getDynamicProperty("gravebound:elite_adapt_target")||""))score-=22;
  if(temperament?.priority==="pressure")score-=Math.max(0,22-d)*0.18;
  if(temperament?.priority==="value"&&boss)score-=4;
  if(temperament?.priority==="ally"&&wounded)score+=woundedGap*0.08;
  score+=unitTraitTargetBias(entity,target,allies);
  return score;
}
function selectDoctrineTarget(entity,foes,allies,doctrine,rank,now){
  if(!foes.length||!doctrinePersonality(doctrine))return undefined;
  const temperament=legendaryTemperament(entity,rank);
  const scored=[...foes].map(target=>({target,score:doctrineTargetScore(entity,target,doctrine,allies,foes,temperament)}));
  scored.sort((a,b)=>a.score-b.score||distance(a.target.location,entity.location)-distance(b.target.location,entity.location)||String(a.target.id).localeCompare(String(b.target.id)));
  const candidate=scored[0]?.target;if(!candidate)return undefined;
  const priorId=String(entity.getDynamicProperty("gravebound:doctrine_memory_target")||"");
  const prior=foes.find(t=>String(t.id)===priorId);
  let selected=candidate;
  if(prior&&prior.id!==candidate.id){
    const lockUntil=Number(entity.getDynamicProperty("gravebound:doctrine_memory_lock_until")||0);
    const oldScore=doctrineTargetScore(entity,prior,doctrine,allies,foes,temperament);
    const newScore=doctrineTargetScore(entity,candidate,doctrine,allies,foes,temperament);
    const baseLock=rank>=3?76:44,lockBonus=Number(temperament?.lock||0);
    const margin=(doctrinePersonality(doctrine)?.stickiness||0)+(rank>=3?3:0)+(temperament?.id==="resolute"?4:0);
    if(now<lockUntil&&oldScore<=newScore+margin)selected=prior;
    else entity.setDynamicProperty("gravebound:doctrine_memory_lock_until",now+Math.max(28,baseLock+lockBonus));
  }else if(!prior||prior.id!==candidate.id){
    entity.setDynamicProperty("gravebound:doctrine_memory_lock_until",now+Math.max(28,(rank>=3?76:44)+Number(temperament?.lock||0)));
  }
  if(String(entity.getDynamicProperty("gravebound:doctrine_memory_target")||"")!==String(selected.id)){
    entity.setDynamicProperty("gravebound:doctrine_memory_target",String(selected.id));
    entity.setDynamicProperty("gravebound:doctrine_memory_since",now);
  }
  entity.setDynamicProperty("gravebound:doctrine_memory_score",doctrineTargetScore(entity,selected,doctrine,allies,foes,temperament));
  return selected;
}
function resolveGeneralSquadTarget(entity,foes,now){
  const until=Number(entity.getDynamicProperty("gravebound:general_focus_until")||0);
  if(until<=Number(now||0)){
    if(until){try{entity.setDynamicProperty("gravebound:general_focus_target",undefined);entity.setDynamicProperty("gravebound:general_focus_until",undefined);}catch{}}
    return undefined;
  }
  const targetId=String(entity.getDynamicProperty("gravebound:general_focus_target")||"");
  return targetId?(foes||[]).find(target=>String(target.id)===targetId):undefined;
}
function issueGeneralSquadDirective(squad,focus,now,ttl=130){
  const targetId=String(focus?.id||"");if(!targetId)return 0;
  let issued=0;
  for(const ally of squad||[]){
    try{ally.setDynamicProperty("gravebound:general_focus_target",targetId);ally.setDynamicProperty("gravebound:general_focus_until",Number(now||0)+Math.max(20,Number(ttl)||130));issued++;}catch{}
  }
  return issued;
}
function chooseTacticalTarget(entity,foes,role,rank,sharedThreat,adaptiveThreat,generalThreat){
  if(!foes.length)return undefined;
  const owner=String(entity.getDynamicProperty("gravebound:owner")||""),now=world.getAbsoluteTime();
  // Explicit player and commander marks are absolute priorities; learned instincts never overrule them.
  const manual=foes.find(t=>hostileFocusPriority(owner,t,now)===2);if(manual)return manual;
  const commanderMarked=foes.find(t=>hostileFocusPriority(owner,t,now)===1);if(commanderMarked)return commanderMarked;
  const rememberedId=String(entity.getDynamicProperty("gravebound:brain_target")||"");
  const remembered=foes.find(t=>String(t.id)===rememberedId);
  // A unit that has learned Vengeful recognises its own recent attacker before considering squad reports.
  if(unitHasLearnedTrait(entity,"vengeful")){
    const attackerId=String(entity.getDynamicProperty("gravebound:unit_last_attacker")||"");
    const attackerUntil=Number(entity.getDynamicProperty("gravebound:unit_last_attacker_until")||0);
    const avenger=attackerId&&attackerUntil>now?foes.find(t=>String(t.id)===attackerId):undefined;
    if(avenger)return avenger;
  }
  if(rank<1){
    const traitAllies=alliesNear(entity,16).filter(a=>a.id!==entity.id);
    return [...foes].sort((a,b)=>(remembered&&a.id===remembered.id?-100:0)-(remembered&&b.id===remembered.id?-100:0)+
      (generalThreat&&String(a.id)===String(generalThreat.id)?-5:0)-(generalThreat&&String(b.id)===String(generalThreat.id)?-5:0)+
      distance(a.location,entity.location)-distance(b.location,entity.location)+unitTraitTargetBias(entity,a,traitAllies)-unitTraitTargetBias(entity,b,traitAllies))[0]||remembered;
  }
  const squadDoctrine=String(entity.getDynamicProperty("gravebound:squad_doctrine")||"balanced");
  const doctrine=String(entity.getDynamicProperty("gravebound:ascension_path")||"");
  const allies=alliesNear(entity,16).filter(a=>a.id!==entity.id);
  const vulnerable=allies.map(a=>({a,hp:legionHealthRatio(a)})).filter(x=>x.hp<0.95).sort((a,b)=>a.hp-b.hp)[0]?.a||null;
  const temperament=legendaryTemperament(entity,rank);
  const scoreTarget=target=>{
    const d=distance(target.location,entity.location),hp=legionHealthRatio(target),boss=doctrineIsBoss(target);
    const bias=unitTraitTargetBias(entity,target,allies);
    let score;
    if(squadDoctrine==="aggressive"){
      // Lower scores win: the negative boss weight deliberately puts sovereign threats first.
      score=(boss?-80:0)+hp*18+d*0.22+bias;
    }else if(squadDoctrine==="defensive"){
      score=(vulnerable?distance(target.location,vulnerable.location):d)+bias;
    }else if(squadDoctrine==="pursuit"){
      const isolation=foes.reduce((n,other)=>n+(other.id!==target.id&&distance(other.location,target.location)<=6?1:0),0);
      score=(boss?-80:0)+isolation*5+hp*16+d*0.2+bias;
    }else if(doctrinePersonality(doctrine)){
      score=doctrineTargetScore(entity,target,doctrine,allies,foes,temperament);
    }else if(role==="artillery")score=d+bias;
    else if(role==="vanguard")score=hp*22+d*0.22-(boss?1.5:0)+bias;
    else if(role==="skirmisher")score=hp*13+d*0.12-(boss?1.0:0)+bias;
    else if(role==="hexer")score=-((boss?8:0)+(hp*5))+d*0.08+bias;
    else if(role==="bulwark")score=d-(boss?2:0)+bias;
    else score=d+bias;
    // Shared intelligence is a strong preference, not an absolute override of doctrine or role.
    if(rank>=2&&adaptiveThreat&&String(target.id)===String(adaptiveThreat.id))score-=rank>=3?25:19;
    if(rank>=2&&sharedThreat&&String(target.id)===String(sharedThreat.id))score-=rank>=3?17:13;
    // A General's target is a squad-local preference; it cannot override a unit's doctrine or personal instinct.
    if(rank>=1&&generalThreat&&String(target.id)===String(generalThreat.id))score-=rank>=3?14:rank>=2?10:6;
    // Lower ranks retain their current balanced target until it leaves detection range.
    if(squadDoctrine==="balanced"&&remembered&&rank<2&&String(target.id)===rememberedId)score-=100;
    return score;
  };
  const scored=[...foes].map(target=>({target,score:scoreTarget(target)}));
  scored.sort((a,b)=>a.score-b.score||distance(a.target.location,entity.location)-distance(b.target.location,entity.location)||String(a.target.id).localeCompare(String(b.target.id)));
  const candidate=scored[0]?.target;if(!candidate)return undefined;
  let selected=candidate;
  // Champion and Legendary units commit to a useful target instead of oscillating whenever squad intel changes.
  if(rank>=2&&remembered&&remembered.id!==candidate.id){
    const lockUntil=Number(entity.getDynamicProperty("gravebound:brain_target_lock_until")||0);
    const priorScore=scoreTarget(remembered),candidateScore=scoreTarget(candidate);
    const margin=(rank>=3?10:7)+(temperament?.id==="resolute"?3:0);
    if(now<lockUntil&&priorScore<=candidateScore+margin)selected=remembered;
    else entity.setDynamicProperty("gravebound:brain_target_lock_until",now+(rank>=3?120:90)+Number(temperament?.lock||0));
  }else if(!remembered||remembered.id!==candidate.id){
    if(rank>=2)entity.setDynamicProperty("gravebound:brain_target_lock_until",now+(rank>=3?120:90)+Number(temperament?.lock||0));
  }
  if(doctrinePersonality(doctrine)){
    if(String(entity.getDynamicProperty("gravebound:doctrine_memory_target")||"")!==String(selected.id)){
      entity.setDynamicProperty("gravebound:doctrine_memory_target",String(selected.id));
      entity.setDynamicProperty("gravebound:doctrine_memory_since",now);
    }
    entity.setDynamicProperty("gravebound:doctrine_memory_score",scoreTarget(selected));
  }
  return selected;
}
function doctrineSafeNudge(entity,requested,now,strength=0.06){
  try{
    const safe=terrainAwareLegionTarget(entity,requested,now);if(!safe)return false;
    const dx=safe.x-entity.location.x,dz=safe.z-entity.location.z,len=Math.max(0.01,Math.hypot(dx,dz));
    if(len<0.8)return false;
    entity.applyImpulse({x:dx/len*strength,y:0.01,z:dz/len*strength});return true;
  }catch{return false;}
}
function doctrineMaintainDistance(entity,target,minRange,maxRange,now,strength=0.055){
  if(!target)return false;
  const dx=target.location.x-entity.location.x,dz=target.location.z-entity.location.z,d=Math.hypot(dx,dz);
  if(d<0.001)return false;
  if(d>maxRange+1){const step=Math.min(4.2,d-maxRange);return doctrineSafeNudge(entity,{x:entity.location.x+dx/d*step,y:entity.location.y,z:entity.location.z+dz/d*step},now,strength);}
  if(d<minRange-0.8){const step=Math.min(3.2,minRange-d+0.8);return doctrineSafeNudge(entity,{x:entity.location.x-dx/d*step,y:entity.location.y,z:entity.location.z-dz/d*step},now,strength*0.82);}
  return false;
}
function doctrineProtectiveAnchor(entity,ally,now,radius=4.6,strength=0.055){
  if(!ally)return false;
  const dx=ally.location.x-entity.location.x,dz=ally.location.z-entity.location.z,d=Math.hypot(dx,dz);
  if(d<=radius+1)return false;
  const step=Math.min(4.0,d-radius);
  return doctrineSafeNudge(entity,{x:entity.location.x+dx/d*step,y:entity.location.y,z:entity.location.z+dz/d*step},now,strength);
}
function applyDoctrinePersonalityMind(entity,player,target,allies,foes,now,rank,role,command,manualOrder){
  const doctrine=String(entity.getDynamicProperty("gravebound:ascension_path")||""),identity=doctrinePersonality(doctrine);
  if(rank<2||!identity)return String(entity.getDynamicProperty("gravebound:doctrine_stance")||"Unbound");
  const temperament=legendaryTemperament(entity,rank);
  const next=Number(entity.getDynamicProperty("gravebound:doctrine_mind_next")||0);
  if(now<next)return String(entity.getDynamicProperty("gravebound:doctrine_stance")||identity.stance);
  entity.setDynamicProperty("gravebound:doctrine_mind_next",now+(rank>=3?58:82));
  const wounded=(allies||[]).map(a=>({a,hp:legionHealthRatio(a)})).filter(x=>x.a.id!==entity.id&&x.hp<0.94).sort((a,b)=>a.hp-b.hp)[0];
  const weak=wounded?.a||null;
  const canReposition=command!=="guard"||!!(target&&distance(target.location,entity.location)<9);
  const actionReady=now>=Number(entity.getDynamicProperty("gravebound:doctrine_action_next")||0);
  const setActionCooldown=()=>entity.setDynamicProperty("gravebound:doctrine_action_next",now+(rank>=3?72:96));
  let stance=identity.stance;
  const targetDistance=target?distance(target.location,entity.location):0;
  const targetHp=target?legionHealthRatio(target):1;
  switch(doctrine){
    case "ravager":
      stance=target&&targetHp<=0.55?"Cull the Wounded":"Hunting for an Opening";
      if(target&&canReposition)doctrineMaintainDistance(entity,target,2.8,6.2,now,temperament?.id==="zealous"?0.075:0.06);
      if(target&&targetHp<=0.62&&actionReady){entity.addEffect("strength",rank>=3?72:48,{amplifier:rank>=3?1:0,showParticles:false});entity.addEffect("speed",55,{amplifier:0,showParticles:false});setActionCooldown();}
      break;
    case "oathbreaker":
      stance=target&&doctrineIsBoss(target)?"Breaking the Great Oath":"Shattering Armour";
      if(target&&canReposition)doctrineMaintainDistance(entity,target,2.8,6.4,now,0.052);
      if(target&&actionReady){target.addEffect("weakness",rank>=3?92:64,{amplifier:0,showParticles:false});target.addEffect("slowness",48,{amplifier:0,showParticles:false});setActionCooldown();}
      break;
    case "bastion":
      stance=weak?"Guarding the Wounded":"Holding the Line";
      if(weak&&canReposition)doctrineProtectiveAnchor(entity,weak,now,4.8,0.05);
      if(weak&&actionReady){weak.addEffect("resistance",rank>=3?78:54,{amplifier:0,showParticles:false});entity.addEffect("resistance",64,{amplifier:rank>=3?1:0,showParticles:false});setActionCooldown();}
      break;
    case "grave_sentinel":
      stance=weak?"Interposing for an Ally":"Watching the Cohort";
      if(weak&&target&&canReposition){const ax=weak.location.x,az=weak.location.z,dx=target.location.x-ax,dz=target.location.z-az,len=Math.max(0.01,Math.hypot(dx,dz));const intercept={x:ax+dx/len*3.2,y:entity.location.y,z:az+dz/len*3.2};if(distance(entity.location,intercept)>2.2)doctrineSafeNudge(entity,intercept,now,0.058);}
      else if(weak&&canReposition)doctrineProtectiveAnchor(entity,weak,now,4.2,0.052);
      if(weak&&actionReady){weak.addEffect("resistance",rank>=3?85:60,{amplifier:0,showParticles:false});weak.addEffect("absorption",55,{amplifier:0,showParticles:false});setActionCooldown();}
      break;
    case "veil_stalker":
      stance=target&&targetDistance>6?"Circling from the Veil":"Striking from the Flank";
      if(target&&canReposition&&targetDistance>3.5&&targetDistance<18){const side=stableTacticalFlankSide(entity,target),dx=target.location.x-entity.location.x,dz=target.location.z-entity.location.z,len=Math.max(0.01,Math.hypot(dx,dz));const goal={x:entity.location.x+dx/len*1.6-dz/len*3.1*side,y:entity.location.y,z:entity.location.z+dz/len*1.6+dx/len*3.1*side};doctrineSafeNudge(entity,goal,now,0.07);}
      if(actionReady){entity.addEffect("speed",rank>=3?70:48,{amplifier:rank>=3?1:0,showParticles:false});setActionCooldown();}
      break;
    case "riftblade":
      stance=target&&targetHp<0.72?"Exploiting an Opening":"Measuring the Duel";
      if(target&&canReposition&&targetDistance>4.2&&targetDistance<15&&actionReady){const side=stableTacticalFlankSide(entity,target),dx=target.location.x-entity.location.x,dz=target.location.z-entity.location.z,len=Math.max(0.01,Math.hypot(dx,dz));const goal={x:entity.location.x+dx/len*3.4-dz/len*1.7*side,y:entity.location.y,z:entity.location.z+dz/len*3.4+dx/len*1.7*side};doctrineSafeNudge(entity,goal,now,temperament?.id==="zealous"?0.105:0.085);entity.addEffect("speed",rank>=3?62:42,{amplifier:rank>=3?1:0,showParticles:false});setActionCooldown();}
      break;
    case "soul_sniper":
      stance=target&&targetDistance<12?"Creating Firing Distance":"Maintaining Long Sight";
      if(target&&canReposition)doctrineMaintainDistance(entity,target,13,20,now,0.065);
      break;
    case "bone_ballista":
      stance=target&&foes.filter(f=>distance(f.location,target.location)<=7).length>=3?"Preparing Suppression Volley":"Maintaining Siege Range";
      if(target&&canReposition)doctrineMaintainDistance(entity,target,9,15,now,0.05);
      break;
    case "grave_cantor":
      stance=weak?"Tending the Fallen":"Singing the Cohort Forward";
      if(weak&&canReposition)doctrineProtectiveAnchor(entity,weak,now,7.0,0.05);
      if(weak&&actionReady){weak.addEffect("regeneration",rank>=3?100:72,{amplifier:rank>=3?1:0,showParticles:false});weak.addEffect("absorption",62,{amplifier:0,showParticles:false});particle(entity.dimension,"soul_arc",{x:weak.location.x,y:weak.location.y+1,z:weak.location.z});setActionCooldown();}
      break;
    case "soul_shepherd":
      stance="Keeping the Cohort Together";
      if(allies.length&&canReposition){const cx=allies.reduce((n,a)=>n+a.location.x,0)/allies.length,cz=allies.reduce((n,a)=>n+a.location.z,0)/allies.length;const d=Math.hypot(cx-entity.location.x,cz-entity.location.z);if(d>7)doctrineSafeNudge(entity,{x:cx,y:entity.location.y,z:cz},now,0.045);}
      if(actionReady){for(const ally of allies.slice(0,10)){ally.addEffect("regeneration",rank>=3?75:52,{amplifier:0,showParticles:false});ally.addEffect("absorption",45,{amplifier:0,showParticles:false});}setActionCooldown();}
      break;
    case "harbinger":
      stance=target&&doctrineIsBoss(target)?"Suppressing the Sovereign Threat":"Binding the Dangerous";
      if(target&&canReposition)doctrineMaintainDistance(entity,target,8,15,now,0.047);
      if(target&&actionReady){target.addEffect("weakness",rank>=3?110:78,{amplifier:rank>=3?1:0,showParticles:false});target.addEffect("slowness",rank>=3?75:52,{amplifier:0,showParticles:false});setActionCooldown();}
      break;
    case "plague_oracle":
      stance=target&&foes.filter(f=>distance(f.location,target.location)<=6).length>=3?"Containing the Swarm":"Seeking a Dense Cluster";
      if(target&&canReposition)doctrineMaintainDistance(entity,target,6,10,now,0.05);
      if(target&&actionReady&&stance==="Containing the Swarm"){target.addEffect("poison",rank>=3?72:50,{amplifier:0,showParticles:false});target.addEffect("slowness",62,{amplifier:0,showParticles:false});setActionCooldown();}
      break;
  }
  // Personality modifies risk and persistence without overriding the chosen doctrine or player orders.
  if(rank>=3&&temperament?.id==="resolute"&&weak&&actionReady){weak.addEffect("resistance",55,{amplifier:0,showParticles:false});setActionCooldown();}
  else if(rank>=3&&temperament?.id==="vengeful"&&target&&actionReady&&String(target.id)===String(entity.getDynamicProperty("gravebound:elite_adapt_target")||"")){target.addEffect("weakness",55,{amplifier:0,showParticles:false});setActionCooldown();}
  else if(rank>=3&&temperament?.id==="zealous"&&target&&actionReady){entity.addEffect("strength",55,{amplifier:0,showParticles:false});setActionCooldown();}
  entity.setDynamicProperty("gravebound:doctrine_stance",stance);
  entity.setDynamicProperty("gravebound:doctrine_target_type",target?String(target.typeId||"").slice(0,80):"");
  entity.setDynamicProperty("gravebound:doctrine_last_think",now);
  entity.setDynamicProperty("gravebound:doctrine_decisions",Math.min(100000,Number(entity.getDynamicProperty("gravebound:doctrine_decisions")||0)+1));
  return stance;
}
function runUndeadTactics(entity,player,loadedUnits,profile){
  const rank=Math.max(0,Math.min(3,Number(entity.getDynamicProperty("gravebound:rank")||0)));
  if(entity.hasTag("gb_temporary"))return;
  const now=world.getAbsoluteTime();
  if(now<Number(entity.getDynamicProperty("gravebound:brain_next")||0))return;
  // Higher ascension means faster assessment and more deliberate use of incoming-threat reports.
  entity.setDynamicProperty("gravebound:brain_next",now+(rank>=3?48:rank>=2?68:110));
  const role=legionCombatRole(entity),owner=String(entity.getDynamicProperty("gravebound:owner")||"");
  const temperament=legendaryTemperament(entity,rank);
  const foes=hostileNear(entity,unitDetectionRange(entity,rank));
  const squadSlot=Number(entity.getDynamicProperty("gravebound:squad_slot")||0)-1;
  const sharedThreat=resolveSquadIntelTarget(entity,profile,squadSlot,foes,now);
  const alert=eliteBattlefieldAlert(entity,now,foes);
  if(alert?.target&&!foes.some(t=>t.id===alert.target.id))foes.push(alert.target);
  if(sharedThreat&&!foes.some(t=>t.id===sharedThreat.id))foes.push(sharedThreat);
  const adaptiveThreat=rank>=2?alert?.target:undefined;
  const generalThreat=resolveGeneralSquadTarget(entity,foes,now);
  const target=chooseTacticalTarget(entity,foes,role,rank,sharedThreat,adaptiveThreat,generalThreat);
  const allies=alliesNear(entity,rank>=3?14:11).filter(a=>a.id!==entity.id);
  const weakAlly=allies.map(a=>({entity:a,ratio:legionHealthRatio(a)})).filter(x=>x.ratio<0.82).sort((a,b)=>a.ratio-b.ratio)[0];
  const selfRatio=legionHealthRatio(entity);
  const learnedTraits=readUnitTraits(entity);
  if(unitShouldBrace(entity,selfRatio,now)){
    entity.addEffect("resistance",55,{amplifier:0,showParticles:false});
    entity.setDynamicProperty("gravebound:unit_unbreakable_next",now+180);
  }
  const ownerCommand=String(entity.getDynamicProperty("gravebound:command")||"");
  const manualOrder=foes.some(t=>hostileFocusPriority(owner,t,now)===2);
  const closeFoes=foes.filter(t=>distance(t.location,entity.location)<=9);
  const bossPressure=closeFoes.some(t=>t.hasTag("gb_boss")||/wither|ender_dragon|warden|crypt_king|hollow_king|abyssal_colossus|eclipse_abomination/.test(t.typeId));
  const retreatModifier=(rank>=3?Number(temperament?.retreat||0):0)-(learnedTraits.includes("unbreakable")?0.055:0);
  const retreating=rank>=2&&eliteShouldRetreat(rank,role,selfRatio,closeFoes.length,bossPressure,manualOrder,ownerCommand,retreatModifier);
  if(alert)applyEliteBattlefieldAlert(entity,alert,role,rank,now);
  if(retreating){
    if(now>=Number(entity.getDynamicProperty("gravebound:elite_retreat_next")||0))executeEliteRetreat(entity,player,allies,foes,now,rank,role);
  }else if(target){
    entity.setDynamicProperty("gravebound:brain_target",target.id);
    if(rank>=2&&role==="skirmisher"){
      const dx=target.location.x-entity.location.x,dz=target.location.z-entity.location.z,len=Math.max(0.01,Math.sqrt(dx*dx+dz*dz));
      const side=stableTacticalFlankSide(entity,target);
      if(len>3.2&&len<18)entity.applyImpulse({x:(dx/len)*0.018+(-dz/len)*0.105*side,y:0.012,z:(dz/len)*0.018+(dx/len)*0.105*side});
    }else if(rank>=2&&role==="artillery"){
      const dx=entity.location.x-target.location.x,dz=entity.location.z-target.location.z,len=Math.max(0.01,Math.sqrt(dx*dx+dz*dz));
      if(len<8)entity.applyImpulse({x:dx/len*0.12,y:0.012,z:dz/len*0.12});
    }else if(rank>=2&&role==="vanguard"){
      const targetHealth=legionHealthRatio(target);
      if(targetHealth<0.38&&distance(target.location,entity.location)<7){
        target.addEffect("slowness",35,{amplifier:0,showParticles:false});
        if(now>=Number(entity.getDynamicProperty("gravebound:brain_execute_next")||0)){
          entity.setDynamicProperty("gravebound:brain_execute_next",now+95);
          target.applyDamage(rank>=3?7:4,{cause:"entityAttack",damagingEntity:entity});
          particle(entity.dimension,"blood_hex",{x:target.location.x,y:target.location.y+0.8,z:target.location.z});
        }
      }
    }else if(rank>=2&&role==="hexer"){
      target.addEffect("weakness",rank>=3?85:55,{amplifier:rank>=3?1:0,showParticles:false});
      if(rank>=3)target.addEffect("poison",55,{amplifier:0,showParticles:false});
    }
  }
  if(rank>=2&&role==="support"&&weakAlly){
    weakAlly.entity.addEffect("regeneration",rank>=3?115:80,{amplifier:rank>=3?1:0,showParticles:false});
    weakAlly.entity.addEffect("resistance",rank>=3?75:45,{amplifier:0,showParticles:false});
    particle(entity.dimension,"soul_arc",{x:weakAlly.entity.location.x,y:weakAlly.entity.location.y+1,z:weakAlly.entity.location.z});
  }
  if(rank>=2&&role==="bulwark"&&weakAlly){
    weakAlly.entity.addEffect("resistance",rank>=3?100:70,{amplifier:rank>=3?1:0,showParticles:false});
    if(target&&distance(weakAlly.entity.location,target.location)<8){
      const dx=weakAlly.entity.location.x-entity.location.x,dz=weakAlly.entity.location.z-entity.location.z,len=Math.max(0.01,Math.sqrt(dx*dx+dz*dz));
      if(len>2.5)entity.applyImpulse({x:dx/len*0.10,y:0.015,z:dz/len*0.10});
    }
  }
  if(rank>=3){
    // Legendary minds adapt their defence and command aura to the current battlefield.
    if(selfRatio<0.3&&!retreating){entity.addEffect("resistance",75,{amplifier:1,showParticles:false});entity.addEffect("speed",55,{amplifier:1,showParticles:false});}
    for(const ally of allies){
      if(role==="bulwark")ally.addEffect("resistance",65,{amplifier:0,showParticles:false});
      else if(role==="support")ally.addEffect("regeneration",65,{amplifier:0,showParticles:false});
      else if(role==="hexer")ally.addEffect("strength",55,{amplifier:0,showParticles:false});
      else if(role==="skirmisher")ally.addEffect("speed",55,{amplifier:0,showParticles:false});
    }
    if(target)particle(entity.dimension,"grave_sigil",{x:target.location.x,y:target.location.y+0.9,z:target.location.z});
  }
  applyDoctrinePersonalityMind(entity,player,target,allies,foes,now,rank,role,ownerCommand,manualOrder);
}
function generalRally(entity,profile,squadIndex,loadedUnits){
  const now=world.getAbsoluteTime(),rank=Math.max(0,Math.min(3,Number(entity.getDynamicProperty("gravebound:rank")||0)));
  if(now<Number(entity.getDynamicProperty("gravebound:general_rally_next")||0))return;
  entity.setDynamicProperty("gravebound:general_rally_next",now+(rank>=3?70:rank>=2?85:110));
  const squadKeys=new Set(Array.isArray(profile.squads?.[squadIndex])?profile.squads[squadIndex]:[]);
  const ownKey=String(entity.getDynamicProperty("gravebound:unit_key")||"");if(ownKey)squadKeys.add(ownKey);
  const radius=rank>=3?24:rank>=2?21:18;
  const squad=loadedUnits.filter(unit=>{
    try{return squadKeys.has(String(unit.getDynamicProperty("gravebound:unit_key")||""))&&unit.dimension.id===entity.dimension.id&&distance(unit.location,entity.location)<=radius;}
    catch{return false;}
  });
  if(!squad.length)return;
  const foes=hostileNear(entity,rank>=3?28:24),ownerId=String(entity.getDynamicProperty("gravebound:owner")||"");
  const manualFocus=foes.find(t=>Number(t.getDynamicProperty(focusManualProperty(ownerId))||0)>now);
  const strategy=String(profile.squadDoctrines?.[squadIndex]||"balanced"),path=String(entity.getDynamicProperty("gravebound:ascension_path")||"");
  const vulnerable=squad.filter(a=>a.id!==entity.id).map(a=>({a,hp:legionHealthRatio(a)})).filter(x=>x.hp<0.96).sort((a,b)=>a.hp-b.hp)[0];
  let focus=manualFocus;
  if(!focus&&foes.length){
    if(strategy==="defensive"&&vulnerable)focus=[...foes].sort((a,b)=>distance(a.location,vulnerable.a.location)-distance(b.location,vulnerable.a.location))[0];
    else if(strategy==="aggressive"||["oathbreaker","ravager","harbinger","plague_oracle"].includes(path))focus=[...foes].sort((a,b)=>(Number(b.hasTag("gb_boss"))-Number(a.hasTag("gb_boss")))||(legionHealthRatio(a)-legionHealthRatio(b))||distance(a.location,entity.location)-distance(b.location,entity.location))[0];
    else if(strategy==="pursuit"){
      const isolation=t=>foes.reduce((n,other)=>n+(other.id!==t.id&&distance(other.location,t.location)<=6?1:0),0);
      focus=[...foes].sort((a,b)=>(isolation(a)-isolation(b))||(Number(b.hasTag("gb_boss"))-Number(a.hasTag("gb_boss")))||distance(a.location,entity.location)-distance(b.location,entity.location))[0];
    }
    else if(strategy==="balanced"&&doctrinePersonality(path))focus=selectDoctrineTarget(entity,foes,squad,path,rank,now);
    else focus=foes[0];
  }
  if(focus){
    try{
      // Broadcast only to this General's loaded squad. An owner-wide focus mark would
      // incorrectly redirect other cohorts and is reserved for player/commander orders.
      issueGeneralSquadDirective(squad,focus,now,rank>=3?170:rank>=2?150:130);
      particle(entity.dimension,manualFocus?"grave_sigil":"grave_rune",{x:focus.location.x,y:focus.location.y+0.1,z:focus.location.z});
      particle(entity.dimension,"soul_mote",{x:focus.location.x,y:focus.location.y+1.1,z:focus.location.z});
      if(["oathbreaker","ravager","harbinger"].includes(path))focus.addEffect("weakness",rank>=3?85:60,{amplifier:0,showParticles:false});
      if(path==="plague_oracle"){focus.addEffect("weakness",85,{amplifier:0,showParticles:false});focus.addEffect("slowness",65,{amplifier:0,showParticles:false});}
      if(path==="riftblade"||path==="veil_stalker")focus.addEffect("slowness",55,{amplifier:0,showParticles:false});
    }catch{}
  }
  const role=legionCombatRole(entity),guarding=String(entity.getDynamicProperty("gravebound:command")||"")==="guard";
  const temperament=legendaryTemperament(entity,rank);
  if(focus){
    try{
      if(["oathbreaker","harbinger"].includes(path))focus.addEffect("weakness",rank>=3?105:75,{amplifier:rank>=3?1:0,showParticles:false});
      if(path==="ravager"&&legionHealthRatio(focus)<0.62)focus.addEffect("slowness",75,{amplifier:0,showParticles:false});
      if(["veil_stalker","riftblade"].includes(path))focus.addEffect("slowness",70,{amplifier:0,showParticles:false});
      if(path==="plague_oracle")for(const foe of foes.filter(t=>distance(t.location,focus.location)<=6).slice(0,7)){foe.addEffect("poison",rank>=3?80:56,{amplifier:0,showParticles:false});foe.addEffect("slowness",65,{amplifier:0,showParticles:false});}
    }catch{}
  }
  if(vulnerable){
    try{
      if(["bastion","grave_sentinel"].includes(path)){vulnerable.a.addEffect("resistance",rank>=3?120:85,{amplifier:rank>=3?1:0,showParticles:false});vulnerable.a.addEffect("absorption",rank>=3?90:60,{amplifier:0,showParticles:false});}
      if(path==="grave_cantor")vulnerable.a.addEffect("regeneration",rank>=3?120:85,{amplifier:rank>=3?1:0,showParticles:false});
    }catch{}
  }
  for(const ally of squad){
    try{
      // The squad's strategic doctrine controls the main rally; role and General doctrine add a smaller identity bonus.
      const memberRole=legionCombatRole(ally);
      if(strategy==="aggressive"){
        ally.addEffect("strength",rank>=3?105:85,{amplifier:rank>=3?1:0,showParticles:false});
        ally.addEffect("speed",90,{amplifier:0,showParticles:false});
        if(memberRole==="support")ally.addEffect("regeneration",85,{amplifier:0,showParticles:false});
        else if(memberRole==="bulwark")ally.addEffect("resistance",65,{amplifier:0,showParticles:false});
        else if(memberRole==="skirmisher")ally.addEffect("speed",105,{amplifier:rank>=3?2:1,showParticles:false});
      }else if(strategy==="defensive"){
        ally.addEffect("resistance",rank>=3?115:90,{amplifier:rank>=3?1:0,showParticles:false});
        ally.addEffect("absorption",guarding?100:65,{amplifier:0,showParticles:false});
        if(memberRole==="support")ally.addEffect("regeneration",100,{amplifier:rank>=3?1:0,showParticles:false});
        else if(memberRole==="skirmisher")ally.addEffect("speed",70,{amplifier:0,showParticles:false});
      }else if(strategy==="pursuit"){
        ally.addEffect("speed",rank>=3?120:100,{amplifier:1,showParticles:false});
        if(focus)ally.addEffect("strength",75,{amplifier:0,showParticles:false});
        if(memberRole==="support")ally.addEffect("regeneration",75,{amplifier:0,showParticles:false});
        else if(memberRole==="bulwark")ally.addEffect("resistance",70,{amplifier:0,showParticles:false});
        else if(memberRole==="skirmisher")ally.addEffect("speed",100,{amplifier:rank>=3?2:1,showParticles:false});
      }else if(memberRole==="bulwark"){
        ally.addEffect("resistance",100,{amplifier:0,showParticles:false});
        if(guarding)ally.addEffect("absorption",70,{amplifier:0,showParticles:false});
      }else if(memberRole==="support"){
        ally.addEffect("regeneration",85,{amplifier:0,showParticles:false});
        ally.addEffect("speed",80,{amplifier:0,showParticles:false});
      }else if(memberRole==="skirmisher"){
        ally.addEffect("speed",95,{amplifier:1,showParticles:false});
        if(guarding)ally.addEffect("resistance",60,{amplifier:0,showParticles:false});
      }else if(memberRole==="hexer"){
        ally.addEffect("resistance",75,{amplifier:0,showParticles:false});
        if(focus)ally.addEffect("strength",75,{amplifier:0,showParticles:false});
      }else if(memberRole==="artillery"){
        ally.addEffect("resistance",65,{amplifier:0,showParticles:false});
        ally.addEffect("speed",75,{amplifier:0,showParticles:false});
      }else{
        ally.addEffect("strength",85,{amplifier:0,showParticles:false});
        ally.addEffect("speed",85,{amplifier:0,showParticles:false});
      }
      if(["soul_shepherd","grave_cantor"].includes(path))ally.addEffect("regeneration",70,{amplifier:0,showParticles:false});
      if(["bastion","grave_sentinel"].includes(path))ally.addEffect("resistance",70,{amplifier:0,showParticles:false});
      if(rank>=3&&temperament?.id==="resolute")ally.addEffect("resistance",65,{amplifier:0,showParticles:false});
      else if(rank>=3&&temperament?.id==="calculating"&&focus)ally.addEffect("strength",58,{amplifier:0,showParticles:false});
      else if(rank>=3&&temperament?.id==="vengeful"&&focus&&String(focus.id)===String(entity.getDynamicProperty("gravebound:elite_adapt_target")||""))ally.addEffect("strength",75,{amplifier:0,showParticles:false});
      else if(rank>=3&&temperament?.id==="zealous"){ally.addEffect("speed",70,{amplifier:0,showParticles:false});ally.addEffect("strength",55,{amplifier:0,showParticles:false});}
    }catch{}
  }
  const fx=strategy==="defensive"?"bone_ward":strategy==="pursuit"?"wraith_afterimage":strategy==="aggressive"?"blood_hex":role==="support"?"soul_arc":role==="skirmisher"?"wraith_afterimage":role==="hexer"?"void_rift":"bone_ward";
  particle(entity.dimension,fx,{x:entity.location.x,y:entity.location.y+1.1,z:entity.location.z});
  soundFX(entity.dimension,"spell_cast",entity.location,0.28,strategy==="defensive"?0.58:strategy==="pursuit"?1.02:0.92);
}
// TERRAIN-AWARE LEGION STEERING — conservative local navigation assistance.
// Bedrock's native mob navigation remains authoritative; these checks only
// select safe nearby waypoints for the existing low-strength formation impulses.
const LEGION_BODY_HEIGHT={
  "gravebound:skeletal_thrall":1.35,"gravebound:bone_archer":2.15,
  "gravebound:grave_knight":2.45,"gravebound:wraith":2.55,
  "gravebound:crypt_guardian":1.55,"gravebound:death_knight":2.45,
  "gravebound:soul_colossus":2.8,"gravebound:eclipse_abomination":1.9,
  "gravebound:grave_seraph":2.2,"gravebound:crypt_stalker":1.75,
  "gravebound:ashen_revenant":2.8,"gravebound:crypt_king":3.2,
  "gravebound:hollow_king":2.95,"gravebound:abyssal_colossus":2.9,
  "gravebound:soul_devourer":2.35,"gravebound:void_revenant":2.35,
  "gravebound:dread_cavalier":3.05,"gravebound:grave_lancer":3.0,"gravebound:grave_arcanist":2.8,"gravebound:soulweaver":2.9,
  "gravebound:soul_reaver":3.1,"gravebound:crypt_chariot":3.2,"gravebound:plague_hierophant":2.95,"gravebound:archlich":3.25,
  "gravebound:soul_reaver":3.1,"gravebound:crypt_chariot":3.2,"gravebound:plague_hierophant":2.95,"gravebound:archlich":3.25,
  "gravebound:soul_reaver":3.1,"gravebound:crypt_chariot":3.2,"gravebound:plague_hierophant":2.95,"gravebound:archlich":3.25,
  "gravebound:soul_reaver":3.1,"gravebound:crypt_chariot":3.2,"gravebound:plague_hierophant":2.95,"gravebound:archlich":3.25
};
const LEGION_BODY_WIDTH={
  "gravebound:skeletal_thrall":1.15,"gravebound:bone_archer":0.85,
  "gravebound:grave_knight":1.65,"gravebound:wraith":1.25,
  "gravebound:crypt_guardian":2.0,"gravebound:death_knight":1.85,
  "gravebound:soul_colossus":2.45,"gravebound:eclipse_abomination":2.2,
  "gravebound:grave_seraph":1.85,"gravebound:crypt_stalker":2.0,
  "gravebound:ashen_revenant":1.75,"gravebound:crypt_king":2.55,
  "gravebound:hollow_king":1.8,"gravebound:abyssal_colossus":2.7,
  "gravebound:soul_devourer":1.7,"gravebound:void_revenant":1.55,
  "gravebound:dread_cavalier":2.0,"gravebound:grave_lancer":1.8,"gravebound:grave_arcanist":1.15,"gravebound:soulweaver":1.25,
  "gravebound:soul_reaver":2.1,"gravebound:crypt_chariot":3.4,"gravebound:plague_hierophant":1.25,"gravebound:archlich":1.45,
  "gravebound:soul_reaver":2.1,"gravebound:crypt_chariot":3.4,"gravebound:plague_hierophant":1.25,"gravebound:archlich":1.45,
  "gravebound:soul_reaver":2.1,"gravebound:crypt_chariot":3.4,"gravebound:plague_hierophant":1.25,"gravebound:archlich":1.45,
  "gravebound:soul_reaver":2.1,"gravebound:crypt_chariot":3.4,"gravebound:plague_hierophant":1.25,"gravebound:archlich":1.45
};
const LEGION_FLYERS=new Set(["gravebound:wraith","gravebound:grave_seraph","gravebound:soulweaver","gravebound:archlich"]);
const LEGION_NAV_HAZARDS=new Set([
  "minecraft:magma","minecraft:cactus","minecraft:fire","minecraft:soul_fire",
  "minecraft:campfire","minecraft:soul_campfire","minecraft:sweet_berry_bush",
  "minecraft:powder_snow","minecraft:lava","minecraft:flowing_lava"
]);
function legionBodyHeight(entity){return Math.max(1.35,Number(LEGION_BODY_HEIGHT[entity?.typeId]||2.0));}
function legionBodyWidth(entity){return Math.max(0.8,Number(LEGION_BODY_WIDTH[entity?.typeId]||1.5));}
function isLegionFlyer(entity){return LEGION_FLYERS.has(String(entity?.typeId||""));}
function legionBlockAt(dimension,x,y,z){
  try{return dimension.getBlock({x:Math.floor(x),y:Math.floor(y),z:Math.floor(z)});}catch{return undefined;}
}
function legionUnsafeBlock(block){return !block||block.isLiquid||LEGION_NAV_HAZARDS.has(String(block.typeId||""));}
// The solidness convenience property is pre-release and is not guaranteed by stable 2.11.0
// dependency declared by this pack. Use stable Block.isAir plus a small list of
// non-colliding blocks instead, so ordinary terrain remains spawnable on mobile.
const LEGION_NAV_PASSABLE_BLOCKS=new Set([
  "minecraft:short_grass","minecraft:tall_grass","minecraft:fern","minecraft:large_fern","minecraft:deadbush",
  "minecraft:dandelion","minecraft:poppy","minecraft:blue_orchid","minecraft:allium","minecraft:azure_bluet",
  "minecraft:red_tulip","minecraft:orange_tulip","minecraft:white_tulip","minecraft:pink_tulip",
  "minecraft:oxeye_daisy","minecraft:cornflower","minecraft:lily_of_the_valley","minecraft:torch","minecraft:wall_torch",
  "minecraft:soul_torch","minecraft:soul_wall_torch","minecraft:redstone_torch","minecraft:redstone_wall_torch",
  "minecraft:redstone_wire","minecraft:lever","minecraft:stone_button","minecraft:polished_blackstone_button",
  "minecraft:oak_button","minecraft:spruce_button","minecraft:birch_button","minecraft:jungle_button",
  "minecraft:acacia_button","minecraft:dark_oak_button","minecraft:mangrove_button","minecraft:cherry_button",
  "minecraft:bamboo_button","minecraft:crimson_button","minecraft:warped_button","minecraft:stone_pressure_plate",
  "minecraft:oak_pressure_plate","minecraft:spruce_pressure_plate","minecraft:birch_pressure_plate",
  "minecraft:jungle_pressure_plate","minecraft:acacia_pressure_plate","minecraft:dark_oak_pressure_plate",
  "minecraft:mangrove_pressure_plate","minecraft:cherry_pressure_plate","minecraft:crimson_pressure_plate",
  "minecraft:warped_pressure_plate","minecraft:rail","minecraft:powered_rail","minecraft:detector_rail",
  "minecraft:activator_rail","minecraft:carpet","minecraft:snow_layer","minecraft:vine","minecraft:glow_lichen",
  "minecraft:tripwire","minecraft:tripwire_hook"
]);
function legionBlockPassable(block){
  try{
    if(legionUnsafeBlock(block))return false;
    return block.isAir===true||LEGION_NAV_PASSABLE_BLOCKS.has(String(block.typeId||""));
  }catch{return false;}
}
function legionBlockSupportsEntity(block){
  try{
    if(legionUnsafeBlock(block))return false;
    return block.isAir===false&&!LEGION_NAV_PASSABLE_BLOCKS.has(String(block.typeId||""));
  }catch{return false;}
}
function legionClearanceAt(dimension,x,y,z,height,width){
  const levels=Math.max(2,Math.ceil(height));
  const offsets=[[0,0]];
  if(width>=1.55){const r=Math.min(1.05,width*0.42);offsets.push([r,0],[-r,0],[0,r],[0,-r]);}
  for(const [ox,oz] of offsets){
    for(let level=0;level<levels;level++){
      const block=legionBlockAt(dimension,x+ox,y+level,z+oz);
      if(!legionBlockPassable(block))return false;
    }
  }
  return true;
}
function findLegionStandingPoint(dimension,x,z,desiredY,entity){
  if(!Number.isFinite(x)||!Number.isFinite(z)||!Number.isFinite(desiredY))return null;
  const cx=Math.floor(x)+0.5,cz=Math.floor(z)+0.5,base=Math.floor(desiredY)-1;
  const height=legionBodyHeight(entity),width=legionBodyWidth(entity);
  const supportOffsets=[[0,0]];
  if(width>=1.55){const r=Math.min(1.05,width*0.42);supportOffsets.push([r,0],[-r,0],[0,r],[0,-r]);}
  // Prefer same elevation, then a one-block descent, then a one-block rise.
  for(const delta of [0,-1,1]){
    const floorY=base+delta;
    const supported=supportOffsets.every(([ox,oz])=>{const b=legionBlockAt(dimension,cx+ox,floorY,cz+oz);return legionBlockSupportsEntity(b);});
    if(!supported)continue;
    const feetY=floorY+1;
    if(!legionClearanceAt(dimension,cx,feetY,cz,height,width))continue;
    return {x:cx,y:feetY,z:cz};
  }
  return null;
}
function findLegionNavigationPoint(dimension,x,z,desiredY,entity){
  if(!isLegionFlyer(entity))return findLegionStandingPoint(dimension,x,z,desiredY,entity);
  const cx=Math.floor(x)+0.5,cz=Math.floor(z)+0.5,base=Math.floor(desiredY);
  const height=legionBodyHeight(entity),width=legionBodyWidth(entity);
  for(const delta of [0,1,-1]){
    const feetY=base+delta;
    if(legionClearanceAt(dimension,cx,feetY,cz,height,width))return {x:cx,y:feetY,z:cz};
  }
  return null;
}
function legionRayBlocked(entity,destination){
  const dx=destination.x-entity.location.x,dz=destination.z-entity.location.z;
  const length=Math.sqrt(dx*dx+dz*dz);
  if(length<1.0)return false;
  const direction={x:dx/length,y:0,z:dz/length};
  const height=legionBodyHeight(entity),levels=[Math.min(0.72,height*0.36),Math.max(0.35,height-0.32)];
  if(height>=2.7)levels.splice(1,0,Math.min(1.55,height*0.58));
  const maxDistance=Math.max(0.6,length-0.38);
  try{
    for(const lift of levels){
      const hit=entity.dimension.getBlockFromRay(
        {x:entity.location.x,y:entity.location.y+lift,z:entity.location.z},
        direction,
        {maxDistance,includeLiquidBlocks:true,includePassableBlocks:false}
      );
      if(hit)return true;
    }
    return false;
  }catch{return true;}
}
const LEGION_NAV_MEMORY_PROPERTY="gravebound:navigation_memory";
function readLegionNavigationMemory(entity){
  const blank={dimension:"",goal:null,waypoint:null,side:legionSidePreference(entity),phase:"idle",stuckCount:0,blockedCount:0,replans:0,
    sampleAt:0,lastPosition:null,lastGoalGap:Infinity,waypointExpiresAt:0,lastFlipAt:0,reuseCount:0};
  try{
    const raw=entity.getDynamicProperty(LEGION_NAV_MEMORY_PROPERTY);
    if(typeof raw!=="string"||!raw)return blank;
    const v=JSON.parse(raw);if(!v||typeof v!=="object")return blank;
    const point=q=>q&&Number.isFinite(q.x)&&Number.isFinite(q.y)&&Number.isFinite(q.z)?{x:Number(q.x),y:Number(q.y),z:Number(q.z)}:null;
    return {...blank,dimension:typeof v.dimension==="string"?v.dimension:"",goal:point(v.goal),waypoint:point(v.waypoint),
      side:Number(v.side)<0?-1:1,phase:typeof v.phase==="string"?v.phase:"idle",
      stuckCount:Math.max(0,Math.min(12,Number(v.stuckCount)||0)),blockedCount:Math.max(0,Math.min(12,Number(v.blockedCount)||0)),
      replans:Math.max(0,Math.min(50,Number(v.replans)||0)),sampleAt:Math.max(0,Number(v.sampleAt)||0),lastPosition:point(v.lastPosition),
      lastGoalGap:Number.isFinite(Number(v.lastGoalGap))?Number(v.lastGoalGap):Infinity,
      waypointExpiresAt:Math.max(0,Number(v.waypointExpiresAt)||0),lastFlipAt:Math.max(0,Number(v.lastFlipAt)||0),
      reuseCount:Math.max(0,Math.min(1000,Number(v.reuseCount)||0))};
  }catch{return blank;}
}
function writeLegionNavigationMemory(entity,memory){
  try{
    const point=q=>q&&Number.isFinite(q.x)&&Number.isFinite(q.y)&&Number.isFinite(q.z)?{x:Number(q.x),y:Number(q.y),z:Number(q.z)}:null;
    const compact={dimension:String(memory.dimension||""),goal:point(memory.goal),waypoint:point(memory.waypoint),side:Number(memory.side)<0?-1:1,
      phase:String(memory.phase||"idle").slice(0,16),stuckCount:Math.max(0,Math.min(12,Number(memory.stuckCount)||0)),
      blockedCount:Math.max(0,Math.min(12,Number(memory.blockedCount)||0)),replans:Math.max(0,Math.min(50,Number(memory.replans)||0)),
      sampleAt:Math.max(0,Number(memory.sampleAt)||0),lastPosition:point(memory.lastPosition),
      lastGoalGap:Number.isFinite(Number(memory.lastGoalGap))?Number(memory.lastGoalGap):0,
      waypointExpiresAt:Math.max(0,Number(memory.waypointExpiresAt)||0),lastFlipAt:Math.max(0,Number(memory.lastFlipAt)||0),
      reuseCount:Math.max(0,Math.min(1000,Number(memory.reuseCount)||0))};
    entity.setDynamicProperty(LEGION_NAV_MEMORY_PROPERTY,JSON.stringify(compact));
  }catch{}
}
function clearLegionNavigationMemory(entity){
  try{entity.setDynamicProperty(LEGION_NAV_MEMORY_PROPERTY,JSON.stringify({dimension:"",goal:null,waypoint:null,side:legionSidePreference(entity),phase:"idle",stuckCount:0,blockedCount:0,replans:0,sampleAt:0,lastPosition:null,lastGoalGap:0,waypointExpiresAt:0,lastFlipAt:0,reuseCount:0}));}catch{}
}
function legionSidePreference(entity,memory){
  if(memory&&Number(memory.side))return Number(memory.side)<0?-1:1;
  const key=String(entity.getDynamicProperty("gravebound:unit_key")||entity.id||"");
  let hash=0;for(let i=0;i<key.length;i++)hash=(hash+key.charCodeAt(i)*(i+1))|0;
  return (hash&1)===0?1:-1;
}
function updateLegionNavigationProgress(entity,memory,goal,now){
  const here={x:entity.location.x,y:entity.location.y,z:entity.location.z};
  const gap=Math.hypot(goal.x-here.x,goal.z-here.z);
  if(!memory.lastPosition||!memory.sampleAt){memory.lastPosition=here;memory.lastGoalGap=gap;memory.sampleAt=now;return;}
  if(now-memory.sampleAt<35)return;
  const moved=Math.hypot(here.x-memory.lastPosition.x,here.y-memory.lastPosition.y,here.z-memory.lastPosition.z);
  const gapImproved=memory.lastGoalGap-gap;
  if(moved>=0.55||gapImproved>=0.5){memory.stuckCount=0;memory.blockedCount=0;memory.phase=memory.phase==="blocked"?"recovering":memory.phase;}
  else{
    memory.stuckCount=Math.min(12,memory.stuckCount+1);
    if(memory.phase==="blocked")memory.blockedCount=Math.min(12,memory.blockedCount+1);
  }
  memory.lastPosition=here;memory.lastGoalGap=gap;memory.sampleAt=now;
  // One side change per two minutes of game time avoids rapid left/right oscillation.
  if(memory.stuckCount>=2&&now-memory.lastFlipAt>=120){memory.side=-legionSidePreference(entity,memory);memory.lastFlipAt=now;memory.waypoint=null;memory.waypointExpiresAt=0;memory.replans=Math.min(50,memory.replans+1);memory.phase="replan";}
}
function findLegionDetour(entity,goal,preferredSide){
  const dx=goal.x-entity.location.x,dz=goal.z-entity.location.z,length=Math.max(0.01,Math.hypot(dx,dz));
  const forward={x:dx/length,z:dz/length},right={x:-forward.z,z:forward.x};
  const preferred=Number(preferredSide)<0?-1:1,currentGap=distance(entity.location,goal);
  let best=null,bestScore=Infinity;
  const candidates=[];
  for(const [advance,lateral] of [[1.2,1.15],[2.0,1.4],[2.7,1.8]])for(const side of [preferred,-preferred]){
    candidates.push({x:entity.location.x+forward.x*advance+right.x*side*lateral,
      z:entity.location.z+forward.z*advance+right.z*side*lateral,side});
  }
  for(const raw of candidates){
    const point=findLegionNavigationPoint(entity.dimension,raw.x,raw.z,entity.location.y,entity);
    if(!point||legionRayBlocked(entity,point))continue;
    const gap=distance(point,goal),step=distance(entity.location,point);
    if(gap>=currentGap-0.18||step<0.7||step>3.7)continue;
    const score=gap+step*0.38+(raw.side===preferred?0:0.42);
    if(score<bestScore){bestScore=score;best={point,side:raw.side};}
  }
  return best;
}
function terrainAwareLegionTarget(entity,requested,now=0){
  const dimension=String(entity.dimension?.id||""),samePoint=(a,b)=>!!a&&!!b&&Math.hypot(a.x-b.x,a.z-b.z)<3.4;
  let memory=readLegionNavigationMemory(entity);
  if(memory.dimension!==dimension||!samePoint(memory.goal,requested)){
    memory={...memory,dimension,goal:{x:requested.x,y:requested.y,z:requested.z},waypoint:null,phase:"new_goal",stuckCount:0,blockedCount:0,lastPosition:null,lastGoalGap:Infinity,sampleAt:0,waypointExpiresAt:0};
  }else memory.goal={x:requested.x,y:requested.y,z:requested.z};
  updateLegionNavigationProgress(entity,memory,requested,now);
  const direct=findLegionNavigationPoint(entity.dimension,requested.x,requested.z,requested.y,entity);
  if(direct&&!legionRayBlocked(entity,direct)){
    memory.phase="direct";memory.waypoint=null;memory.waypointExpiresAt=0;memory.blockedCount=0;
    writeLegionNavigationMemory(entity,memory);return direct;
  }
  // Reuse a previously selected detour while its route remains valid. This
  // preserves route intent across ticks, chunk unloads and world reloads.
  if(memory.waypoint&&now<=memory.waypointExpiresAt){
    const step=distance(entity.location,memory.waypoint);
    if(step>=0.85&&step<=5.5){
      const cached=findLegionNavigationPoint(entity.dimension,memory.waypoint.x,memory.waypoint.z,memory.waypoint.y,entity);
      if(cached&&!legionRayBlocked(entity,cached)&&distance(cached,requested)<distance(entity.location,requested)-0.2){
        memory.phase="detour_cached";memory.reuseCount=Math.min(1000,memory.reuseCount+1);memory.blockedCount=0;
        writeLegionNavigationMemory(entity,memory);return cached;
      }
    }
  }
  const planned=findLegionDetour(entity,direct||requested,memory.side);
  if(planned){
    memory.side=planned.side;memory.waypoint=planned.point;memory.waypointExpiresAt=now+200;memory.phase="detour_planned";memory.blockedCount=0;
    writeLegionNavigationMemory(entity,memory);return planned.point;
  }
  memory.phase="blocked";memory.blockedCount=Math.min(12,memory.blockedCount+1);memory.stuckCount=Math.min(12,memory.stuckCount+1);
  memory.waypoint=null;memory.waypointExpiresAt=0;memory.lastPosition={x:entity.location.x,y:entity.location.y,z:entity.location.z};memory.sampleAt=now;
  memory.lastGoalGap=Math.hypot(requested.x-entity.location.x,requested.z-entity.location.z);
  writeLegionNavigationMemory(entity,memory);return null;
}
function legionNavigationNeedsRecovery(entity,now){
  const memory=readLegionNavigationMemory(entity);
  // Do not treat stale combat/idle records as active navigation failures.
  if(Number.isFinite(Number(now))&&Number(now)>0&&memory.sampleAt>0&&Number(now)-memory.sampleAt>200)return false;
  return memory.stuckCount>=4||memory.blockedCount>=2;
}
function legionSquadRecoveryThreshold(memberCount){return Math.max(2,Math.ceil(Math.max(0,Number(memberCount)||0)*0.35));}
function legionSquadRecoveryAssessment(entities,now){
  const stalled=(entities||[]).filter(entity=>legionNavigationNeedsRecovery(entity,now)).length,threshold=legionSquadRecoveryThreshold((entities||[]).length);
  return {stalled,threshold,needed:stalled>=threshold&&threshold>0};
}
function findLegionRecoveryPoint(entity,anchor,minRadius=2.6,maxRadius=4.8){
  const phase=(legionSidePreference(entity)>0?0:Math.PI/12);
  for(const radius of [minRadius,(minRadius+maxRadius)/2,maxRadius]){
    for(let i=0;i<12;i++){
      const angle=phase+(Math.PI*2*i/12);
      const point=findLegionNavigationPoint(entity.dimension,anchor.x+Math.cos(angle)*radius,
        anchor.z+Math.sin(angle)*radius,anchor.y,entity);
      if(!point||Math.abs(point.y-anchor.y)>1.25)continue;
      try{
        const nearby=entity.dimension.getEntities({location:point,maxDistance:1.35});
        if(nearby.some(other=>other.id!==entity.id&&other.hasTag?.("gb_owned")))continue;
      }catch{}
      return point;
    }
  }
  return null;
}

function squadFormationOffset(formation,index,count){
  if(formation==="line")return {x:(index-(count-1)/2)*1.9,z:2.8};
  if(formation==="column")return {x:0,z:(index+1)*1.8+1.0};
  if(formation==="circle"){
    const angle=(Math.PI*2*index)/Math.max(1,count),radius=Math.max(2.8,Math.min(6.5,count*0.62));
    return {x:Math.cos(angle)*radius,z:Math.sin(angle)*radius};
  }
  const n=index+1,row=Math.ceil((Math.sqrt(8*n+1)-1)/2),before=(row*(row-1))/2,column=index-before;
  return {x:(column-(row-1)/2)*2.0,z:row*1.8+0.8};
}
function chooseSquadEngagementTarget(sample,profile,squadIndex,members,foes,sharedThreat){
  if(!foes.length)return undefined;
  const owner=String(sample.getDynamicProperty("gravebound:owner")||""),now=world.getAbsoluteTime();
  const manual=foes.find(t=>hostileFocusPriority(owner,t,now)===2);if(manual)return manual;
  const commander=foes.find(t=>hostileFocusPriority(owner,t,now)===1);if(commander)return commander;
  if(sharedThreat)return sharedThreat;
  const doctrine=String(profile.squadDoctrines?.[squadIndex]||"balanced");
  if(doctrine==="defensive"){
    const vulnerable=members.map(a=>({a,hp:legionHealthRatio(a)})).filter(x=>x.hp<0.9).sort((a,b)=>a.hp-b.hp)[0];
    if(vulnerable)return [...foes].sort((a,b)=>distance(a.location,vulnerable.a.location)-distance(b.location,vulnerable.a.location)||distance(a.location,sample.location)-distance(b.location,sample.location))[0];
  }
  const isBoss=t=>t.hasTag("gb_boss")||/wither|ender_dragon|warden|crypt_king|hollow_king|abyssal_colossus|eclipse_abomination/.test(t.typeId);
  if(doctrine==="aggressive")return [...foes].sort((a,b)=>(Number(isBoss(b))-Number(isBoss(a)))||(legionHealthRatio(a)-legionHealthRatio(b))||distance(a.location,sample.location)-distance(b.location,sample.location))[0];
  if(doctrine==="pursuit"){
    const isolation=t=>foes.reduce((n,o)=>n+(o.id!==t.id&&distance(o.location,t.location)<=6?1:0),0);
    return [...foes].sort((a,b)=>(isolation(a)-isolation(b))||(Number(isBoss(b))-Number(isBoss(a)))||distance(a.location,sample.location)-distance(b.location,sample.location))[0];
  }
  return [...foes].sort((a,b)=>distance(a.location,sample.location)-distance(b.location,sample.location))[0];
}
function squadEngagementPosition(maneuver,unit,index,count,target,anchor,roleIndex=index,roleCount=count){
  const dx=anchor.x-target.location.x,dz=anchor.z-target.location.z,len=Math.max(0.01,Math.sqrt(dx*dx+dz*dz));
  const back=len>0.05?{x:dx/len,z:dz/len}:{x:0,z:-1},right={x:-back.z,z:back.x};
  const role=legionCombatRole(unit),ranged=role==="artillery"||role==="support"||role==="hexer";
  const slot=Math.max(0,Number(roleIndex)||0),groupSize=Math.max(1,Number(roleCount)||1);
  const lane=(slot-(groupSize-1)/2)*1.7;
  const radius=role==="artillery"||role==="support"||role==="hexer"?8.4:role==="skirmisher"?6.2:role==="bulwark"?4.3:5.0;
  if(maneuver==="advance"){
    // Bulwarks and vanguards hold the first line; skirmishers screen the approach;
    // artillery, support and hexers are deliberately assigned the rear firing line.
    const depth=role==="bulwark"?3.8:role==="vanguard"?4.8:role==="skirmisher"?6.1:8.4+Math.floor(slot/4)*1.35;
    return {x:target.location.x+back.x*depth+right.x*lane,y:target.location.y,z:target.location.z+back.z*depth+right.z*lane};
  }
  if(maneuver==="flank"){
    const side=stableTacticalFlankSide(unit,target);
    let vx,vz,reach;
    if(role==="skirmisher"){
      // Each skirmisher commits to a stable wing rather than alternating sides every update.
      vx=back.x*0.24+right.x*side*0.971;vz=back.z*0.24+right.z*side*0.971;reach=7.0+slot*1.1;
    }else if(ranged){
      vx=back.x*0.88+right.x*side*0.475;vz=back.z*0.88+right.z*side*0.475;reach=9.0+slot*0.8;
    }else if(role==="bulwark"){
      vx=back.x*0.94+right.x*side*0.34;vz=back.z*0.94+right.z*side*0.34;reach=4.2+Math.abs(lane)*0.25;
    }else{
      vx=back.x*0.62+right.x*side*0.785;vz=back.z*0.62+right.z*side*0.785;reach=5.2+slot*0.7;
    }
    return {x:target.location.x+vx*reach,y:target.location.y,z:target.location.z+vz*reach};
  }
  // Encirclement creates distinct front, flank and rear rings by battlefield role.
  const phase=Math.atan2(back.z,back.x),angle=phase+(Math.PI*2*index)/Math.max(1,count);
  const ring=maneuver==="encircle"?(ranged?9.0:role==="skirmisher"?7.2:role==="bulwark"?4.8:5.8):radius;
  return {x:target.location.x+Math.cos(angle)*ring,y:target.location.y,z:target.location.z+Math.sin(angle)*ring};
}
function updateSquadRecovery(player,profile,squadIndex,all,sample,command,anchor,general,now){
  let state=profile.squadRecovery?.[squadIndex]||null;
  if(state?.active){
    if(state.dimension!==player.dimension.id||!state.point||now>=state.until){
      state={active:false,nextAt:Math.max(Number(state.nextAt)||0,now+600)};
      profile.squadRecovery[squadIndex]=state;saveProfile(player,profile);
    }else{
      const radius=Math.min(24,Math.max(8,all.length*1.05));
      if(all.every(unit=>distance(unit.location,state.point)<=radius)){
        state={active:false,nextAt:now+800,lastCompletedAt:now};
        profile.squadRecovery[squadIndex]=state;all.forEach(clearLegionNavigationMemory);saveProfile(player,profile);
      }
    }
  }
  if(!state?.active&&now>=Number(state?.nextAt||0)){
    const assessment=legionSquadRecoveryAssessment(all,now);
    if(assessment.needed){
      let rallyAnchor=command==="guard"?anchor:(general?.location||player.location);
      let point=findLegionRecoveryPoint(sample,rallyAnchor,3.5,6.5);
      if(!point&&rallyAnchor!==player.location)point=findLegionRecoveryPoint(sample,player.location,3.5,6.5);
      if(point){
        state={active:true,dimension:player.dimension.id,point,startedAt:now,until:now+320,nextAt:now+920,stalledCount:assessment.stalled};
        profile.squadRecovery[squadIndex]=state;saveProfile(player,profile);
        say(player,`${SQUAD_NAMES[squadIndex]} is regrouping at a safe rally point. Its members will retain their detour memory while reforming.`);
      }else{
        profile.squadRecovery[squadIndex]={active:false,nextAt:now+160};saveProfile(player,profile);state=profile.squadRecovery[squadIndex];
      }
    }
  }
  return state?.active?state:null;
}
function updateSquadFormations(player,profile,loadedUnits){
  if(!player||!profile||player.dimension.id==="")return;
  for(let squadIndex=0;squadIndex<4;squadIndex++){
    const all=squadMembers(player,profile,squadIndex,loadedUnits).filter(e=>e.dimension.id===player.dimension.id);
    if(all.length<2)continue;
    const generalKey=profile.generals[squadIndex];
    const general=all.find(e=>String(e.getDynamicProperty("gravebound:unit_key")||"")===generalKey);
    const sample=general||all[0],command=String(sample.getDynamicProperty("gravebound:command")||"follow");
    if(command==="follow")continue; // Native minecraft:behavior.follow_owner owns movement in Follow mode.
    if(!["guard","assault"].includes(command))continue;
    let anchor={x:player.location.x,y:player.location.y,z:player.location.z};
    if(command==="guard"){
      const guard=general?.getDynamicProperty("gravebound:guard_pos")||sample.getDynamicProperty("gravebound:guard_pos");
      if(guard&&Number.isFinite(guard.x)&&Number.isFinite(guard.y)&&Number.isFinite(guard.z))anchor={x:guard.x,y:guard.y,z:guard.z};
    }else if(general)anchor={x:general.location.x,y:general.location.y,z:general.location.z};
    const now=world.getAbsoluteTime();
    const recovery=updateSquadRecovery(player,profile,squadIndex,all,sample,command,anchor,general,now);
    const regrouping=!!recovery;
    if(recovery)anchor={x:recovery.point.x,y:recovery.point.y,z:recovery.point.z};
    let yaw=0;try{yaw=(general||sample||player).getRotation().y*Math.PI/180;}catch{}
    const cosYaw=Math.cos(yaw),sinYaw=Math.sin(yaw);
    const members=all.filter(e=>e.id!==general?.id);
    const roleSlots=new Map(),roleCounts=new Map();
    for(const unit of members){
      const role=legionCombatRole(unit),group=(role==="artillery"||role==="support"||role==="hexer")?"rear":role==="skirmisher"?"skirmisher":"front";
      const slot=roleCounts.get(group)||0;roleSlots.set(unit,{index:slot,group});roleCounts.set(group,slot+1);
    }
    const formation=profile.squadFormations?.[squadIndex]||"wedge";
    const maneuver=profile.squadManeuvers?.[squadIndex]||"adaptive";
    const foes=regrouping?[]:hostileNear(sample,18);
    const sharedThreat=regrouping?undefined:resolveSquadIntelTarget(sample,profile,squadIndex,foes,now);
    if(sharedThreat&&!foes.some(t=>t.id===sharedThreat.id))foes.push(sharedThreat);
    const focus=regrouping?undefined:chooseSquadEngagementTarget(sample,profile,squadIndex,all,foes,sharedThreat);
    const focusDistance=focus?distance(focus.location,sample.location):Infinity;
    const engage=!regrouping&&!!focus&&maneuver!=="withdraw"&&(command==="assault"||(command==="guard"?focusDistance<=8:focusDistance<=16)||hostileFocusPriority(String(player.id),focus,world.getAbsoluteTime())>0);
    for(let index=0;index<members.length;index++){
      const unit=members[index];
      try{
        let target;
        if(regrouping){
          const local=squadFormationOffset(formation,index,members.length);
          target={x:anchor.x+local.x*cosYaw-local.z*sinYaw,y:anchor.y,z:anchor.z+local.x*sinYaw+local.z*cosYaw};
        }else if(focus&&maneuver==="withdraw"){
          const local=squadFormationOffset(formation,index,members.length);
          target={x:anchor.x+local.x*cosYaw-local.z*sinYaw,y:anchor.y,z:anchor.z+local.x*sinYaw+local.z*cosYaw};
        }else if(focus&&engage){
          const roleSlot=roleSlots.get(unit)||{index,group:"front"};
          target=squadEngagementPosition(maneuver,unit,index,members.length,focus,anchor,roleSlot.index,roleCounts.get(roleSlot.group)||1);
        }else{
          const local=squadFormationOffset(formation,index,members.length);
          target={x:anchor.x+local.x*cosYaw-local.z*sinYaw,y:anchor.y,z:anchor.z+local.x*sinYaw+local.z*cosYaw};
        }
        // Let native melee combat own the final few blocks unless the cohort is regrouping.
        if(!regrouping&&focus&&engage&&distance(unit.location,focus.location)<3.8)continue;
        const requestedDistance=Math.hypot(target.x-unit.location.x,target.z-unit.location.z);
        if(requestedDistance<2.7||requestedDistance>20)continue;
        const navigable=terrainAwareLegionTarget(unit,target,now);
        if(!navigable)continue;
        target=navigable;
        const dx=target.x-unit.location.x,dy=target.y-unit.location.y,dz=target.z-unit.location.z;
        const horizontal=Math.sqrt(dx*dx+dz*dz),d=Math.sqrt(dx*dx+dy*dy+dz*dz);
        if(d<2.7||d>20)continue;
        // Reduce steering while reforming so native pathfinding and unit spacing can settle.
        const impulse=Math.min(regrouping?0.075:0.105,0.032+(d-2.7)*(regrouping?0.0045:0.0065));
        const verticalImpulse=Math.abs(dy)<=0.65?Math.max(-0.008,Math.min(0.008,dy*0.012)):0;
        unit.applyImpulse({x:(dx/Math.max(0.01,horizontal))*impulse,y:verticalImpulse,z:(dz/Math.max(0.01,horizontal))*impulse});
      }catch{}
    }
  }
}
function legionHurtReaction(event){
  try{
    const entity=event.hurtEntity;
    if(!entity||!entity.hasTag("gb_owned"))return;
    const now=world.getAbsoluteTime();
    const attacker=resolveDamageSourceEntity(event.damageSource?.damagingEntity,event.damageSource?.damagingProjectile);
    const hostileAttacker=attacker&&attacker.isValid&&!attacker.hasTag("gb_owned")&&isHostileEntity(attacker);
    eliteThreatResponse(entity,attacker,String(event.damageSource?.cause||""),now,event.damage);
    if(now<Number(entity.getDynamicProperty("gravebound:hurt_reaction_next")||0))return;
    entity.setDynamicProperty("gravebound:hurt_reaction_next",now+85);
    const role=legionCombatRole(entity);
    if(hostileAttacker){
      const ownerId=String(entity.getDynamicProperty("gravebound:owner")||"");
      const owner=world.getAllPlayers().find(p=>String(p.id)===ownerId);
      if(owner){
        const profile=getProfile(owner),key=String(entity.getDynamicProperty("gravebound:unit_key")||"");
        let slot=Number(entity.getDynamicProperty("gravebound:squad_slot")||0)-1;
        if(slot<0||slot>3)slot=(profile.squads||[]).findIndex(a=>Array.isArray(a)&&a.includes(key));
        if(slot<0)slot=(profile.generals||[]).indexOf(key);
        if(slot>=0&&recordSquadThreat(owner,profile,slot,attacker,entity,"under_attack",now,true))saveProfile(owner,profile);
      }
    }
    if(entity.hasTag("gb_boss")){
      entity.addEffect("resistance",45,{amplifier:0,showParticles:false});
      particle(entity.dimension,"void_rift",{x:entity.location.x,y:entity.location.y+1.3,z:entity.location.z});
      return;
    }
    if(role==="bulwark"){
      entity.addEffect("resistance",75,{amplifier:1,showParticles:false});
      for(const ally of alliesNear(entity,6))ally.addEffect("resistance",45,{amplifier:0,showParticles:false});
      particle(entity.dimension,"bone_ward",{x:entity.location.x,y:entity.location.y+1,z:entity.location.z});
    }else if(role==="skirmisher"){
      entity.addEffect("speed",65,{amplifier:2,showParticles:false});
      
      particle(entity.dimension,"wraith_afterimage",{x:entity.location.x,y:entity.location.y+0.8,z:entity.location.z});
    }else if(role==="support"){
      entity.addEffect("regeneration",75,{amplifier:1,showParticles:false});
      for(const ally of alliesNear(entity,7))ally.addEffect("regeneration",50,{amplifier:0,showParticles:false});
      particle(entity.dimension,"soul_arc",{x:entity.location.x,y:entity.location.y+1,z:entity.location.z});
    }else if(role==="hexer"){
      if(hostileAttacker){attacker.addEffect("weakness",65,{amplifier:0,showParticles:false});attacker.addEffect("poison",45,{amplifier:0,showParticles:false});}
      entity.addEffect("resistance",55,{amplifier:0,showParticles:false});
      particle(entity.dimension,"necrotic_ash",{x:entity.location.x,y:entity.location.y+0.8,z:entity.location.z});
    }else{
      entity.addEffect("strength",60,{amplifier:0,showParticles:false});
      entity.addEffect("speed",45,{amplifier:0,showParticles:false});
      particle(entity.dimension,"blood_hex",{x:entity.location.x,y:entity.location.y+0.9,z:entity.location.z});
    }
  }catch(e){console.warn(`[Gravebound] legion hurt reaction: ${e}`);}
}
world.afterEvents.entityHurt.subscribe(legionHurtReaction);
world.afterEvents.entityHurt.subscribe(recordUnitCombatContribution);
// A bound legion protects its summoner as well as itself. Convert hostile hits on
// the owner into the same short-lived focus marks used by the Grimoire Target Decree.
world.afterEvents.entityHurt.subscribe(event=>{
  try{
    const owner=event.hurtEntity,attacker=resolveDamageSourceEntity(event.damageSource?.damagingEntity,event.damageSource?.damagingProjectile);
    if(!owner||owner.typeId!=="minecraft:player"||!attacker||!attacker.isValid||!isHostileEntity(attacker)||attacker.hasTag("gb_owned"))return;
    const now=world.getAbsoluteTime(),until=now+160,ownerId=String(owner.id);
    attacker.setDynamicProperty(focusUntilProperty(ownerId),until);
    attacker.setDynamicProperty(focusManualProperty(ownerId),until);
    for(const unit of ownedUnits(owner)){
      try{
        if(unit.dimension.id!==owner.dimension.id||distance(unit.location,owner.location)>36)continue;
        unit.setDynamicProperty("gravebound:owner_threat_target",String(attacker.id));
        unit.setDynamicProperty("gravebound:owner_threat_until",until);
      }catch{}
    }
  }catch(e){console.warn(`[Gravebound] owner defence alert: ${e}`);}
});
// When the player damages a hostile, issue a brief owner-wide focus mark so even
// Initiate-rank undead assist instead of waiting to be hit themselves.
world.afterEvents.entityHurt.subscribe(event=>{
  try{
    const target=event.hurtEntity,player=resolveDamageSourceEntity(event.damageSource?.damagingEntity,event.damageSource?.damagingProjectile);
    if(!player||player.typeId!=="minecraft:player"||!target||!target.isValid||!isHostileEntity(target)||target.hasTag("gb_owned"))return;
    const now=world.getAbsoluteTime(),ownerId=String(player.id),until=now+120;
    target.setDynamicProperty(focusUntilProperty(ownerId),until);
    target.setDynamicProperty(focusManualProperty(ownerId),until);
  }catch(e){console.warn(`[Gravebound] owner attack assist: ${e}`);}
});

// Any living target deliberately damaged by the player becomes a short-lived legion focus target.
world.afterEvents.entityHurt.subscribe(event=>{
 try{
  const target=event.hurtEntity,player=resolveDamageSourceEntity(event.damageSource?.damagingEntity,event.damageSource?.damagingProjectile);
  if(!player||player.typeId!=="minecraft:player"||!target?.isValid||target.typeId==="minecraft:player"||target.hasTag("gb_owned")||!target.getComponent("minecraft:health"))return;
  const now=world.getAbsoluteTime(),owner=String(player.id),until=now+120;
  target.setDynamicProperty(focusUntilProperty(owner),until);target.setDynamicProperty(focusManualProperty(owner),until);target.addTag("gb_player_marked_prey");
  system.runTimeout(()=>{try{if(target.isValid&&Number(target.getDynamicProperty(focusUntilProperty(owner))||0)<=world.getAbsoluteTime()&&Number(target.getDynamicProperty("gravebound:hunt_prey_until")||0)<=world.getAbsoluteTime())target.removeTag("gb_player_marked_prey");}catch{}},125);
 }catch(e){console.warn(`[Gravebound] player attack focus: ${e}`);}
});
world.afterEvents.entityHurt.subscribe(event=>{
 try{const target=event.hurtEntity,attacker=resolveDamageSourceEntity(event.damageSource?.damagingEntity,event.damageSource?.damagingProjectile);if(target?.isValid&&target.getDynamicProperty("gravebound:hunt_owner")&&attacker?.hasTag?.("gb_hunting_member"))snapshotHuntDrops(target);}catch{}
});
function doctrinePulse(entity,doctrine,rank,scale=1){
  const dim=entity.dimension,pos=entity.location,legendary=rank>=3;
  const foes=hostileNear(entity,doctrine==="soul_sniper"||doctrine==="bone_ballista"?28:doctrine==="harbinger"?22:16);
  const allies=alliesNear(entity,12).filter(a=>a.id!==entity.id);
  const wounded=allies.map(a=>({entity:a,ratio:legionHealthRatio(a)})).filter(x=>x.ratio<0.94).sort((a,b)=>a.ratio-b.ratio)[0];
  const bossFirst=foes.find(t=>t.hasTag("gb_boss")||/wither|ender_dragon|warden|crypt_king|hollow_king|abyssal_colossus|eclipse_abomination/.test(t.typeId));
  const target=bossFirst||foes[0];
  const point=e=>({x:e.location.x,y:e.location.y+0.85,z:e.location.z});
  if(doctrine==="ravager"){
    entity.addEffect("strength",100,{amplifier:legendary?1:0,showParticles:false});
    if(target&&legionHealthRatio(target)<0.55){target.applyDamage(Math.round((legendary?13:8)*scale),{cause:"entityAttack",damagingEntity:entity});target.addEffect("slowness",50,{amplifier:0,showParticles:false});particle(dim,"blood_hex",point(target));}
    particle(dim,"blood_hex",{x:pos.x,y:pos.y+1,z:pos.z});
  }else if(doctrine==="oathbreaker"){
    if(target){entity.addEffect("strength",80,{amplifier:legendary?1:0,showParticles:false});target.applyDamage(Math.round((legendary?15:10)*scale),{cause:"magic",damagingEntity:entity});target.addEffect("weakness",legendary?115:80,{amplifier:legendary?1:0,showParticles:false});target.addEffect("slowness",65,{amplifier:0,showParticles:false});lineFX(dim,{x:pos.x,y:pos.y+1.1,z:pos.z},point(target),12);particle(dim,"bone_splinter",point(target));}
  }else if(doctrine==="bastion"){
    entity.addEffect("resistance",120,{amplifier:legendary?1:0,showParticles:false});
    for(const a of allies){a.addEffect("resistance",legendary?110:80,{amplifier:0,showParticles:false});if(legendary)a.addEffect("absorption",90,{amplifier:0,showParticles:false});}
    ringFX(dim,pos,legendary?5:3.8,20);particle(dim,"bone_shard",{x:pos.x,y:pos.y+1.15,z:pos.z});
  }else if(doctrine==="grave_sentinel"){
    if(wounded){wounded.entity.addEffect("resistance",legendary?130:95,{amplifier:legendary?1:0,showParticles:false});wounded.entity.addEffect("absorption",legendary?115:75,{amplifier:0,showParticles:false});particle(dim,"grave_rune",point(wounded.entity));lineFX(dim,point(entity),point(wounded.entity),8);}
    for(const foe of foes.filter(t=>distance(t.location,pos)<=5.5).slice(0,4)){foe.addEffect("slowness",55,{amplifier:0,showParticles:false});const dx=foe.location.x-pos.x,dz=foe.location.z-pos.z,len=Math.max(0.01,Math.sqrt(dx*dx+dz*dz));try{foe.applyImpulse({x:dx/len*0.09,y:0.025,z:dz/len*0.09});}catch{}}
    ringFX(dim,pos,4.2,18);
  }else if(doctrine==="veil_stalker"){
    if(target){entity.addEffect("speed",legendary?105:80,{amplifier:legendary?2:1,showParticles:false});const dx=target.location.x-pos.x,dz=target.location.z-pos.z,len=Math.max(0.01,Math.sqrt(dx*dx+dz*dz));const side=stableTacticalFlankSide(entity,target);entity.applyImpulse({x:dx/len*0.035+(-dz/len)*0.15*side,y:0.018,z:dz/len*0.035+(dx/len)*0.15*side});if(len<5.5){target.applyDamage(Math.round((legendary?12:8)*scale),{cause:"magic",damagingEntity:entity});target.addEffect("weakness",60,{amplifier:0,showParticles:false});}particle(dim,"wraith_flame",{x:pos.x,y:pos.y+1,z:pos.z});particle(dim,"void_rift",point(target));}
  }else if(doctrine==="riftblade"){
    if(target){const dx=target.location.x-pos.x,dz=target.location.z-pos.z,len=Math.max(0.01,Math.sqrt(dx*dx+dz*dz));const side=stableTacticalFlankSide(entity,target);entity.addEffect("speed",75,{amplifier:legendary?2:1,showParticles:false});entity.applyImpulse({x:dx/len*0.075+(-dz/len)*0.12*side,y:0.025,z:dz/len*0.075+(dx/len)*0.12*side});if(len<9){target.applyDamage(Math.round((legendary?14:9)*scale),{cause:"magic",damagingEntity:entity});target.addEffect("slowness",legendary?90:65,{amplifier:0,showParticles:false});target.addEffect("weakness",55,{amplifier:0,showParticles:false});}lineFX(dim,{x:pos.x,y:pos.y+1,z:pos.z},point(target),10);}
  }else if(doctrine==="soul_sniper"){
    if(target){entity.setDynamicProperty("gravebound:brain_target",target.id);target.applyDamage(Math.round((legendary?17:12)*scale),{cause:"magic",damagingEntity:entity});target.addEffect("weakness",legendary?100:70,{amplifier:0,showParticles:false});target.addEffect("slowness",45,{amplifier:0,showParticles:false});lineFX(dim,{x:pos.x,y:pos.y+1.45,z:pos.z},point(target),14);particle(dim,"soul_arc",point(target));}
  }else if(doctrine==="bone_ballista"){
    const volley=foes.slice(0,legendary?4:3);
    for(let i=0;i<volley.length;i++){const foe=volley[i];foe.applyDamage(Math.round((legendary?10:7)*scale),{cause:"magic",damagingEntity:entity});foe.addEffect("slowness",legendary?85:60,{amplifier:0,showParticles:false});lineFX(dim,{x:pos.x,y:pos.y+1.35,z:pos.z},point(foe),8);particle(dim,"bone_splinter",point(foe));}
  }else if(doctrine==="grave_cantor"){
    if(wounded){wounded.entity.addEffect("regeneration",legendary?150:105,{amplifier:legendary?1:0,showParticles:false});wounded.entity.addEffect("absorption",legendary?130:90,{amplifier:0,showParticles:false});particle(dim,"soul_arc",point(wounded.entity));lineFX(dim,point(entity),point(wounded.entity),9);}
  }else if(doctrine==="soul_shepherd"){
    for(const ally of allies){ally.addEffect("regeneration",legendary?115:85,{amplifier:legendary?1:0,showParticles:false});ally.addEffect("absorption",legendary?105:70,{amplifier:0,showParticles:false});if(legendary)ally.addEffect("resistance",65,{amplifier:0,showParticles:false});}
    particle(dim,"soul_mote",{x:pos.x,y:pos.y+1.5,z:pos.z});particle(dim,"lich_crown",{x:pos.x,y:pos.y+2,z:pos.z});ringFX(dim,pos,legendary?5.2:4.1,22);
  }else if(doctrine==="harbinger"){
    if(target){target.applyDamage(Math.round((legendary?14:9)*scale),{cause:"magic",damagingEntity:entity});target.addEffect("weakness",legendary?120:85,{amplifier:legendary?1:0,showParticles:false});target.addEffect("slowness",legendary?100:70,{amplifier:0,showParticles:false});lineFX(dim,{x:pos.x,y:pos.y+1.15,z:pos.z},point(target),12);particle(dim,"soul_arc",point(target));}
  }else if(doctrine==="plague_oracle"){
    const cluster=foes.filter(t=>distance(t.location,pos)<=8).slice(0,legendary?9:6);
    for(const foe of cluster){foe.applyDamage(Math.round((legendary?7:4)*scale),{cause:"magic",damagingEntity:entity});foe.addEffect("poison",legendary?125:85,{amplifier:legendary?1:0,showParticles:false});foe.addEffect("slowness",legendary?105:70,{amplifier:0,showParticles:false});particle(dim,"necrotic_ash",point(foe));}
    if(cluster.length){ringFX(dim,pos,legendary?6:4.8,22);particle(dim,"blood_hex",{x:pos.x,y:pos.y+1,z:pos.z});}
  }
}
function abilityPulse(entity,ownerProfile){
  const now=world.getAbsoluteTime();const next=Number(entity.getDynamicProperty("gravebound:ability_next")||0);if(now<next)return;
  const id=entity.typeId.split(":").pop();const rank=Number(entity.getDynamicProperty("gravebound:rank")||0);const resonance=String(entity.getDynamicProperty("gravebound:resonance")||"");
  const resonanceScale=resonance==="feral"?1.16:resonance==="arcanist"?1.08:resonance==="sovereign"?1.28:1;
  const doctrine=String(entity.getDynamicProperty("gravebound:ascension_path")||"");
  const doctrineScale={ravager:1.24,oathbreaker:1.15,riftblade:1.10,soul_sniper:1.14,bone_ballista:1.08,harbinger:1.12,plague_oracle:1.06}[doctrine]||1;
  const scale=(rank>=3?1.35:rank>=2?1.16:1)*resonanceScale*doctrineScale;const cadence=(rank>=2?90:125)*(resonance==="feral"?0.86:1);
  entity.setDynamicProperty("gravebound:ability_next",now+Math.max(55,Math.floor(cadence)));
  try{
    if(rank>=2&&doctrine)doctrinePulse(entity,doctrine,rank,resonanceScale);
    const lineage=String(entity.getDynamicProperty("gravebound:lineage")||"raw");
    const lineageParticle=LINEAGE_FX[lineage];
    if(lineageParticle)particle(entity.dimension,lineageParticle,{x:entity.location.x,y:entity.location.y+0.85,z:entity.location.z});
    if(resonance==="bastion"){
      for(const ally of alliesNear(entity,7)){ally.addEffect("resistance",85,{amplifier:1,showParticles:false});}
      particle(entity.dimension,"bone_shard",{x:entity.location.x,y:entity.location.y+1.2,z:entity.location.z});
    }else if(resonance==="arcanist"){
      for(const ally of alliesNear(entity,8)){ally.addEffect("regeneration",65,{amplifier:0,showParticles:false});}
      particle(entity.dimension,"soul_arc",{x:entity.location.x,y:entity.location.y+1.2,z:entity.location.z});
    }else if(resonance==="sovereign"){
      for(const ally of alliesNear(entity,10)){ally.addEffect("strength",75,{amplifier:0,showParticles:false});ally.addEffect("resistance",75,{amplifier:0,showParticles:false});}
      particle(entity.dimension,"void_rift",{x:entity.location.x,y:entity.location.y+1.2,z:entity.location.z});
    }
    if(id==="void_revenant"){
      const riftNext=Number(entity.getDynamicProperty("gravebound:void_rift_next")||0);
      if(now>=riftNext){
        entity.setDynamicProperty("gravebound:void_rift_next",now+(rank>=3?190:rank>=2?225:270));
        const radius=rank>=3?18:rank>=2?15:12;
        const foes=hostileNear(entity,radius).slice(0,rank>=3?4:rank>=2?3:2);
        if(foes.length){
          const focus=foes[0],dim=entity.dimension,origin={x:entity.location.x,y:entity.location.y+1,z:entity.location.z};
          const centre={x:(entity.location.x+focus.location.x)*0.5,y:(entity.location.y+focus.location.y)*0.5+0.8,z:(entity.location.z+focus.location.z)*0.5};
          const allies=alliesNear(entity,rank>=3?15:12).filter(a=>a.id!==entity.id&&a.dimension.id===dim.id).sort((a,b)=>distance(a.location,entity.location)-distance(b.location,entity.location));
          const limit=Math.min(allies.length,rank>=3?4:rank>=2?3:2);let moved=0;
          particle(dim,"void_rift",origin);particle(dim,"void_collapse",centre);ringFX(dim,entity.location,2.2,18);ringFX(dim,centre,rank>=3?5:3.8,24);lineFX(dim,origin,centre,18);
          for(let i=0;i<limit;i++){
            const ally=allies[i];let landing=null;
            for(let attempt=0;attempt<8&&!landing;attempt++){
              const angle=(Math.PI*2*(i+attempt*0.5)/Math.max(3,limit))+(rank>=2?0.35:0);
              const r=rank>=3?4.2:3.6;
              landing=findLegionNavigationPoint(dim,focus.location.x+Math.cos(angle)*r,focus.location.z+Math.sin(angle)*r,focus.location.y,ally);
            }
            if(landing){try{particle(dim,"void_rift",{x:ally.location.x,y:ally.location.y+0.8,z:ally.location.z});ally.teleport(landing,{checkForBlocks:true});particle(dim,"void_collapse",{x:landing.x,y:landing.y+0.8,z:landing.z});ally.addEffect("speed",rank>=3?65:45,{amplifier:rank>=2?1:0,showParticles:false});moved++;}catch{}}
          }
          for(const foe of foes){
            try{const dx=centre.x-foe.location.x,dz=centre.z-foe.location.z,len=Math.max(0.01,Math.hypot(dx,dz));foe.applyImpulse({x:dx/len*(rank>=3?0.34:0.24),y:0.06,z:dz/len*(rank>=3?0.34:0.24)});foe.addEffect("slowness",rank>=3?80:55,{amplifier:rank>=2?1:0,showParticles:false});foe.addEffect("weakness",rank>=3?65:40,{amplifier:0,showParticles:false});if(rank>=3)foe.applyDamage(4,{cause:"magic",damagingEntity:entity});particle(dim,"void_collapse",{x:foe.location.x,y:foe.location.y+0.8,z:foe.location.z});}catch{}
          }
          particle(dim,"eclipse_legendary_rift",{x:centre.x,y:centre.y+0.3,z:centre.z});soundFX(dim,"spell_impact",centre,rank>=3?0.9:0.65,0.55);
          entity.setDynamicProperty("gravebound:void_rift_last_moved",moved);
        }else{particle(entity.dimension,"void_rift",{x:entity.location.x,y:entity.location.y+1,z:entity.location.z});}
      }
    }else if(id==="soul_devourer"){
      const feastNext=Number(entity.getDynamicProperty("gravebound:soul_feast_next")||0);
      if(now>=feastNext){
        entity.setDynamicProperty("gravebound:soul_feast_next",now+(rank>=3?190:rank>=2?220:250));
        const dim=entity.dimension,radius=rank>=3?11:rank>=2?9:7;
        const prey=hostileNear(entity,radius).filter(t=>t.getComponent("minecraft:health"))
          .sort((a,b)=>legionHealthRatio(a)-legionHealthRatio(b)).slice(0,rank>=3?5:rank>=2?4:3);
        const point={x:entity.location.x,y:entity.location.y+1.1,z:entity.location.z};
        let stolen=0,feeds=0;
        if(prey.length){
          particle(dim,"soul_burst",point);particle(dim,"soul_mote",{x:point.x,y:point.y+0.45,z:point.z});
          for(const foe of prey){
            try{
              if(!foe.getComponent("minecraft:health"))continue;
              const amount=rank>=3?14:rank>=2?11:8;
              const applied=foe.applyDamage(amount,{cause:"magic",damagingEntity:entity});
              if(!applied)continue;
              stolen+=amount;feeds++;
              foe.addEffect("weakness",rank>=3?90:65,{amplifier:0,showParticles:false});
              particle(dim,"soul_arc",{x:foe.location.x,y:foe.location.y+0.8,z:foe.location.z});
              lineFX(dim,{x:foe.location.x,y:foe.location.y+0.8,z:foe.location.z},point,8);
            }catch{}
          }
        }
        const reserve=Math.min(100,Math.max(0,Number(entity.getDynamicProperty("gravebound:soul_feast_reserve")||0))+stolen);
        entity.setDynamicProperty("gravebound:soul_feast_reserve",reserve);
        const threshold=rank>=2?28:36;
        if(reserve>=threshold){
          entity.setDynamicProperty("gravebound:soul_feast_reserve",0);
          const pulseDamage=Math.min(rank>=3?16:rank>=2?13:10,Math.max(4,Math.floor(reserve*0.18)));
          try{
            const hp=entity.getComponent("minecraft:health");
            if(hp)hp.setCurrentValue(Math.min(hp.effectiveMax,hp.currentValue+Math.max(4,Math.floor(reserve*0.62))));
          }catch{}
          const pulseTargets=hostileNear(entity,rank>=3?10:8).slice(0,rank>=3?8:rank>=2?6:4);
          for(const foe of pulseTargets){
            try{
              foe.applyDamage(pulseDamage,{cause:"magic",damagingEntity:entity});
              foe.addEffect("slowness",rank>=3?75:50,{amplifier:0,showParticles:false});
              particle(dim,"soul_burst",{x:foe.location.x,y:foe.location.y+0.8,z:foe.location.z});
            }catch{}
          }
          const allies=alliesNear(entity,rank>=3?13:10).filter(a=>a.id!==entity.id);
          for(const ally of allies){
            try{
              ally.addEffect("regeneration",rank>=3?140:95,{amplifier:rank>=3?1:0,showParticles:false});
              ally.addEffect("strength",rank>=3?120:80,{amplifier:rank>=2?1:0,showParticles:false});
              if(rank>=3)ally.addEffect("absorption",120,{amplifier:0,showParticles:false});
            }catch{}
          }
          entity.addEffect("regeneration",rank>=3?120:85,{amplifier:rank>=3?1:0,showParticles:false});
          particle(dim,"soul_burst",{x:entity.location.x,y:entity.location.y+1.3,z:entity.location.z});
          particle(dim,"soul_arc",{x:entity.location.x,y:entity.location.y+1.8,z:entity.location.z});
          ringFX(dim,entity.location,rank>=3?5.2:4.1,rank>=3?26:20);
          soundFX(dim,"spell_impact",entity.location,rank>=3?0.95:0.7,rank>=3?0.45:0.6);
          entity.setDynamicProperty("gravebound:soul_feast_last_targets",feeds);
          entity.setDynamicProperty("gravebound:soul_feast_last_stolen",reserve);
        }else if(reserve>0){
          particle(dim,"soul_mote",{x:entity.location.x,y:entity.location.y+1.5,z:entity.location.z});
        }
      }
    }else if(id==="ashen_revenant"){
      const radius=rank>=3?8.5:rank>=2?7:5.8;
      const allies=alliesNear(entity,radius);
      const foes=hostileNear(entity,radius).slice(0,rank>=3?8:rank>=2?6:4);
      const duration=rank>=3?125:rank>=2?105:85;
      entity.addEffect("resistance",duration,{amplifier:rank>=3?2:1,showParticles:false});
      for(const ally of allies){ally.addEffect("resistance",duration,{amplifier:rank>=3?1:0,showParticles:false});if(rank>=3)ally.addEffect("absorption",90,{amplifier:0,showParticles:false});}
      for(const foe of foes){foe.addEffect("slowness",rank>=3?85:60,{amplifier:rank>=2?1:0,showParticles:false});foe.addEffect("weakness",rank>=3?75:50,{amplifier:0,showParticles:false});foe.applyDamage(rank>=3?5:rank>=2?3:2,{cause:"magic",damagingEntity:entity});try{foe.setOnFire(2,true);}catch{}particle(entity.dimension,"necrotic_ash",{x:foe.location.x,y:foe.location.y+0.8,z:foe.location.z});}
      ringFX(entity.dimension,entity.location,radius*0.72,rank>=3?24:18);
      particle(entity.dimension,"bone_ward",{x:entity.location.x,y:entity.location.y+1.1,z:entity.location.z});
      particle(entity.dimension,"grave_rune",{x:entity.location.x,y:entity.location.y+0.2,z:entity.location.z});
      if(rank>=2)particle(entity.dimension,"necrotic_ash",{x:entity.location.x,y:entity.location.y+1.5,z:entity.location.z});
    }else if(id==="skeletal_thrall"){
      if(rank>=2){for(const a of alliesNear(entity,5)){a.addEffect("speed",70,{amplifier:1,showParticles:false});a.addEffect("strength",70,{amplifier:0,showParticles:false});}particle(entity.dimension,"soul_mote",{x:entity.location.x,y:entity.location.y+1,z:entity.location.z});}
    }else if(id==="bone_archer"){
      const targets=hostileNear(entity,24);const t=targets[0];
      if(t){const amount=Math.round((rank>=2?12:8)*scale);t.applyDamage(amount,{cause:"magic",damagingEntity:entity});t.addEffect("slowness",55,{amplifier:0,showParticles:false});lineFX(entity.dimension,{x:entity.location.x,y:entity.location.y+1.5,z:entity.location.z},{x:t.location.x,y:t.location.y+0.8,z:t.location.z},8);particle(entity.dimension,"bone_shard",{x:t.location.x,y:t.location.y+0.9,z:t.location.z});particle(entity.dimension,"bone_splinter",{x:t.location.x,y:t.location.y+0.9,z:t.location.z});soundFX(entity.dimension,"spell_impact",t.location,0.45,1.35);}
    }else if(id==="grave_knight"){
      const targets=hostileNear(entity,4.4);if(targets.length){ringFX(entity.dimension,entity.location,3.1,10);for(const t of targets.slice(0,6)){t.applyDamage(Math.round(10*scale),{cause:"entityAttack",damagingEntity:entity});t.addEffect("slowness",45,{amplifier:0,showParticles:false});particle(entity.dimension,"bone_shard",{x:t.location.x,y:t.location.y+0.7,z:t.location.z});}particle(entity.dimension,"blood_hex",{x:entity.location.x,y:entity.location.y+1,z:entity.location.z});}
    }else if(id==="wraith"){
      entity.addEffect("speed",70,{amplifier:rank>=2?2:1,showParticles:false});particle(entity.dimension,"wraith_flame",{x:entity.location.x,y:entity.location.y+1,z:entity.location.z});
      if(rank>=2){const t=hostileNear(entity,5)[0];if(t){t.applyDamage(Math.round(9*scale),{cause:"magic",damagingEntity:entity});t.addEffect("weakness",45,{amplifier:0,showParticles:false});}}
    }else if(id==="crypt_guardian"){
      for(const a of alliesNear(entity,8)){a.addEffect("resistance",85,{amplifier:rank>=3?1:0,showParticles:false});}
      entity.addEffect("resistance",100,{amplifier:1,showParticles:false});if(rank>=2)ringFX(entity.dimension,entity.location,3.4,12);
    }else if(id==="death_knight"){
      const targets=hostileNear(entity,5.2);if(targets.length){ringFX(entity.dimension,entity.location,3.7,12);for(const t of targets.slice(0,7)){t.applyDamage(Math.round(15*scale),{cause:"magic",damagingEntity:entity});t.addEffect("weakness",65,{amplifier:0,showParticles:false});particle(entity.dimension,"blood_hex",{x:t.location.x,y:t.location.y+0.8,z:t.location.z});}entity.addEffect("regeneration",65,{amplifier:rank>=3?1:0,showParticles:false});soundFX(entity.dimension,"spell_impact",entity.location,0.5,0.7);}
    }else if(id==="soul_colossus"){
      const targets=hostileNear(entity,6.5);if(targets.length){ringFX(entity.dimension,entity.location,4.8,16);for(const t of targets.slice(0,9)){t.applyDamage(Math.round(18*scale),{cause:"magic",damagingEntity:entity});t.addEffect("slowness",70,{amplifier:1,showParticles:false});}particle(entity.dimension,"wraith_flame",{x:entity.location.x,y:entity.location.y+0.5,z:entity.location.z});}
    }else if(id==="eclipse_abomination"){
      const targets=hostileNear(entity,6.8);if(targets.length){ringFX(entity.dimension,entity.location,5.3,16);burstFX(entity.dimension,entity.location,3);for(const t of targets.slice(0,10)){t.applyDamage(Math.round(14*scale),{cause:"magic",damagingEntity:entity});t.addEffect("poison",80,{amplifier:rank>=3?1:0,showParticles:false});}}
    }else if(id==="grave_seraph"){
      for(const a of alliesNear(entity,10)){a.addEffect("regeneration",90,{amplifier:rank>=3?1:0,showParticles:false});a.addEffect("resistance",65,{amplifier:0,showParticles:false});}
      particle(entity.dimension,"soul_mote",{x:entity.location.x,y:entity.location.y+2,z:entity.location.z});particle(entity.dimension,"lich_crown",{x:entity.location.x,y:entity.location.y+2.3,z:entity.location.z});if(rank>=2)ringFX(entity.dimension,entity.location,4,12);
    }
    if(rank<2)missingSpeciesPulse(entity,id,rank,scale);
    if(rank>=2)ascendedSpeciesPulse(entity,id,rank,scale);
    const imprint=JSON.parse(entity.getDynamicProperty("gravebound:imprint")||"{}");
    mutationPulse(entity,imprint.mutations||[],rank,scale);
  }catch(e){console.warn(`[Gravebound] ability pulse ${id}: ${e}`);}
}
function ascendedSpeciesPulse(entity,id,rank,scale){
  const legendary=rank>=3;const dim=entity.dimension;const pos=entity.location;
  if(id==="skeletal_thrall"){
    const allies=alliesNear(entity,legendary?7:5);
    for(const a of allies){a.addEffect("strength",90,{amplifier:legendary?1:0,showParticles:false});a.addEffect("speed",90,{amplifier:0,showParticles:false});if(legendary)a.addEffect("resistance",90,{amplifier:0,showParticles:false});}
    particle(dim,"soul_mote",{x:pos.x,y:pos.y+1,z:pos.z});if(legendary)ringFX(dim,pos,4.2,16);
  }else if(id==="bone_archer"){
    const targets=hostileNear(entity,legendary?29:24).slice(0,legendary?3:2);
    for(const t of targets){t.applyDamage(Math.round((legendary?8:5)*scale),{cause:"magic",damagingEntity:entity});t.addEffect("weakness",legendary?90:60,{amplifier:0,showParticles:false});lineFX(dim,{x:pos.x,y:pos.y+1.5,z:pos.z},{x:t.location.x,y:t.location.y+0.8,z:t.location.z},10);particle(dim,legendary?"soul_arc":"bone_splinter",{x:t.location.x,y:t.location.y+0.9,z:t.location.z});}
  }else if(id==="grave_knight"){
    const targets=hostileNear(entity,legendary?6:5).slice(0,legendary?8:6);
    if(targets.length){ringFX(dim,pos,legendary?5.1:4.1,legendary?18:14);for(const t of targets){t.applyDamage(Math.round((legendary?8:5)*scale),{cause:"entityAttack",damagingEntity:entity});t.addEffect("slowness",legendary?95:65,{amplifier:legendary?1:0,showParticles:false});}particle(dim,"blood_hex",{x:pos.x,y:pos.y+1,z:pos.z});if(legendary)entity.addEffect("regeneration",100,{amplifier:1,showParticles:false});}
  }else if(id==="wraith"){
    entity.addEffect("speed",100,{amplifier:legendary?3:2,showParticles:false});
    const targets=hostileNear(entity,legendary?7:5).slice(0,legendary?4:2);for(const t of targets){t.applyDamage(Math.round((legendary?10:6)*scale),{cause:"magic",damagingEntity:entity});t.addEffect("weakness",70,{amplifier:0,showParticles:false});particle(dim,"wraith_flame",{x:t.location.x,y:t.location.y+0.8,z:t.location.z});}
    particle(dim,legendary?"void_rift":"wraith_flame",{x:pos.x,y:pos.y+1,z:pos.z});
  }else if(id==="crypt_guardian"){
    const allies=alliesNear(entity,legendary?11:8);for(const a of allies){a.addEffect("resistance",legendary?120:90,{amplifier:legendary?2:1,showParticles:false});if(legendary)a.addEffect("absorption",100,{amplifier:1,showParticles:false});}
    entity.addEffect("resistance",120,{amplifier:2,showParticles:false});particle(dim,"bone_shard",{x:pos.x,y:pos.y+1,z:pos.z});ringFX(dim,pos,legendary?5:3.7,legendary?18:12);
  }else if(id==="death_knight"){
    const targets=hostileNear(entity,legendary?7:5.8).sort((a,b)=>hostileFocusPriority(String(entity.getDynamicProperty("gravebound:owner")||""),b,world.getAbsoluteTime())-hostileFocusPriority(String(entity.getDynamicProperty("gravebound:owner")||""),a,world.getAbsoluteTime())||((a.getComponent("minecraft:health")?.currentValue??999)-(b.getComponent("minecraft:health")?.currentValue??999))).slice(0,legendary?4:2);
    for(const t of targets){t.applyDamage(Math.round((legendary?14:9)*scale),{cause:"magic",damagingEntity:entity});t.addEffect("weakness",90,{amplifier:legendary?1:0,showParticles:false});particle(dim,"blood_hex",{x:t.location.x,y:t.location.y+0.8,z:t.location.z});}
    if(legendary)entity.addEffect("regeneration",120,{amplifier:1,showParticles:false});
  }else if(id==="soul_colossus"){
    const targets=hostileNear(entity,legendary?9:7).slice(0,legendary?12:9);if(targets.length){ringFX(dim,pos,legendary?7:5.2,legendary?24:17);burstFX(dim,{x:pos.x,y:pos.y+0.4,z:pos.z},legendary?4:3);for(const t of targets){t.applyDamage(Math.round((legendary?12:8)*scale),{cause:"magic",damagingEntity:entity});t.addEffect("slowness",100,{amplifier:1,showParticles:false});if(legendary)t.addEffect("weakness",90,{amplifier:0,showParticles:false});}particle(dim,"void_rift",{x:pos.x,y:pos.y+0.5,z:pos.z});}
  }else if(id==="eclipse_abomination"){
    const targets=hostileNear(entity,legendary?9:7).slice(0,legendary?12:9);if(targets.length){ringFX(dim,pos,legendary?6.2:4.8,20);for(const t of targets){t.applyDamage(Math.round((legendary?11:7)*scale),{cause:"magic",damagingEntity:entity});t.addEffect("poison",legendary?130:95,{amplifier:legendary?1:0,showParticles:false});t.addEffect("weakness",80,{amplifier:0,showParticles:false});}particle(dim,"abyssal_eye",{x:pos.x,y:pos.y+1,z:pos.z});particle(dim,"blood_hex",{x:pos.x,y:pos.y+1.4,z:pos.z});}
  }else if(id==="grave_seraph"){
    const allies=alliesNear(entity,legendary?13:10);for(const a of allies){a.addEffect("regeneration",legendary?140:100,{amplifier:legendary?2:1,showParticles:false});a.addEffect("resistance",100,{amplifier:legendary?1:0,showParticles:false});if(legendary)a.addEffect("absorption",100,{amplifier:1,showParticles:false});}
    const foes=hostileNear(entity,legendary?8:6);for(const t of foes.slice(0,legendary?8:5)){t.applyDamage(Math.round((legendary?8:5)*scale),{cause:"magic",damagingEntity:entity});t.addEffect("weakness",75,{amplifier:0,showParticles:false});}
    particle(dim,"lich_crown",{x:pos.x,y:pos.y+2.3,z:pos.z});if(legendary)ringFX(dim,pos,5.5,20);
  }
  ascendedMissingSpeciesPulse(entity,id,rank,scale);
}

function missingSpeciesPulse(entity,id,rank,scale){
  const dim=entity.dimension,pos=entity.location;
  if(id==="crypt_stalker"){
    const t=hostileNear(entity,6.2)[0];
    if(t){entity.addEffect("speed",55,{amplifier:0,showParticles:false});t.applyDamage(Math.round(6*scale),{cause:"entityAttack",damagingEntity:entity});t.addEffect("poison",45,{amplifier:0,showParticles:false});t.addEffect("slowness",35,{amplifier:0,showParticles:false});particle(dim,"bone_splinter",{x:t.location.x,y:t.location.y+0.8,z:t.location.z});}
  }else if(id==="soul_devourer"){
    const foes=hostileNear(entity,11).slice(0,2);
    for(const t of foes){t.applyDamage(Math.round(5*scale),{cause:"magic",damagingEntity:entity});t.addEffect("weakness",55,{amplifier:0,showParticles:false});lineFX(dim,{x:pos.x,y:pos.y+1,z:pos.z},{x:t.location.x,y:t.location.y+0.8,z:t.location.z},8);particle(dim,"soul_arc",{x:t.location.x,y:t.location.y+0.8,z:t.location.z});}
    if(foes.length){entity.addEffect("regeneration",80,{amplifier:0,showParticles:false});for(const a of alliesNear(entity,6))a.addEffect("regeneration",60,{amplifier:0,showParticles:false});}
  }else if(id==="void_revenant"){
    const t=hostileNear(entity,17)[0];
    if(t){t.applyDamage(Math.round(7*scale),{cause:"magic",damagingEntity:entity});t.addEffect("weakness",65,{amplifier:0,showParticles:false});t.addEffect("slowness",50,{amplifier:0,showParticles:false});lineFX(dim,{x:pos.x,y:pos.y+1.1,z:pos.z},{x:t.location.x,y:t.location.y+0.8,z:t.location.z},10);particle(dim,"void_rift",{x:t.location.x,y:t.location.y+0.8,z:t.location.z});}
  }else if(id==="ashen_revenant"){
    const foes=hostileNear(entity,5).slice(0,4);if(foes.length){ringFX(dim,pos,3.5,14);for(const t of foes){t.applyDamage(Math.round(5*scale),{cause:"magic",damagingEntity:entity});t.addEffect("poison",65,{amplifier:0,showParticles:false});t.addEffect("slowness",55,{amplifier:0,showParticles:false});particle(dim,"necrotic_ash",{x:t.location.x,y:t.location.y+0.8,z:t.location.z});}}
  }else if(id==="crypt_king"){
    const foes=hostileNear(entity,5.8).slice(0,6);if(foes.length){ringFX(dim,pos,4.4,18);for(const t of foes){t.applyDamage(Math.round(8*scale),{cause:"entityAttack",damagingEntity:entity});t.addEffect("weakness",65,{amplifier:0,showParticles:false});particle(dim,"bone_shard",{x:t.location.x,y:t.location.y+0.8,z:t.location.z});}entity.addEffect("resistance",65,{amplifier:0,showParticles:false});}
  }else if(id==="hollow_king"){
    const target=hostileNear(entity,20)[0];
    if(target){const mark={x:target.location.x,y:target.location.y,z:target.location.z},radius=2.8;ringFX(dim,mark,radius,18);particle(dim,"abyssal_eye",{x:mark.x,y:mark.y+0.9,z:mark.z});soundFX(dim,"spell_cast",mark,0.55,0.62);system.runTimeout(()=>{try{if(!entity.isValid)return;const victims=dim.getEntities({location:mark,maxDistance:radius}).filter(t=>t.id!==entity.id&&!t.hasTag("gb_owned")&&isHostileEntity(t));for(const t of victims.slice(0,4)){t.applyDamage(Math.round(7*scale),{cause:"magic",damagingEntity:entity});t.addEffect("slowness",65,{amplifier:0,showParticles:false});particle(dim,"void_rift",{x:t.location.x,y:t.location.y+0.8,z:t.location.z});}}catch(e){console.warn(`[Gravebound] Hollow King rift: ${e}`);}},18);}
  }else if(id==="abyssal_colossus"){
    const foes=hostileNear(entity,7.2).slice(0,8);if(foes.length){ringFX(dim,pos,6,22);particle(dim,"abyssal_eye",{x:pos.x,y:pos.y+1.1,z:pos.z});for(const t of foes){t.applyDamage(Math.round(9*scale),{cause:"magic",damagingEntity:entity});t.addEffect("slowness",75,{amplifier:0,showParticles:false});t.addEffect("weakness",50,{amplifier:0,showParticles:false});}burstFX(dim,{x:pos.x,y:pos.y+0.35,z:pos.z},3);}
  }else if(id==="dread_cavalier"){
    const foes=hostileNear(entity,8).slice(0,4);if(foes.length){entity.addEffect("speed",50,{amplifier:1,showParticles:false});ringFX(dim,pos,3.2,14);for(const t of foes){t.applyDamage(Math.round(8*scale),{cause:"entityAttack",damagingEntity:entity});t.addEffect("slowness",55,{amplifier:0,showParticles:false});particle(dim,"soul_lance",{x:t.location.x,y:t.location.y+0.9,z:t.location.z});}}
  }else if(id==="grave_lancer"){
    const t=hostileNear(entity,15)[0];if(t){entity.addEffect("speed",65,{amplifier:2,showParticles:false});t.applyDamage(Math.round(9*scale),{cause:"entityAttack",damagingEntity:entity});t.addEffect("slowness",60,{amplifier:0,showParticles:false});lineFX(dim,{x:pos.x,y:pos.y+1.5,z:pos.z},{x:t.location.x,y:t.location.y+0.9,z:t.location.z},10);particle(dim,"soul_lance",{x:t.location.x,y:t.location.y+1,z:t.location.z});}
  }else if(id==="grave_arcanist"){
    const foes=hostileNear(entity,22).slice(0,2);for(const t of foes){t.applyDamage(Math.round(6*scale),{cause:"magic",damagingEntity:entity});t.addEffect("weakness",65,{amplifier:0,showParticles:false});lineFX(dim,{x:pos.x,y:pos.y+2,z:pos.z},{x:t.location.x,y:t.location.y+0.8,z:t.location.z},9);particle(dim,"soul_arc",{x:t.location.x,y:t.location.y+0.9,z:t.location.z});}
  }else if(id==="soulweaver"){
    for(const a of alliesNear(entity,10)){a.addEffect("regeneration",85,{amplifier:0,showParticles:false});a.addEffect("resistance",55,{amplifier:0,showParticles:false});}particle(dim,"soul_mote",{x:pos.x,y:pos.y+2,z:pos.z});ringFX(dim,pos,3.4,14);
  }else if(id==="soul_reaver"){
    const prey=hostileNear(entity,12).sort((a,b)=>legionHealthRatio(a)-legionHealthRatio(b))[0];if(prey){entity.addEffect("speed",70,{amplifier:1,showParticles:false});prey.applyDamage(Math.round(11*scale),{cause:"entityAttack",damagingEntity:entity});prey.addEffect("weakness",70,{amplifier:0,showParticles:false});entity.addEffect("regeneration",60,{amplifier:0,showParticles:false});lineFX(dim,{x:pos.x,y:pos.y+1.8,z:pos.z},{x:prey.location.x,y:prey.location.y+0.8,z:prey.location.z},11);particle(dim,"void_rift",{x:prey.location.x,y:prey.location.y+0.8,z:prey.location.z});}
  }else if(id==="crypt_chariot"){
    const foes=hostileNear(entity,22).slice(0,6);if(foes.length){ringFX(dim,pos,4.5,18);for(const t of foes){t.applyDamage(Math.round(10*scale),{cause:"magic",damagingEntity:entity});t.addEffect("slowness",90,{amplifier:0,showParticles:false});particle(dim,"bone_shard",{x:t.location.x,y:t.location.y+0.8,z:t.location.z});}particle(dim,"soul_arc",{x:pos.x,y:pos.y+2.6,z:pos.z});}
  }else if(id==="plague_hierophant"){
    const foes=hostileNear(entity,13).slice(0,5);for(const t of foes){t.applyDamage(Math.round(4*scale),{cause:"magic",damagingEntity:entity});t.addEffect("poison",95,{amplifier:0,showParticles:false});t.addEffect("weakness",80,{amplifier:0,showParticles:false});t.addEffect("slowness",55,{amplifier:0,showParticles:false});particle(dim,"necrotic_ash",{x:t.location.x,y:t.location.y+0.8,z:t.location.z});}if(foes.length){ringFX(dim,pos,4.2,18);particle(dim,"grave_rune",{x:pos.x,y:pos.y+2,z:pos.z});}
  }else if(id==="archlich"){
    const foes=hostileNear(entity,25).slice(0,4);for(const t of foes){t.applyDamage(Math.round(13*scale),{cause:"magic",damagingEntity:entity});t.addEffect("weakness",100,{amplifier:0,showParticles:false});t.addEffect("slowness",75,{amplifier:0,showParticles:false});lineFX(dim,{x:pos.x,y:pos.y+2.7,z:pos.z},{x:t.location.x,y:t.location.y+0.9,z:t.location.z},14);particle(dim,"void_rift",{x:t.location.x,y:t.location.y+0.9,z:t.location.z});}entity.addEffect("resistance",70,{amplifier:0,showParticles:false});particle(dim,"lich_crown",{x:pos.x,y:pos.y+3,z:pos.z});
  }
}

function ascendedMissingSpeciesPulse(entity,id,rank,scale){
  const legendary=rank>=3,dim=entity.dimension,pos=entity.location;
  if(id==="grave_arcanist"){const foes=hostileNear(entity,legendary?28:22).slice(0,legendary?5:3);for(const t of foes){t.applyDamage(Math.round((legendary?15:11)*scale),{cause:"magic",damagingEntity:entity});t.addEffect("weakness",legendary?140:100,{amplifier:1,showParticles:false});lineFX(dim,{x:pos.x,y:pos.y+2,z:pos.z},{x:t.location.x,y:t.location.y+0.8,z:t.location.z},12);particle(dim,"void_rift",{x:t.location.x,y:t.location.y+0.8,z:t.location.z});}}
  else if(id==="soulweaver"){for(const a of alliesNear(entity,legendary?16:13)){a.addEffect("regeneration",legendary?180:130,{amplifier:legendary?2:1,showParticles:false});a.addEffect("resistance",legendary?130:100,{amplifier:1,showParticles:false});a.addEffect("absorption",legendary?120:85,{amplifier:1,showParticles:false});}particle(dim,"lich_crown",{x:pos.x,y:pos.y+2.6,z:pos.z});ringFX(dim,pos,legendary?7:5.5,22);}
  else if(id==="dread_cavalier"){entity.addEffect("speed",100,{amplifier:legendary?3:2,showParticles:false});for(const t of hostileNear(entity,legendary?12:10).slice(0,legendary?8:6)){t.applyDamage(Math.round((legendary?18:14)*scale),{cause:"entityAttack",damagingEntity:entity});t.addEffect("slowness",120,{amplifier:1,showParticles:false});particle(dim,"soul_lance",{x:t.location.x,y:t.location.y+1,z:t.location.z});}}
  else if(id==="grave_lancer"){entity.addEffect("speed",120,{amplifier:legendary?4:3,showParticles:false});for(const t of hostileNear(entity,legendary?24:20).slice(0,legendary?4:2)){t.applyDamage(Math.round((legendary?20:16)*scale),{cause:"entityAttack",damagingEntity:entity});t.addEffect("slowness",130,{amplifier:2,showParticles:false});lineFX(dim,{x:pos.x,y:pos.y+1.5,z:pos.z},{x:t.location.x,y:t.location.y+1,z:t.location.z},14);}}
  else if(id==="soul_reaver"){entity.addEffect("speed",120,{amplifier:legendary?3:2,showParticles:false});const prey=hostileNear(entity,legendary?18:14).sort((a,b)=>legionHealthRatio(a)-legionHealthRatio(b))[0];if(prey){prey.applyDamage(Math.round((legendary?22:17)*scale),{cause:"entityAttack",damagingEntity:entity});prey.addEffect("weakness",140,{amplifier:1,showParticles:false});entity.addEffect("regeneration",100,{amplifier:1,showParticles:false});particle(dim,"void_rift",{x:prey.location.x,y:prey.location.y+1,z:prey.location.z});}}
  else if(id==="crypt_chariot"){const foes=hostileNear(entity,legendary?28:23).slice(0,legendary?10:7);if(foes.length){ringFX(dim,pos,legendary?7:5.5,24);for(const t of foes){t.applyDamage(Math.round((legendary?18:14)*scale),{cause:"magic",damagingEntity:entity});t.addEffect("slowness",140,{amplifier:1,showParticles:false});t.addEffect("weakness",100,{amplifier:0,showParticles:false});particle(dim,"bone_shard",{x:t.location.x,y:t.location.y+1,z:t.location.z});}burstFX(dim,{x:pos.x,y:pos.y+1,z:pos.z},legendary?5:3.5);}}
  else if(id==="plague_hierophant"){const foes=hostileNear(entity,legendary?17:14).slice(0,legendary?8:6);for(const t of foes){t.applyDamage(Math.round((legendary?10:7)*scale),{cause:"magic",damagingEntity:entity});t.addEffect("poison",legendary?190:145,{amplifier:legendary?1:0,showParticles:false});t.addEffect("weakness",150,{amplifier:1,showParticles:false});t.addEffect("slowness",110,{amplifier:1,showParticles:false});particle(dim,"necrotic_ash",{x:t.location.x,y:t.location.y+1,z:t.location.z});}if(foes.length){ringFX(dim,pos,legendary?6.5:5,22);particle(dim,"grave_rune",{x:pos.x,y:pos.y+2.4,z:pos.z});}}
  else if(id==="archlich"){const foes=hostileNear(entity,legendary?32:27).slice(0,legendary?8:5);for(const t of foes){t.applyDamage(Math.round((legendary?23:17)*scale),{cause:"magic",damagingEntity:entity});t.addEffect("weakness",legendary?160:125,{amplifier:1,showParticles:false});t.addEffect("slowness",legendary?130:95,{amplifier:1,showParticles:false});lineFX(dim,{x:pos.x,y:pos.y+3,z:pos.z},{x:t.location.x,y:t.location.y+0.9,z:t.location.z},16);particle(dim,"void_rift",{x:t.location.x,y:t.location.y+1,z:t.location.z});}for(const a of alliesNear(entity,legendary?14:10))a.addEffect("resistance",legendary?130:90,{amplifier:0,showParticles:false});particle(dim,"lich_crown",{x:pos.x,y:pos.y+3.3,z:pos.z});ringFX(dim,pos,legendary?7:5.5,24);}
  if(id==="crypt_stalker"){
    const foes=hostileNear(entity,legendary?9:7).slice(0,legendary?5:3);entity.addEffect("speed",90,{amplifier:legendary?2:1,showParticles:false});
    for(const t of foes){t.applyDamage(Math.round((legendary?11:8)*scale),{cause:"entityAttack",damagingEntity:entity});t.addEffect("poison",legendary?120:90,{amplifier:legendary?1:0,showParticles:false});t.addEffect("slowness",75,{amplifier:0,showParticles:false});particle(dim,"blood_hex",{x:t.location.x,y:t.location.y+0.8,z:t.location.z});}
  }else if(id==="soul_devourer"){
    const foes=hostileNear(entity,legendary?15:12).slice(0,legendary?5:3);
    for(const t of foes){t.applyDamage(Math.round((legendary?12:8)*scale),{cause:"magic",damagingEntity:entity});t.addEffect("weakness",90,{amplifier:legendary?1:0,showParticles:false});lineFX(dim,{x:pos.x,y:pos.y+1,z:pos.z},{x:t.location.x,y:t.location.y+0.8,z:t.location.z},10);particle(dim,"soul_arc",{x:t.location.x,y:t.location.y+0.8,z:t.location.z});}
    for(const a of alliesNear(entity,legendary?11:8))a.addEffect("regeneration",legendary?130:95,{amplifier:legendary?1:0,showParticles:false});
  }else if(id==="void_revenant"){
    const foes=hostileNear(entity,legendary?22:18).slice(0,legendary?4:2);
    for(const t of foes){t.applyDamage(Math.round((legendary?13:9)*scale),{cause:"magic",damagingEntity:entity});t.addEffect("weakness",legendary?110:80,{amplifier:legendary?1:0,showParticles:false});t.addEffect("slowness",90,{amplifier:0,showParticles:false});lineFX(dim,{x:pos.x,y:pos.y+1.2,z:pos.z},{x:t.location.x,y:t.location.y+0.8,z:t.location.z},11);particle(dim,"void_rift",{x:t.location.x,y:t.location.y+0.8,z:t.location.z});}
  }else if(id==="ashen_revenant"){
    const foes=hostileNear(entity,legendary?8:6).slice(0,legendary?10:7);if(foes.length){ringFX(dim,pos,legendary?6:4.6,20);for(const t of foes){t.applyDamage(Math.round((legendary?11:7)*scale),{cause:"magic",damagingEntity:entity});t.addEffect("poison",legendary?150:110,{amplifier:legendary?1:0,showParticles:false});t.addEffect("slowness",100,{amplifier:0,showParticles:false});particle(dim,"necrotic_ash",{x:t.location.x,y:t.location.y+0.8,z:t.location.z});}particle(dim,"wraith_flame",{x:pos.x,y:pos.y+1,z:pos.z});}
  }else if(id==="crypt_king"){
    const foes=hostileNear(entity,legendary?8:6.5).slice(0,legendary?12:9);if(foes.length){ringFX(dim,pos,legendary?6.4:5.1,22);for(const t of foes){t.applyDamage(Math.round((legendary?15:10)*scale),{cause:"entityAttack",damagingEntity:entity});t.addEffect("weakness",legendary?110:80,{amplifier:legendary?1:0,showParticles:false});particle(dim,"bone_shard",{x:t.location.x,y:t.location.y+0.8,z:t.location.z});}entity.addEffect("resistance",120,{amplifier:legendary?1:0,showParticles:false});particle(dim,"lich_crown",{x:pos.x,y:pos.y+2,z:pos.z});}
  }else if(id==="hollow_king"){
    const foes=hostileNear(entity,legendary?24:19).slice(0,legendary?5:3);
    for(const t of foes){const mark={x:t.location.x,y:t.location.y,z:t.location.z},radius=legendary?3.8:3;ringFX(dim,mark,radius,18);particle(dim,"abyssal_eye",{x:mark.x,y:mark.y+0.8,z:mark.z});system.runTimeout(()=>{try{if(!entity.isValid)return;const victims=dim.getEntities({location:mark,maxDistance:radius}).filter(v=>v.id!==entity.id&&!v.hasTag("gb_owned")&&isHostileEntity(v));for(const v of victims.slice(0,4)){v.applyDamage(Math.round((legendary?13:9)*scale),{cause:"magic",damagingEntity:entity});v.addEffect("slowness",90,{amplifier:legendary?1:0,showParticles:false});particle(dim,"void_rift",{x:v.location.x,y:v.location.y+0.8,z:v.location.z});}}catch(e){console.warn(`[Gravebound] Hollow King ascension: ${e}`);}},14);}
  }else if(id==="abyssal_colossus"){
    const foes=hostileNear(entity,legendary?11:8.5).slice(0,legendary?16:12);if(foes.length){ringFX(dim,pos,legendary?9:7,28);burstFX(dim,{x:pos.x,y:pos.y+0.45,z:pos.z},legendary?5:4);for(const t of foes){t.applyDamage(Math.round((legendary?17:12)*scale),{cause:"magic",damagingEntity:entity});t.addEffect("slowness",legendary?130:95,{amplifier:legendary?1:0,showParticles:false});t.addEffect("weakness",100,{amplifier:0,showParticles:false});}particle(dim,"abyssal_eye",{x:pos.x,y:pos.y+1.4,z:pos.z});}
  }
}
function mutationPulse(entity,mutationIds,rank,scale){
  if(!Array.isArray(mutationIds)||!mutationIds.length)return;
  const dim=entity.dimension,pos=entity.location;const ids=mutationIds.slice(0,2);
  for(const id of ids){
    const fx=MUTATION_FX[id];if(fx)particle(dim,fx,{x:pos.x,y:pos.y+1,z:pos.z});
    if(id==="gravefire"){
      const targets=hostileNear(entity,5).slice(0,4);for(const t of targets){t.applyDamage(Math.round((rank>=3?7:4)*scale),{cause:"magic",damagingEntity:entity});t.addEffect("weakness",65,{amplifier:0,showParticles:false});}
    }else if(id==="feral_blood"){
      entity.addEffect("speed",90,{amplifier:2,showParticles:false});const t=hostileNear(entity,4.5)[0];if(t)t.applyDamage(Math.round(5*scale),{cause:"entityAttack",damagingEntity:entity});
    }else if(id==="cryptsteel"){
      for(const a of alliesNear(entity,7))a.addEffect("resistance",100,{amplifier:1,showParticles:false});
    }else if(id==="voidglass"){
      const t=hostileNear(entity,16)[0];if(t){t.addEffect("weakness",100,{amplifier:1,showParticles:false});t.addEffect("slowness",80,{amplifier:1,showParticles:false});lineFX(dim,{x:pos.x,y:pos.y+1.1,z:pos.z},{x:t.location.x,y:t.location.y+0.8,z:t.location.z},11);}
    }else if(id==="sovereign_heart"){
      for(const a of alliesNear(entity,9)){a.addEffect("regeneration",100,{amplifier:1,showParticles:false});a.addEffect("resistance",90,{amplifier:1,showParticles:false});}
    }else if(id==="wraithsong"){
      entity.addEffect("speed",100,{amplifier:1,showParticles:false});entity.addEffect("slow_falling",100,{amplifier:0,showParticles:false});const t=hostileNear(entity,7)[0];if(t){t.applyDamage(Math.round(6*scale),{cause:"magic",damagingEntity:entity});t.addEffect("slowness",75,{amplifier:1,showParticles:false});}
    }else if(id==="soulweft"){
      for(const a of alliesNear(entity,9)){a.addEffect("regeneration",110,{amplifier:1,showParticles:false});a.addEffect("absorption",90,{amplifier:0,showParticles:false});}
    }else if(id==="hollow_crown"){
      const targets=hostileNear(entity,6).slice(0,7);for(const t of targets){t.applyDamage(Math.round((rank>=3?8:5)*scale),{cause:"magic",damagingEntity:entity});t.addEffect("slowness",100,{amplifier:1,showParticles:false});t.addEffect("weakness",80,{amplifier:0,showParticles:false});}if(targets.length)ringFX(dim,pos,4.8,18);
    }
  }
}
function bossTargets(entity,ownerId,radius){
  return entity.dimension.getEntities({location:entity.location,maxDistance:radius}).filter(t=>{
    // Summoned bosses are environmental encounters, not a PvP weapon. Their scripted
    // signatures only hit hostile mobs; players are never included in splash damage.
    if(t.id===entity.id||t.typeId==="minecraft:player"||t.hasTag("gb_owned"))return false;
    return isHostileEntity(t);
  });
}
function bossTargetsAt(dimension,position,bossId,ownerId,radius){
  return dimension.getEntities({location:position,maxDistance:radius}).filter(t=>{
    if(t.id===bossId||t.typeId==="minecraft:player"||t.hasTag("gb_owned"))return false;
    return isHostileEntity(t);
  });
}
function bossStageForHealthRatio(ratio){return ratio<=0.30?3:ratio<=0.66?2:1;}
function bossWaveSize(stage){return stage===2?2:stage>=3?3:0;}
function bossSignaturePulse(entity,owner){
  const now=world.getAbsoluteTime();const next=Number(entity.getDynamicProperty("gravebound:boss_ability_next")||0);if(now<next)return;
  entity.setDynamicProperty("gravebound:boss_ability_next",now+220);
  const id=entity.typeId.split(":").pop();const phase=Math.max(1,Number(entity.getDynamicProperty("gravebound:boss_phase")||1));
  const ownerId=entity.getDynamicProperty("gravebound:owner");const dim=entity.dimension;
  const origin={x:entity.location.x,y:entity.location.y,z:entity.location.z};
  const targets=bossTargets(entity,ownerId,id==="abyssal_colossus"?17:15).sort((a,b)=>distance(a.location,origin)-distance(b.location,origin));
  if(!targets.length)return;
  const focus=targets[0];const pulse=Number(entity.getDynamicProperty("gravebound:boss_pulse")||0)+1;entity.setDynamicProperty("gravebound:boss_pulse",pulse);
  try{
    if(id==="crypt_king"){
      const adds=dim.getEntities({location:origin,maxDistance:13,tags:["gb_boss_add"]}).filter(e=>e.id!==entity.id);
      if(phase>=2&&adds.length){
        entity.addEffect("resistance",95,{amplifier:0,showParticles:false});
        for(const add of adds.slice(0,5))add.addEffect("strength",85,{amplifier:0,showParticles:false});
        if(pulse%2===0)particle(dim,"bone_ward",{x:entity.location.x,y:entity.location.y+1.7,z:entity.location.z});
      }
      if(phase>=3&&pulse%2===0){
        // Execution Decree: a focused strike at the target's last marked position.
        const mark={x:focus.location.x,y:focus.location.y,z:focus.location.z};const radius=3.8;
        ringFX(dim,mark,radius,22);particle(dim,"grave_sigil",{x:mark.x,y:mark.y+0.1,z:mark.z});
        soundFX(dim,"spell_cast",mark,1,0.62);
        system.runTimeout(()=>{try{if(!entity.isValid)return;const victims=bossTargetsAt(dim,mark,entity.id,ownerId,radius);for(const t of victims.slice(0,4)){t.applyDamage(20,{cause:"entityAttack",damagingEntity:entity});t.addEffect("weakness",90,{amplifier:1,showParticles:false});}if(victims.length){burstFX(dim,mark,4);particle(dim,"bone_shard",{x:mark.x,y:mark.y+1,z:mark.z});soundFX(dim,"spell_impact",mark,1,0.62);}}catch{}},25);
      }else{
        // The King's cleave grows wider, but still leaves a readable escape window.
        const radius=phase>=3?6.1:phase>=2?5.2:4.6;
        ringFX(dim,origin,radius,26);particle(dim,"grave_rune",{x:origin.x,y:origin.y+0.1,z:origin.z});soundFX(dim,"spell_cast",origin,0.85,0.72);
        system.runTimeout(()=>{try{if(!entity.isValid)return;const victims=bossTargetsAt(dim,origin,entity.id,ownerId,radius);for(const t of victims.slice(0,10)){t.applyDamage(10+phase*3,{cause:"entityAttack",damagingEntity:entity});t.addEffect("weakness",65,{amplifier:phase>=3?1:0,showParticles:false});}if(victims.length){ringFX(dim,origin,radius,26);particle(dim,"bone_shard",{x:origin.x,y:origin.y+1,z:origin.z});soundFX(dim,"spell_impact",origin,0.9,0.7);}}catch(e){console.warn(`[Gravebound] Crypt King cleave: ${e}`);}},22);
      }
    }else if(id==="hollow_king"){
      // Each phase opens more rifts. Later rifts are staggered, forcing movement rather than a single dodge.
      const count=phase>=3?3:phase>=2?2:1;
      const marks=[];
      for(let i=0;i<count;i++){
        const t=targets[i%targets.length];const offset=i===0?{x:0,z:0}:{x:Math.cos(i*2.1)*2.5,z:Math.sin(i*2.1)*2.5};
        marks.push({x:t.location.x+offset.x,y:t.location.y,z:t.location.z+offset.z});
      }
      for(let i=0;i<marks.length;i++){
        const mark=marks[i],radius=phase>=3?3.6:3.2;const delay=20+i*9;
        ringFX(dim,mark,radius,20);particle(dim,"void_rift",{x:mark.x,y:mark.y+0.2,z:mark.z});particle(dim,"abyssal_eye",{x:mark.x,y:mark.y+1,z:mark.z});
        soundFX(dim,"spell_cast",mark,0.65,0.58+i*0.08);
        system.runTimeout(()=>{try{if(!entity.isValid)return;const victims=bossTargetsAt(dim,mark,entity.id,ownerId,radius);for(const t of victims.slice(0,6)){t.applyDamage(11+phase*3,{cause:"magic",damagingEntity:entity});t.addEffect("slowness",phase>=3?110:85,{amplifier:phase>=2?1:0,showParticles:false});if(phase>=3)t.addEffect("weakness",60,{amplifier:0,showParticles:false});}if(victims.length){burstFX(dim,mark,phase>=3?4:3);particle(dim,"void_collapse",{x:mark.x,y:mark.y+0.5,z:mark.z});soundFX(dim,"spell_impact",mark,0.9,0.52);}}catch{}},delay);
      }
    }else if(id==="abyssal_colossus"){
      const targetsNow=targets.slice(0,14);const outer=phase>=3?9.5:phase>=2?8.1:7.2;
      ringFX(dim,origin,outer,30);particle(dim,"abyssal_eye",{x:origin.x,y:origin.y+1.2,z:origin.z});particle(dim,"void_rift",{x:origin.x,y:origin.y+0.25,z:origin.z});soundFX(dim,"spell_cast",origin,1,0.48);
      if(phase>=2){
        // Undertow first drags quarry inward. The warning is visible before the crushing wave.
        for(const t of targetsNow){try{const dx=origin.x-t.location.x,dz=origin.z-t.location.z,len=Math.max(1,Math.sqrt(dx*dx+dz*dz));t.applyImpulse({x:(dx/len)*(phase>=3?0.34:0.25),y:0.07,z:(dz/len)*(phase>=3?0.34:0.25)});}catch{}}
      }
      if(phase>=3){
        system.runTimeout(()=>{try{if(!entity.isValid)return;const inner=bossTargetsAt(dim,origin,entity.id,ownerId,4.7);for(const t of inner.slice(0,8)){t.applyDamage(12,{cause:"magic",damagingEntity:entity});t.addEffect("slowness",70,{amplifier:1,showParticles:false});}ringFX(dim,origin,4.7,22);burstFX(dim,{x:origin.x,y:origin.y+0.4,z:origin.z},4);}catch{}},18);
        system.runTimeout(()=>{try{if(!entity.isValid)return;const outerVictims=bossTargetsAt(dim,origin,entity.id,ownerId,outer);for(const t of outerVictims.slice(0,14)){t.applyDamage(13,{cause:"magic",damagingEntity:entity});t.addEffect("weakness",85,{amplifier:1,showParticles:false});t.addEffect("slowness",55,{amplifier:0,showParticles:false});}ringFX(dim,origin,outer,30);particle(dim,"soulstorm_vortex",{x:origin.x,y:origin.y+0.8,z:origin.z});soundFX(dim,"spell_impact",origin,1,0.42);}catch{}},31);
      }else{
        system.runTimeout(()=>{try{if(!entity.isValid)return;const victims=bossTargetsAt(dim,origin,entity.id,ownerId,outer);for(const t of victims.slice(0,14)){t.applyDamage(12+phase*3,{cause:"magic",damagingEntity:entity});t.addEffect("weakness",80,{amplifier:0,showParticles:false});t.addEffect("slowness",55,{amplifier:0,showParticles:false});}if(victims.length){ringFX(dim,origin,outer,30);burstFX(dim,{x:origin.x,y:origin.y+0.5,z:origin.z},4);soundFX(dim,"spell_impact",origin,1,0.42);}}catch(e){console.warn(`[Gravebound] Abyssal undertow: ${e}`);}},26);
      }
    }
  }catch(e){console.warn(`[Gravebound] boss telegraph ${id}: ${e}`);}
}
function addBossReinforcementOwnerData(entity,ownerId){
  const owner=String(ownerId||"");
  if(!entity||!owner)return false;
  try{
    const key=keygen(),kind=String(entity.typeId||"").split(":").pop();
    entity.addTag(OWNER_PREFIX+safeTag(owner));
    entity.addTag(unitTag(key));
    entity.addTag("gb_temporary");
    entity.addTag("gb_owned");
    entity.addTag("gb_boss_add");
    entity.setDynamicProperty("gravebound:owner",owner);
    entity.setDynamicProperty("gravebound:unit_key",key);
    entity.setDynamicProperty("gravebound:unit_type",kind);
    entity.setDynamicProperty("gravebound:rank",0);
    entity.setDynamicProperty("gravebound:command","follow");
    entity.setDynamicProperty("gravebound:squad",0);
    entity.setDynamicProperty("gravebound:imprint",JSON.stringify({quality:"Faint",potential:1,traits:[]}));
    entity.setDynamicProperty("gravebound:temp_until",Date.now()+180000);
    return true;
  }catch(e){console.warn("[Gravebound] boss reinforcement owner data: "+e);return false;}
}
function bossPhase(entity){
  const h=entity.getComponent("minecraft:health");if(!h)return;
  const base={"crypt_king":1150,"hollow_king":1500,"abyssal_colossus":2200}[entity.typeId.split(":").pop()]||1000;
  const phase=bossStageForHealthRatio(h.currentValue/base);
  let old=Number(entity.getDynamicProperty("gravebound:boss_phase"));
  // Existing worlds may contain v2.9 bosses saved with phase 0. Migrate them to stage I
  // without firing a false transition, but still honour a genuinely low current health.
  if(!Number.isFinite(old)||old<1){old=1;entity.setDynamicProperty("gravebound:boss_phase",1);}
  if(phase<=old)return;
  entity.setDynamicProperty("gravebound:boss_phase",phase);
  const id=entity.typeId.split(":").pop();
  try{entity.triggerEvent(phase>=3?"gravebound:set_legendary":"gravebound:set_champion");}
  catch(e){console.warn(`[Gravebound] boss ascension visual ${id}: ${e}`);}
  entity.addEffect("strength",700,{amplifier:phase-1,showParticles:true});
  const count=bossWaveSize(phase);
  const owner=String(entity.getDynamicProperty("gravebound:owner")||"");
  const minion=id==="abyssal_colossus"?"gravebound:soul_devourer":id==="hollow_king"?"gravebound:void_revenant":"gravebound:crypt_stalker";
  for(let i=0;i<count;i++){
    try{
      if(!owner)break;
      const a=i*Math.PI*2/count;
      const add=entity.dimension.spawnEntity(minion,{x:entity.location.x+Math.cos(a)*4,y:entity.location.y,z:entity.location.z+Math.sin(a)*4});
      add.triggerEvent("gravebound:make_boss_ally");
      addBossReinforcementOwnerData(add,owner);
    }catch(e){console.warn("[Gravebound] boss reinforcement binding: "+e);}
  }
  if(id==="crypt_king")entity.addEffect("resistance",700,{amplifier:phase,showParticles:true});
  else if(id==="hollow_king"){entity.addEffect("speed",700,{amplifier:phase,showParticles:true});entity.addEffect("slow_falling",100,{amplifier:0,showParticles:false});}
  else if(id==="abyssal_colossus"){
    for(const target of bossTargets(entity,owner,14)){
      try{target.addEffect("slowness",100,{amplifier:phase-1,showParticles:true});target.addEffect("weakness",100,{amplifier:phase-1,showParticles:true});}catch{}
    }
    entity.addEffect("resistance",700,{amplifier:phase-1,showParticles:true});
  }
  try{
    const fx=id==="crypt_king"?"lich_crown":id==="hollow_king"?"void_rift":"abyssal_eye";
    ringFX(entity.dimension,entity.location,5+phase,24);burstFX(entity.dimension,entity.location,phase+2);
    particle(entity.dimension,fx,{x:entity.location.x,y:entity.location.y+2,z:entity.location.z});
    particle(entity.dimension,"soul_arc",{x:entity.location.x,y:entity.location.y+1,z:entity.location.z});
  }catch{}
  const player=world.getAllPlayers().find(p=>p.id===owner);
  const phaseLore={crypt_king:["The Crypt King's honor guard forms a royal bulwark.","The King now issues Execution Decrees between cleaves."],hollow_king:["The Hollow King opens paired rifts.","Three cascading rifts now hunt the living."],abyssal_colossus:["The Abyssal Colossus begins drawing quarry into its undertow.","The undertow now collapses in two successive pressure waves."]};
  if(player){const line=phaseLore[id]?.[phase-2]||"A new ascension power has awakened.";say(player,`${id} enters Phase ${phase}. ${line}`);}
}
function huntRoleForType(typeId){
  const id=String(typeId||"").split(":").pop();
  if(id==="crypt_stalker")return "flanker";
  if(id==="void_revenant")return "artillery";
  if(id==="ashen_revenant")return "hexer";
  if(id==="soul_devourer")return "medic";
  return "vanguard";
}
function nearestPlayerInDimension(dimension,location,radius=30){
  let best=null,bestD=radius;
  for(const player of world.getAllPlayers()){
    try{if(player.dimension.id!==dimension.id)continue;const d=distance(player.location,location);if(d<bestD){best=player;bestD=d;}}catch{}
  }
  return best;
}
const HAZARDOUS_ENCOUNTER_FLOORS=new Set([
  "minecraft:magma_block","minecraft:campfire","minecraft:soul_campfire","minecraft:cactus",
  "minecraft:sweet_berry_bush","minecraft:wither_rose","minecraft:fire","minecraft:soul_fire",
  "minecraft:powder_snow","minecraft:pointed_dripstone"
]);
function safeEncounterSpawn(dimension,center,angle,radius){
  for(let attempt=0;attempt<8;attempt++){
    const a=angle+attempt*Math.PI/4;const r=radius+(attempt%3)*2;
    const x=Math.floor(center.x+Math.cos(a)*r),z=Math.floor(center.z+Math.sin(a)*r),y=Math.floor(center.y);
    try{
      const floor=dimension.getBlock({x,y:y-1,z}),feet=dimension.getBlock({x,y,z}),head=dimension.getBlock({x,y:y+1,z});
      if(floor&&!floor.isAir&&!floor.isLiquid&&!HAZARDOUS_ENCOUNTER_FLOORS.has(floor.typeId)&&feet?.isAir&&head?.isAir)return {x:x+0.5,y,z:z+0.5};
    }catch{}
  }
  return null;
}
function attachHuntData(entity,packId,role,leader=false,site=null){
  entity.addTag("gb_hunt_member");if(leader)entity.addTag("gb_hunt_leader");
  entity.setDynamicProperty("gravebound:hunt_pack",String(packId));entity.setDynamicProperty("gravebound:hunt_role",String(role));
  entity.setDynamicProperty("gravebound:hunt_next",0);
  if(site){entity.addTag("gb_site_encounter");entity.addTag(siteTag(site.id));entity.setDynamicProperty("gravebound:site_id",site.id);entity.setDynamicProperty("gravebound:site_owner",String(site.owner||""));}
}
function spawnHuntPack(dimension,center,dimensionId,site=null,wave=0){
  const packId=site?`site_${site.id}`:`wild_${keygen()}`;
  const tables={
    "minecraft:overworld":["gravebound:crypt_stalker","gravebound:ashen_revenant","gravebound:soul_devourer","gravebound:void_revenant"],
    "minecraft:nether":["gravebound:ashen_revenant","gravebound:soul_devourer","gravebound:crypt_stalker","gravebound:void_revenant"],
    "minecraft:the_end":["gravebound:void_revenant","gravebound:crypt_stalker","gravebound:soul_devourer","gravebound:ashen_revenant"]
  };
  const base=tables[dimensionId]||tables["minecraft:overworld"];
  let ids;
  if(site&&wave===2){ids=[base[0],base[1],base[2],base[3]];}
  else if(site&&wave===3){ids=[base[(site.structure+wave)%4],base[(site.structure+1)%4],base[(site.structure+2)%4]];}
  else ids=base.slice(0,Math.random()<0.45?4:3);
  let spawned=0;
  for(let i=0;i<ids.length;i++){
    const loc=safeEncounterSpawn(dimension,center,(Math.PI*2*i)/ids.length+Math.random()*0.22,site?10:21+Math.random()*5);
    if(!loc)continue;
    try{
      const e=dimension.spawnEntity(ids[i],loc);
      const role=huntRoleForType(ids[i]);const leader=i===0;
      attachHuntData(e,packId,role,leader,site);
      if(site&&wave===3&&leader){
        e.addTag("gb_site_warden");e.addTag("gb_elite_warden");
        try{e.triggerEvent("gravebound:set_legendary");e.setDynamicProperty("gravebound:rank",3);}catch{}
      }else if(leader){
        try{e.triggerEvent("gravebound:set_elite");e.setDynamicProperty("gravebound:rank",1);}catch{}
        try{if(world.getDifficulty()==="hard"&&Math.random()<0.22){e.triggerEvent("gravebound:set_champion");e.setDynamicProperty("gravebound:rank",2);}}catch{}
      }
      if(site&&wave===3&&i>0){try{e.triggerEvent("gravebound:set_elite");e.setDynamicProperty("gravebound:rank",1);}catch{}}
      spawned++;
    }catch{}
  }
  return spawned;
}
function updateHuntPacks(){
  const now=world.getAbsoluteTime();
  for(const dim of allDimensions()){
    let members=[];try{members=dim.getEntities({tags:["gb_hunt_member"]});}catch{continue;}
    const packs=new Map();
    for(const e of members){try{const key=String(e.getDynamicProperty("gravebound:hunt_pack")||"");if(!key)continue;if(!packs.has(key))packs.set(key,[]);packs.get(key).push(e);}catch{}}
    for(const [packId,group] of packs){
      const valid=group.filter(e=>{try{return e.isValid&&!e.hasTag("gb_owned");}catch{return false;}});if(!valid.length)continue;
      let leader=valid.find(e=>e.hasTag("gb_hunt_leader"));
      if(!leader){leader=valid[0];try{leader.addTag("gb_hunt_leader");}catch{}}
      for(const e of valid)if(e.id!==leader.id&&e.hasTag("gb_hunt_leader")){try{e.removeTag("gb_hunt_leader");}catch{}}
      const target=nearestPlayerInDimension(dim,leader.location,32);
      if(!target)continue;
      const targetLoc={x:target.location.x,y:target.location.y,z:target.location.z};
      const leaderNext=Number(leader.getDynamicProperty("gravebound:hunt_command_next")||0);
      if(now>=leaderNext){
        leader.setDynamicProperty("gravebound:hunt_command_next",now+100);
        for(const ally of valid){
          try{
            ally.setDynamicProperty("gravebound:hunt_target_until",now+115);
            ally.addEffect("strength",90,{amplifier:0,showParticles:false});
            if(ally.hasTag("gb_site_warden"))ally.addEffect("resistance",75,{amplifier:0,showParticles:false});
          }catch{}
        }
        try{particle(dim,"grave_rune",{x:targetLoc.x,y:targetLoc.y+0.1,z:targetLoc.z});}catch{}
      }
      for(const e of valid){
        const next=Number(e.getDynamicProperty("gravebound:hunt_next")||0);if(now<next)continue;
        const role=String(e.getDynamicProperty("gravebound:hunt_role")||huntRoleForType(e.typeId));
        const rank=Math.max(0,Math.min(3,Number(e.getDynamicProperty("gravebound:rank")||0)));
        const d=distance(e.location,targetLoc);
        const cadence=role==="medic"?120:role==="artillery"?110:role==="hexer"?125:90;
        e.setDynamicProperty("gravebound:hunt_next",now+cadence);
        try{
          if(role==="artillery"&&d>=7&&d<=25){
            particle(dim,"soul_lance",{x:e.location.x,y:e.location.y+1.1,z:e.location.z});
            system.runTimeout(()=>{try{if(target.isValid&&distance(target.location,e.location)<=27){target.applyDamage(3+rank*1.2,{cause:"magic",damagingEntity:e});target.addEffect("slowness",35,{amplifier:0,showParticles:false});particle(dim,"soul_burst",{x:target.location.x,y:target.location.y+0.8,z:target.location.z});}}catch{}},12);
          }else if(role==="hexer"&&d<=11){
            target.addEffect("weakness",55,{amplifier:rank>=2?1:0,showParticles:false});
            if(rank>=1)target.addEffect("poison",35,{amplifier:0,showParticles:false});
            particle(dim,"necrotic_ash",{x:target.location.x,y:target.location.y+1,z:target.location.z});
          }else if(role==="medic"){
            for(const ally of valid){if(distance(ally.location,e.location)<=13)ally.addEffect("regeneration",75,{amplifier:rank>=2?1:0,showParticles:false});}
            particle(dim,"soul_arc",{x:e.location.x,y:e.location.y+1,z:e.location.z});
          }else if(role==="flanker"&&d<=24){
            e.addEffect("speed",55,{amplifier:rank>=2?2:1,showParticles:false});
            const dx=targetLoc.x-e.location.x,dz=targetLoc.z-e.location.z,len=Math.max(0.01,Math.sqrt(dx*dx+dz*dz));
            const side=(Number(e.getDynamicProperty("gravebound:flank_side")||1)>=0?1:-1);
            e.setDynamicProperty("gravebound:flank_side",-side);
            e.applyImpulse({x:(dx/len)*0.035+(-dz/len)*0.09*side,y:0.015,z:(dz/len)*0.035+(dx/len)*0.09*side});
            particle(dim,"wraith_afterimage",{x:e.location.x,y:e.location.y+0.6,z:e.location.z});
          }else if(role==="vanguard"&&d<=9){
            e.addEffect("strength",55,{amplifier:rank>=2?1:0,showParticles:false});
          }
        }catch{}
      }
    }
  }
}
function siteEntities(dimension,site){
  try{return dimension.getEntities({tags:["gb_site_encounter"]}).filter(e=>e.hasTag(siteTag(site.id))&&String(e.getDynamicProperty("gravebound:site_id")||"")===String(site.id));}catch{return [];}
}
function updateGraveworkTrials(player,profile){
  if(!getAdminSettings().graveworkTrials)return;
  if(!Array.isArray(profile.graveworks)||!profile.graveworks.length)return;
  const now=world.getAbsoluteTime();let dirty=false;
  for(const site of profile.graveworks){
    if(site.cleared)continue;
    if(site.dimension!==player.dimension.id||distance(player.location,{x:site.x,y:site.y,z:site.z})>52)continue;
    const live=siteEntities(player.dimension,site);
    if(live.length){if(site.pendingAt){site.pendingAt=0;dirty=true;}continue;}
    if(!site.pendingAt){site.pendingAt=now+100;dirty=true;continue;}
    if(now<site.pendingAt)continue;
    if(Number(site.wave||1)<3){
      site.wave=Number(site.wave||1)+1;site.pendingAt=0;dirty=true;
      const count=spawnHuntPack(player.dimension,{x:site.x,y:site.y,z:site.z},site.dimension,site,site.wave);
      if(count===0){site.pendingAt=now+100;site.wave--;dirty=true;}
      else say(player,`${STRUCTURES[site.structure]||"Gravework"}: Trial ${site.wave}/3 has begun. The next wardens have answered.`);
    }else{
      site.cleared=true;site.pendingAt=0;profile.graveworkTrialsCleared=(Number(profile.graveworkTrialsCleared)||0)+1;
      const rewardXp=140+Math.max(0,Number(site.structure)||0)*35;
      profile.xp+=rewardXp;profile.souls.raw=(Number(profile.souls.raw)||0)+2;profile.souls.ancient=(Number(profile.souls.ancient)||0)+1;
      dirty=true;
      try{ringFX(player.dimension,{x:site.x,y:site.y,z:site.z},7,32);burstFX(player.dimension,{x:site.x,y:site.y+1,z:site.z},5);particle(player.dimension,"soulstorm_vortex",{x:site.x,y:site.y+1.5,z:site.z});soundFX(player.dimension,"ritual_bind",{x:site.x,y:site.y,z:site.z},1,0.72);}catch{}
      say(player,`${STRUCTURES[site.structure]||"Gravework"} sealed. Trial complete: +${rewardXp} XP, 2 Raw Souls and 1 Ancient Soul.`);
      updateRank(player,profile);
    }
  }
  if(dirty)saveProfile(player,profile);
}

// ─────────────────────────────────────────────────────────────────────────────
// NATURAL CRYPT EXPLORATION — persistent, terrain-safe underground sites
// These are runtime-generated structures placed in suitable Overworld terrain.
// They are not claimed to be engine-level chunk-feature generation.
// ─────────────────────────────────────────────────────────────────────────────
const CRYPT_LEDGER_KEY = "gravebound:crypt_registry_v1";
let CRYPT_LEDGER_QUARANTINED=false;
const CRYPT_MAX_SITES = 36;
const CRYPT_MAX_LEDGER_CHARS = 30000;
const CRYPT_STYLES = [
  {name:"Crown Ossuary",wall:"minecraft:deepslate_bricks",floor:"minecraft:polished_deepslate",trim:"minecraft:chiseled_deepslate",accent:"minecraft:bone_block",light:"minecraft:soul_lantern",warden:"gravebound:death_knight",wardenName:"The Crown's Last Warden",keybearer:"gravebound:crypt_stalker",keybearerName:"Ossuary Castellan",guards:["gravebound:bone_archer","gravebound:ashen_revenant"],keybearerRole:"duelist",guardRoles:["artillery","flanker"],wardenPattern:"execution",hazardKind:"bone_surge",hazardBlock:"minecraft:chiseled_deepslate"},
  {name:"Veilbound Reliquary",wall:"minecraft:polished_blackstone_bricks",floor:"minecraft:polished_blackstone",trim:"minecraft:chiseled_polished_blackstone",accent:"minecraft:crying_obsidian",light:"minecraft:soul_lantern",warden:"gravebound:crypt_guardian",wardenName:"The Veilbound Sentinel",keybearer:"gravebound:void_revenant",keybearerName:"Veilbound Curator",guards:["gravebound:wraith","gravebound:soul_devourer"],keybearerRole:"hexer",guardRoles:["artillery","support"],wardenPattern:"rift",hazardKind:"veil_collapse",hazardBlock:"minecraft:crying_obsidian"},
  {name:"Ashen Sepulchre",wall:"minecraft:tuff_bricks",floor:"minecraft:polished_tuff",trim:"minecraft:chiseled_tuff",accent:"minecraft:basalt",light:"minecraft:soul_lantern",warden:"gravebound:ashen_revenant",wardenName:"Warden of the Ashen Sepulchre",keybearer:"gravebound:soul_devourer",keybearerName:"Ashen Soulkeeper",guards:["gravebound:crypt_stalker","gravebound:void_revenant"],keybearerRole:"bruiser",guardRoles:["flanker","hexer"],wardenPattern:"inferno",hazardKind:"ash_vent",hazardBlock:"minecraft:magma_block"},
  {name:"Soulfall Site",wall:"minecraft:polished_blackstone_bricks",floor:"minecraft:soul_soil",trim:"minecraft:crying_obsidian",accent:"minecraft:sculk",light:"minecraft:soul_lantern",warden:"gravebound:crypt_guardian",wardenName:"Soulfall Sentinel",keybearer:"gravebound:soul_devourer",keybearerName:"Ashen Soulkeeper",guards:["gravebound:ashen_revenant","gravebound:wraith"],keybearerRole:"bruiser",guardRoles:["support","hexer"],wardenPattern:"rift",hazardKind:"ash_vent",hazardBlock:"minecraft:soul_sand"}
];
const CRYPT_NATURAL_BLOCKS = new Set([
  "minecraft:stone","minecraft:deepslate","minecraft:granite","minecraft:diorite","minecraft:andesite",
  "minecraft:tuff","minecraft:calcite","minecraft:dirt","minecraft:coarse_dirt","minecraft:rooted_dirt",
  "minecraft:gravel","minecraft:clay","minecraft:dripstone_block","minecraft:mud","minecraft:packed_mud",
  "minecraft:sandstone","minecraft:red_sandstone","minecraft:terracotta","minecraft:basalt"
]);
const CRYPT_SURFACE_BLOCKS = new Set([
  "minecraft:grass_block","minecraft:dirt","minecraft:coarse_dirt","minecraft:podzol","minecraft:mycelium",
  "minecraft:stone","minecraft:deepslate","minecraft:andesite","minecraft:diorite","minecraft:granite",
  "minecraft:tuff","minecraft:gravel","minecraft:sand","minecraft:red_sand","minecraft:snow_block",
  "minecraft:clay","minecraft:moss_block"
]);
function getCryptLedger(){
  if(CRYPT_LEDGER_QUARANTINED)return null;
  try{
    const raw=world.getDynamicProperty(CRYPT_LEDGER_KEY);
    if(raw===undefined)return {version:1,sites:[]};
    if(typeof raw!=="string"||raw.length>CRYPT_MAX_LEDGER_CHARS)throw new Error("crypt ledger property has an invalid type or exceeds the safe size");
    const data=JSON.parse(raw);
    if(!data||typeof data!=="object"||Array.isArray(data)||data.version!==1||!Array.isArray(data.sites))throw new Error("crypt ledger root/schema is invalid");
    if(data.sites.length>CRYPT_MAX_SITES)throw new Error("crypt ledger contains more sites than the supported cap");
    const ids=new Set();
    for(const site of data.sites){
      if(!site||typeof site!=="object"||Array.isArray(site)||typeof site.id!=="string"||!site.id.trim()||ids.has(site.id))throw new Error("crypt ledger contains an invalid or duplicate site record");
      ids.add(site.id);
    }
    return {version:1,sites:data.sites};
  }catch(e){
    CRYPT_LEDGER_QUARANTINED=true;
    console.warn(`[Gravebound] crypt ledger quarantined; existing world data will not be replaced: ${e}`);
    return null;
  }
}
function saveCryptLedger(ledger){
  if(CRYPT_LEDGER_QUARANTINED||!ledger||!Array.isArray(ledger.sites))return false;
  try{
    // Prune a candidate copy so a failed commit cannot discard records in memory.
    // Only sealed sites without pending recipients may be removed.
    const candidate=ledger.sites.slice();
    let encoded=JSON.stringify({version:1,sites:candidate});
    while(candidate.length>CRYPT_MAX_SITES||encoded.length>CRYPT_MAX_LEDGER_CHARS){
      const oldest=candidate.filter(x=>x.cleared&&!(Array.isArray(x.rewardPending)&&x.rewardPending.length)).sort((a,b)=>(Number(a.clearedAt)||Number(a.createdAt)||0)-(Number(b.clearedAt)||Number(b.createdAt)||0))[0];
      if(!oldest)return false;
      candidate.splice(candidate.indexOf(oldest),1);
      encoded=JSON.stringify({version:1,sites:candidate});
    }
    if(encoded.length>CRYPT_MAX_LEDGER_CHARS)return false;
    world.setDynamicProperty(CRYPT_LEDGER_KEY,encoded);
    if(world.getDynamicProperty(CRYPT_LEDGER_KEY)!==encoded)throw new Error("crypt ledger read-back did not match the committed value");
    ledger.sites=candidate;
    return true;
  }catch(e){
    CRYPT_LEDGER_QUARANTINED=true;
    console.warn(`[Gravebound] crypt ledger save quarantined further world-ledger writes: ${e}`);
    return false;
  }
}
function ensureCryptLedgerCapacity(ledger){
  while(ledger.sites.length>=CRYPT_MAX_SITES){
    const oldest=ledger.sites.filter(x=>x.cleared&&!(Array.isArray(x.rewardPending)&&x.rewardPending.length)).sort((a,b)=>(Number(a.clearedAt)||Number(a.createdAt)||0)-(Number(b.clearedAt)||Number(b.createdAt)||0))[0];
    if(!oldest)return false;
    ledger.sites.splice(ledger.sites.indexOf(oldest),1);
  }
  return JSON.stringify({version:1,sites:ledger.sites}).length<CRYPT_MAX_LEDGER_CHARS;
}
function cryptNear(ledger,dimensionId,x,z,radius){
  return ledger.sites.some(site=>site.dimension===dimensionId&&(site.x-x)*(site.x-x)+(site.z-z)*(site.z-z)<radius*radius);
}
function cryptSurface(dim,x,z,minHeight){
  try{return dim.getTopmostBlock({x,z},minHeight);}catch{return undefined;}
}
function cryptSitePreflight(dim,cx,cz,surfaceY){
  const floorY=surfaceY-12;
  const heightMin=dim.heightRange?.min??-64;
  // Flat natural cover prevents the crypt roof from intersecting a hillside or a cave.
  const sample=new Set([[0,0],[-7,-8],[7,-8],[-7,9],[7,9],[-2,-18],[2,-18]]);
  // Sample the complete footprint on a coarse grid to avoid obvious surface builds.
  for(let x=-7;x<=7;x+=3)for(let z=-8;z<=9;z+=3)sample.add([x,z].join(","));
  // The covered entrance tunnel must not collide with a steep slope or surface structure.
  for(let x=-2;x<=2;x++)for(let z=-18;z<=-7;z++)sample.add([x,z].join(","));
  for(const key of sample){
    const [ox,oz]=Array.isArray(key)?key:key.split(",").map(Number);
    const top=cryptSurface(dim,cx+ox,cz+oz,heightMin);
    if(!top||!CRYPT_SURFACE_BLOCKS.has(top.typeId)||Math.abs(top.location.y-surfaceY)>2)return null;
  }
  // Main chamber: only dense natural terrain is eligible. Existing caves, ores,
  // structures and player-placed blocks are rejected rather than overwritten.
  try{
    for(let x=-7;x<=7;x++)for(let z=-8;z<=9;z++)for(let y=floorY;y<=floorY+6;y++){
      const b=dim.getBlock({x:cx+x,y,z:cz+z});if(!b||!CRYPT_NATURAL_BLOCKS.has(b.typeId))return null;
    }
    // Descending passage is also checked as a solid natural volume.
    for(let x=-2;x<=2;x++)for(let z=-18;z<=-7;z++)for(let y=floorY+1;y<surfaceY;y++){
      const b=dim.getBlock({x:cx+x,y,z:cz+z});if(!b||!CRYPT_NATURAL_BLOCKS.has(b.typeId))return null;
    }
    // The surface opening must be natural ground; its arch must have clear headroom.
    for(let x=-1;x<=1;x++){
      const top=cryptSurface(dim,cx+x,cz-18,heightMin);
      if(!top||!CRYPT_SURFACE_BLOCKS.has(top.typeId)||top.location.y!==surfaceY)return null;
    }
    for(const x of [-2,2])for(let y=surfaceY+1;y<=surfaceY+4;y++){
      const b=dim.getBlock({x:cx+x,y,z:cz-18});if(!b||!b.isAir)return null;
    }
  }catch{return null;}
  return {floorY,surfaceY};
}
function buildNaturalCrypt(dimension,cx,cz,surfaceY,styleIndex){
  const style=CRYPT_STYLES[styleIndex]||CRYPT_STYLES[0];
  const check=cryptSitePreflight(dimension,cx,cz,surfaceY);if(!check)return null;
  const {floorY}=check;const originals=new Map();
  const set=(x,y,z,typeId)=>{
    const block=dimension.getBlock({x,y,z});if(!block)throw new Error("crypt block position is not loaded");
    const key=`${x},${y},${z}`;if(!originals.has(key))originals.set(key,{x,y,z,typeId:block.typeId});
    block.setType(typeId);
  };
  try{
    // Excavated rectangular nave and sealed reliquary vault.
    for(let x=-7;x<=7;x++)for(let z=-8;z<=9;z++){
      set(cx+x,floorY,cz+z,style.floor);set(cx+x,floorY+6,cz+z,style.wall);
      const boundary=Math.abs(x)===7||z===-8||z===9;
      if(boundary){for(let y=1;y<=5;y++)set(cx+x,floorY+y,cz+z,style.wall);}
      else for(let y=1;y<=5;y++)set(cx+x,floorY+y,cz+z,"minecraft:air");
    }
    // Open the north-side entrance in the chamber wall.
    for(let x=-1;x<=1;x++)for(let y=1;y<=5;y++)set(cx+x,floorY+y,cz-8,"minecraft:air");
    // The crypt's descending, covered stair passage. Each tread drops one block.
    for(let i=0;i<=11;i++){
      const z=-18+i,stepY=surfaceY-1-i;
      for(let x=-1;x<=1;x++){
        set(cx+x,stepY,cz+z,style.floor);
        for(let h=1;h<=3;h++)set(cx+x,stepY+h,cz+z,"minecraft:air");
      }
      for(const x of [-2,2])for(let h=0;h<=3;h++)set(cx+x,stepY+h,cz+z,style.wall);
      for(let x=-1;x<=1;x++)set(cx+x,stepY+4,cz+z,style.wall);
    }
    // Ruined surface arch and two soul-lantern standards mark the hidden entrance.
    for(const x of [-2,2]){
      for(let y=0;y<=2;y++)set(cx+x,surfaceY+y,cz-18,style.trim);
      set(cx+x,surfaceY+3,cz-18,style.accent);
      set(cx+x,surfaceY+4,cz-18,style.light);
    }
    for(let x=-2;x<=2;x++)set(cx+x,surfaceY+3,cz-18,style.wall);
    set(cx,surfaceY+4,cz-18,style.light);
    // Distinct nave pillars, ribs, reliquary recesses and ritual marker.
    for(const [x,z] of [[-5,-3],[5,-3],[-5,2],[5,2]]){
      set(cx+x,floorY+1,cz+z,style.trim);
      for(let y=2;y<=4;y++)set(cx+x,floorY+y,cz+z,style.accent);
      set(cx+x,floorY+5,cz+z,style.light);
    }
    for(const z of [-5,0,5]){
      set(cx-6,floorY+4,cz+z,style.light);set(cx+6,floorY+4,cz+z,style.light);
    }
    for(let x=-2;x<=2;x++){
      set(cx+x,floorY,cz+0,style.trim);
      if(x!==0)set(cx+x,floorY+1,cz+0,style.accent);
    }
    set(cx,floorY+1,cz-1,"gravebound:soul_altar");
    set(cx,floorY+2,cz-1,style.light);
    // Each architectural order has its own focal arrangement and burial language.
    if(styleIndex===0){
      // Crown Ossuary: four low tombs, bone markers and a royal burial dais.
      for(const x of [-4,-2,2,4]){
        set(cx+x,floorY+1,cz-5,"minecraft:chiseled_deepslate");
        set(cx+x,floorY+2,cz-5,"minecraft:bone_block");
        set(cx+x,floorY+1,cz+5,"minecraft:chiseled_deepslate");
        set(cx+x,floorY+2,cz+5,"minecraft:bone_block");
      }
      for(const x of [-3,3]){set(cx+x,floorY+1,cz+7,"minecraft:deepslate_bricks");set(cx+x,floorY+2,cz+7,"minecraft:chiseled_deepslate");}
      set(cx,floorY+1,cz+6,"minecraft:bone_block");set(cx,floorY+2,cz+6,"minecraft:bone_block");
    }else if(styleIndex===1){
      // Veilbound Reliquary: twin void pylons and an amethyst resonance altar.
      for(const x of [-5,5]){
        for(let y=1;y<=3;y++)set(cx+x,floorY+y,cz-5,"minecraft:crying_obsidian");
        set(cx+x,floorY+4,cz-5,"minecraft:amethyst_block");
        for(let y=1;y<=3;y++)set(cx+x,floorY+y,cz+5,"minecraft:obsidian");
        set(cx+x,floorY+4,cz+5,"minecraft:crying_obsidian");
      }
      set(cx,floorY+1,cz+1,"minecraft:respawn_anchor");
      for(const x of [-2,2])set(cx+x,floorY+1,cz+1,"minecraft:amethyst_block");
    }else if(styleIndex===2){
      // Ashen Sepulchre: basalt vents and soul-fire braziers flank the nave.
      for(const x of [-5,5])for(const z of [-5,0,5]){
        set(cx+x,floorY+1,cz+z,"minecraft:polished_basalt");
        set(cx+x,floorY+2,cz+z,"minecraft:basalt");
      }
      for(const x of [-4,4]){
        set(cx+x,floorY+1,cz-6,"minecraft:magma_block");
        set(cx+x,floorY+2,cz-6,"minecraft:soul_campfire");
      }
      for(const x of [-2,2])set(cx+x,floorY+1,cz+6,"minecraft:polished_basalt");
    }else{
      // Soulfall Site: a corrupted altar sits in a basin of soul soil and sculk.
      for(const x of [-5,5])for(const z of [-5,0,5]){
        set(cx+x,floorY+1,cz+z,"minecraft:crying_obsidian");
        set(cx+x,floorY+2,cz+z,"minecraft:sculk");
      }
      for(const x of [-3,3])for(const z of [-4,4]){
        set(cx+x,floorY+1,cz+z,"minecraft:soul_sand");
        set(cx+x,floorY+2,cz+z,"minecraft:soul_lantern");
      }
      set(cx,floorY+1,cz-1,"gravebound:soul_altar");
      for(const x of [-2,2])set(cx+x,floorY+1,cz+2,"minecraft:crying_obsidian");
      for(const x of [-1,1])set(cx+x,floorY+1,cz-3,"minecraft:sculk");
    }
    // Four visible seal-plates create a telegraphed environmental trial in each order.
    // Their effect is scripted rather than relying on unpredictable vanilla block damage.
    const hazardOffsets=styleIndex===0?[[-4,0],[4,0],[-3,4],[3,4]]:styleIndex===1?[[-4,-2],[4,-2],[-4,3],[4,3]]:[[-4,-2],[4,-2],[-3,4],[3,4]];
    const hazards=hazardOffsets.map(([ox,oz],i)=>({x:cx+ox,y:floorY,z:cz+oz,kind:style.hazardKind,index:i}));
    for(const hazard of hazards)set(hazard.x,hazard.y,hazard.z,style.hazardBlock);
    // Two secondary reliquaries reward searching the nave's side alcoves.
    const cacheChests=[{x:cx-5,y:floorY+1,z:cz+7},{x:cx+5,y:floorY+1,z:cz+7}];
    for(const cache of cacheChests)set(cache.x,cache.y,cache.z,"minecraft:barrel");
    // Locked iron-bar gate. The exact centre bar is the key interaction target.
    const gateZ=cz+3;
    for(let x=-2;x<=2;x++)for(let y=1;y<=3;y++)set(cx+x,floorY+y,gateZ,"minecraft:iron_bars");
    // Vault chamber beyond the gate; its chest is stocked only after the warden falls.
    set(cx,floorY+1,cz+8,"minecraft:chest");
    set(cx,floorY+2,cz+8,style.light);
    for(const x of [-4,4]){
      set(cx+x,floorY+1,cz+7,style.trim);
      set(cx+x,floorY+2,cz+7,style.accent);
    }
    const id=keygen();
    const site={
      id,name:style.name,style:styleIndex,dimension:dimension.id,x:cx,z:cz,surfaceY,floorY,
      entrance:{x:cx,y:surfaceY,z:cz-18},lock:{x:cx,y:floorY+2,z:gateZ},
      chest:{x:cx,y:floorY+1,z:cz+8},cacheChests,hazards,warden:{x:cx,y:floorY+1,z:cz+6},
      createdAt:world.getAbsoluteTime(),vaultUnlocked:false,wardenSpawned:false,cleared:false,lootFilled:false
    };
    return {site,originals};
  }catch(e){
    for(const old of Array.from(originals.values()).reverse())try{dimension.getBlock({x:old.x,y:old.y,z:old.z})?.setType(old.typeId);}catch{}
    console.warn(`[Gravebound] crypt construction rolled back: ${e}`);return null;
  }
}
function spawnCryptEntity(dimension,site,typeId,location,role,tier=0,doctrine=null){
  let entity=null;
  try{
    entity=dimension.spawnEntity(typeId,location,{initialPersistence:true});entity.addTag("gb_crypt_entity");entity.addTag(`gb_crypt_${safeTag(site.id)}`);
    entity.setDynamicProperty("gravebound:crypt_site_id",site.id);entity.setDynamicProperty("gravebound:crypt_role",role);entity.setDynamicProperty("gravebound:crypt_doctrine",String(doctrine||role));
    entity.setDynamicProperty("gravebound:crypt_attack_next",0);entity.setDynamicProperty("gravebound:crypt_special_next",0);
    const style=CRYPT_STYLES[site.style]||CRYPT_STYLES[0];
    if(role==="keybearer"){entity.addTag("gb_crypt_keybearer");try{entity.nameTag=style.keybearerName;}catch{}}
    if(role==="warden"){
      entity.addTag("gb_crypt_warden");entity.setDynamicProperty("gravebound:crypt_phase",1);
      try{entity.nameTag=style.wardenName;}catch{}
    }
    if(role==="artillery")entity.addTag("gb_crypt_artillery");
    if(role==="flanker")entity.addTag("gb_crypt_flanker");
    if(role==="hexer")entity.addTag("gb_crypt_hexer");
    if(role==="support")entity.addTag("gb_crypt_support");
    if(tier>0){const event=tier===1?"gravebound:set_elite":tier===2?"gravebound:set_champion":"gravebound:set_legendary";try{entity.triggerEvent(event);entity.setDynamicProperty("gravebound:rank",tier);}catch{}}
    if(role==="warden")entity.addEffect("resistance",2400,{amplifier:0,showParticles:false});
    return entity;
  }catch(e){
    try{entity?.remove();}catch{}
    console.warn(`[Gravebound] crypt entity spawn ${typeId}: ${e}`);
    return null;
  }
}
function spawnCryptDefenders(dimension,site){
  const style=CRYPT_STYLES[site.style]||CRYPT_STYLES[0];const positions=[
    {x:site.x+0.5,y:site.floorY+1,z:site.z-2.5},
    {x:site.x-4.5,y:site.floorY+1,z:site.z+0.5},
    {x:site.x+4.5,y:site.floorY+1,z:site.z+0.5}
  ];
  // Soulfall’s Ashen Soulkeeper remains dormant until the corrupted altar is investigated.
  if(site.style!==3)spawnCryptEntity(dimension,site,style.keybearer,positions[0],"keybearer",2,style.keybearerRole);
  spawnCryptEntity(dimension,site,style.guards[0],positions[1],style.guardRoles[0],0);
  spawnCryptEntity(dimension,site,style.guards[1],positions[2],style.guardRoles[1],0);
}
function spawnCryptWarden(site){
  const ledger=getCryptLedger();if(!ledger)return false;const stored=ledger.sites.find(x=>x.id===site.id)||site;
  if(stored.cleared||!stored.vaultUnlocked||stored.wardenSpawned)return false;
  let dimension;try{dimension=world.getDimension(stored.dimension);}catch{return false;}
  const style=CRYPT_STYLES[stored.style]||CRYPT_STYLES[0];const tier=stored.style===2?3:2;
  // A warden may exist even when the previous attempt to persist
  // wardenSpawned failed. Reconcile by site ID instead of spawning duplicates.
  try{
    const existing=dimension.getEntities({tags:["gb_crypt_warden"],location:stored.warden,maxDistance:18})
      .find(entity=>String(entity.getDynamicProperty("gravebound:crypt_site_id")||"")===stored.id);
    if(existing){
      stored.wardenSpawned=true;
      if(!saveCryptLedger(ledger))console.warn("[Gravebound] existing crypt warden found but its ledger flag could not be saved.");
      return false;
    }
  }catch{}
  const entity=spawnCryptEntity(dimension,stored,style.warden,stored.warden,"warden",tier,style.wardenPattern);
  if(!entity)return false;
  stored.wardenSpawned=true;
  if(!saveCryptLedger(ledger))console.warn("[Gravebound] crypt warden spawned but its ledger flag could not be saved; site-bound entity detection prevents duplicate spawns.");
  // The warden's awakening is visible and audible from inside the reliquary.
  try{ringFX(dimension,stored.warden,5,24);burstFX(dimension,stored.warden,4);particle(dimension,"void_rift",{x:stored.x,y:stored.floorY+2,z:stored.z+6});soundFX(dimension,"ritual_bind",stored.warden,1,0.58);}catch{}
  return true;
}
function generateNaturalCryptAt(dimension,cx,cz,surfaceY,styleIndex){
  const ledger=getCryptLedger();if(!ledger)return null;const settings=getAdminSettings();
  if(dimension.id!=="minecraft:overworld")return null;
  const spacing= Math.round(270/Math.max(0.5,settings.cryptDensity));
  if(cryptNear(ledger,dimension.id,cx,cz,spacing)||!ensureCryptLedgerCapacity(ledger))return null;
  const built=buildNaturalCrypt(dimension,cx,cz,surfaceY,styleIndex);if(!built)return null;
  ledger.sites.push(built.site);
  if(!saveCryptLedger(ledger)){
    for(const old of Array.from(built.originals.values()).reverse())try{dimension.getBlock({x:old.x,y:old.y,z:old.z})?.setType(old.typeId);}catch{}
    return null;
  }
  spawnCryptDefenders(dimension,built.site);
  try{ringFX(dimension,built.site.entrance,3,18);particle(dimension,"grave_rune",{x:cx,y:surfaceY+0.1,z:cz-18});soundFX(dimension,"ritual_bind",built.site.entrance,0.7,0.5);}catch{}
  return built.site;
}
function tryGenerateCryptNearPlayer(player,forced=false){
  if(player.dimension.id!=="minecraft:overworld")return null;
  const settings=getAdminSettings();if(!forced&&!settings.naturalCrypts)return null;
  if(!forced&&Math.random()>Math.min(0.92,0.42*settings.cryptDensity))return null;
  const attempts=forced?6:5;const minHeight=player.dimension.heightRange?.min??-64;
  let worldSpawn=null;if(!forced){try{worldSpawn=world.getDefaultSpawnLocation();}catch{}}
  for(let n=0;n<attempts;n++){
    const angle=Math.random()*Math.PI*2;const range=forced?28+Math.random()*12:72+Math.random()*24;
    const cx=Math.floor(player.location.x+Math.cos(angle)*range),cz=Math.floor(player.location.z+Math.sin(angle)*range);
    if(!forced&&worldSpawn&&Math.hypot(cx-worldSpawn.x,cz-worldSpawn.z)<128)continue;
    const top=cryptSurface(player.dimension,cx,cz,minHeight);if(!top||!CRYPT_SURFACE_BLOCKS.has(top.typeId))continue;
    const styleIndex=Math.floor(Math.random()*CRYPT_STYLES.length);
    const site=generateNaturalCryptAt(player.dimension,cx,cz,top.location.y,styleIndex);if(site)return site;
  }
  return null;
}
function naturalCryptSpawn(){
  const settings=getAdminSettings();if(!settings.naturalCrypts)return;
  try{if(world.getDifficulty()==="peaceful")return;}catch{}
  // Crypt defenders are hostile too: apply the same nocturnal and respawn-safety rules as wild hunts.
  let timeOfDay=0;try{timeOfDay=world.getAbsoluteTime()%24000;}catch{return;}
  if(timeOfDay<13000||timeOfDay>23000)return;
  let worldSpawn=null;try{worldSpawn=world.getDefaultSpawnLocation();}catch{}
  const players=world.getAllPlayers().filter(p=>{
    try{
      if(p.dimension.id!=="minecraft:overworld")return false;
      if(Date.now()<Number(p.getDynamicProperty("gravebound:spawn_grace_until")||0))return false;
      if(worldSpawn&&Math.hypot(p.location.x-worldSpawn.x,p.location.z-worldSpawn.z)<160)return false;
      return true;
    }catch{return false;}
  });
  if(!players.length)return;
  // At most one crypt is generated per cycle across the world to limit terrain work.
  const player=players[Math.floor(Math.random()*players.length)];
  const site=tryGenerateCryptNearPlayer(player,false);
  if(site)say(player,"A buried structure has surfaced somewhere in the surrounding wilds. Follow the broken stone arch and the cold soul-lantern glow.");
}
function handleCryptGateInteraction(player,block){
  if(!block||block.typeId!=="minecraft:iron_bars")return false;
  const loc=block.location;const ledger=getCryptLedger();if(!ledger){say(player,"Crypt records are unavailable. The gate remains sealed.");return true;}
  const site=ledger.sites.find(x=>!x.cleared&&x.dimension===player.dimension.id&&x.lock&&x.lock.x===loc.x&&x.lock.y===loc.y&&x.lock.z===loc.z);
  if(!site)return false;
  // Recover the physical gate if the unlock record committed but the earlier
  // attempt had to restore blocks after an ambiguous read-back failure.
  if(site.vaultUnlocked){
    try{
      for(let x=-2;x<=2;x++)for(let y=1;y<=3;y++)player.dimension.getBlock({x:site.x+x,y:site.floorY+y,z:site.z+3})?.setType("minecraft:air");
    }catch(e){say(player,"The saved vault is unlocked, but its gate could not be reopened: "+String(e).slice(0,80));return true;}
    if(!site.wardenSpawned&&!spawnCryptWarden(site))say(player,"The vault is open, but its warden has not awakened yet.");
    return true;
  }
  if(countItem(player,"gravebound:grave_key")<1){say(player,"The reliquary gate is sealed. Find and defeat the keybearer in the outer nave.");return true;}
  if(!takeItem(player,"gravebound:grave_key",1)){say(player,"The crypt key could not be used.");return true;}
  const opened=[];
  try{
    for(let x=-2;x<=2;x++)for(let y=1;y<=3;y++){
      const block=player.dimension.getBlock({x:site.x+x,y:site.floorY+y,z:site.z+3});
      if(!block)throw new Error("gate block is unavailable");
      opened.push({block,typeId:block.typeId});
      block.setType("minecraft:air");
    }
  }catch(e){
    for(const entry of opened.reverse())try{entry.block.setType(entry.typeId);}catch{}
    give(player,"gravebound:grave_key",1);
    say(player,"The gate could not be opened safely; its blocks were restored and the key was returned.");
    console.warn("[Gravebound] crypt gate block transaction failed: "+e);
    return true;
  }
  site.vaultUnlocked=true;
  if(!saveCryptLedger(ledger)){
    site.vaultUnlocked=false;
    for(const entry of opened.reverse())try{entry.block.setType(entry.typeId);}catch{}
    say(player,"The world ledger could not confirm the gate unlock. The gate was restored; the key was consumed to avoid a possible duplicate if the save actually committed.");
    return true;
  }
  say(player,site.name+": the reliquary seal breaks. Something ancient stirs beyond the bars.");
  if(!spawnCryptWarden(site))say(player,"The vault opened, but its warden could not awaken yet. Step away and return; the seal remains broken.");
  return true;
}
function dropCryptKey(dead,killer){
  const siteId=String(dead.getDynamicProperty("gravebound:crypt_site_id")||"");const ledger=getCryptLedger();if(!ledger)return;const site=ledger.sites.find(x=>x.id===siteId);
  if(!site||site.cleared||site.keyDropped)return;
  const recipient=killer&&killer.typeId==="minecraft:player"?killer:nearestPlayerInDimension(dead.dimension,dead.location,28);
  if(!recipient)return;
  // Persist the one-way key claim before physical delivery. A failed write
  // must never leave a free key in the recipient's inventory.
  site.keyDropped=true;
  if(!saveCryptLedger(ledger)){site.keyDropped=false;console.warn("[Gravebound] crypt key delivery cancelled because the site claim could not be committed.");return;}
  if(!give(recipient,"gravebound:grave_key",1)){
    site.keyDropped=false;
    if(!saveCryptLedger(ledger))console.warn("[Gravebound] Grave Key delivery failed and its retry flag could not be restored.");
    return;
  }
  say(recipient,`The crypt keybearer falls. A Grave Key has been recovered for ${site.name}'s sealed vault.`);
}
function fillCryptLootChest(dimension,site){
  let mainFilled=false;
  const fill=(location,loot)=>{
    try{
      const container=dimension.getBlock(location)?.getComponent("minecraft:inventory")?.container;if(!container)return false;
      for(const [id,count] of loot){const overflow=container.addItem(new ItemStack(id,count));if(overflow)dimension.spawnItem(overflow,{x:location.x+0.5,y:location.y+0.6,z:location.z+0.5});}
      return true;
    }catch(e){console.warn(`[Gravebound] crypt cache reward: ${e}`);return false;}
  };
  mainFilled=fill(site.chest,[["gravebound:soul_core",1],["gravebound:ancient_soul",4],["gravebound:void_soul",3],["gravebound:sovereign_soul",1],["minecraft:diamond",4],["minecraft:gold_ingot",8]]);
  // Side reliquaries are deliberately smaller; the central vault remains the main prize.
  for(const cache of site.cacheChests||[])fill(cache,[["gravebound:ancient_soul",1],["gravebound:raw_soul",3],["minecraft:gold_ingot",3],["minecraft:iron_ingot",4]]);
  return mainFilled;
}
function grantCryptCompletionReward(player,site){
  const profile=getProfile(player);let profileBefore;
  try{profileBefore=snapshotProfileState(profile);}catch{return false;}
  if(!Array.isArray(profile.cryptRewardClaims))profile.cryptRewardClaims=[];
  if(profile.cryptRewardClaims.includes(site.id))return true;
  const siphon=Number(player.getDynamicProperty("gravebound:siphon_until")||0)>Date.now();
  const rewards=[["ancient",3],["void",2]];
  for(const [kind,baseAmount] of rewards){
    const amount=baseAmount*(siphon?2:1),traits=TRAITS[kind]||TRAITS.raw,q=qualityFor(kind);
    for(let i=0;i<amount;i++){
      profile.souls[kind]=(profile.souls[kind]||0)+1;
      const potential=Math.min(5,Math.max(1,q[1]+(Math.random()<0.2?1:0)));
      profile.soulRecords.push({kind,quality:q[0],potential,trait:traits[Math.floor(Math.random()*traits.length)],source:`crypt:${site.name}`.slice(0,64),stamp:Date.now()});
    }
    profile.xp+=amount*(kind==="ancient"?16:14);
  }
  profile.cryptsSealed=(Number(profile.cryptsSealed)||0)+1;
  profile.cryptRewardClaims.push(site.id);
  // A pending site is retained in the world ledger until this receipt is saved
  // and acknowledged. 256 receipts safely exceed the 36-site world-ledger cap.
  profile.cryptRewardClaims=profile.cryptRewardClaims.slice(-256);
  if(!updateRank(player,profile)){
    restoreProfileState(profile,profileBefore);
    console.warn(`[Gravebound] crypt reward for ${site.id} was not committed; it remains queued.`);
    return false;
  }
  say(player,`${site.name} sealed. The vault's treasury is now yours; crypt completion recorded in your Dossier.`);
  try{
    const dimension=world.getDimension(site.dimension),pos={x:Number(site.x)+0.5,y:Number(site.floorY)+1,z:Number(site.z)+0.5};
    particle(dimension,"soul_mote",{x:pos.x,y:pos.y+0.7,z:pos.z});
    particle(dimension,"grave_rune",{x:pos.x+0.35,y:pos.y+0.8,z:pos.z});
  }catch{}
  return true;
}
function processPendingCryptCompletionRewards(player){
  try{
    const ledger=getCryptLedger();if(!ledger)return 0;let changed=false,processed=0;
    for(const site of ledger.sites){
      if(!Array.isArray(site.rewardPending)||!site.rewardPending.includes(String(player.id)))continue;
      if(!grantCryptCompletionReward(player,site))continue;
      site.rewardPending=site.rewardPending.filter(id=>id!==String(player.id));
      changed=true;processed++;
    }
    if(changed&&!saveCryptLedger(ledger))console.warn("[Gravebound] crypt reward receipt saved, but world-ledger acknowledgement failed; duplicate payment is blocked by the player receipt.");
    return processed;
  }catch(e){console.warn(`[Gravebound] pending crypt rewards failed: ${e}`);return 0;}
}
function completeCryptSite(dead,killer){
  const siteId=String(dead.getDynamicProperty("gravebound:crypt_site_id")||"");const ledger=getCryptLedger();if(!ledger)return false;const site=ledger.sites.find(x=>x.id===siteId);
  if(!site||site.cleared)return false;
  let prior;
  try{prior=JSON.parse(JSON.stringify(site));}catch{return false;}
  const party=world.getAllPlayers().filter(p=>p.dimension.id===dead.dimension.id&&distance(p.location,dead.location)<=34);
  const recipientIds=new Set(party.map(p=>String(p.id)));
  if(killer?.typeId==="minecraft:player")recipientIds.add(String(killer.id));
  else if(killer?.hasTag?.("gb_owned")){const owner=String(killer.getDynamicProperty("gravebound:owner")||"");if(owner){recipientIds.add(owner);const ownerPlayer=world.getAllPlayers().find(p=>String(p.id)===owner);if(ownerPlayer&&!party.some(p=>String(p.id)===owner))party.push(ownerPlayer);}}
  site.cleared=true;site.wardenSpawned=true;site.clearedAt=world.getAbsoluteTime();
  site.rewardPending=Array.from(new Set([...(Array.isArray(site.rewardPending)?site.rewardPending:[]),...recipientIds]));
  // The recipient queue and one-way completion flag are committed together,
  // before chest changes or any player reward is delivered.
  if(!saveCryptLedger(ledger)){
    for(const key of Object.keys(site))delete site[key];
    Object.assign(site,prior);
    console.warn("[Gravebound] crypt completion cancelled because its reward queue could not be saved.");
    return false;
  }
  site.lootFilled=fillCryptLootChest(dead.dimension,site);
  if(!saveCryptLedger(ledger))console.warn("[Gravebound] crypt completion was saved, but chest-fill status could not be persisted.");
  try{for(const entity of dead.dimension.getEntities({tags:["gb_crypt_entity"]}))if(entity.id!==dead.id&&String(entity.getDynamicProperty("gravebound:crypt_site_id")||"")===siteId)entity.kill();}catch{}
  CRYPT_RUNTIME.delete(siteId);
  for(const player of party)processPendingCryptCompletionRewards(player);
  if(killer?.typeId==="minecraft:player"&&!party.some(p=>p.id===killer.id))processPendingCryptCompletionRewards(killer);
  try{ringFX(dead.dimension,dead.location,7,34);burstFX(dead.dimension,dead.location,5);particle(dead.dimension,"soulstorm_vortex",{x:dead.location.x,y:dead.location.y+1,z:dead.location.z});soundFX(dead.dimension,"ritual_bind",dead.location,1,0.5);}catch{}
  return true;
}
function nearestPlayerInDimensionSafe(dimensionId,location,radius){
  try{return nearestPlayerInDimension(world.getDimension(dimensionId),location,radius);}catch{return null;}
}
const CRYPT_RUNTIME = new Map();
function cryptSiteCentre(site){return {x:site.x+0.5,y:site.floorY+1,z:site.z+0.5};}
function updateCryptWardenPhase(entity,site){
  try{
    const health=entity.getComponent("minecraft:health");if(!health)return;
    const ratio=health.currentValue/Math.max(1,health.effectiveMax||health.currentValue||1);
    const phase=ratio<=0.30?3:ratio<=0.66?2:1;
    let old=Number(entity.getDynamicProperty("gravebound:crypt_phase")||1);
    if(!Number.isFinite(old)||old<1)old=1;
    if(phase<=old)return;
    entity.setDynamicProperty("gravebound:crypt_phase",phase);
    if(phase>=3)entity.triggerEvent("gravebound:set_legendary");
    else if(site.style!==2)entity.triggerEvent("gravebound:set_champion");
    entity.addEffect("strength",520,{amplifier:phase-1,showParticles:false});
    entity.addEffect("resistance",520,{amplifier:phase-1,showParticles:false});
    if(site.style===1)entity.addEffect("speed",360,{amplifier:phase-1,showParticles:false});
    const style=CRYPT_STYLES[site.style]||CRYPT_STYLES[0];
    // A new protector enters at each crossed threshold, including damage spikes that skip a stage.
    for(let ascension=old+1;ascension<=phase;ascension++){
      const addIndex=ascension-2;if(addIndex<0||addIndex>=style.guards.length)continue;
      const angle=ascension*Math.PI/2;const loc={x:site.x+Math.cos(angle)*4.5,y:site.floorY+1,z:site.z+Math.sin(angle)*4.5};
      spawnCryptEntity(entity.dimension,site,style.guards[addIndex],loc,style.guardRoles[addIndex],ascension>=3?1:0);
    }
    try{
      ringFX(entity.dimension,entity.location,4+phase,24);burstFX(entity.dimension,{x:entity.location.x,y:entity.location.y+0.5,z:entity.location.z},phase+1);
      const fx=site.style===0?"bone_shard":site.style===1?"void_rift":"blood_hex";
      particle(entity.dimension,fx,{x:entity.location.x,y:entity.location.y+1.6,z:entity.location.z});
      soundFX(entity.dimension,"ritual_bind",entity.location,0.9,0.52);
    }catch{}
    for(const player of world.getAllPlayers()){
      try{if(player.dimension.id===site.dimension&&distance(player.location,cryptSiteCentre(site))<=28)say(player,`${style.wardenName} enters Phase ${phase}. The reliquary summons another defender.`);}catch{}
    }
  }catch(e){console.warn(`[Gravebound] crypt warden phase: ${e}`);}
}
function cryptWardenSignature(entity,target,site,now){
  const next=Number(entity.getDynamicProperty("gravebound:crypt_special_next")||0);if(now<next)return;
  const phase=Math.max(1,Number(entity.getDynamicProperty("gravebound:crypt_phase")||1));
  entity.setDynamicProperty("gravebound:crypt_special_next",now+(phase>=3?145:phase===2?165:190));
  const dim=entity.dimension,style=CRYPT_STYLES[site.style]||CRYPT_STYLES[0];
  const mark={x:target.location.x,y:target.location.y,z:target.location.z};
  const radius=style.wardenPattern==="execution"?3.0+phase*0.55:style.wardenPattern==="rift"?2.7+phase*0.5:2.9+phase*0.55;
  try{
    ringFX(dim,mark,radius,22);
    const fx=style.wardenPattern==="execution"?"grave_sigil":style.wardenPattern==="rift"?"abyssal_eye":"blood_hex";
    particle(dim,fx,{x:mark.x,y:mark.y+0.15,z:mark.z});
    if(style.wardenPattern==="execution")lineFX(dim,{x:entity.location.x,y:entity.location.y+1,z:entity.location.z},{x:mark.x,y:mark.y+0.7,z:mark.z},12);
    if(style.wardenPattern==="rift")particle(dim,"void_rift",{x:mark.x,y:mark.y+0.9,z:mark.z});
    if(style.wardenPattern==="inferno")particle(dim,"wraith_flame",{x:mark.x,y:mark.y+0.5,z:mark.z});
    soundFX(dim,"spell_cast",mark,0.8,style.wardenPattern==="inferno"?0.52:0.64);
    system.runTimeout(()=>{
      try{
        if(!entity.isValid)return;
        const victims=world.getAllPlayers().filter(p=>p.dimension.id===site.dimension&&distance(p.location,mark)<=radius);
        for(const victim of victims){
          const damage=style.wardenPattern==="execution"?8+phase*2:style.wardenPattern==="rift"?7+phase*2:9+phase*2;
          victim.applyDamage(damage,{cause:"magic",damagingEntity:entity});
          if(style.wardenPattern==="execution")victim.addEffect("weakness",55+phase*15,{amplifier:phase>=3?1:0,showParticles:false});
          else if(style.wardenPattern==="rift"){
            victim.addEffect("slowness",65+phase*15,{amplifier:phase>=3?1:0,showParticles:false});
            const dx=entity.location.x-victim.location.x,dz=entity.location.z-victim.location.z,len=Math.max(0.01,Math.sqrt(dx*dx+dz*dz));
            victim.applyImpulse({x:dx/len*0.22,y:0.035,z:dz/len*0.22});
          }else{
            victim.addEffect("slowness",50+phase*12,{amplifier:0,showParticles:false});
            victim.addEffect("weakness",45,{amplifier:0,showParticles:false});
          }
        }
        if(victims.length){burstFX(dim,mark,phase+2);particle(dim,style.wardenPattern==="execution"?"bone_splinter":style.wardenPattern==="rift"?"void_collapse":"soul_burst",{x:mark.x,y:mark.y+0.6,z:mark.z});soundFX(dim,"spell_impact",mark,0.88,0.56);}
      }catch(e){console.warn(`[Gravebound] crypt signature ${style.wardenPattern}: ${e}`);}
    },style.wardenPattern==="rift"?28:24);
  }catch{}
}
function updateCryptHazards(ledger,now){
  for(const site of ledger.sites){
    if(site.cleared||!Array.isArray(site.hazards)||!site.hazards.length)continue;
    const centre=cryptSiteCentre(site);
    const players=world.getAllPlayers().filter(p=>{try{return p.dimension.id===site.dimension&&distance(p.location,centre)<=14;}catch{return false;}});
    if(!players.length)continue;
    let state=CRYPT_RUNTIME.get(site.id);
    if(!state){state={hazardNext:now+180,hazardIndex:-1};CRYPT_RUNTIME.set(site.id,state);}
    if(now<state.hazardNext)continue;
    state.hazardNext=now+220+Math.floor(Math.random()*80);
    state.hazardIndex=(state.hazardIndex+1)%site.hazards.length;
    const hazard=site.hazards[state.hazardIndex];const mark={x:hazard.x+0.5,y:hazard.y+1,z:hazard.z+0.5};
    const kind=hazard.kind;
    try{
      ringFX(players[0].dimension,mark,2.4,18);
      const fx=kind==="bone_surge"?"bone_shard":kind==="veil_collapse"?"void_rift":"blood_hex";
      particle(players[0].dimension,fx,{x:mark.x,y:mark.y+0.25,z:mark.z});
      soundFX(players[0].dimension,"spell_cast",mark,0.55,kind==="ash_vent"?0.48:0.7);
    }catch{}
    system.runTimeout(()=>{
      try{
        const dim=world.getDimension(site.dimension);
        const victims=world.getAllPlayers().filter(p=>p.dimension.id===site.dimension&&distance(p.location,mark)<=2.35);
        for(const victim of victims){
          victim.applyDamage(kind==="ash_vent"?7:kind==="bone_surge"?6:5,{cause:"magic"});
          if(kind==="bone_surge")victim.addEffect("weakness",45,{amplifier:0,showParticles:false});
          else if(kind==="veil_collapse")victim.addEffect("slowness",65,{amplifier:0,showParticles:false});
          else victim.addEffect("slowness",40,{amplifier:0,showParticles:false});
          particle(dim,kind==="bone_surge"?"bone_splinter":kind==="veil_collapse"?"void_collapse":"soul_burst",{x:victim.location.x,y:victim.location.y+0.5,z:victim.location.z});
        }
      }catch{}
    },26);
  }
}
function updateCryptEncounters(){
  const now=world.getAbsoluteTime();
  const ledger=getCryptLedger();if(!ledger)return;
  const sitesById=new Map(ledger.sites.map(site=>[site.id,site]));
  for(const site of ledger.sites){
    if(site.cleared||!site.vaultUnlocked||site.wardenSpawned)continue;
    const player=nearestPlayerInDimensionSafe(site.dimension,site.warden,24);
    if(player)spawnCryptWarden(site);
  }
  updateCryptHazards(ledger,now);
  for(const dimension of allDimensions()){
    let enemies=[];try{enemies=dimension.getEntities({tags:["gb_crypt_entity"]});}catch{continue;}
    for(const entity of enemies){
      try{
        const siteId=String(entity.getDynamicProperty("gravebound:crypt_site_id")||"");
        const site=sitesById.get(siteId);if(!site||site.cleared)continue;
        const target=nearestPlayerInDimension(dimension,entity.location,32);if(!target||distance(target.location,cryptSiteCentre(site))>23)continue;
        const d=distance(entity.location,target.location);const isWarden=entity.hasTag("gb_crypt_warden");
        const role=String(entity.getDynamicProperty("gravebound:crypt_role")||"guard");
        const doctrine=String(entity.getDynamicProperty("gravebound:crypt_doctrine")||role);
        if(isWarden)updateCryptWardenPhase(entity,site);
        if(d>2.6){
          const dx=target.location.x-entity.location.x,dz=target.location.z-entity.location.z,len=Math.max(0.01,Math.sqrt(dx*dx+dz*dz));
          const speed=role==="flanker"?0.095:isWarden?0.055:0.072;
          entity.applyImpulse({x:(dx/len)*speed,y:0.012,z:(dz/len)*speed});
        }
        let attackNext=Number(entity.getDynamicProperty("gravebound:crypt_attack_next")||0);
        if(d<=2.9&&now>=attackNext){
          entity.setDynamicProperty("gravebound:crypt_attack_next",now+(isWarden?42:role==="bruiser"?48:36));
          target.applyDamage(isWarden?8:(role==="bruiser"||doctrine==="bruiser")?7:3.5,{cause:"entityAttack",damagingEntity:entity});
          if(isWarden){target.addEffect("weakness",45,{amplifier:0,showParticles:false});particle(dimension,"bone_shard",{x:target.location.x,y:target.location.y+1,z:target.location.z});}
          else particle(dimension,"necrotic_ash",{x:target.location.x,y:target.location.y+0.8,z:target.location.z});
        }
        let specialNext=Number(entity.getDynamicProperty("gravebound:crypt_special_next")||0);
        if(role==="keybearer"&&doctrine==="duelist"&&d>=3&&d<=15&&now>=specialNext){
          entity.setDynamicProperty("gravebound:crypt_special_next",now+125);
          const dx=target.location.x-entity.location.x,dz=target.location.z-entity.location.z,len=Math.max(0.01,Math.sqrt(dx*dx+dz*dz));
          entity.addEffect("speed",70,{amplifier:2,showParticles:false});
          entity.applyImpulse({x:dx/len*0.16,y:0.035,z:dz/len*0.16});
          particle(dimension,"wraith_afterimage",{x:entity.location.x,y:entity.location.y+0.7,z:entity.location.z});
        }else if(role==="keybearer"&&doctrine==="bruiser"&&d>=3&&d<=9&&now>=specialNext){
          entity.setDynamicProperty("gravebound:crypt_special_next",now+155);
          const mark={x:target.location.x,y:target.location.y,z:target.location.z};ringFX(dimension,mark,2.7,18);particle(dimension,"bone_ward",{x:mark.x,y:mark.y+0.2,z:mark.z});
          system.runTimeout(()=>{try{if(!entity.isValid||!target.isValid||distance(target.location,mark)>2.7)return;target.applyDamage(8,{cause:"entityAttack",damagingEntity:entity});target.addEffect("weakness",55,{amplifier:0,showParticles:false});burstFX(dimension,mark,2);}catch{}},20);
        }else if(role==="artillery"&&d>=6&&d<=19&&now>=specialNext){
          entity.setDynamicProperty("gravebound:crypt_special_next",now+135);
          const mark={x:target.location.x,y:target.location.y,z:target.location.z};
          lineFX(dimension,{x:entity.location.x,y:entity.location.y+1,z:entity.location.z},{x:mark.x,y:mark.y+0.7,z:mark.z},10);
          particle(dimension,"soul_lance",{x:entity.location.x,y:entity.location.y+1,z:entity.location.z});soundFX(dimension,"spell_cast",mark,0.45,0.82);
          system.runTimeout(()=>{try{if(!entity.isValid||!target.isValid||distance(target.location,mark)>2.2)return;target.applyDamage(5,{cause:"magic",damagingEntity:entity});target.addEffect("slowness",35,{amplifier:0,showParticles:false});particle(dimension,"soul_burst",{x:mark.x,y:mark.y+0.7,z:mark.z});}catch{}},14);
        }else if(role==="flanker"&&d>=4&&d<=17&&now>=specialNext){
          entity.setDynamicProperty("gravebound:crypt_special_next",now+115);
          const dx=target.location.x-entity.location.x,dz=target.location.z-entity.location.z,len=Math.max(0.01,Math.sqrt(dx*dx+dz*dz));
          const side=Number(entity.getDynamicProperty("gravebound:crypt_flank_side")||1)>=0?1:-1;
          entity.setDynamicProperty("gravebound:crypt_flank_side",-side);entity.addEffect("speed",55,{amplifier:1,showParticles:false});
          entity.applyImpulse({x:(dx/len)*0.025+(-dz/len)*0.11*side,y:0.02,z:(dz/len)*0.025+(dx/len)*0.11*side});
          particle(dimension,"wraith_afterimage",{x:entity.location.x,y:entity.location.y+0.6,z:entity.location.z});
        }else if((role==="hexer"||doctrine==="hexer")&&d<=13&&now>=specialNext){
          entity.setDynamicProperty("gravebound:crypt_special_next",now+160);
          target.addEffect("weakness",75,{amplifier:0,showParticles:false});target.addEffect("poison",35,{amplifier:0,showParticles:false});
          particle(dimension,"blood_hex",{x:target.location.x,y:target.location.y+1,z:target.location.z});soundFX(dimension,"spell_cast",target.location,0.42,0.62);
        }else if(role==="support"&&now>=specialNext){
          entity.setDynamicProperty("gravebound:crypt_special_next",now+120);
          for(const ally of dimension.getEntities({location:entity.location,maxDistance:9,tags:["gb_crypt_entity"]})){
            if(ally.id!==entity.id&&String(ally.getDynamicProperty("gravebound:crypt_site_id")||"")===siteId){ally.addEffect("resistance",65,{amplifier:0,showParticles:false});ally.addEffect("regeneration",55,{amplifier:0,showParticles:false});}
          }
          particle(dimension,"soul_arc",{x:entity.location.x,y:entity.location.y+1,z:entity.location.z});
        }
        if(isWarden&&d>=3&&d<=16)cryptWardenSignature(entity,target,site,now);
      }catch(e){console.warn(`[Gravebound] crypt encounter update: ${e}`);}
    }
  }
}

function updateCryptDiscoveries(){
  const ledger=getCryptLedger();if(!ledger||!ledger.sites.length)return;
  for(const player of world.getAllPlayers()){
    if(player.dimension.id!=="minecraft:overworld")continue;
    const profile=getProfile(player);let dirty=false;
    for(const site of ledger.sites){
      if(site.dimension!==player.dimension.id||(profile.cryptDiscoveries||[]).includes(site.id))continue;
      if(distance(player.location,site.entrance)>24)continue;
      profile.cryptDiscoveries.push(site.id);profile.cryptDiscoveries=profile.cryptDiscoveries.slice(-80);dirty=true;
      say(player,`You have discovered ${site.name}. A buried entrance lies close by; the keybearer guards its sealed reliquary.`);
      try{particle(player.dimension,"grave_rune",{x:site.entrance.x+0.5,y:site.entrance.y+0.4,z:site.entrance.z+0.5});soundFX(player.dimension,"ritual_bind",site.entrance,0.55,0.72);}catch{}
    }
    if(dirty)saveProfile(player,profile);
  }
}

// Guard orders are spatial anchors, not permission to roam.
// Unassigned guards make a slow, deterministic four-point patrol around the order location.
// Assigned multi-unit squads retain their configured formation around the same fixed anchor.
function updateOwnedGuardMovement(){
  for(const player of world.getAllPlayers()){
    let units=[];try{units=ownedUnits(player);}catch{continue;}
    let profile;try{profile=getProfile(player);}catch{}
    const now=world.getAbsoluteTime();
    for(const entity of units){
      try{
        if(entity.dimension.id!==player.dimension.id)continue;
        if(String(entity.getDynamicProperty("gravebound:command")||"follow")!=="guard")continue;
        const anchor=entity.getDynamicProperty("gravebound:guard_pos");
        if(!anchor||![anchor.x,anchor.y,anchor.z].every(Number.isFinite))continue;
        const slot=Number(entity.getDynamicProperty("gravebound:squad_slot")||0)-1;
        if(profile&&slot>=0&&slot<4&&squadMembers(player,profile,slot,units).length>=2)continue;
        const nearby=hostileNear(entity,10);
        if(isUnitActivelyEngaged(entity,now,nearby))continue;
        const dx=entity.location.x-anchor.x,dz=entity.location.z-anchor.z;
        const radius=Math.hypot(dx,dz);
        let target;
        if(radius>7.2){
          target={x:anchor.x,y:anchor.y,z:anchor.z};
        }else{
          const key=String(entity.getDynamicProperty("gravebound:unit_key")||entity.id||"guard");
          let hash=0;for(let i=0;i<key.length;i++)hash=(Math.imul(hash,31)+key.charCodeAt(i))|0;
          const phase=((hash>>>0)%4);
          const patrolIndex=(Math.floor(now/240)+phase)%4;
          const angle=patrolIndex*(Math.PI/2);
          const patrolRadius=3.6;
          target={x:anchor.x+Math.cos(angle)*patrolRadius,y:anchor.y,z:anchor.z+Math.sin(angle)*patrolRadius};
        }
        if(Math.hypot(target.x-entity.location.x,target.z-entity.location.z)<1.65)continue;
        const point=findLegionNavigationPoint(entity.dimension,target.x,target.z,target.y,entity);
        if(!point)continue;
        const vx=point.x-entity.location.x,vz=point.z-entity.location.z;
        const d=Math.max(0.01,Math.hypot(vx,vz));
        const velocity=entity.getVelocity();
        const along=(velocity.x*vx+velocity.z*vz)/d;
        const desired=radius>7.2?0.22:0.12;
        const deficit=desired-along;
        if(deficit<=0.02)continue;
        const push=Math.min(0.075,Math.max(0.018,deficit*0.42));
        entity.applyImpulse({x:(vx/d)*push,y:point.y-entity.location.y>0.9&&velocity.y<0.08?0.025:0,z:(vz/d)*push});
      }catch{}
    }
  }
}
function updateOwnedFollowMovement(){
  for(const player of world.getAllPlayers()){
    let units=[];
    try{units=ownedUnits(player);}catch{continue;}
    const now=world.getAbsoluteTime();
    for(const entity of units){
      try{
        if(entity.dimension.id!==player.dimension.id)continue;
        if(String(entity.getDynamicProperty("gravebound:command")||"follow")!=="follow")continue;
        const dx=player.location.x-entity.location.x,dz=player.location.z-entity.location.z;
        const d=Math.hypot(dx,dz);
        if(d<=3.15)continue;
        // Nearby enemies alone must not freeze a follower. Pause only after this unit
        // has actually dealt or taken hostile damage recently; otherwise keep moving
        // toward its owner while native targeting decides whether to engage.
        const nearbyHostiles=hostileNear(entity,10);
        if(isUnitActivelyEngaged(entity,now,nearbyHostiles))continue;
        const waypoint=findLegionNavigationPoint(entity.dimension,player.location.x,player.location.z,player.location.y,entity)
          ||{x:player.location.x,y:player.location.y,z:player.location.z};
        const vx=waypoint.x-entity.location.x,vz=waypoint.z-entity.location.z;
        const horizontal=Math.max(0.01,Math.hypot(vx,vz));
        const dirX=vx/horizontal,dirZ=vz/horizontal;
        const velocity=entity.getVelocity();
        const forwardSpeed=velocity.x*dirX+velocity.z*dirZ;
        const desiredSpeed=d>24?0.36:d>12?0.31:d>6?0.25:0.17;
        const deficit=desiredSpeed-forwardSpeed;
        if(deficit<=0.025)continue;
        const maxPush=d>24?0.13:d>12?0.11:d>6?0.085:0.055;
        const push=Math.max(0.025,Math.min(maxPush,deficit*0.55));
        const lateralSpeed=velocity.x*dirZ-velocity.z*dirX;
        const lateralCorrection=Math.max(-0.035,Math.min(0.035,-lateralSpeed*0.18));
        const heightDelta=waypoint.y-entity.location.y;
        let vertical=0;
        if(isLegionFlyer(entity))vertical=Math.max(-0.065,Math.min(0.065,heightDelta*0.045));
        else if(heightDelta>0.9&&velocity.y<0.08)vertical=0.035;
        entity.applyImpulse({
          x:dirX*push+dirZ*lateralCorrection,
          y:vertical,
          z:dirZ*push-dirX*lateralCorrection
        });
        entity.setDynamicProperty("gravebound:follow_assist_tick",now);
      }catch{}
    }
  }
}
function boneGuardAbilityPulse(entity,now){
  if(!entity||!entity.isValid||entity.typeId!=="gravebound:skeletal_thrall"||entity.hasTag("gb_temporary")||entity.hasTag("gb_boss"))return;
  const stage=ensureBattleRankMigration(entity);
  const at={x:entity.location.x,y:entity.location.y+0.9,z:entity.location.z};
  if(stage>=3){
    const auraNext=Number(entity.getDynamicProperty("gravebound:bone_guard_aura_next")||0);
    if(now>=auraNext){entity.setDynamicProperty("gravebound:bone_guard_aura_next",now+40);particle(entity.dimension,"wraith_flame",{x:entity.location.x+0.25,y:entity.location.y+1.05,z:entity.location.z});if(stage===4)particle(entity.dimension,"grave_rune",{x:entity.location.x,y:entity.location.y+1.35,z:entity.location.z});}
  }
  const next=Number(entity.getDynamicProperty("gravebound:bone_guard_ability_next")||0);if(now<next)return;
  if(stage===0){const target=hostileNear(entity,3.4)[0];if(!target)return;entity.setDynamicProperty("gravebound:bone_guard_ability_next",now+100);entity.addEffect("resistance",36,{amplifier:0,showParticles:false});target.addEffect("slowness",24,{amplifier:0,showParticles:false});particle(entity.dimension,"bone_ward",at);}
  else if(stage===1){const target=hostileNear(entity,3.8).sort((a,b)=>distance(a.location,entity.location)-distance(b.location,entity.location))[0];if(!target)return;entity.setDynamicProperty("gravebound:bone_guard_ability_next",now+120);target.applyDamage(5,{cause:"entityAttack",damagingEntity:entity});const dx=target.location.x-entity.location.x,dz=target.location.z-entity.location.z,len=Math.max(0.01,Math.hypot(dx,dz));target.applyImpulse({x:dx/len*0.38,y:0.07,z:dz/len*0.38});target.addEffect("slowness",38,{amplifier:0,showParticles:false});particle(entity.dimension,"bone_shard",{x:target.location.x,y:target.location.y+0.7,z:target.location.z});}
  else if(stage===2){const allies=alliesNear(entity,8).filter(a=>a.id!==entity.id&&a.dimension.id===entity.dimension.id);if(!allies.length)return;entity.setDynamicProperty("gravebound:bone_guard_ability_next",now+180);for(const ally of allies.slice(0,6))ally.addEffect("resistance",55,{amplifier:0,showParticles:false});entity.addEffect("resistance",55,{amplifier:0,showParticles:false});ringFX(entity.dimension,entity.location,5.2,18);particle(entity.dimension,"grave_rune",at);}
  else if(stage===3){const targets=hostileNear(entity,4.8).sort((a,b)=>distance(a.location,entity.location)-distance(b.location,entity.location)).slice(0,4);if(!targets.length)return;entity.setDynamicProperty("gravebound:bone_guard_ability_next",now+170);for(const target of targets){target.applyDamage(7,{cause:"magic",damagingEntity:entity});target.addEffect("weakness",48,{amplifier:0,showParticles:false});target.addEffect("slowness",28,{amplifier:0,showParticles:false});particle(entity.dimension,"wraith_flame",{x:target.location.x,y:target.location.y+0.8,z:target.location.z});}ringFX(entity.dimension,entity.location,4.8,22);particle(entity.dimension,"grave_rune",at);}
  else{const allies=alliesNear(entity,10).filter(a=>a.id!==entity.id&&a.dimension.id===entity.dimension.id).slice(0,8),targets=hostileNear(entity,8).slice(0,6);if(!allies.length&&!targets.length)return;entity.setDynamicProperty("gravebound:bone_guard_ability_next",now+240);entity.addEffect("resistance",75,{amplifier:0,showParticles:false});entity.addEffect("strength",65,{amplifier:0,showParticles:false});entity.addEffect("absorption",55,{amplifier:0,showParticles:false});for(const ally of allies){ally.addEffect("resistance",75,{amplifier:0,showParticles:false});ally.addEffect("strength",65,{amplifier:0,showParticles:false});ally.addEffect("absorption",55,{amplifier:0,showParticles:false});}for(const target of targets){target.addEffect("weakness",65,{amplifier:0,showParticles:false});target.addEffect("slowness",45,{amplifier:0,showParticles:false});}ringFX(entity.dimension,entity.location,7.5,30);particle(entity.dimension,"lich_crown",{x:at.x,y:at.y+0.8,z:at.z});particle(entity.dimension,"grave_rune",at);}
}
function updateLegion(){
  for(const player of world.getAllPlayers()){
    const p=getProfile(player);updateGraveworkTrials(player,p);const weaving=p.schools.soulweaving||0;const before=p.mana;p.maxMana=RANKS[p.rank].mana+weaving*22;if(p.mana<p.maxMana)p.mana=Math.min(p.maxMana,p.mana+1+weaving);if(before!==p.mana)saveProfile(player,p);
    if(p.lichdom&&world.getAbsoluteTime()>=Number(player.getDynamicProperty("gravebound:lich_aura_refresh_at")||0)){
      try{player.addEffect("resistance",2400,{amplifier:0,showParticles:false});player.addEffect("night_vision",2400,{amplifier:0,showParticles:false});player.setDynamicProperty("gravebound:lich_aura_refresh_at",world.getAbsoluteTime()+1200);}catch{}
    }
    const loadedUnits=ownedUnits(player);
    const now=world.getAbsoluteTime();let identityProfileDirty=false;
    if(updateSquadIntelligence(player,p,loadedUnits,now))saveProfile(player,p);
    if(now>=Number(player.getDynamicProperty("gravebound:squad_formations_next")||0)){
      player.setDynamicProperty("gravebound:squad_formations_next",now+40);
      updateSquadFormations(player,p,loadedUnits);
    }
    for(const e of loadedUnits){
      try{
        if(!e.hasTag("gb_temporary")&&!e.hasTag("gb_boss")){
          ensureBattleRankMigration(e);
          boneGuardAbilityPulse(e,now);
          const key=String(e.getDynamicProperty("gravebound:unit_key")||""),record=p.units.find(x=>x.key===key);
          if(ensureUnitIdentity(e,p,record))identityProfileDirty=true;
          const learnedTrait=evaluateUnitTraitGrowth(e);
          if(learnedTrait)say(player,`${String(e.getDynamicProperty("gravebound:unit_name")||e.typeId.split(":").pop())} has learned the battlefield instinct §d${learnedTrait.name}§r. Its behaviour has changed.`);
          applyPersonalEvolutionPassives(e,now);
          if(isPermanentLegionEntity(e))syncPersonalEvolutionAppearance(e);
          const nearbyHostiles=hostileNear(e,16);
          const inBattle=isUnitActivelyEngaged(e,now,nearbyHostiles),wasInBattle=!!e.getDynamicProperty("gravebound:unit_battle_active");
          if(inBattle){
            if(!wasInBattle){e.setDynamicProperty("gravebound:unit_battle_active",true);e.setDynamicProperty("gravebound:unit_battles",Math.max(0,Number(e.getDynamicProperty("gravebound:unit_battles")||0))+1);}
            e.setDynamicProperty("gravebound:unit_battle_ticks",Math.max(0,Number(e.getDynamicProperty("gravebound:unit_battle_ticks")||0))+40);
            const lastBattleXP=Number(e.getDynamicProperty("gravebound:unit_xp_last_battle_tick")||0);
            if(now-lastBattleXP>=200){grantUnitExperience(e,"battle",1);e.setDynamicProperty("gravebound:unit_xp_last_battle_tick",now);}
          }else if(wasInBattle)e.setDynamicProperty("gravebound:unit_battle_active",false);
        }
        syncDoctrineAppearance(e);
        if(e.hasTag("gb_temporary")){const until=Number(e.getDynamicProperty("gravebound:temp_until")||0);if(until&&Date.now()>=until){const key=e.getDynamicProperty("gravebound:unit_key");removeRoster(player,key);e.kill();continue;}}
        const command=e.getDynamicProperty("gravebound:command");
        syncOwnedUnitFollowBehavior(e,player,command);
        if(e.dimension.id===player.dimension.id&&command==="follow"){
          const d=distance(e.location,player.location);
          // Teleport only as stuck recovery at extreme separation, never simply because the player jogged away.
          if(d>64&&legionNavigationNeedsRecovery(e,now)){
            const landing=findLegionRecoveryPoint(e,player.location,3.0,5.0);
            if(landing)e.teleport(landing);
          }
        }
        if(command==="guard"){
          const guard=e.getDynamicProperty("gravebound:guard_pos");
          if(guard&&e.dimension.id===player.dimension.id&&distance(e.location,guard)>28){const landing=findLegionRecoveryPoint(e,guard,2.4,4.0);if(landing)e.teleport(landing);}
          e.addEffect("resistance",100,{amplifier:1,showParticles:false});
        }
        if(command==="assault"){
          e.addEffect("strength",100,{amplifier:1,showParticles:false});
          e.addEffect("speed",100,{amplifier:1,showParticles:false});
        }
        const unitKey=e.getDynamicProperty("gravebound:unit_key");
        const generalSlot=p.generals.indexOf(unitKey);
        let squadSlot=(p.squads||[]).findIndex(arr=>Array.isArray(arr)&&arr.includes(unitKey));
        if(squadSlot<0&&generalSlot>=0)squadSlot=generalSlot;
        const squadDoctrine=squadSlot>=0?(p.squadDoctrines?.[squadSlot]||"balanced"):"balanced";
        if(String(e.getDynamicProperty("gravebound:squad_doctrine")||"")!==squadDoctrine)e.setDynamicProperty("gravebound:squad_doctrine",squadDoctrine);
        if(Number(e.getDynamicProperty("gravebound:squad_slot")||0)!==(squadSlot+1))e.setDynamicProperty("gravebound:squad_slot",squadSlot+1);
        if(generalSlot>=0){
          if(!e.hasTag("gb_general"))e.addTag("gb_general");
          e.setDynamicProperty("gravebound:general_squad",generalSlot+1);
          e.addEffect("strength",100,{amplifier:0,showParticles:false});
          e.addEffect("resistance",100,{amplifier:0,showParticles:false});
          generalRally(e,p,generalSlot,loadedUnits);
        }else if(e.hasTag("gb_general")){e.removeTag("gb_general");e.setDynamicProperty("gravebound:general_squad",0);}
        if(e.dimension.id===player.dimension.id)runUndeadTactics(e,player,loadedUnits,p);
        const imprint=JSON.parse(e.getDynamicProperty("gravebound:imprint")||"{}");
        if(world.getAbsoluteTime()>=Number(e.getDynamicProperty("gravebound:imprint_refresh_at")||0))applyImprint(e,imprint,p);
        if(e.hasTag("gb_boss")){bossPhase(e);if(getAdminSettings().bossSignatures)bossSignaturePulse(e,player);}else abilityPulse(e,p);
      }catch{}
    }
    if(identityProfileDirty)saveProfile(player,p);
  }
}
system.runInterval(updateLegion,40);
system.runInterval(updateOwnedFollowMovement,5);
system.runInterval(updateOwnedGuardMovement,20);
system.runInterval(updateHuntingSquads,40);
system.runInterval(updateHuntPacks,80);
system.runInterval(updateCryptEncounters,40);
system.runInterval(updateCryptDiscoveries,100);

// Natural hostiles now arrive as dimension-specific hunting parties, not isolated mobs.
function naturalSpawn(){
  const cfg=getAdminSettings();if(!cfg.naturalHunts)return;
  try{if(world.getDifficulty()==="peaceful")return;}catch{}
  // Wild hunting parties are nocturnal encounters, never a daylight ambush.
  let timeOfDay=0;try{timeOfDay=world.getAbsoluteTime()%24000;}catch{return;}
  if(timeOfDay<13000||timeOfDay>23000)return;
  const spawnChance=Math.min(1,0.48*cfg.naturalDensity);const localCap=Math.max(2,Math.ceil(8*cfg.naturalDensity));
  let worldSpawn=null;try{worldSpawn=world.getDefaultSpawnLocation();}catch{}
  for(const player of world.getAllPlayers()){
    try{
      const dim=player.dimension;
      if(Date.now()<Number(player.getDynamicProperty("gravebound:spawn_grace_until")||0))continue;
      // Keep the protected world-spawn region clear of automatically generated hunts.
      if(dim.id==="minecraft:overworld"&&worldSpawn&&Math.hypot(player.location.x-worldSpawn.x,player.location.z-worldSpawn.z)<96)continue;
      const near=dim.getEntities({location:player.location,maxDistance:48});
      const existing=near.filter(e=>HOSTILES.includes(e.typeId)).length;
      if(existing>=localCap||Math.random()>spawnChance)continue;
      const angle=Math.random()*Math.PI*2,range=42+Math.random()*12;
      const center={x:player.location.x+Math.cos(angle)*range,y:player.location.y,z:player.location.z+Math.sin(angle)*range};
      spawnHuntPack(dim,center,dim.id,null,0);
    }catch{}
  }
}
system.runInterval(naturalSpawn,2400);
system.runInterval(naturalCryptSpawn,3600);

// Cleanup timed units on chunk load as well as during normal ticking.
world.afterEvents.entityLoad.subscribe(event=>{try{const e=event.entity;if(consumeOwnerEntityPurge(e))return;if(e.hasTag("gb_temporary")){const until=Number(e.getDynamicProperty("gravebound:temp_until")||0);if(until&&Date.now()>=until)e.kill();}}catch{}});

console.warn("[Gravebound] Rise of the Necromancer v2.42.31 initialized. Individual undead evolution, learned tactical instincts, squad-local General commands, role-assigned manoeuvres, role-aware threat scoring, disciplined target commitment, operator administration, persistent crypts, hunting parties, gravework trials, boss patterns, legion coordination and the themed soul dossier are loaded.");
