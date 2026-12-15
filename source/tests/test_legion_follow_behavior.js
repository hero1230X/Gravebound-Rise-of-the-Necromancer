const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
const root=path.join(__dirname,"../src/BP/entities");
const ids=["abyssal_colossus","archlich","ashen_revenant","bone_archer","crypt_chariot","crypt_guardian","crypt_king","crypt_stalker","death_knight","dread_cavalier","eclipse_abomination","grave_arcanist","grave_knight","grave_lancer","grave_seraph","hollow_king","plague_hierophant","skeletal_thrall","soul_colossus","soul_devourer","soul_reaver","soulweaver","void_revenant","wraith"];
for(const id of ids){
 const entity=JSON.parse(fs.readFileSync(path.join(root,id+".json"),"utf8"))["minecraft:entity"];
 const c=entity.components||{};
 const flying=!!c["minecraft:navigation.fly"];
 assert.ok(!c["minecraft:behavior.random_stroll"],id+" owned AI must not retain autonomous random strolling");
 assert.ok(flying?!!c["minecraft:movement.fly"]:!!c["minecraft:movement.basic"],id+" needs a movement controller component");
 assert.ok(flying||!!c["minecraft:navigation.walk"],id+" needs walk navigation");
 assert.ok(flying?!c["minecraft:jump.static"]:!!c["minecraft:jump.static"],id+" needs jump capability only for ground navigation");
 const follow=entity.component_groups?.["gravebound:follow_owner"]?.["minecraft:behavior.follow_owner"];
 assert.ok(follow,id+" needs follow_owner goal");
 assert.equal(follow.can_teleport,false,id+" must walk instead of teleporting");
 assert.ok(follow.start_distance<=3.5,id+" should stay close to owner");
}
const script=fs.readFileSync(path.join(__dirname,"../src/BP/scripts/main.js"),"utf8");
assert.ok(script.includes("function updateOwnedFollowMovement()"),"script follow steering exists");
assert.ok(script.includes("function updateOwnedGuardMovement()"),"guard duty has a dedicated anchored patrol controller");
assert.ok(script.includes("system.runInterval(updateOwnedGuardMovement,20)"),"guard patrol controller runs periodically");
assert.ok(script.includes('const patrolRadius=3.6'),"guard patrol remains inside a compact 3.6-block ring");
assert.ok(script.includes('if(radius>7.2)'),"guards are pulled back when they leave the assigned region");
assert.ok(script.includes('squadMembers(player,profile,slot,units).length>=2'),"multi-unit squads retain their squad formation controller");

assert.ok(script.includes("system.runInterval(updateOwnedFollowMovement,5)"),"script follow steering runs frequently");
assert.ok(script.includes("if(isHostileEntity(other))continue"),"nearby hostiles cannot block summoning");
assert.ok(script.includes("Math.max(2.7,playerClearance+0.1)"),"ordinary summons use the smallest safe player clearance");
assert.ok(script.includes("Math.max(3.5,playerClearance+0.55)"),"large summons expand only for physical clearance");
assert.ok(!script.includes("const rings=[2.7,3.2,3.8,4.4]"),"summons no longer search the oversized 4.4-block ring");
assert.ok(script.includes("const nearbyHostiles=hostileNear(entity,10);"),"follow checks nearby threats before steering");
assert.ok(script.includes("if(isUnitActivelyEngaged(entity,now,nearbyHostiles))continue"),"only actually engaged units pause owner steering");
assert.ok(!script.includes("if(hostileNear(entity,10).length>0)continue"),"unengaged nearby hostiles must not freeze followers");
assert.ok(script.includes("const velocity=entity.getVelocity();"),"follow assist must account for actual entity velocity");
assert.ok(script.includes("const desiredSpeed=d>24?0.36:d>12?0.31:d>6?0.25:0.17"),"follow assist uses distance-scaled movement targets");
assert.ok(script.includes("const lateralCorrection="),"follow assist corrects sideways drift");
assert.ok(!script.includes("entity.applyImpulse({x:vx/horizontal*strength"),"old fixed follow impulse is removed");
assert.ok(script.includes("if(d>64&&legionNavigationNeedsRecovery(e,now))"),"teleport is only stuck recovery at extreme range");
for(const id of ids){
 const client=JSON.parse(fs.readFileSync(path.join(__dirname,"../src/RP/entity",id+".entity.json"),"utf8"))["minecraft:client_entity"].description;
 const animate=JSON.stringify(client.scripts?.animate||[]);
 assert.ok(animate.includes("variable.attack_time"),id+" uses the supported attack progress variable");
 assert.ok(!animate.includes("query.attack_time"),id+" must not use the unsupported attack-time query");
 assert.ok(!animate.includes("query.is_attacking"),id+" must not use an unsupported attack query");
}
const animations=JSON.parse(fs.readFileSync(path.join(__dirname,"../src/RP/animations/gravebound.animation.json"),"utf8")).animations;
assert.ok(animations["animation.gravebound.skeletal_thrall.idle"].bones.torso.position,"Thrall idle animation has visible breathing");
assert.ok(animations["animation.gravebound.skeletal_thrall.move"].bones.leg_left,"Thrall walk cycle exists");
const rpRoot=path.join(__dirname,"../src/RP");
const geometryById=new Map();
for(const file of fs.readdirSync(path.join(rpRoot,"models/entity")).filter(x=>x.endsWith(".json"))){
 const model=JSON.parse(fs.readFileSync(path.join(rpRoot,"models/entity",file),"utf8"));
 for(const geo of model["minecraft:geometry"]||[]){
  const geometryId=geo.description.identifier;
  assert.ok(!geometryById.has(geometryId),"duplicate geometry identifier must not shadow a rig: "+geometryId+" ("+file+")");
  geometryById.set(geometryId,new Set((geo.bones||[]).map(b=>b.name)));
 }
}
for(const id of ids){
 const desc=JSON.parse(fs.readFileSync(path.join(rpRoot,"entity",id+".entity.json"),"utf8"))["minecraft:client_entity"].description;
 for(const [form,geometryId] of Object.entries(desc.geometry||{})){
  const modelBones=geometryById.get(geometryId);
  assert.ok(modelBones,id+" "+form+" must resolve to a model rig: "+geometryId);
  for(const action of ["idle","move","attack","hurt"]){
   const animationId=desc.animations?.[action];
   const animation=animations[animationId];
   assert.ok(animation,id+" "+action+" animation must exist: "+animationId);
   const activeBones=Object.keys(animation.bones||{}).filter(name=>modelBones.has(name));
   assert.ok(activeBones.length>0,id+" "+form+" "+action+" animation must animate at least one bone in this rig");
  }
 }
}

console.log("Legion movement, follow, combat summoning, animation and all-form rig compatibility checks passed.");

for(const modelPath of ["bone_archer.geo.json","bone_archer_evolution.geo.json"]){
 const model=JSON.parse(fs.readFileSync(path.join(__dirname,"../src/RP/models/entity",modelPath),"utf8"));
 for(const geo of model["minecraft:geometry"]||[]){
  const bones=Object.fromEntries((geo.bones||[]).map(b=>[b.name,b]));
  for(const name of ["oathbow_stave","bowstring","drawn_arrow"]){
   if(bones[name])assert.equal(bones[name].parent,"arm_bow",modelPath+" "+geo.description.identifier+" "+name+" must follow the bow arm");
  }
 }
}

// Re-run validation after the generated creature animation rig commit.


// Player-attacked passive prey is valid for the whole legion; autonomous hunting is opt-in per squad member.
for(const id of ids){
 const entity=JSON.parse(fs.readFileSync(path.join(root,id+".json"),"utf8"))["minecraft:entity"];
 const goal=entity.components?.["minecraft:behavior.nearest_attackable_target"];
 if(goal){
  const filters=goal.entity_types?.[0]?.filters;
  assert.ok(filters?.any_of?.some(x=>x.test==="has_tag"&&x.value==="gb_player_marked_prey"),id+" must acquire prey deliberately attacked by the player");
  assert.ok(!filters?.any_of?.some(x=>x.test==="has_tag"&&x.value==="gb_hunt_prey"),id+" must not autonomously hunt without a squad order");
  assert.ok(entity.component_groups?.["gravebound:hunting_mode"]?.["minecraft:behavior.nearest_attackable_target"],id+" must have opt-in hunting target AI");
  assert.ok(entity.events?.["gravebound:enable_hunting"]?.add?.component_groups?.includes("gravebound:hunting_mode"),id+" must enable hunting AI by event");
  assert.ok(entity.events?.["gravebound:disable_hunting"]?.remove?.component_groups?.includes("gravebound:hunting_mode"),id+" must disable hunting AI by event");
 }
}
assert.ok(script.includes('target.addTag("gb_player_marked_prey")'),"player attacks must mark passive targets for legion assistance");
assert.ok(script.includes("function openHuntingCommand(player)"),"Legion Command must expose Hunting Squad");
assert.ok(script.includes("function updateHuntingSquads()"),"hunting squads must scan loaded nearby entities");
assert.ok(script.includes("maxDistance:56"),"hunting scan must stay within a bounded loaded area");
assert.ok(script.includes("function openArmyLootChest(player)"),"Army Loot Chest UI must exist");
assert.ok(script.includes("function depositHuntDrops("),"hunting loot must be deposited from real item drops");
assert.ok(script.includes("system.runInterval(updateHuntingSquads,40)"),"hunting squad controller must run periodically");
