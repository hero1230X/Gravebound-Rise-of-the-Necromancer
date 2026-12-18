# Gravebound — Project Timeline, File Index and Forward Plan
Last consolidated: 2026-12-18
Repository: https://github.com/hero1230X/Gravebound-Rise-of-the-Necromancer

> **READ THIS FIRST BEFORE CONTINUING ANY PROJECT WORK.** This is the single chronological source of truth for recent work, the current active task, completed/approved work, rejected experiments, and next steps. Do not choose a workstream by looking at whichever old technical document happens to be open. Follow the **Current active work** section.

## 1. Current active work — Legendary Executioner v63 B: Primal Sovereign, Pass 05 runtime review

**Active workstream: user-selected Legendary Executioner v63 B — Primal Sovereign.** The user confirmed this is the chosen candidate on 2026-12-18. Do not substitute an older rejected model, Dread Lord branch, or discarded beast-form experiment.

### Frozen candidate
- Original source package: `Legendary_Executioner_v63_B_Primal_Sovereign_Blockbench_Files.zip`.
- Character source: v60 B Primal Sovereign; 49 bones / 262 cubes; 512×512 atlas.
- Weapon source: v63 Greatblade; separate 8-bone geometry / 762 cubes; 512×512 atlas.
- Character geometry/texture and weapon geometry/texture remain immutable during animation work.

### Pass 05 — weapon-driven presence and host-rig blade magic (2026-12-18)
- Pass 04 was **rejected after the user's Bedrock runtime review**: the Greatblade looked idle, body motion was not visibly substantial, and the only noticed effect was a faint intermittent pulse near the leg; the effects looked glitchy/unrefined.
- Forensic audit found the attachment chain itself follows the project's user-confirmed copied-host-skeleton / parented-item-bone pattern: 49 copied host bones, mesh root parented to `rightItem`, exact anchor [7.7,18.3,-3.4], and exact anchor-relative rebasing. Do not replace this proven architecture.
- Actual motion was under-authored: Pass 04's right upper arm peaked at 2.2°, hand at 0.7°, and the Greatblade animation only scaled its soul-channel bone by 7.5%; it contained no visible whole-weapon flourish. The body animation was a single idle loop, not a reveal/animation sequence.
- Pass 05 adds a 2.4-second one-shot Sovereign Reveal that drives the right shoulder/upper-arm/forearm/hand chain so the separate Greatblade is carried by the animated host hand, then transitions into a 5.2-second weighted presence loop. This is a presentation preview, not a combat attack or damage event.
- Blade particles are now emitted from three metadata-only locators on the host `rightItem` bone (guard, soulflow, tip), rather than relying on attachable particle locators. A new 64×64 tapered violet/cyan blade-wisp sprite and stronger bounded soul effects improve intended readability.
- Frozen body cubes (49 bones / 262 cubes), Greatblade mesh (8 weapon bones / 762 cubes), and both original textures remain unchanged. Body geometry adds only three non-rendering locator entries; the attachable retains its exact copied skeleton fields and anchor. No two-handed grip is introduced.
- Static audit: 40 checks passed, 0 failures; 23 source JSON files; exact host skeleton/anchor, parent graph, item/attachable/geometry/render-controller chain, animation targets and seams, intro-to-idle continuity, particle aliases/locators, source textures, nested archive CRCs and SHA-256 values verified.
- BP/RP version 1.0.4. Package: `Primal_Sovereign_v63_Pass_05.mcaddon`; source ZIP: `Primal_Sovereign_v63_Pass_05_Source.zip`; separate BP/RP MCPACKs included.
- GitHub record: `source/releases/legendary_executioner_primal_sovereign_v63_pass_05/`.
- **Not tested:** Blockbench GUI import or Minecraft Bedrock runtime. Actual reveal playback, blade follow-through, particle appearance, clipping, Content Log and Android performance remain unverified. Pass 05 is a static-pass candidate, not runtime-approved.


### Pass 05 release-integrity recheck — 2026-12-18
- Independently reopened and CRC-tested the installable Pass 05 MCADDON and standalone BP/RP MCPACKs; all three archives pass.
- Rechecked BP/RP version 1.0.4 and dependency UUID/version, BP/RP entity identifier, attachable-to-item identifier, copied host rig and rightItem parent/anchor, all body/weapon animation bone references, controller/timeline particle aliases, and locator references.
- 24 grouped static release-integrity checks passed; 0 failed. This is source/package closure, not a runtime or visual test.
- Found and corrected a release hygiene defect: the original Pass 05 source ZIP accidentally included stale Pass 04 audit and binary archives. The cleaned ZIP contains no Pass 04 files.
- Cleaned source ZIP SHA-256: `3d55b800e682ca23bc7d47e2c8b8a7fd80160caece2d9d9da1bf4679bf36ca20`.
- The MCADDON/BP/RP package bytes were not changed by this source-archive cleanup. Minecraft runtime, Blockbench GUI import, weapon follow-through, particle rendering, clipping, Content Log and Android performance remain unverified.
- GitHub record: `source/releases/legendary_executioner_primal_sovereign_v63_pass_05/`.

### Pass 04 — Legendary Presence refinement and alias closure fix (2026-12-18)
- User asked for further refinement so the chosen model reads unmistakably as a Legendary undead. Body/weapon geometry and original textures remain frozen.
- Pass 04 catches and fixes a concrete Pass 03 defect: the body animation timeline called the core_pulse particle alias at soul_core, but the client entity did not register that alias. Pass 04 maps core_pulse to gravebound:primal_sovereign_core_pulse and adds strict alias-closure validation across animation timelines and controllers for both body and attachable.
- Refined the 5.2-second Sovereign Presence loop: slightly stronger torso/chest breathing, head authority, jaw/shoulder/forearm/hand settling, mantle and articulated tail counterbalance. It retains 21 existing body bones; the right-hand-mounted Greatblade follows the right-arm chain.
- Increased the chest-core pulse to 1.13 scale and made the expanding Blood Omen ring more legible. Crown wisps, soul motes, eye cinders and Greatblade soul-channel wisps are more visible while remaining capped: the combined maximum across steady emitters is 21 active particles.
- Pass 04 BP/RP version 1.0.3. Original character 49-bone/262-cube model and weapon 8-bone/762-cube mesh, both textures, attachment anchor and copied host skeleton are preserved.
- Preview summon: /summon gravebound:primal_sovereign_legendary_preview ~ ~ ~.
- Static validation: 24 JSON files including audit/manifests; all IDs, item/attachable/geometry chain, BP→RP dependencies, 49/57-bone hierarchies, acyclic parent graphs, cube dimensions, finite values, UV bounds, animation target bones, particle alias closure, locators, 64×64 particle textures, source texture hashes and BP/RP/MCADDON/source ZIP CRCs pass.
- Package: Primal_Sovereign_v63_Pass_04.mcaddon; source archive: Primal_Sovereign_v63_Pass_04_Source.zip.
- GitHub record: source/releases/legendary_executioner_primal_sovereign_v63_pass_04/.
- User-side Minecraft runtime result: **Pass 04 rejected.** The user reported the Greatblade remained idle, body movement was not substantially visible, only a faint intermittent pulse near the leg was noticed, and effects looked glitchy/unrefined. This overrides the earlier static-only expectation; do not present Pass 04 as visually successful.
- Not tested: Blockbench GUI import, exact Content Log diagnostics, particle renderer details, clipping/culling diagnosis or Android performance. Pass 05 is the replacement static-pass candidate.

### Pass 03 — Sovereign Presence foundation (2026-12-18)
- Added 21-bone body presence animation, separate Greatblade channel pulse, and seven custom particle emitters using chest, eye, crown, foot and blade locators.
- Added five 64×64 particle sprites; body and Greatblade textures remained unchanged.
- Pass 03 was superseded by Pass 04 after the missing core_pulse client-entity alias was found and corrected.

### Pass 02 — visible idle + arcane presentation correction (2026-12-18)
- User reported Pass 01 animations were not visibly playing and the magical model animations/effects had been omitted.
- Root cause found in the authored pass: the idle was routed only through a controller-to-animation alias chain, adding unnecessary indirection; additionally, most original keyframe rotations were below one degree and therefore visually imperceptible in a degree-based animation system.
- Pass 02 calls `primal_sovereign_idle` directly from `scripts.animate`, with the arcane aura in a separate controller.
- Idle now animates 20 bones, including right shoulder/upper arm/forearm/hand, so the right-hand-parented Greatblade moves with the arm. Motion remains a subtle idle sway, not a combat attack.
- Added locators to chest core, both eyes and Greatblade hilt; added ambient chest/eye particles and timed soul pulses / blade-trail sparks using vanilla particle IDs: `minecraft:obsidian_glow_dust_particle`, `minecraft:evoker_spell`, `minecraft:endrod`, `minecraft:dragon_breath_trail`.
- GitHub Pass 02 directory: `source/releases/legendary_executioner_primal_sovereign_v63_pass_02/`; it includes README, actual animation JSON, aura controller JSON, client entity wiring and static audit.
- Local downloadable package: `Primal_Sovereign_v63_Pass_02.mcaddon`; source archive: `Primal_Sovereign_v63_Pass_02_Source.zip`.
- Static checks: 15 JSON files parse; animation bones and particle locators resolve; direct idle and aura aliases are wired; BP/RP/MCADDON/source ZIP CRC pass.
- Not tested: actual Bedrock playback, particles on Android, weapon sway/clipping, Content Log or Blockbench GUI import. User-side Android test remains mandatory. This pass is not runtime-approved.

### Pass 01 — hand attachable + Sovereign idle
- Separate isolated preview MCADDON built at BP/RP 1.0.0, minimum engine [1,26,70].
- Preview entity: `gravebound:primal_sovereign_legendary_preview`.
- Summon: `/summon gravebound:primal_sovereign_legendary_preview ~ ~ ~`.
- Equipment item/attachable: `gravebound:primal_sovereign_greatblade_v63`, main-hand slot.
- Character geometry: 49 bones / 262 cubes; source texture byte-identical.
- Weapon attachable geometry: exact 49-bone host skeleton + 8 weapon bones = 57 bones; 262 host cubes + 762 weapon cubes = 1,024 cubes.
- Weapon mesh parent bone is first and intentionally references copied `rightItem`, parented to `calamity_right_hand` at [7.7,18.3,-3.4]. All weapon cube origins and explicit pivots are rebased by that exact anchor. The forward parent reference follows the proven copied-host-skeleton recipe; parent graph is checked for resolution and cycles.
- Sovereign idle: 3.6-second loop, 12 animated bones (torso, neck, head, jaw, mantle, rear cloth and five tail segments). Arms, hands and `rightItem` remain untouched during idle.
- Static audit: 15 JSON files parse; identifier/path chain, BP→RP dependency, unique bones, parent integrity, 1,024 cube count, positive dimensions, finite coordinates, 512×512 UV bounds, texture byte identity, animation references and nested archive CRCs pass.
- MCADDON SHA-256: `0b97b1b0bfdb526f565dbd09cb05c21ad62ceb7b4c3a01739b50eb396e4edce5`.
- Source ZIP SHA-256: `8becd7f62427085edd5f0f8a5794897df87c271f2b84891861e7269e84ca481f`.
- GitHub record and text configuration files: `source/releases/legendary_executioner_primal_sovereign_v63_pass_01/`; animation design: `source/docs/LEGENDARY_EXECUTIONER_PRIMAL_SOVEREIGN_V63_ANIMATION_DESIGN.md`.
- GitHub stores the pass documentation, audit/hash records, manifests and text BP/RP configs. Binary geometry/textures and downloadable archives are delivered separately; do not claim those binary objects are in the repository.

### Important grip constraint
The original v60 left-hand pivot is [-7.4,18.3,-1.8], while the v63 Greatblade's short grip is positioned at the right-hand anchor [7.7,18.3,-3.4] and spans about 6.2 model units. A natural left-hand support cannot be reached with the frozen geometry. Pass 01 therefore uses a stable right-hand carry; do not force an implausible two-handed reach or alter the chosen model. Revisit only if a valid contact pose can be demonstrated without model redesign.

### Current next work
1. User-side Android Bedrock import and review of **Pass 05**. Check the one-shot Sovereign Reveal, the subsequent weighted idle, visible right-hand/Greatblade follow-through, chest-core ring, eyes/crown/soul motes, blade wisps at guard/soulflow/tip, and whether effects remain clean.
2. Inspect the Resource Pack Content Log if any effect is missing, displaced, flickering or malformed. The blade particle emitters now use host-entity rightItem locators; verify they track the blade through the reveal.
3. Check that the Greatblade stays aligned through the reveal and that particles do not clip, cull, overwhelm the screen or hurt Android performance.
4. After Pass 05's presentation and attachment are visually accepted in Bedrock, implement walk/run with stable right-hand carry, then Greatblade sweep and Sovereign's Sentence as deliberate one-hand attacks.
5. Add attack trails and impact magic only after the attack path is proven; then add hurt/death and optional threat flourish.
6. Treat Blockbench GUI import, Bedrock runtime, Content Log and Android performance as separate acceptance gates. Pass 05 is static-pass only; Pass 04 is runtime-rejected.

### Paused / preserved workstreams
- Dread Lord Legendary base-body work remains a separate preserved candidate/workstream.
- Dread Bastion remains separate and preserved.
- Approved Legion / Bone Guard progression remains separate. Preserve each approved design and its existing verification boundary.

## 2. Recent chronological timeline

### 2026-12-18 — Primal Sovereign v63 Pass 04: legendary presence refinement and particle alias closure
- Corrected a real Pass 03 wiring defect: the body animation fired effect alias core_pulse at soul_core, but the client entity's particle alias map omitted it. Pass 04 adds core_pulse: gravebound:primal_sovereign_core_pulse.
- Strengthened the Sovereign Presence idle while preserving the chosen character and Greatblade: chest/torso breathing, skull/head presence, jaw tension, shoulder/forearm/hand settling, mantle and tail counterbalance. The attached weapon follows the right-hand chain in the authored animation; runtime follow-through is not yet verified.
- Increased chest-core pulse to 1.13 scale and made the expanding Blood Omen ring more legible. Crown wisp, soul motes, eye cinders and Greatblade channel wisps were modestly enhanced with a steady-emitter aggregate cap of 21 particles.
- Frozen: v60 character 49 bones / 262 cubes and v63 Greatblade 8 weapon bones / 762 cubes; original body and weapon texture bytes unchanged. BP/RP version 1.0.3.
- Static validation: 24 JSON files; BP→RP manifest/dependency, entity/item/attachable chain, exact host skeleton / 57-bone attachable, acyclic parent graphs, positive cube dimensions, finite coordinates, UV bounds, animation bones, complete particle alias closure for timeline/controller references, locators, 64×64 particle textures, source texture hashes and nested pack/source archive CRC passed.
- MCADDON SHA-256: 765247a63defdd143243fc8fb8121d34b907b882230da3c15b19c250669e95b3.
- Source ZIP SHA-256: c17b86094bd599965fdaa3c205d6bd11f5140cfbc8cfa7a855ed568ae801b763.
- Release record: source/releases/legendary_executioner_primal_sovereign_v63_pass_04/.
- Not tested: Blockbench GUI import, Minecraft Bedrock animation/particle playback, actual weapon follow-through, clipping/culling, Content Log or Android performance. Pass 04 awaits user's in-game review.


### 2026-12-18 — Primal Sovereign v63 Pass 01: main-hand attachable + Sovereign idle
- Built isolated BP/RP preview package: `Primal_Sovereign_v63_Pass_01.mcaddon`; source ZIP: `Primal_Sovereign_v63_Pass_01_Source.zip`.
- Added copied-host-skeleton Greatblade attachable with exact v60 49-bone host skeleton; mesh root parents to `rightItem` at [7.7,18.3,-3.4]. Weapon geometry preserves 8 weapon mesh bones/762 cubes; full attachable geometry 57 bones/1,024 cubes.
- Added `gravebound:primal_sovereign_legendary_preview` with auto-equipped separate main-hand `gravebound:primal_sovereign_greatblade_v63`.
- Added 3.6-second idle on 12 bones; hands and `rightItem` deliberately untouched.
- Exact frozen source texture hashes match v60/v63; static validation passes 15 JSON files, identifier/dependency/path checks, bone hierarchy, cube dimensions, finite values, UV bounds, animation/controller references, and nested BP/RP/MCADDON CRC.
- Key grip correction: left hand [-7.4,18.3,-1.8] cannot naturally reach the short Greatblade handle at the right-hand anchor [7.7,18.3,-3.4]. Pass01 is intentionally a right-hand carry; do not force a two-hand reach or alter the chosen model.
- GitHub pass directory: `source/releases/legendary_executioner_primal_sovereign_v63_pass_01/`; animation design updated with this correction. Text configurations, audit and hashes are committed. Binary geometry/textures/MCADDON remain separately delivered, not GitHub binary uploads.
- Not tested: Blockbench GUI import, Minecraft runtime/hand-following, culling/clipping, Content Log and Android performance. Next gate is user-side Android runtime review before locomotion/attacks.


### 2026-12-18 — Legendary Executioner v63 B: Primal Sovereign selected; audit and animation design archived
- User selected the v63 B Primal Sovereign candidate as the definitive Legendary Executioner visual; all geometry and texture are frozen during animation work.
- Inspected the 5,008,594-byte uploaded Blockbench source ZIP, all included geometry/texture/audit/manifest files, and front/rear/side/three-quarter previews. Archive CRC passed.
- Character: v60 geometry 49 bones / 262 cubes; texture 512×512. Character geometry and texture hashes match the locked package manifest.
- Greatblade: v63 separate geometry 8 bones / 762 cubes; texture 512×512. Combined 57-bone / 1,024-cube model is explicitly preview-only.
- Static checks pass for JSON parsing, unique bone names, parent references, positive cube dimensions, finite values, texture dimensions, UV origin bounds, SHA-256 manifest and archive CRC.
- Important attachment follow-up: standalone Greatblade is rooted independently; combined preview roots the weapon to `calamity_root`, not the character's `rightItem` anchor. Build the production attachable using the copied-host-skeleton / parented-item-bone method; parent to `rightItem` (child of `calamity_right_hand`, pivot [7.7,18.3,-3.4]) and rebase exact coordinates.
- Visual follow-ups: inspect actual Bedrock texture readability before any recolour; observe Android performance with the 762-cube Greatblade after attachable integration.
- Added v63 audit, hash manifest, release README and detailed 49-bone animation design under `source/releases/legendary_executioner_primal_sovereign_v63/` and `source/docs/LEGENDARY_EXECUTIONER_PRIMAL_SOVEREIGN_V63_ANIMATION_DESIGN.md`.
- Animation set specified: 3.6s Sovereign idle; 1.2s walk; 0.88–0.96s pursuit run; target acquisition; Greatblade sweep; 1.65–1.9s overhead execution; hurt/death; optional restrained threat flourish.
- Not yet implemented or runtime verified: production attachable, animation JSON/controllers, Blockbench import, Minecraft runtime, Content Log and Android performance.
- Binary source package remains in the user's ChatGPT Library; this commit archives the audit/design records and source hashes, not the 5 MB ZIP binary itself.



### 2026-12-16 — Dread Executioner Legendary: The Dread Lord, Base Body Pass 01
- User approved the Dread Lord hybrid sovereign/beast direction, crown antlers, ornamental armour, hybrid mantle/tabard and the combined ornamentation hierarchy (silver filigree primary, bone ornamentation secondary, restrained crimson Blood Omen focal points).
- User explicitly directed modelling to begin with the Legendary base body; equipment remains separate and is deferred.
- Built Pass01 from the integrated Pass13 Champion source as a separate preview candidate. 51 bones / 524 cubes; 19 added bones / 114 added cubes; 15% vertical and 10% horizontal scale increase; dedicated 512×512 atlas; summon `/summon gravebound:dread_lord_legendary_preview`.
- Offline JSON/hierarchy/UV/texture/manifest/dependency/package CRC checks passed. Blockbench GUI import and Bedrock runtime remain untested. No weapon, animation or gameplay is included.
- Release record: `source/releases/dread_executioner_legendary_dread_lord_pass_01/`; design: `source/docs/DREAD_EXECUTIONER_LEGENDARY_DREAD_LORD_DESIGN.md`.


### 2026-12-12 to 2026-12-14 — Bone Guard equipment and evolution work
- Established the separate sword/shield attachable method and user-confirmed tests: Test 02 mainhand sword, Test 03 offhand shield, Test 04 dual sword+shield with animated arm-following.
- Advanced Test 05 and Elite Test 06 were user-confirmed in the combined package; Elite sword flourish was explicitly confirmed.
- Test 07 redesign was rejected. Test 08 Legion Captain and Test 09 armour refinements were documented as distinct design work.
- Test 13 Cult Knight concept was approved/frozen: manufactured silver-white plate, dark blood-red cape/lappets, closed knight helm, teal skull chest heraldry, separate shield.
- Test 14 integrated Cult Knight into the five-entity progression package. Static checks passed; it is **not runtime verified**. The reported 42 Content Log warnings remain undiagnosed.

**File trail**
- `source/docs/SKELETON_PARENT_OFFHAND_SHIELD_TEST_03.md`
- `source/docs/SKELETON_PARENT_DUAL_ATTACHMENT_ANIMATION_TEST_04.md`
- `source/docs/SKELETON_PARENT_ADVANCED_DUAL_ATTACHMENT_TEST_05.md`
- `source/docs/SKELETON_PARENT_ELITE_DUAL_ATTACHMENT_FLIP_TEST_06.md`
- `source/docs/ELITE_BONE_GUARD_REMODEL_TEST_07.md`
- `source/docs/ELITE_BONE_GUARD_LEGION_CAPTAIN_TEST_08.md`
- `source/docs/ELITE_BONE_GUARD_CAPTAIN_TEST_09.md`
- `source/docs/ELITE_BONE_GUARD_CULT_KNIGHT_TEST_13.md`
- `source/docs/ELITE_BONE_GUARD_CULT_KNIGHT_TEST_14.md`

### 2026-12-15 — Dread Bastion R12 recovery and presentation passes
- Pass 04 was a runtime-failed/rejected regression. Recovery notes preserve the actual causes and prevention rules.
- Pass 05 archived source corrections, reproducible build/validation scripts, equipment geometry and static audit.
- Pass 06 refined animation curves/keyframes and controller blends while preserving the approved body and equipment.
- Pass 07 refined shield presentation and ward veil.
- Pass 08 fixed the particle emitter lifetime component identifier. User reported the Bastion looked good and confirmed installation; do not overstate that as proof of every edge case.
- Bastion remains a **separate, preserved workstream**, not the active task.

**File trail**
- `source/docs/DREAD_BASTION_CHAMPION_R12_BODY_LOCATORS_AND_MAGIC_DESIGN.md`
- `source/docs/DREAD_BASTION_R12_EQUIPMENT_AUDIT.md`
- `source/releases/dread_bastion_r12_pass_05/` — README, BP/RP source, compressed equipment geometry, particle files, build/package/restore/validation scripts, SHA256SUMS and static audit.
- `source/releases/dread_bastion_r12_pass_06/` — animation/controller source, refinement specification, README, source notes, SHA256SUMS and static audit.
- `source/releases/dread_bastion_r12_pass_07/` — change specification, patch script, README, source notes and static validation.
- `source/releases/dread_bastion_r12_pass_08/` — README, particle fix and static audit.

### 2026-12-15 — Dread Executioner Blood Omen presentation passes
- Pass 01 archived the separate-halberd presentation baseline and restrained 2.8-second cloth-only idle. Body/atlas were preserved; weapon remained separate.
- Pass 02 expanded Blood Omen body/weapon particles and locator-driven halberd-head presentation.
- Pass 03 stabilized the body and weapon controllers, expanded the halberd-head locator layout to eight front/rear anchors, bounded particle counts and preserved the approved geometry, angle, grip and idle.
- Pass 03 static validation: 58 production JSON files parsed; 34/34 assertions passed; archive CRCs passed; embedded BP/RP matched standalone packs byte-for-byte.
- Pass 03 was **not** Blockbench application-import or Minecraft-runtime verified. Its README explicitly defers the swing trail until an actual attack animation exists.

**File trail**
- `source/releases/dread_executioner_presentation_pass_01/` — README, static audit and idle animation.
- `source/releases/dread_executioner_blood_omen_pass_02/` — README, checksums, audit, controllers, attachable, locators and particles.
- `source/releases/dread_executioner_blood_omen_pass_03/` — README, checksums, audit, controllers, attachable aliases, eight-anchor locator source and Blood Omen edge particle.
- Start with the Pass 03 README and audit, then compare Pass 01/02 animation/controller files. Do not assume a later attack animation exists simply because a presentation pass exists.

### 2026-12-15 — Repository documentation consolidation
- Created `PROJECT_MASTER_RECORD.md` as the consolidated project design, technical history, decision and verification ledger.
- Updated root `README.md` and `PROJECT_PROGRESS_2026-12-15.md` to point to the master record.
- Added explicit current-workstream routing. This is now superseded by this timeline so there is one authoritative chronological source rather than multiple competing pointers.

## 3. Current status by workstream

| Workstream | Latest recorded state | What is next |
|---|---|---|
| **Approved Legion consolidation** | **Package 1.0.12 built; static validation PASS.** Test14 Standard/Advanced/Elite are integrated with the frozen R12 Pass08 Bastion; Executioner excluded. | User-side Android Bedrock test; inspect Content Log and diagnose the 42 reported warnings. |
| Bone Guard | Standard/Advanced/Elite integrated from Test14; Elite Cult Knight and Test06 animations retained. Static integration checks pass. | Runtime-test all three tiers and inspect Content Log. |
| Dread Bastion | Approved R12 Pass08 Champion body/equipment/presentation; user reported it looked good and confirmed installation. | Use R12 Pass08 as authoritative consolidation source; avoid unnecessary redesign. |
| Dread Executioner | Pass06 halberd visual rejected pending thicker rear blade body and face clearance. Intimidating idle exists; attack animations not authored. | Paused/excluded from current consolidation. Resume only when user directs and weapon issue is addressed. |
| Core RPG systems | Architecture and implementation history recorded in master record. | Audit feature-by-feature; distinguish design, source implementation and runtime acceptance. |
| Source archive | Root v2.42.14 ZIP predates changelog history through v2.42.19 and later specialist work. | Create a clearly versioned complete current source snapshot; preserve historical v2.42.14 archive. |

## 4. Forward plan — ordered and gated

1. **Android runtime acceptance (next).** Import Approved Legion 1.0.12 and test the four preview entities, equipment, Elite Test06 animations and Bastion presentation. Capture the actual Content Log.
2. **Diagnose the reported 42 warnings.** Use the actual log; do not guess from the static audit.
3. **Executioner (paused/excluded).** Do not add it to this release. Later fix halberd rear body/face clearance, then resume idle review, flourish and overhead execution in that order; defer trail until attack motion exists.
4. **Core RPG implementation/acceptance.** Continue the master record's pillar-by-pillar audit: persistent undead progression, eight soul lineages, mutations/resonance, 24 archetypes, five evolution stages, squads/War Table, spells/Grimoire, rituals, Graveworks, crypts, ranks, Lichdom and mobile UI.

## 5. Non-negotiable continuity rules

- “Start” or “continue” means follow the current active workstream stated at the top of this timeline. The active workstream changes only when the user directs it.
- Do not switch workstreams based on an old document or stale task pointer. This timeline's current-active section governs routing.
- Never change frozen/approved geometry, texture, palette, proportions, weapon attachment architecture or user-confirmed models without explicit instruction or a demonstrated fault requiring a targeted fix.
- Preserve history: rejected experiments stay labelled rejected; completed passes remain archived; superseded conclusions are explicitly corrected rather than silently erased.
- Read `AGENTS.md` and `source/docs/ASSISTANT_FAILURE_LOG_AND_PREVENTION.md` before modifying assets.
- Separate static validation, Blockbench import and Minecraft runtime testing. Never claim one gate proves another.
- Every build delivery includes complete editable source ZIP, MCADDON, separate BP/RP MCPACKs when applicable, README/install notes, SHA-256 checksums and an honest audit/verification statement.
- GitHub is the source of truth for editable source and documentation. Fetch current blob SHA before editing existing files; verify commits by fetching changed files again. Do not claim binary release assets are on GitHub unless actually uploaded.

## 6. Repository guide / authoritative documents

- **This file:** `PROJECT_TIMELINE.md` — chronology, active task, file map and next actions.
- `PROJECT_MASTER_RECORD.md` — complete project vision, locked decisions, roster, technical history and system status.
- `AGENTS.md` — mandatory engineering and delivery instructions.
- `source/docs/ASSISTANT_FAILURE_LOG_AND_PREVENTION.md` — regression history and prevention rules.
- `source/RELEASE_GATE.md` and `source/BUILD_INSTRUCTIONS.md` — release/build requirements.
- `source/CHANGELOG_v2.42.0.md` through `source/CHANGELOG_v2.42.19.md` (only versions present in repository) — historical base-project changes.
- `PROJECT_PROGRESS_2026-12-15.md` — short snapshot; defer to this timeline and the master record for details.

**When records appear to disagree, use this priority:** latest explicit user instruction → this timeline's Current active work → relevant latest release README/audit → master record → older changelogs and historical experiment notes.


### 2026-12-15 — Dread Executioner Pass 05: halberd hand-anchor repair (static only)
- User reported the Pass 04 halberd rendered underground. Exact Pass 04 archive inspection found a single `root` geometry bone with `q.item_slot_to_bone_name(context.item_slot)` binding and no copied host skeleton. The exact Executioner host has 32 bones; `rightItem` is parented to `dread_right_hand` at `[1.85,19.2,-3.72]`. The weapon mesh is authored around local origin, so a failed custom-entity binding leaves its long shaft around the entity/world origin and below terrain.
- Pass 05 replaces that binding with the user-confirmed Test 02–04 copied-skeleton method: mesh-first 44-cube halberd bone parented to `rightItem`, exact 32-bone Executioner skeleton appended, exact anchor pivot and full cube-origin/per-cube-pivot rebasing. Approved `-31.09731°` weapon rotation, cube dimensions/UVs/rotations, weapon texture, body, atlas, equipment IDs and particle/animation systems preserved. Weapon locators retain local grip-relative offsets.
- BP/RP/dependency incremented together to 1.0.14. Static validation: production JSON parsed; copied skeleton 32 + mesh bone; parent references resolved/acyclic; 44 cubes; item chain and manifests checked; final nested archive CRC and BP/RP byte identity passed. Package hashes are in `source/releases/dread_executioner_animation_pass_05/SHA256SUMS.txt` and the delivered source ZIP.
- **Not Blockbench-import or Minecraft-runtime verified.** The user must test Pass 05 for right-hand placement, left-hand support, ground clearance, particle locator alignment, Content Log and Android performance. Do not proceed to flourish until attachment is accepted.


### 2026-12-15 — Dread Executioner Pass 06: user-approved crescent halberd redesign (static only)
- User reported Pass 05 attachment now appears in the hand, but the attacking head is obscured by/inside the chest or visually absent. User approved the sweeping crescent fantasy-halberd direction and requested a longer, more fantastical weapon with a natural two-hand hold.
- Pass 06 replaces only the separate halberd mesh and texture: 61-cube extended haft, large crescent blade, hooked tip, rear counter-spike, reinforced socket, dark forged steel, pale cutting edge, oxblood inlay and restrained violet rune details, with a dedicated lower grip aligned to the support hand.
- Frozen Executioner body/atlas, exact copied 32-bone host skeleton, mesh-first parented attachable, rightItem anchor [1.85,19.2,-3.72], weapon rotation [0,0,-31.09731], eight Blood Omen locators, equipment identifiers/chains and animation systems are preserved. BP/RP header/module/dependency versions synchronized to 1.0.15.
- Static JSON, geometry/skeleton/anchor/locator preservation, ZIP CRC, duplicate-entry, nested-pack byte identity and checksums passed. Packages/source ZIP delivered in chat. GitHub Pass 06 folder stores release docs/manifests/checksums only, not binary assets.
- NOT Blockbench-import or Minecraft-runtime tested. User must inspect front/side/rear blade clearance, natural two-hand grip, idle stability, ground clearance, Content Log and Android performance. Do not claim visual acceptance until user confirms.


### 2026-12-15 — Pass 06 user review: halberd blade depth and clearance revision required
- User reports the new crescent curve is visually good and the weapon is visible, but the blade lacks a substantial back/body and reads like a curved outline. The weapon also sits too close to the Executioner's head and clips/glitches with his face.
- Pass 06 is therefore NOT visually accepted. Do not proceed to flourish or overhead execution animation.
- Next revision must give the crescent head real three-dimensional blade mass: broad forged body, visible rear/back face, substantial thickness, defined spine and reinforced socket; preserve the approved crescent silhouette. Reposition the weapon/holding pose so the blade clears the face/head while keeping a believable two-hand grip. Inspect exact Pass 06 geometry, hand pivots and rendered views before changing transforms; do not guess offsets.
- Keep frozen Executioner body/armour/texture untouched. Preserve separate attachable architecture and validate front/side/rear views, support-hand contact, head clearance, ground clearance, idle stability, Content Log and Android runtime. Static validation is not visual/runtime acceptance.
- Documentation-only update: no source geometry, texture, package or checksum changed. Pass 06 artifacts remain unchanged.


### 2026-12-15 — Approved Legion Asset Collection staged in GitHub
- Added `source/releases/approved_legion_asset_collection/` containing actual copied Git blobs: six Standard/Advanced/Elite Bone Guard sword/shield attachable definitions; Dread Bastion Champion preview entity definition; Bastion maul and Bulwark Shield geometry; Bastion Pass 06 presentation animation and controller; and Pass 08 Warding Veil particle.
- Collection README explicitly marks this as a partial staging snapshot, not an installable add-on. Latest body geometry/textures for all five models are not yet individually assembled in this folder; Bone Guard attachable definitions alone do not supply their referenced geometry. Executioner attack animations are intentionally absent because they have not been authored and weapon visual acceptance is pending.
- GitHub commit: `66467ce53308d55f6aa4c76e44c95739247252ec` (asset tree) followed by `aae6482074f8d35b4e2e14bc5b9d1e3c60a555a8` (collection README). Actual copied files were fetched back and their blob identities matched their source release blobs. This is source staging only, not a complete MCADDON or runtime-verified build.


### 2026-12-15 — Consolidated approved-legion source audit and build gate
- Began the actual Standard → Advanced → Elite → Dread Bastion Champion consolidation in source/releases/approved_legion_asset_collection/.
- Added CONSOLIDATION_STATUS.json and MODEL_SOURCE_MATRIX.md; revised README with exact included files, missing authoritative sources and validation gates.
- Inspected candidate crypt_guardian_champion_bastion geometry (11 bones, 68 cubes) and confirmed it is NOT the approved Dread Bastion R12 body (29 bones, 401 visible cubes). It was deliberately not substituted.
- The workspace currently includes the previously staged six Bone Guard equipment attachable definitions and Bastion preview entity, maul/shield geometry, Pass 06 presentation animation/controller and Pass 08 ward particle. The authoritative Bone Guard bodies/textures/equipment geometry and Bastion R12 body/texture are not present in the tracked GitHub source tree. Therefore no installable consolidated MCADDON was fabricated. Executioner remains excluded pending halberd correction; its attack animations are not authored.
- This milestone is a source audit and staging update, not pack integration or runtime validation. Next hard dependency: recover/add the exact approved source geometry and texture files, then integrate manifests/dependencies and validate the complete packs.


### 2026-12-15 — Deep source reconciliation for approved legion consolidation
- Corrected the earlier claim that Bastion authoritative source was unavailable: the Library contains the approved R11 body geometry and 512×512 atlas under `/Gravebound/Dread Bastion/Approved/`, plus the R11 source archive. The Equipment_01 folder contains maul/shield geometry, item/attachable definitions, equipment atlas and its source archive. R12 documentation confirms the 29-bone/401-cube body and 16-locator-only extension; stripping locator maps reproduces the R11 body exactly.
- Bone Guard Library folder `/Gravebound/Bone Guard Full Progression 01/` contains P01 v1.1 source ZIP and MCADDON. Test14 audit confirms the approved Elite Cult Knight integration was built from the exact P11 source archive and that Standard/Advanced/Bastion/Executioner assets were byte-identical to P11. However, the exact P11/Test14 source ZIP was not located in the inspected Library listings during this pass; P01 must not be substituted without byte-level comparison.
- Test14 Elite approval and animation scope documented: Cult Knight silver-white plate, blood-red cape/lappets, closed helm, teal skull heraldry; Elite Test06 sword flip/catch and shield-brace animation files included by Test14 audit. Static validation only; runtime not verified.
- Dread Executioner remains excluded from this milestone. Frozen Concept30/native Blockbench sources exist in Library; intimidating idle exists in Pass04/05; Pass06 halberd is rejected pending thicker rear blade body and face clearance. No attack animations authored.
- Updated collection README, MODEL_SOURCE_MATRIX and CONSOLIDATION_STATUS with exact Library source locations and recovery gates. No binary source extraction/reassembly or consolidated MCADDON build was performed in this turn. Workspace remains non-installable until exact current archives are recovered and merged.


### 2026-12-15 — Test 14 source archive recovered and extracted from GitHub upload
- User uploaded `Gravebound_Bone_Guard_Full_Progression_12_Cult_Knight_Test_14_Source.zip` to the repository root because direct ChatGPT attachment upload was unavailable. The exact GitHub blob was confirmed (blob SHA `9e1ad85dc7767f4cb662e8f03b00567f1162c220`; ZIP signature and base64 payload confirmed).
- Added a GitHub Actions extraction workflow and successfully extracted the archive into branch `automation/import-test14-source`, commit `83917e144c33882beb92f971a75c5fe656980827`. The extraction step passed. A workflow attempt to create a PR was blocked by the repository's Actions permission, but a PR was then successfully opened through the GitHub integration: [PR #56](https://github.com/hero1230X/Gravebound-Rise-of-the-Necromancer/pull/56). PR remains open/unmerged; do not describe these extracted files as merged into main.
- The extracted source tree contains 87 entries (65 changed files; 142,703 additions in PR #56), including BP/RP manifests, five preview entity definitions, item/loot definitions, client entities, nine attachables, 14 geometry files, textures, render controllers, the Elite Test06 sword flip/catch and shield-brace animations, README and Test14 audit.
- Test14 audit records 55 JSON files parsed, 14 geometries, five BP/client entity matches, nine attachable/item chains, synchronized pack version 1.0.11, and nested MCADDON pack CRC pass. It explicitly says STATIC VALIDATION ONLY; Bedrock runtime was not launched. The user's previously reported 42 Content Log warnings remain undiagnosed.
- This corrects earlier timeline statements that the exact P11/Test14 archive was not located: it is now recovered from the user's GitHub upload and extracted. Earlier investigation notes remain valid as historical records of what was known at that time, but their “still missing” conclusion is superseded.
- Scope for the current consolidation remains Bone Guard Standard → Advanced → Elite plus Dread Bastion Champion. Executioner is excluded even though the full Test14 base archive includes an Executioner preview/model; the user asked to consolidate only through Bastion while the Executioner weapon remains under revision and attack animations are not authored.
- Important source distinction: Test14 audit says Standard, Advanced, Dread Bastion and Executioner assets are byte-identical to its P11 baseline. That does NOT establish that the Bastion asset is the later approved R12 presentation/equipment source. Continue to use the R12 Pass 08 source as authoritative for the Bastion Champion, and compare/reconcile before replacing it with any P11 copy.
- PR #56 is now merged into `main` (merge commit `03871f1647e58855f33113146d9819a8e8b843b1`), so the recovered Test14 source is part of the repository. No unified four-model MCADDON, separate MCPACKs, or complete editable consolidation ZIP has been built. No new Bedrock runtime test has occurred.


### 2026-12-15 — Approved Legion consolidation started: Test14 source merged and Bastion body source reconciled
- Merged PR #56 into `main`; merge commit `03871f1647e58855f33113146d9819a8e8b843b1`. The complete extracted Test14 tree is now on the default branch at `source/imports/test14/`. The import still contains a fifth Executioner preview because the source archive is a five-entity baseline; Executioner remains excluded from the four-model release build.
- Read `AGENTS.md`, `source/docs/ASSISTANT_FAILURE_LOG_AND_PREVENTION.md`, the active timeline and build instructions before source work. The stale AGENTS opening pointer says Executioner is active, but the timeline's current-active section explicitly supersedes it; continue Approved Legion consolidation.
- Recovered the approved R11 Bastion source archive and Equipment_01 source archive from Library and materialized the exact files for inspection. SHA-256: R11 source ZIP `243adc59b92be52e3596eb35b0cf89a0cd4ec7c049053883346d9cfee05a0d5a`; Equipment_01 ZIP `29fdde017f240946100f8d8fd7f29634909691d48fe0e4ce95407580543c9acb`; approved 512x512 body atlas `cba1750b4af57e66fb22a41d0be81a229bdfa1798a201ca92c7e86e7604a1f89`.
- Inspected `Dread_Bastion_body_with_item_anchors.geo.json`: 29 bones / 401 cubes. Compared it against the geometry in `Dread_Bastion_Refinement_11_Source.zip`; after exact JSON parsing, the geometry objects are equal. This confirms the approved body/anchor geometry lineage. The separately stored R12 Locator Audit defines the 16 invisible locator maps and confirms only those maps differ from the approved Full Progression v1.1 geometry. The audit's geometry SHA-256 is `5a4e398c75ee09edc1c45b2de5a7355e4190e9ae42718c7eeb74d88571df95a3`.
- This is source reconciliation only. The materialized `body_with_item_anchors` geometry does not itself contain the 16 locators; those remain specified in the separate locator audit. The R12 Pass08 binary package/source archive is not stored in GitHub's text-only release records. Do not label a four-model build complete or substitute the Test14 P11 Bastion model. The approved Dread Bastion R12 Pass08 model, separate maul and shield, presentation animations/controllers, Warding Veil and particle hotfix were already completed and approved before work moved to the Dread Executioner. Do not rebuild or reapply those passes. The current task is to integrate the frozen, completed R12 Bastion deliverables with Bone Guard Standard/Advanced/Elite from Test14, preserving their approved assets, then build and audit the four-model pack.
- No unified BP/RP or MCADDON was built in this milestone. No Blockbench application import or new Minecraft runtime test occurred. Test14's 42 reported Content Log warnings remain undiagnosed.


### 2026-12-15 — Redundant Bastion geometry cross-check (not a new Bastion development milestone)
- During consolidation, an additional local cross-check reconstructed the R12 locator geometry from the approved R11-equivalent body and locator audit. Its SHA-256 matched the audit's expected value exactly. This did not create, improve, or replace the approved Bastion model; it was redundant bookkeeping/verification after Bastion R12 Pass08 had already been completed and approved.
- `R12_BODY_RECONSTRUCTION_AUDIT.json` records this cross-check only. It is not a new authoritative Bastion asset and must not be treated as a request or requirement to rebuild the Bastion.
- Correct active work: preserve the already completed/frozen R12 Pass08 body, equipment, animations/controllers, Warding Veil and particle hotfix as-is; integrate those finished assets with Bone Guard Standard/Advanced/Elite from Test14. No Bastion redesign or pass reapplication is authorized.
- No consolidated four-model MCADDON/MCPACK/source ZIP has yet been built. Test14's 42 reported Content Log warnings remain undiagnosed.


## 2026-12-15 — Approved Legion 1.0.12 assembled and statically validated
- Recovered the actual `Dread_Bastion_R12_Presentation_Pass_08_Source.zip` from Library (SHA-256 `e4a666042c0a23bd728fda2a86acace74fd75260e996ce63b86820fa9fa68a4d`) and the Test14 source ZIP (SHA-256 `65717c92e3a27d1ba6845ef75e7d1ebc7c1631278aae8cbee51aa0e62fe3219b`). This corrects the earlier mistaken claim that Pass08 source was inaccessible.
- Built four-entity release 1.0.12: Standard, Advanced, Elite Cult Knight and Dread Bastion R12 Pass08. Dread Executioner is absent from the installable pack.
- Pass08 Bastion body, equipment, animations/controllers, particles and textures were copied as-is; 21 Bastion production files byte-compared identical to the Pass08 source. Body geometry hash `5a4e398c75ee09edc1c45b2de5a7355e4190e9ae42718c7eeb74d88571df95a3`; body atlas hash `cba1750b4af57e66fb22a41d0be81a229bdfa1798a201ca92c7e86e7604a1f89`.
- Static validation: 52 production JSON files; 21,257 checks passed, zero failures; 12 geometry files; 4 BP entities/client entities; 8 items/attachables; 4 loot tables; ZIP CRC and embedded-pack identity passed.
- Deliverables: `Gravebound_Approved_Legion_1.0.12.mcaddon`, standalone BP/RP MCPACKs, complete editable source ZIP, README and SHA-256 manifest. Checksums are in `source/releases/approved_legion_asset_collection/PACKAGE_SHA256SUMS.txt`.
- Blockbench import and Minecraft runtime remain NOT TESTED. The 42 reported Content Log warnings remain UNDIAGNOSED pending the actual log.


## 2026-12-15 — Dread Executioner Halberd Pass 07 weapon-only correction
- Resumed the explicit Executioner weapon-revision workstream. Recovered the exact `Gravebound_Dread_Executioner_Halberd_Pass_06_Source.zip` from Library after paginating the full Library; the prior narrow search had missed it. Pass06 is preserved as an immutable base.
- Inspected the actual 61-cube Pass06 halberd mesh, copied host skeleton, rightItem anchor, root rotation, body geometry and texture. The blade's arc was visibly separated from the haft/socket and presented as a thin segmented crescent; its front projection crowded the face. No body/armour/arm changes were made.
- Pass07 weapon-only candidate: retained original crescent and shaft/grip, shifted blade arc 1.5 local X / -1.0 local Y, added a reinforced throat bridge and four broad/deep backing plates. Weapon mesh now 66 cubes. Body geometry/atlas, host skeleton, anchors, rightItem pivot `[1.85,19.2,-3.72]`, root rotation `[0,0,-31.09731]`, eight Blood Omen locators and equipment/effect/animation references remain unchanged.
- BP/RP pack versions synchronized at 1.0.16. Static validation: 58 production JSON files parse; weapon UVs within 512x512 atlas; frozen body texture hash matches Pass06; BP/RP/MCADDON/source ZIP CRC pass; embedded BP/RP bytes match standalone packs. Checksums are in `source/releases/dread_executioner_halberd_pass_07/SHA256SUMS.txt`.
- Deliverables: MCADDON, standalone BP/RP MCPACKs, complete editable source ZIP, README, static audit and front/side/rear custom offline geometry projections. The original bundled Blockbench project is retained as historical Pass01 source; the corrected production geometry JSON and texture are authoritative and can be imported into Blockbench. No claim of a native Pass07 Blockbench project.
- NOT TESTED: Blockbench application import, Minecraft Bedrock runtime, actual in-game blade clearance/grip, Content Log or Android performance. This is a review candidate, not an approved Executioner weapon.
- Next: user imports Pass07 on Android and checks front/side/rear blade clearance, face/head clearance, both hand grip, and Content Log. Do not author flourish or overhead execution until the weapon is approved.


## 2026-12-15 — Dread Executioner Halberd Pass 08 position-only correction
- User rejected Pass07 because the crescent still crowded/intersected the Executioner's face. Root cause was weapon depth placement, not blade silhouette or thickness. Pass08 therefore changes the whole separate weapon bone's depth pivot only: `[1.85,19.2,-3.72]` → `[1.85,19.2,-6.0]` (2.28 model units forward, negative Z).
- Preserved unchanged: weapon mesh (66 cubes), XY pivot/grip line, root rotation `[0,0,-31.09731]`, rightItem/left-hand host rig, Executioner body/atlas, Blood Omen locators and equipment/effect chain. BP/RP versions advanced to 1.0.17.
- Static JSON/ZIP/embedded-pack checks and SHA-256 verification passed. Deliverables: Pass08 MCADDON, standalone BP/RP MCPACKs, complete editable source ZIP and checksum manifest.
- NOT TESTED: Blockbench import, Minecraft runtime, actual face clearance, grip appearance, culling or Android performance. Pass08 is a review candidate, not approved. User must check front/side and hand grip in-game before any animation work.


### Pass 08 package recheck correction — 2026-12-15
- User requested a recheck. Found one packaging defect: BP dependency referenced RP 1.0.16 while RP was 1.0.17. Corrected BP dependency to 1.0.17 and rebuilt MCADDON, standalone BP/RP packs and source ZIP; regenerated SHA-256 manifest.
- Recheck: 58 production JSON files parse; all four ZIP archives pass CRC; MCADDON embeds byte-identical standalone packs; BP/RP header/module/dependency versions synchronized at 1.0.17; all four checksums verify.
- GitHub Pass08 README, static audit and checksum manifest updated and fetched back for verification. Runtime placement and hand grip remain untested.


## 2026-12-15 — Dread Executioner Halberd Pass 09 coordinate-space correction
- Deep source inspection found the weapon geometry was expressed in entity-space coordinates while being used as an attachable/item-local model. Pass08's pivot-only Z adjustment could not provide the intended translation because root rotation was solely around Z.
- Pass09 converts all 66 cube origins, all cube pivots present, and all eight Blood Omen locator offsets to item-local coordinates by subtracting frozen rightItem anchor [1.85,19.2,-3.72]. Geometry now has root bone pivot [0,0,0], no external parent; rotation remains [0,0,-31.09731].
- Preserves weapon design, dimensions, UVs, per-cube rotations, silhouette, texture, body geometry/atlas, separate item/attachable architecture and effect references. BP/RP 1.0.18; dependency synchronized.
- Static checks: 58 production JSON files parse; manifest/dependency versions match; ZIP CRC and embedded-pack identity pass; all four SHA-256 values verify.
- Pass09 is a candidate, not runtime-approved. Blockbench/Minecraft runtime, face clearance, two-hand contact, particles and Android performance remain untested. No animation until user approval.



## 2026-12-16 — Dread Executioner Halberd Pass 10 attachment and locator correction
- User rejected Pass09 in-game because the weapon remained stuck in the head. Deeper source recheck found Pass09's geometry was a hybrid: a root bone with neither binding nor parent, plus 32 empty copied body-skeleton bones. It was not either documented Bedrock attachable architecture. Pass09 also incorrectly subtracted the entity rightItem anchor from eight locator offsets that were already weapon-bone-local.
- Pass10 uses documented model binding: the sole weapon root has binding q.item_slot_to_bone_name(context.item_slot), geometry format 1.16.0, and no copied body skeleton. The entity's rightItem bone is a child of dread_right_hand at [1.85,19.2,-3.72]; the item is equipped in slot.weapon.mainhand.
- Restored all eight Blood Omen locators to their original weapon-local offsets. Retained all 66 cube origins, dimensions, UVs, per-cube pivots/rotations, root rotation [0,0,-31.09731], weapon texture, item/attachable identifiers, and frozen body geometry/texture. No weapon silhouette or body redesign.
- Coordinate check: inverse-transforming the frozen left-hand anchor [-1.95,12.9,-3.72] into weapon-local space gives approximately [-0.00000037,-7.35730929,0]; lateral distance from the shaft centreline is below 0.000001 model units. Restored locator positions transform onto the blade region. A 3D oriented-box separating-axis check found zero intersections between all weapon cubes and head, jaw, or antler cubes in the intended static pose.
- BP/RP/dependency synchronized at 1.0.19. 58 production JSON files parse; single-root binding, 66-cube preservation, locator count, pack references, archive CRC and all four SHA-256 values pass.
- Deliverables: Pass10 MCADDON, standalone BP/RP MCPACKs, complete editable source ZIP and checksum manifest. See source/releases/dread_executioner_halberd_pass_10/.
- NOT TESTED: Blockbench GUI import, Minecraft runtime, actual engine-side attachment rendering, particle runtime, Content Log, or Android performance. Pass10 is a structurally and mathematically checked candidate, not runtime-approved. No idle/flourish/attack animation work until the user approves the weapon.


## 2026-12-16 — Dread Executioner Pass 13 added to source archive
- Built an additive source ZIP from the 2.42.14 full-source baseline and added the full Pass 13 MCADDON, standalone BP/RP MCPACKs and extracted editable BP/RP trees under `specialist_workstreams/dread_executioner_halberd_pass_13/`.
- Preserved the base project's existing source files without overwriting production packs. Added README, static audit and SHA-256 manifest. Preview summon: `/summon gravebound:dread_executioner_champion_preview`.
- Validation: outer and nested ZIP CRC pass; all 58 Pass 13 JSON files parse; BP/RP manifests and dependency match at 1.0.22; required model, texture, attachable, entity, item and equipment assets are present.
- Pass 13 presentation includes cloth idle, intimidating idle and two-hand halberd guard. Flourish and overhead execution are not included. Blockbench import and Minecraft runtime remain unverified; do not call this runtime-approved.
- Delivered: `Gravebound_Complete_Source_v2.42.14_plus_Dread_Executioner_Pass_13.zip`, 16,297,167 bytes, SHA-256 `d8e7c09a343d79b7b6da5d56c94d49e90649c526f22ec68653d4bf15538160b1`.
- Baseline caveat: this archive adds Pass 13 to the older v2.42.14 complete-source baseline; it does not contain every later change tracked in the current GitHub source tree. A current repository-wide source snapshot is still outstanding.


## 2026-12-16 — Dread Bastion Legendary: Sovereign of the Last Gate, Pass 02
- User approved the theoretical Sovereign concept and authorized implementation.
- Created a separate Legendary preview model based on the frozen Dread Bastion R12 Champion; the Champion's production geometry, atlas and equipment are not modified.
- Pass01 is retained as an immutable first candidate. Pass02 refines the Citadel Mantle into an open braced gate, facets the Imperial Keystone, refines the Crown of the Last Gate, reshapes the Last Gate Aegis crest and rebuilds the Imperial Verdict as a thicker warhammer head.
- Preview ID: gravebound:dread_bastion_legendary_preview; summon: /summon gravebound:dread_bastion_legendary_preview.
- BP/RP 1.0.14; minimum engine [1,26,60] (does not exclude the user's previously reported 1.26.66.1 client; runtime remains untested).
- Static validation: 18 JSON files, 40-bone/457-cube body, 30-bone/41-cube Aegis, 30-bone/43-cube Verdict; UV, hierarchy, animation refs, attachable anchors, texture dimensions, manifests/dependency and nested package integrity pass.
- Complete additive source archive built with the v2.42.14 baseline, Executioner Pass13, Approved Legion 1.0.12/R12 Champion, and Sovereign Pass01/Pass02.
- Not tested: Blockbench import, Minecraft Bedrock runtime, grip/clipping, particle rendering, animation playback in retail client, Content Log or Android performance. Do not mark runtime-approved or merge into production evolution system yet.
- Archive caveat: current complete ZIP is an additive collection of preserved baselines/workstreams, not a byte-for-byte snapshot of every later GitHub main-branch change.


### 2026-12-16 — Pass01 rejected; clean body reconstruction started
- User inspected Pass01 in Blockbench and reported missing hands and insufficient visual distinction from Champion. Pass01 is rejected; do not patch or present it as acceptable.
- Root cause confirmed in builder: it retained Champion torso/limb geometry and overlaid box armour; existing hand/forearm hierarchy had inconsistent pivots. Static JSON/cube checks failed to catch visual defects.
- Pass02 was superseded after it remained too blocky. Pass03–Pass06 are successive clean-body design iterations; Champion torso/limbs/cloth are excluded and the skull/jaw/antler identity is retained.
- Pass06 corrects the neck/head transform issue by removing the inherited neck geometry, lowering the head assembly and rebuilding a compact gorget; the head is parented directly to the root to avoid inherited-parent offset.
- Pass06 currently has 36 bones / 274 cubes, separate articulated hands, rebuilt torso/armour/legs/cloth, and no weapon. Offline JSON/hierarchy/cube/UV checks pass. Preview images are geometry diagnostics only.
- Pass06 is still a DESIGN ITERATION, NOT APPROVED. Blockbench GUI import and Minecraft runtime are NOT TESTED. Do not start halberd integration until the base body is visually accepted.
- Required quality gate remains: clearly visible hands, convincing Legendary silhouette, coherent neck/head connection, refined armour, all four views and Blockbench GUI import.


### 2026-12-16 — Dread Lord Pass07–Pass09 visual refinement
- Pass07–Pass09 supersede Pass06 as successive clean-body iterations. The Champion skull/jaw/antler identity is retained; Champion torso/limbs are not reused.
- Pass09 is current: 40 bones / 281 cubes; faceted pectoral shells, sternum insignia, sloped pauldrons, rebuilt hip/thigh/greave/foot armour, widened split tabard and separate visible hand geometry.
- Pass09 offline JSON, hierarchy, cube-size and UV checks pass. Hero/four-view previews are offline geometry diagnostics only.
- Pass09 remains NOT APPROVED. Blockbench GUI import and Minecraft runtime are NOT TESTED. Halberd remains separate and deferred until the base body is visually accepted.


### 2026-12-16 — Dread Lord Pass10–Pass11 chest and torso refinement
- Pass10 tested a narrower tapered torso and shorter throat bridge, but the offline preview exposed gaps and detached-looking chest plates. Pass10 is rejected as a visual direction; retain it only as iteration history.
- Pass11 restores the full Pass09 torso volume and rebuilds the visible chest surface with a continuous foundation, faceted pectoral plates, overlapping rib plates and a central sternum keel. Secondary cuirass overlays are simplified and the proven gorget proportions are restored.
- Pass11 is the latest design iteration: 40 bones / 275 cubes. Offline JSON, hierarchy, cube-size and UV checks pass; previews remain offline diagnostics, not Blockbench/Minecraft renders.
- Pass11 is NOT APPROVED. Blockbench GUI import and Minecraft runtime are NOT TESTED. Halberd remains separate and deferred until base-body visual acceptance.


### 2026-12-16 — Dread Lord Pass12–Pass16 silhouette and depth iterations
- Pass12 replaced the broad flat chest slab with paired pectoral shells, sternum keel and rib lames; reduced shoulder mass and tapered waist. Pass13 modestly enlarged the beast skull, refined the gorget and segmented arm armour. Both remain historical iterations.
- Pass14 identified and corrected a root depth issue: front-facing chest/limb armour had been embedded behind core geometry. The armour was moved forward on the model's -Z front axis.
- Pass15 replaced the monolithic torso mass with overlapping tapered volumes and lateral rib contours, but exposed an upper chest/gorget continuity gap. Pass16 adds a layered upper-chest foundation, angled clavicle transitions and small side-seam connections.
- Pass16 is the latest iteration: 40 bones / 293 cubes. Offline JSON, hierarchy, cube-size, UV, texture and package integrity checks pass. Hero/four-view previews remain offline diagnostics only.
- Pass16 is NOT APPROVED. Blockbench GUI import and Minecraft runtime are NOT TESTED. The chest still reads too slab-like in the offline hero view and needs further proportion/surface refinement. Halberd remains separate and deferred.


### 2026-12-16 — Dread Lord Pass17 torso silhouette rebuild
- Pass17 replaces the remaining broad torso masses with stepped upper-thorax, pectoral, lower-rib and waist volumes; adds sloped lateral transitions while retaining the separately layered pectoral shells and sternum keel.
- Pass17 is the latest iteration: 40 bones / 296 cubes. Offline JSON, hierarchy, cube-size, UV, texture and package integrity checks pass. The offline hero preview still reads blocky; this is NOT approved. Blockbench GUI import and Minecraft runtime remain NOT TESTED. Halberd remains separate.


### 2026-12-16 — Dread Lord Pass18 chest and material detailing
- Pass18 narrows/facets the pectoral shells, replaces the square chest focal plate with a vertical Blood Omen seal, refines pauldron crest rails and split-tabard hems, and adds subtle etched detail to the bespoke material tiles.
- Pass18 is the latest iteration: 40 bones / 306 cubes. Offline JSON, hierarchy, cube-size, UV, texture and package integrity checks pass. Offline hero preview still reads too blocky and is NOT APPROVED. Blockbench GUI import and Minecraft runtime remain NOT TESTED. Halberd remains separate.


### 2026-12-16 — Dread Lord Pass19–Pass22 body refinement
- Pass19 replaced the oversized overlapping torso slabs with stepped upper-ribcage, mid-torso and waist volumes, lateral contours, paired pectoral shells and segmented rib lames.
- Pass20 improved chest readability with brighter steel pectoral shells, inset plates, silver ridges, angled clavicle accents and a dedicated engraved steel texture tile.
- Pass21 modestly enlarged the Champion-derived skull/jaw and rebuilt pauldrons as tapered sloped layered shells. Pass22 added restrained cheekbone/brow/nasal/jaw facial structure and paired gorget wings to connect the neck into the shoulder line.
- Pass22 is latest: 43 bones / 307 cubes. Offline JSON, hierarchy, cube-size, UV, texture, pack-reference and ZIP integrity checks pass. Preview renderer remains an offline cuboid diagnostic only.
- Pass22 is NOT APPROVED. Blockbench GUI import and Minecraft runtime are NOT TESTED. The torso and head still need visual review; no halberd integration has started.


### 2026-12-16 — Dread Lord Pass23 limb and hand articulation
- Pass23 retains the Pass22 torso/chest/skull/gorget candidate, tapers thigh and greave cores through the knee and ankle, adds articulated knee caps and shaped toe caps, and reinforces the separate hands with knuckle guards and short skeletal claw tips.
- Pass23 is latest: 43 bones / 339 cubes. Offline JSON, hierarchy, cube-size, UV, texture, pack-reference and ZIP integrity checks pass. The preview is an offline cuboid diagnostic only.
- Pass23 is NOT APPROVED. Blockbench GUI import and Minecraft runtime are NOT TESTED. Halberd remains separate.


### 2026-12-16 — Dread Lord Legendary Base Body Pass24–Pass26
- Pass24 rebuilt the torso foundation and cuirass, widened the thorax, tapered the waist, bridged shoulder/arm gaps and added rear scapular armour and mantle depth. Pass25 refined the chest into paired sloped pectorals and segmented ribs, strengthened the shoulder/arm silhouette and rebuilt the rear mantle as broad split cloth panels. Pass26 rebuilt the oversized cranium into a more compact beast-skull structure while preserving the hinged jaw, antlers and facial/eye details, and corrected the overly broad lower-leg additions.
- Pass26 candidate: 43 bones / 360 cubes. Summon: `/summon gravebound:dread_lord_legendary_preview`. No halberd or other equipment is attached.
- Static checks: 63 JSON files parse; unique bone names, parent resolution/acyclic graph, finite positive cubes, UV bounds, texture decode, preview geometry reference, BP/RP UUID/version dependency, standalone MCPACK CRC and nested MCADDON CRC pass. Source archive contains the immutable Pass23 checkpoint and sequential rebuild scripts.
- Pass26 is a **visual-test candidate, NOT APPROVED**. Offline cuboid previews are not Blockbench screenshots. Blockbench GUI import and Minecraft runtime remain NOT TESTED. Complete source ZIP, MCADDON, separate BP/RP MCPACKs and checksums are stored in Library. GitHub contains the release README/audit/checksum record; binary assets are not committed there.
- Release record: `source/releases/dread_lord_legendary_base_pass_26/`.


### 2026-12-16 — Dread Lord Pass26 rejected; Pass27 rebuilt
- User rejected Pass26 for dangling white facial blocks, gaps between leg armour and poor overall refinement. Pass26 remains immutable history and is not an approved model.
- Pass27 rebuilds the head from the preserved Champion beast-skull and hinged-jaw geometry, remapped to the Dread Lord atlas, removes the small facial/teeth fragments that read as hanging blocks, adds dark eye sockets and fitted cheek/muzzle forms, shifts antler roots into the crown region, and adds crown-root collars. The neck/gorget is widened into the skull and torso; torso/chest volumes and shoulder shells are reshaped; thighs, kneecaps, greaves and boots are rebuilt as overlapping continuous assemblies; detached hip/neck trim is removed.
- Pass27: 43 bones / 241 cubes. BP/RP version 1.0.32. Preview summon: `/summon gravebound:dread_lord_legendary_preview`. No equipment/halberd integrated.
- Static validation: 61 JSON files parse; unique bone names, parent resolution/acyclic graph, finite positive cubes, UV bounds, texture decode, BP/RP dependency UUID/version, preview geometry reference and ZIP CRC for both MCPACKs, nested MCADDON and complete source ZIP pass. Pass26 source checkpoint and Pass27 rebuild script are included in the source archive.
- Pass27 remains a **candidate, NOT APPROVED**. Offline previews are cuboid diagnostics only. Blockbench GUI import and Minecraft runtime are NOT TESTED. Complete editable source ZIP, MCADDON, standalone BP/RP MCPACKs and checksums are stored in Library. GitHub has the release record; binary/source assets remain in Library, not committed as binary GitHub files.
- Release record: `source/releases/dread_lord_legendary_base_pass_27/`.


### 2026-12-16 — Dread Lord Legendary Base Body Pass28
- Pass27 was further refined as Pass28 after internal four-view inspection: antler geometry is brought forward into crown sockets; the muzzle is shortened; the thorax/waist silhouette is stepped and tapered; pectoral plates are made more visible; upper-arm and forearm shells are reshaped. Pass27 remains preserved as a checkpoint.
- Pass28: 43 bones / 231 cubes; geometry ID `geometry.gravebound.dread_lord_legendary_base_pass28`; BP/RP version 1.0.33; summon `/summon gravebound:dread_lord_legendary_preview`. No weapon/equipment attached.
- Static validation: 63 JSON files parse; unique names, parent resolution/acyclic graph, finite positive cubes, UV bounds, BP/RP dependency UUID/version, preview geometry reference and archive CRC pass. Explicit lower-leg core overlap checks pass on both sides (thigh/greave 0.55, knee/thigh 0.92, knee/greave 1.35, greave/boot 0.40 model units); antler crown socket/root overlap check passes.
- Pass28 is a **candidate, NOT APPROVED**. Offline cuboid previews are not Blockbench renders. Blockbench GUI import and Minecraft runtime are NOT TESTED. The complete Pass28 source ZIP (including Pass27 checkpoint and builder script) was successfully uploaded to Library. MCADDON/MCPACK Library uploads were throttled; verified local deliverables are available in this chat. GitHub contains release documentation and static audit, not binary packages.
- Release record: `source/releases/dread_lord_legendary_base_pass_28/`.


### 2026-12-16 — Dread Lord Legendary Base Body Pass29 (surgical repair)
- Pass28 was explicitly rejected and was not used as a source. Pass27 was recovered from the Gravebound Library and retained as the immutable repair baseline; it is not approved.
- Pass29 was built directly from Pass27. Exactly one bone changed: `dl_sovereign_waist`. Exactly three overlapping pelvis/hip under-armour cubes were added to bridge the waist, hip tassets and upper-thigh assemblies. All other Pass27 geometry is byte-for-byte structurally unchanged.
- Pass29: 43 bones / 244 cubes; geometry ID `geometry.gravebound.dread_lord_legendary_base_pass29`; BP/RP version 1.0.34. Summon: `/summon gravebound:dread_lord_legendary_preview`. No equipment/halberd integrated.
- Static validation: 63 JSON files parse; unique bone names, parent resolution/acyclic graph, finite positive cube dimensions, UV bounds, matching source/model geometry, RP geometry reference, BP/RP dependency UUID/version, texture decoding and archive CRC checks pass. Strict diff confirms only three cubes appended to `dl_sovereign_waist`; every other Pass27 bone and all pre-existing waist cubes are unchanged.
- Pass29 remains a **candidate, NOT APPROVED**. Offline cuboid previews are diagnostic only and do not apply hierarchical bone transforms. Blockbench GUI import and Minecraft runtime are NOT TESTED. The complete editable source ZIP preserves the Pass27 source checkpoint; MCADDON and separate BP/RP MCPACKs are verified local deliverables.
- Release record: `source/releases/dread_lord_legendary_base_pass_29/`.
