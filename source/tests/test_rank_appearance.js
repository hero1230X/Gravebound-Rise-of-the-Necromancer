const fs = require("node:fs");
const path = require("node:path");
const assert = require("node:assert/strict");
const root = path.resolve(__dirname, "..");
const read = p => JSON.parse(fs.readFileSync(p, "utf8"));
const bpDir = path.join(root, "src/BP/entities");
const rpDir = path.join(root, "src/RP/entity");
const geoDir = path.join(root, "src/RP/models/entity");
const bpFiles = fs.readdirSync(bpDir).filter(x => x.endsWith(".json"));
const rpFiles = fs.readdirSync(rpDir).filter(x => x.endsWith(".json"));
assert.equal(bpFiles.length, 24, "Expected 24 Behavior Pack undead definitions");
assert.equal(rpFiles.length, 24, "Expected 24 Resource Pack client entities");
const geometryIds = new Set();
for (const f of fs.readdirSync(geoDir).filter(x => x.endsWith(".geo.json"))) {
  for (const g of read(path.join(geoDir, f))["minecraft:geometry"] || []) geometryIds.add(g.description.identifier);
}
const rankValues = { elite: 1, champion: 2, legendary: 3 };
const evoMarks = { spectral_ascendant: 1, royal_ascendant: 2, corrupted_ascendant: 3, spectral_exalted: 4, royal_exalted: 5, corrupted_exalted: 6 };
for (const f of bpFiles) {
  const id = f.slice(0, -5);
  const bp = read(path.join(bpDir, f))["minecraft:entity"];
  const rpPath = path.join(rpDir, id + ".entity.json");
  assert.ok(fs.existsSync(rpPath), id + ": missing RP client entity");
  const rp = read(rpPath)["minecraft:client_entity"].description;
  assert.equal(rp.identifier, bp.description.identifier, id + ": BP/RP identifier mismatch");
  const groups = bp.component_groups || {}, events = bp.events || {};
  for (const [rank, value] of Object.entries(rankValues)) {
    assert.equal(groups["gravebound:" + rank]?.["minecraft:variant"]?.value, value, id + ": wrong " + rank + " variant");
    assert.ok(events["gravebound:set_" + rank], id + ": missing " + rank + " upgrade event");
    assert.ok(rp.geometry?.[rank] && rp.textures?.[rank], id + ": missing " + rank + " RP mapping");
  }
  assert.ok(rp.geometry?.default, id + ": missing default geometry");
  for (const [key, geometryId] of Object.entries(rp.geometry || {})) {
    assert.ok(geometryIds.has(geometryId), id + ": unresolved geometry " + key + " -> " + geometryId);
  }
  assert.equal(Object.keys(rp.geometry || {}).filter(k => k.startsWith("evolution_")).length, 7, id + ": expected seven evolution geometry mappings");
  assert.ok((rp.render_controllers || []).some(x => x.includes("evolution")), id + ": missing evolution render controller");
  for (const [suffix, mark] of Object.entries(evoMarks)) {
    const event = events["gravebound:set_visual_" + suffix];
    assert.ok(event, id + ": missing evolution visual event " + suffix);
    const group = event.add?.component_groups?.[0];
    assert.ok(group, id + ": evolution event has no visual group " + suffix);
    assert.equal(groups[group]?.["minecraft:mark_variant"]?.value, mark, id + ": wrong mark for " + suffix);
  }
}
const rc = read(path.join(root, "src/RP/render_controllers/gravebound.render_controllers.json")).render_controllers;
for (const name of ["controller.render.gravebound", "controller.render.gravebound_bone_archer_base", "controller.render.gravebound_full_body_base"]) {
  const c = rc[name]; assert.ok(c, "Missing " + name);
  assert.deepEqual(c.arrays.geometries["Array.gravebound_models"].slice(0, 4), ["Geometry.default", "Geometry.elite", "Geometry.champion", "Geometry.legendary"], name + ": rank selector order");
  assert.ok(String(c.geometry).includes("query.variant"), name + ": missing query.variant selector");
}
for (const name of ["controller.render.gravebound_evolution", "controller.render.gravebound_bone_archer_evolution", "controller.render.gravebound_full_body_evolution"]) {
  const c = rc[name]; assert.ok(c, "Missing " + name);
  assert.equal(c.arrays.geometries["Array.gravebound_evolution_models"].length, 7, name + ": evolution model count");
  assert.ok(String(c.geometry).includes("query.mark_variant"), name + ": missing query.mark_variant selector");
}
const main = fs.readFileSync(path.join(root, "src/BP/scripts/main.js"), "utf8");
assert.ok(main.includes("function syncRankAppearance(entity)"), "Missing rank appearance synchronizer");
assert.ok(main.includes("syncRankAppearance(e);"), "Rank appearance synchronizer is not called");
assert.ok(main.includes("function syncPersonalEvolutionAppearance(entity)"), "Missing evolution appearance synchronizer");
assert.ok(main.includes("syncPersonalEvolutionAppearance(e)"), "Evolution appearance synchronizer is not called");

const cryptStalker = read(path.join(rpDir, "crypt_stalker.entity.json"))["minecraft:client_entity"].description;
for (const rank of ["elite", "champion", "legendary"]) {
  const texturePath = path.join(root, "src/RP", cryptStalker.textures[rank] + ".png");
  assert.ok(fs.existsSync(texturePath), "Crypt Stalker " + rank + " texture must resolve");
  assert.notEqual(cryptStalker.textures[rank], cryptStalker.textures.default, "Crypt Stalker " + rank + " must not silently reuse the Standard material");
}
for (const [key, id] of Object.entries({
  champion_veil_stalker: "geometry.gravebound.crypt_stalker_champion_veil_stalker",
  legendary_veil_stalker: "geometry.gravebound.crypt_stalker_legendary_veil_stalker",
  champion_riftblade: "geometry.gravebound.crypt_stalker_champion_riftblade",
  legendary_riftblade: "geometry.gravebound.crypt_stalker_legendary_riftblade"
})) {
  assert.equal(cryptStalker.geometry[key], id, "Crypt Stalker " + key + " must use its dedicated doctrine mesh");
  assert.ok(geometryIds.has(id), "Crypt Stalker " + key + " mesh must resolve");
}

console.log("Rank appearance regression passed: 24 undead, four ranks, seven evolution forms and runtime synchronization.");
