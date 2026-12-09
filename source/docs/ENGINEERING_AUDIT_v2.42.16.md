# Gravebound v2.42.16 — Legion locomotion and combat-summoning hotfix

## Root cause
The 24 ownable undead Behavior Pack definitions had `minecraft:movement` values and navigation components, but none declared the corresponding movement controller component (`minecraft:movement.basic` for ground units or `minecraft:movement.fly` for flyers). Without that controller, their native goals could select targets and follow owners without actually locomoting. This explains the statue-like behavior and why the archer's behavior differed inconsistently.

## Changes
- Added the matching movement controller to every ownable undead; ensured ground units have walk navigation.
- Raised follow-owner goal priority above idle wandering, increased its movement speed, and reduced its follow start/stop distance.
- Added script-side follow steering every 5 ticks as a fallback independent of native tame/follow state.
- Removed ordinary-distance teleporting; emergency teleport is now limited to extreme separation (>64 blocks) and only when navigation is assessed as stuck.
- Nearby hostiles no longer count as spawn-space blockers. Summoning is allowed during combat; the spawn scan still avoids placing a large body inside the player or another non-hostile entity.
- Fixed client animation selectors to use `query.attack_time` instead of an uninitialized `variable.attack_time`.
- Strengthened Skeletal Thrall breathing, idle head/arm movement, cloth sway and walk-cycle body motion.
- Bumped both pack manifests to v2.42.16 without changing pack UUIDs.

## Visual honesty
The earlier concept sheet was an artistic target, not a render of the generated Bedrock geometry. The approved Skeletal Thrall geometry exists in the Resource Pack, but its current material still uses the existing texture atlas. This hotfix improves its animation and movement; it does not claim the in-game texture has been repainted to match the concept sheet exactly. A visual texture/model fidelity pass still remains.

## Validation
Added a regression test covering movement controllers for all 24 ownable undead, follow steering, non-blocking hostile spawn candidates, teleport threshold and Thrall idle/walk animation. Automated checks must pass before the v2.42.16 package is distributed. Minecraft Android runtime verification remains required.
