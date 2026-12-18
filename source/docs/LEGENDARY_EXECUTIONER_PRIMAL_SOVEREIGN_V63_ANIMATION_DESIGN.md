# Legendary Executioner — B: Primal Sovereign v63
## In-game animation design and rig contract

Date: 2026-12-18  
Status: chosen visual candidate; Pass 04 legendary presence refinement and particle alias correction statically implemented; runtime review pending  
Frozen source: v60 B Primal Sovereign character + v63 Greatblade  
Isolated Pass 01 preview entity: `gravebound:primal_sovereign_legendary_preview`.

## 1. Non-negotiable preservation rules

- v60 B Primal Sovereign is the chosen character candidate. Do not redesign, recolour, rescale, simplify, or replace it during animation authoring.
- v63 Greatblade is the chosen separate weapon candidate. Do not reshape it during animation authoring.
- Character geometry: 49 bones / 262 cubes; character texture 512×512.
- Greatblade geometry: 8 bones / 762 cubes; weapon texture 512×512.
- Combined fit-preview geometry is inspection-only. It is not the production attachable.
- The animation rig must target the exact v60 bone names listed below. Do not reuse the older Dread Executioner Pass 13 / Concept 30 animation aliases or bone names; that was a different 32-bone rig and a different halberd.
- Preserve the separate-asset architecture. The Greatblade must not be baked into the character geometry.
- No combat AI, damage, finisher, loot drops, or progression changes are part of Pass 01. The isolated preview's main-hand equipment table exists only to exercise the separate Greatblade attachable.

## 2. Exact character rig map

The v60 character hierarchy has these 49 bones:

- Core: `calamity_root`, `calamity_pelvis`, `calamity_torso`, `calamity_neck`.
- Head: `calamity_head`, `calamity_jaw`, `calamity_crest_center`, `calamity_crest_left`, `calamity_crest_right`.
- Upper back / mantle: `calamity_back_ridge`, `calamity_mantle_yoke`, `calamity_mantle_left`, `calamity_mantle_right`.
- Left arm: `calamity_left_shoulder`, `calamity_left_upper_arm`, `calamity_left_forearm`, `calamity_left_hand`, `calamity_left_finger_1` through `calamity_left_finger_4`, `calamity_left_thumb`.
- Right arm: `calamity_right_shoulder`, `calamity_right_upper_arm`, `calamity_right_forearm`, `calamity_right_hand`, `calamity_right_finger_1` through `calamity_right_finger_4`, `calamity_right_thumb`.
- Legs: `calamity_left_thigh`, `calamity_left_shin`, `calamity_left_foot`; `calamity_right_thigh`, `calamity_right_shin`, `calamity_right_foot`.
- Waist: `calamity_front_tasset_left`, `calamity_front_tasset_right`, `calamity_rear_tails`.
- Equipment / effects: `rightItem`, `calamity_eye_left`, `calamity_eye_right`, `calamity_chest_core`.
- Tail: `calamity_tail_base`, `calamity_tail_mid_1`, `calamity_tail_mid_2`, `calamity_tail_mid_3`, `calamity_tail_tip`.

Important pivots recovered from the exact geometry:
- Pelvis: [0, 16.4, 0]
- Torso: [0, 27.2, 0]
- Neck: [0, 30.3, -0.2]
- Head: [0, 35.0, -2.6]
- Left shoulder: [-5.8, 30.3, -0.6]
- Right shoulder: [5.8, 30.3, -0.6]
- Left hand: [-7.4, 18.3, -1.8]
- Right hand: [7.7, 18.3, -1.8]
- Right-item anchor: [7.7, 18.3, -3.4], parent `calamity_right_hand`
- Tail pivots are already distributed through a five-bone articulated chain; preserve their authored default rotations as the baseline pose.

The rig has no dedicated left-hand item anchor. Exact source inspection shows the left-hand pivot `[-7.4, 18.3, -1.8]` is far across the torso from the short Greatblade grip, which is located around the right-hand anchor `[7.7, 18.3, -3.4]` and spans only about 6.2 model units along its grip. A natural two-hand support pose is not achievable from the frozen rig and grip without changing approved geometry or inventing an awkward reach. **Do not force a two-hand pose.** Pass 01 keeps the Greatblade as a right-hand carry and leaves the left arm unanimated. Revisit a two-hand grip only if a valid contact position can be demonstrated without altering the chosen model.

## 3. Combat and presentation identity

The Primal Sovereign is the aggressive Legendary Executioner branch:
- Heavy, deliberate, committed attacks.
- Strong target pursuit rather than slow defensive guarding.
- High-impact greatblade attacks suited to breaking armour and eliminating priority targets.
- A controlled, intimidating presence; not frantic, twitchy, or constantly spinning the weapon.

Animation language: heavy mass, anticipation, a short readable commitment, decisive impact, and measured recovery. Every action should make the Greatblade feel heavy.

## 4. Animation set

Durations are authoring targets, not measured gameplay timings. Tune them after observing the actual Bedrock playback and combat cadence.

### A. Sovereign idle — looping, 3.6 seconds
Purpose: communicate command and contained violence while keeping the weapon grip stable.

- Very small torso breathing through `calamity_torso`; avoid large vertical bobbing.
- Counter-motion in `calamity_neck` and a restrained head angle through `calamity_head`.
- Occasional tiny head tracking / re-centering, not a rapid scanning loop.
- Subtle jaw tension through `calamity_jaw`; do not make the mouth chatter.
- Slow, low-amplitude tail counterbalance through `calamity_tail_base` → `calamity_tail_tip`, with a delayed wave rather than all segments moving together.
- Minimal cloth/mantle settling through `calamity_mantle_left`, `calamity_mantle_right`, and `calamity_rear_tails`.
- Keep both arms and hands in a stable pose; the right hand/`rightItem` attachment remains fixed during idle. Do not move the weapon through the body.

Loop seam must be exact: all animated bones return to their starting transforms at 3.6 seconds.

### B. Heavy locomotion — walk loop, 1.2 seconds
Purpose: make the Sovereign feel heavy without making it slow or clumsy.

- Opposing thigh/shin/foot cycles; feet plant clearly before the opposite leg advances.
- Pelvis counter-rotation is restrained; torso remains comparatively stable.
- Tail follows the pelvis with delayed counter-sway.
- The weapon remains carried in a controlled diagonal ready position.
- The right hand remains the weapon anchor. Keep the left arm in a natural non-gripping counterpose; do not reach across the torso for a false support grip.
- Avoid exaggerated arm pumping that would pull either hand away from the weapon.

### C. Aggressive pursuit — run loop, 0.88–0.96 seconds
Purpose: communicate dangerous acceleration while preserving the heavy silhouette.

- Stronger forward body inclination through pelvis/torso, not a full-body horizontal lean.
- Larger thigh and shin travel, with a clear planted contact.
- Tail extends and counterbalances the forward drive; no uncontrolled tail whipping.
- Greatblade stays close to the body in a stable carry pose. No weapon twirling while running.
- Do not add root translation unless the entity movement controller is explicitly designed to consume it; locomotion animation should not double-apply movement.

### D. Target acquisition / ready stance — one-shot, 0.55–0.75 seconds
Purpose: a short readable transition from idle to attack readiness.

- Head locks onto the target.
- Torso settles forward slightly.
- Shoulders set; the right hand stabilizes the weapon while the left arm settles into a natural counterbalance pose.
- Tail stiffens and settles behind the body.
- End on a stable attack-ready pose that can blend into an attack.

### E. Greatblade sweep — one-shot, 0.9–1.1 seconds
Purpose: the regular signature melee strike; a broad, powerful lateral/diagonal cut.

Phases:
1. Preparation (0.18–0.24 s): shift weight to the rear leg and rotate torso/shoulders away from the strike.
2. Acceleration (0.16–0.22 s): hips and torso lead; shoulders and arms follow. The right hand drives the weapon anchor.
3. Cutting arc (0.16–0.20 s): the right hand drives the attached Greatblade; the left arm counterbalances without pretending to touch the short handle.
4. Follow-through (0.12–0.18 s): weapon passes the target line; torso rotation decelerates.
5. Recovery (0.22–0.28 s): controlled return to ready stance.

Do not add a swing trail until the blade path, weapon anchor and actual in-game clearance are confirmed. Any trail must follow the blade's actual arc, not a generic forward particle burst.

### F. Sovereign's Sentence — heavy overhead execution, 1.65–1.9 seconds
Purpose: the Legendary Executioner's defining armour-breaking / priority-target finisher animation.

Phases:
1. Weight-set (0.20–0.25 s): feet plant; pelvis lowers slightly; torso braces.
2. One-hand lift (0.42–0.50 s): the right shoulder, arm and hand raise the Greatblade through a controlled arc. The left arm counterbalances and must not be animated into a grip position it cannot reach.
3. Apex commitment (0.10–0.14 s): brief held pose; head remains locked on target.
4. Downward execution (0.16–0.22 s): torso and arms drive the weapon down; no instant teleport or excessively fast full-body snap.
5. Impact hold (0.18–0.24 s): short readable compression / recoil. Weapon stays attached; do not hide the blade inside the body or floor.
6. Recovery (0.45–0.55 s): measured return to the ready pose, with tail and mantle settling last.

The animation itself must not implement damage or a finisher mechanic. Gameplay timing and damage windows belong to the behavior/attack system and are a separate integration task.

### G. Hurt reaction — one-shot, 0.22–0.32 seconds
- Brief torso recoil and head response.
- Small shoulder compression.
- Keep weapon grip intact; no dramatic arm flail.
- Do not animate the tail as a separate hitbox or imply gameplay knockback.

### H. Death / defeat — one-shot, 1.5–2.0 seconds
- Controlled loss of posture through pelvis and torso.
- Knees give way; body falls with a readable weight shift.
- Tail and mantle settle after the torso.
- Keep equipment attached unless the actual behavior/equipment system explicitly removes or drops it. Do not fake a weapon drop with animation while the item remains equipped.

### I. Optional threat flourish — triggered one-shot, 1.4–1.8 seconds
This is optional and lower priority than locomotion and attacks. It should be a restrained Greatblade regrip / low-to-high presentation, not a rapid spin. It returns exactly to the ready pose. Use only if it improves combat readability and does not add repetitive spectacle.

## 5. Greatblade attachment prerequisite

The current v63 standalone Greatblade geometry contains eight weapon bones, all rooted under `executioner_weapon_root`. The character's `rightItem` anchor is parented to `calamity_right_hand`.

The combined preview's weapon root is parented to `calamity_root`, not `rightItem`; therefore it is a static placement/fit preview and does not prove hand-following.

Before implementing or accepting weapon-driven attack animation:
1. Build a separate Bedrock attachable using the proven copied-host-skeleton / parented-item-bone method.
2. Copy the exact 49-bone host hierarchy, preserving names, parent links, pivots and rotations.
3. Parent the Greatblade mesh root to copied `rightItem`.
4. Rebase all weapon cube origins and explicit pivots into the `rightItem` local coordinate space using the exact anchor pivot [7.7, 18.3, -3.4]. Preserve cube dimensions, UVs and weapon sub-bone structure.
5. Preserve the single-hand right-item carry in Pass 01. Check that the attachable follows the right hand and clears the body. Do not invent left-hand grip contact; the frozen left-hand pivot cannot reach the authored short handle.
6. Verify the attachable/item/equipment/render-controller identifier chain and the host entity's `enable_attachables` setting.
7. Test idle, walk, run, sweep and overhead lift with the attached weapon before accepting the animation set.

Do not use the static combined preview as evidence that the attachable works. Do not guess offsets if the grip is wrong; inspect the exact pivots and a runtime screenshot.

## 6. Controller and playback architecture

- Keep looping presentation separate from one-shot combat animations.
- A stable presentation controller should select idle / walk / run based on the entity's actual movement state; avoid state churn.
- Combat one-shots should be triggered by explicit entity animation events / controller state or the established attack animation pathway, not by adding AI to a preview entity.
- One-shot animations must have a clean return pose and blend back to the appropriate locomotion state.
- Avoid simultaneous controllers writing conflicting transforms to the same bones. In particular, locomotion, attack and idle must have an explicit priority/exclusivity strategy.
- If the Bedrock implementation requires a controller to sequence attacks, keep the state graph small and deterministic.
- Keep particle controllers independent. Add Blood Omen swing trails only after the Greatblade path is validated.

## 7. Implementation order

1. Freeze and checksum the v60 character and v63 weapon source.
2. Build and verify the actual Greatblade attachable against `rightItem`; check left-hand support.
3. Implement Sovereign idle and validate the loop.
4. Implement walk and run with weapon carry.
5. Implement target acquisition / ready stance.
6. Implement Greatblade sweep.
7. Implement Sovereign's Sentence overhead execution.
8. Add hurt and death.
9. Only then consider threat flourish and blade-following swing effects.
10. Validate all animation bone references, keyframes, durations, loop seams, controller transitions, aliases and package references.
11. Blockbench GUI import and Minecraft Bedrock Android runtime remain separate acceptance gates.

## 8. Runtime acceptance checklist

- Character appearance and texture remain byte-identical to the chosen source.
- Weapon appears in the right hand and follows the hand anchor.
- Right hand remains the weapon grip; the left arm stays in a natural non-gripping counterpose. Do not force contact the frozen rig cannot reach.
- No face, crest, shoulder, torso, tail, floor or leg clipping during the attack arc.
- Feet plant and do not skate excessively.
- Tail and mantle do not intersect the weapon or body in a distracting way.
- Every one-shot returns to the correct idle / locomotion pose.
- No animation/controller conflicts or missing aliases in Content Log.
- Android performance remains acceptable with the 762-cube weapon geometry.
- User confirms the in-game visual read before the animation pass is called approved.

## 9. Verification boundary

The v63 package's static model audit passes its declared checks. This design document is an animation specification, not evidence that animations have been authored or tested. The current model package has not been verified by Blockbench GUI import or Minecraft Bedrock runtime. Keep these states separate in all future records.


## 10. Pass 01 implementation record — 2026-12-18

- Built an isolated Bedrock BP/RP preview package: `Primal_Sovereign_v63_Pass_01.mcaddon`.
- Preview summon: `/summon gravebound:primal_sovereign_legendary_preview ~ ~ ~`.
- Character source geometry/texture remain byte-identical to the v60 selected candidate except the isolated preview geometry identifier is renamed.
- Created a production-form main-hand attachable geometry with the exact copied 49-bone host skeleton. The weapon mesh parent is first in the bone array and points forward to copied `rightItem`, following the proven copied-skeleton pattern. Its pivot is [7.7,18.3,-3.4], and all weapon cube origins and explicit cube pivots are translated by the same anchor.
- Retained all 8 Greatblade source bones and 762 weapon cubes, and all 49 host bones and 262 character cubes. Attachment geometry totals 57 bones / 1,024 cubes.
- Added a 3.6-second looping Sovereign idle targeting 12 existing bones: torso, neck, head, jaw, both mantle tails, rear tails and five articulated tail segments. Arms, hands and `rightItem` are not animated, preserving the hand-mounted weapon's idle stability.
- **Grip correction:** the initially proposed two-hand support was not physically supported by the frozen source rig. The right-hand anchor sits at [7.7,18.3,-3.4], whereas the left-hand pivot is [-7.4,18.3,-1.8]; the authored handle is too short to span that gap. Pass 01 therefore implements a right-hand carry. A future two-hand posture requires an independently proven valid grip solution, not a forced limb reach.
- Static validation: 15 JSON files parse; 57 unique bones; all parent references resolve; parent graph is acyclic; host rig is an exact 49-bone copy; 1,024 total geometry cubes; positive finite cube dimensions; UV extents within 512×512; exact texture byte preservation; entity/item/attachable/render-controller/geometry references; BP→RP UUID/version; animation/controller bone references; BP/RP MCPACK, nested MCADDON and source ZIP CRC checks all pass.
- **Not tested:** Blockbench GUI import, Minecraft Bedrock runtime, real hand-following/alignment, culling/clipping, Content Log or Android performance.
- Delivery source ZIP: `Primal_Sovereign_v63_Pass_01_Source.zip`; MCADDON: `Primal_Sovereign_v63_Pass_01.mcaddon`.


## 11. Pass 03 — Sovereign Presence foundation

- 5.2-second body idle across 21 existing bones, separate 2.6-second Greatblade channel pulse, and seven custom particle emitters.
- Body effects use chest, eye, crown and foot locators; weapon effects use its blade guard, soul-channel and tip locators.
- Five custom 64×64 particle sprites were added, with a restrained Blood Omen crimson / cold violet / ivory palette.
- Geometry and original v60/v63 textures remain frozen.
- Pass 03 is superseded by Pass 04 due to a missing client-entity particle alias.

## 12. Pass 04 — Legendary Presence refinement and alias closure correction

- Added the missing body particle alias `core_pulse` → `gravebound:primal_sovereign_core_pulse`. The 5.2-second body animation already triggered this effect at `soul_core`, but Pass 03's client entity had not registered the short name. This is now explicitly validated.
- Refined the body presence motion without changing the rig: more deliberate torso/chest breathing, stronger head authority and jaw tension, slightly clearer shoulder/forearm/hand settling, and delayed mantle/tail counterbalance.
- The separate Greatblade stays attached to `rightItem`; the right arm/hand motion now has a clearer idle cadence while retaining the right-hand carry.
- Chest-core scale pulse increased to 1.13 and the expanding Blood Omen ring was enlarged/lengthened. Crown wisps, soul motes, eye cinders and Greatblade channel wisps are slightly more visible, with steady-emitter capacity sum 21.
- The body remains 49 bones / 262 cubes; the attached weapon hierarchy remains 57 bones / 1,024 cubes; original body and weapon textures remain byte-identical.
- Pass 04 is BP/RP version 1.0.3. Preview summon remains `/summon gravebound:primal_sovereign_legendary_preview ~ ~ ~`.
- Static validation passes: 24 JSON files; entity/item/attachable references; manifest/dependency versions; bone hierarchy and cycles; cube dimensions and UV bounds; body/weapon animation targets; particle alias closure across animation timelines and controllers; locator closure; 64×64 particle textures; original texture hashes; nested MCPACK/MCADDON/source archive CRC.
- **Not tested:** Blockbench GUI import, Minecraft Bedrock playback, actual particle appearance, weapon following during animation, clipping/culling, Content Log or Android performance. Runtime review remains mandatory before calling the animation visually approved.



## 9. Pass 05 presentation correction — 2026-12-18

Pass 04 was rejected after the user's Minecraft runtime review: the Greatblade appeared idle, the body motion was not substantially visible, and the only noticed effect was a faint intermittent pulse near the leg. The effects were described as glitchy and unrefined.

### Forensic conclusion
- The copied-host-skeleton / parented-item-bone attachable chain is not to be replaced. It matches the user-confirmed Test 02–04 method: the 49 host bones are copied, the Greatblade mesh root parents to rightItem, the anchor is [7.7, 18.3, -3.4], and the weapon cubes/pivots are rebased by that exact anchor.
- Pass 04's authored body motion was too restrained for the requested presentation: right upper arm max 2.2°, right hand max 0.7°. The weapon-specific animation only scaled the soul-channel bone by 7.5%; it did not provide a visible whole-weapon presentation movement.
- Particle output was too sparse and small. The prior blade particles also relied on attachable geometry locators. Pass 05 moves blade emission to host-entity locators on rightItem, which follows the same hand transform as the separate attachable.

### Pass 05 architecture
- controller.animation.gravebound.primal_sovereign_intro plays a 2.4-second one-shot reveal and transitions to the 5.2-second looping Sovereign Presence animation.
- The reveal drives the right shoulder, upper arm, forearm and hand as a single chain. The Greatblade remains a separate attachable and follows through the copied host skeleton. This is a preview presentation flourish, not an attack or damage event.
- The idle retains weighted torso/head/tail/mantle presence and a small right-arm sway; it is not a locomotion or combat set.
- Three metadata-only locators were added to the host rightItem bone: primal_blade_guard_spark, primal_blade_soulflow, and primal_blade_tip_wake. Their offsets are copied from the corresponding weapon locator offsets because both weapon and host item-anchor pivots are [7.7, 18.3, -3.4].
- Blade particles are now emitted by the host client entity/controller from those locators. The attachable no longer owns blade particle emission. The weapon's own animation remains confined to the soul-channel pulse.
- Body and Greatblade cubes, the original body/weapon textures, all bone pivots and the separate item/attachable architecture are preserved. Only host locator metadata and presentation assets/configuration change.

### Pass 05 verification boundary
The Pass 05 static audit reports 40 checks passed and 0 failures, including entity/item/attachable/render-controller/geometry references, copied skeleton fields, anchor rebasing, animation targets, loop seam, reveal-to-idle endpoint continuity, particle aliases/locators, source texture identity and archive integrity. It is NOT Blockbench GUI-import verified or Minecraft-runtime verified. User-side Bedrock review remains mandatory for animation playback, actual weapon follow-through, particle appearance, clipping, Content Log and Android performance.
