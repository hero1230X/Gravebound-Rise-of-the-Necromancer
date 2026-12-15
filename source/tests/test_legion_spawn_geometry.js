const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const script = fs.readFileSync(path.join(__dirname, "../src/BP/scripts/main.js"), "utf8");
const start = script.indexOf("const LEGION_BODY_HEIGHT=");
const end = script.indexOf("function legionRayBlocked", start);
assert.ok(start >= 0 && end > start, "legion placement helpers must remain available");
const source = script.slice(start, end);
assert.ok(!source.includes(".isSolid"), "spawn validation must not depend on pre-release Block.isSolid");
const helpers = new Function(`${source}; return {
  findLegionNavigationPoint, legionBlockPassable, legionBlockSupportsEntity
};`)();

const floor = { typeId: "minecraft:stone", isAir: false, isLiquid: false };
const air = { typeId: "minecraft:air", isAir: true, isLiquid: false };
const dimension = {
  getBlock({ x, y, z }) {
    if (y === 64) return floor;
    if (y === 65 || y === 66 || y === 67) return air;
    return { typeId: "minecraft:bedrock", isAir: false, isLiquid: false };
  }
};
const point = helpers.findLegionNavigationPoint(
  dimension, 3.5, 0.5, 65, { typeId: "gravebound:skeletal_thrall" }
);
assert.ok(point, "Thrall placement must work on a clear flat floor with stable isAir only");
assert.equal(point.y, 65);
assert.equal(helpers.legionBlockSupportsEntity(floor), true);
assert.equal(helpers.legionBlockPassable(air), true);
assert.equal(helpers.legionBlockPassable(floor), false);
assert.equal(helpers.legionBlockPassable({
  typeId: "minecraft:water", isAir: false, isLiquid: true
}), false);

const blockedDimension = {
  getBlock({ y }) {
    if (y === 64) return floor;
    if (y === 66) return floor;
    return air;
  }
};
assert.equal(helpers.findLegionNavigationPoint(
  blockedDimension, 3.5, 0.5, 65, { typeId: "gravebound:skeletal_thrall" }
), null, "solid overhead block must still reject the spawn point");

console.log("Legion spawn geometry tests passed (stable Block.isAir; no Block.isSolid dependency).");
