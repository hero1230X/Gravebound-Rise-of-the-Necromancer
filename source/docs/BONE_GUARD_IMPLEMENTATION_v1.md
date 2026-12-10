# Bone Guard — five-stage implementation record

**Entity identity:** `gravebound:skeletal_thrall`  
**Display identity:** Bone Guard (unchanged through every evolution)  
**Base unlock rank:** I — Initiate  
**Battle evolution:** Common → Advanced → Elite → Champion → Legendary

## Physical models

Five independent Bedrock geometry files and five 128×128 texture atlases are registered to the same client entity. Every cube face now has its own packed UV rectangle with a one-pixel gutter; all face rectangles are in bounds and non-overlapping. Each stage atlas contains visible bone, iron, steel, brass and/or violet material pixels rather than reusing the atlas origin. The shared animated rig keeps these core pivots identical: `root`, `body`, `head`, `right_arm`, `left_arm`, `right_leg`, `left_leg`, `sword`, and `shield`.

| Battle stage | Visual title | Distinct physical changes | Geometry cubes |
|---|---|---|---:|
| Common | Bone Guard | Exposed rib cage, bare skull, one scrap shoulder plate, short sword and simple plank/iron shield. | 45 |
| Advanced | Bone Captain | Fitted partial chest harness, second shoulder plate, stronger shield rim and small captain brow crest. | 47 |
| Elite | Bone Knight | Larger torso armour, iron-faced shield, more substantial helm brow and articulated shin protection. | 52 |
| Champion | Bone Champion | Layered plate with bronze/amethyst details, heavier shoulders, raised crest, funerary mantle and spectral sword treatment. | 61 |
| Legendary | Bone General | Three-part crown, command-grade mantle, compact spectral standard, grand shield and brightest sword/sigil treatment. | 67 |

The same skeleton, skull lineage and sword-and-shield role are retained. Higher stages add real geometry and armour coverage; they are not texture recolours of one mesh. The Legendary model remains below the 90-cube review ceiling.

### UV and texture repair

The first geometry audit found that the original cube faces shared the atlas origin and the first texture exports were visually near-empty. All five geometry files have now been repacked face-by-face, with unique in-bounds UV rectangles and no rectangle intersections. All five 128×128 PNG atlases were regenerated with stage-specific material palettes and checked for PNG chunk CRCs and visible pixel content. The automated visual-model tests now assert UV bounds, UV non-overlap, and non-empty texture content. Runtime appearance still requires an in-game review.

## Signature abilities

Abilities are selected by the independent five-stage battle-rank property and execute through the owned-legion update loop with per-unit cooldowns.

| Stage | Ability | Implemented effect |
|---|---|---|
| Common | **Shield Brace** | Brief resistance while an enemy closes, with a short slow on the closest attacker. |
| Advanced | **Shield Bash** | Single-target damage, knockback and a short slow. |
| Elite | **Phalanx Guard** | Temporary resistance ward for nearby allied undead. |
| Champion | **Soulflame Cleave** | Short-range multi-target magical cleave, damage, weakness and spectral flame particles. |
| Legendary | **General's Dominion** | Nearby allied undead gain resistance, strength and absorption; nearby hostiles are weakened and slowed. |

The abilities use bounded target counts, local radii and cooldowns. They do not create projectiles or persistent entities. Champion and Legendary also emit a throttled sword-side wraith-flame pulse every 40 ticks; the General adds a grave-rune pulse. This keeps high-rank magic visible without a continuous particle emitter.

## Rank compatibility and saved worlds

The new five-stage value is stored as `gravebound:battle_rank`:

- 0 Common
- 1 Advanced
- 2 Elite
- 3 Champion
- 4 Legendary

The old `gravebound:rank` is retained as a compatibility tier for existing AI and doctrine systems: Common/Advanced map to legacy 0, Elite to 1, Champion to 2 and Legendary to 3. Existing saves migrate once: old Base → Common, old Elite → Elite, old Champion → Champion, old Legendary → Legendary. This inserts Advanced without demoting existing veteran units.

The player's base unlock rank remains independent. Bone Guard remains an Initiate unlock; its battle evolution does not change when it becomes Legendary.

## Resource-pack wiring

- `minecraft:variant` values 0–4 select the five geometry/texture pairs through `controller.render.gravebound`.
- Doctrine appearance now uses `minecraft:mark_variant`, so it cannot overwrite the battle-stage geometry selector.
- Idle and walk animation tracks use the shared core bones.
- Other creature client entities remain unmapped until their own new models are implemented. The complete add-on package/release gate must remain closed until every roster member is rebuilt and statically validated.

## Validation status

Static source assets and tests are added for geometry uniqueness, shared rig pivots, cube budgets, texture dimensions, render arrays, BP stage events, rank migration and ability gating.

**Not yet claimed:** in-game appearance, animation playback, sword/shield grip quality, hitbox fit, ability balance, full-roster packaging, or Android compatibility. Those remain later gates.
