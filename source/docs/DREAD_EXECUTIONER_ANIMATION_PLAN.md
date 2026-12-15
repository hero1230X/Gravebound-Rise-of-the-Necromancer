# Dread Executioner — Animation Development Plan
Updated: 2026-12-15
Status: Source audit complete; Animation milestone A (intimidating idle) implemented in Pass 04 and statically validated; runtime review pending.

## User-approved animation identity
The Dread Executioner Champion animation set must communicate:
1. **Intimidating idle** — controlled, heavy, threatening presence; no nervous fidgeting or excessive bobbing.
2. **Halberd flourish** — a deliberate, weighty two-handed weapon flourish that showcases the massive separate halberd and returns to a stable ready grip.
3. **Heavy overhead execution** — a committed two-handed overhead wind-up, forceful downward execution strike, readable impact hold/follow-through, and controlled recovery.

These are animation goals recovered from the user's prior direction (2026-12-14). They are not permission to redesign the frozen Concept 30 body or halberd.

## Immutable baseline
- Latest package: Dread Executioner Blood Omen Pass 03.
- Entity: `gravebound:dread_executioner_champion_preview`.
- Frozen Concept 30 body/atlas; separate halberd attachable.
- Halberd geometry: 44 visible cubes; approved Z rotation `-31.09731°`; dynamic binding `q.item_slot_to_bone_name(context.item_slot)`.
- Existing cloth idle is 2.8 seconds and affects only four cloth/mantle bones.
- Blood Omen particle controllers remain stable single-state controllers; retain eight front/rear halberd-head locators.
- Do not alter geometry, texture, UVs, pivots, weapon orientation, attachable binding, or particle architecture as part of animation authoring unless a concrete animation defect is proven.

## Source audit findings (2026-12-15)
The Pass 03 source archive was materialized and inspected. Its SHA-256 is:
`c337c31b7ff54219aad156122975bda6d1c8b021b1a3d6601bc6f7e20706cf28`

The frozen body geometry contains 32 bones and 410 cubes. Its geometry object is byte-for-byte-equivalent at parsed JSON level to the archived Concept 30 body geometry inspected from the user's Library source. The rig includes:
- Core: `dread_root`, `dread_pelvis`, `dread_torso`, `dread_neck`.
- Head: `dread_animal_head`, `dread_animal_jaw`, `dread_antler_left`, `dread_antler_right`.
- Legs: left/right thigh, shin and foot chains.
- Cloth: `dread_left_cloth_tail`, `dread_right_cloth_tail`, `dread_rear_mantle`, `dread_front_wartabard`, plus `dread_shoulder_mantle`.
- Arms: left/right shoulder, upper arm, forearm and hand chains.
- Existing locators: eye left/right, chest, finisher.
- Weapon anchor: `rightItem`, parented to `dread_right_hand`.

Important grip coordinates in the frozen geometry:
- `rightItem` / `dread_right_hand` pivot: `[1.85, 19.2, -3.72]`.
- `dread_left_hand` pivot: `[-1.95, 12.9, -3.72]`.
- The left hand is the support hand along the haft; preserve the visible two-hand grip during flourishes and the execution swing. The halberd is attached at the right hand and must remain a separate attachable.

Pass 03 contains only the existing cloth idle animation. No intimidating idle, halberd flourish, overhead execution animation, or swing trail is authored in that package. Its preview BP entity has no melee-attack AI; do not invent an attack trigger or change combat behaviour merely to showcase animations.

## Implementation order
### Animation milestone A — intimidating idle
- Extend the existing idle carefully, retaining its cloth motion.
- Add restrained upper-body/head presence only after confirming pivots and rotation axes against the exact rig.
- Keep both arms, hands and halberd steady so the approved two-hand grip is not disturbed.
- Keep the animation loop seamless and avoid excessive body bobbing.

### Animation milestone B — halberd flourish
- Author as a separate one-shot animation.
- Preserve the right-hand weapon anchor and animate the support arm to remain aligned with the haft.
- Keep the motion deliberate and weighty; no rapid spin or weapon detachment.
- Return to the same ready pose so it can blend cleanly back to idle.

### Animation milestone C — overhead execution
- Author as a separate one-shot animation.
- Phases: controlled wind-up → brief apex/commitment → forceful overhead downswing → impact hold/follow-through → measured recovery.
- Both hands must track the same weapon through the full arc. The halberd remains attached to `rightItem`; do not animate it as a baked body mesh.
- Do not add the crimson swing trail until the motion path and timing are established.

## Trigger and test strategy
- Preserve the current preview entity's non-combat nature. Register the authored animations for explicit preview/testing; do not add unrequested AI, damage or finisher mechanics.
- Use the supported Bedrock animation playback path for one-shot previews, and keep the normal presentation controller on the intimidating idle.
- Validate all bone references against the 32-bone frozen rig, keyframe values, animation lengths, loops, controller/alias references, and package manifests.
- Static JSON validation, Blockbench import, and Minecraft Bedrock runtime testing are separate gates. A static pass cannot prove the grip or visual quality.
- Runtime checks: front/side/rear views; both hands remain on the haft; no shoulder/arm clipping; halberd head clears the body and ground; recovery returns to idle; Content Log and Android performance.

## Milestone documentation rule
After each completed milestone, update:
- `PROJECT_TIMELINE.md` (chronology and next action),
- `PROJECT_MASTER_RECORD.md` (durable technical status),
- `PROJECT_PROGRESS_2026-12-15.md` (short pointer),
- this animation plan and the relevant release README/audit.
Fetch and verify every edited GitHub file after commit. Preserve prior pass files as immutable historical checkpoints.


## Pass 04 milestone A record — 2026-12-15
- Added `animation.gravebound.dread_executioner_intimidating_idle`, 2.8-second loop, in the Pass 04 animation source.
- Added restrained torso breathing, neck counter-motion and lowered watchful head angle; original cloth idle is unchanged and runs concurrently.
- Both arms/hands and halberd remain in the approved ready pose.
- BP/RP/dependency version: 1.0.13.
- Static validation: 58 JSON parsed; 32 body bones / 410 cubes; 44 halberd cubes; new animation bone references resolve; controller and entity aliases connected; package CRC and nested BP/RP equality passed.
- Pass 04 is not Blockbench-import or Minecraft-runtime verified. The animation's visual read and Android performance need user review.
- Next: review intimidating idle in-game; then implement halberd flourish; then heavy overhead execution; swing trail only after attack motion is established.


## Attachment regression and Pass 05 correction — 2026-12-15
- Pass 04 runtime report: user observed the halberd underground. Exact Pass 04 source inspection found the one-bone root + dynamic item-slot binding, not a copied host skeleton. The host's exact `rightItem` is parented to `dread_right_hand`, pivot `[1.85,19.2,-3.72]`.
- Pass 05 uses a mesh-first attachable bone parented to copied `rightItem`, the exact 32-bone host skeleton, and anchor-relative rebasing of every cube origin and explicit cube pivot. Preserve weapon bone rotation `[0,0,-31.09731]`; preserve eight local blade locators and all approved mesh/texture data. This is a source-level correction, not runtime acceptance.
- Before flourish or attack authoring, the user must confirm the halberd is seated in the right hand, supported by the left hand, above ground, follows idle, and has no Content Log errors. Do not use arbitrary offsets if it remains wrong; inspect runtime screenshots and exact logs first.


## Pass 06 — Reforged crescent halberd
User approved the sweeping crescent fantasy-halberd direction after reporting the Pass 05 weapon appeared in the hand but its head was obscured by/inside the chest. Pass 06 replaces only the separate weapon mesh and texture; frozen body, copied skeleton, right-hand anchor, weapon rotation, Blood Omen locators and equipment chain remain unchanged. Static validation passed. Runtime visual acceptance remains pending; verify blade clearance and natural two-hand grip before proceeding to flourish or attack animations.


## Pass 06 review — blade construction and placement defects (2026-12-15)
User feedback: crescent curve is approved and weapon is visible, but the blade lacks a substantial back/body and reads like a curved outline; weapon is too close to the head and glitches with the face. Pass 06 is not accepted. Next revision: inspect actual mesh/pivots/host anchors; construct a genuinely thick, broad forged crescent with visible rear face and spine; move/repose the separate weapon to clear the face while retaining natural right-hand and left-hand support. Keep body/armour frozen. No guessed offsets. Verify front/side/rear and Android runtime before flourish/overhead execution work.


## Pass 07 — weapon-only correction review candidate (2026-12-15)
- Exact Pass06 source recovered and preserved. Pass07 retains the crescent silhouette and two-hand shaft/grip; blade arc moved local +1.5 X / -1.0 Y to increase separation from the face. One throat bridge and four broad/deep backing plates added. Weapon geometry: 66 cubes.
- Frozen: body/atlas, copied host skeleton, `rightItem` pivot `[1.85,19.2,-3.72]`, root rotation `[0,0,-31.09731]`, left support-hand anchor, eight Blood Omen locators, particle/controller/animation assets and equipment identifiers.
- Static package checks pass. Blockbench import and Bedrock runtime are not tested. The updated geometry JSON is authoritative; the bundled native Blockbench file is historical Pass01, not a Pass07 native project.
- The weapon remains unapproved. Required next gate: user-side Android import and front/side/rear checks for face/head clearance, natural two-hand grip and Content Log. Do not proceed to flourish, overhead execution or swing trails until explicit weapon approval.


## Pass 08 — depth-position correction review candidate (2026-12-15)
- User rejected Pass07 because the crescent remained in/crowded the Executioner's face. Treat this as an attachment depth-position issue, not a request to reshape or enlarge the blade.
- Pass08 moves the entire separate halberd child bone 2.28 model units forward (negative Z): pivot `[1.85,19.2,-3.72]` → `[1.85,19.2,-6.0]`. X/Y pivot and root rotation `[0,0,-31.09731]` are unchanged; mesh, shaft, two-hand XY grip line, frozen body/atlas, host rig, Blood Omen locators and equipment references are unchanged.
- Static package validation passed. Blockbench import and Minecraft runtime are NOT TESTED. User must verify front/side face clearance and natural two-hand grip on Android. No flourish/attack animation until explicit approval.
