# Timeline and active task routing

**Read [PROJECT_TIMELINE.md](PROJECT_TIMELINE.md) before starting any work.** The Approved Legion consolidation is now at 1.0.14 with the Dread Executioner Champion restored as a separate Champion-stage model beside its Primal Sovereign Legendary evolution. Preserve both designs independently. The immediate acceptance gate is user-side Blockbench/Minecraft review of the restored Champion and its separate halberd; do not claim runtime approval before that review.

---

# GRAVEBOUND — MASTER PROJECT RECORD
**Project:** Gravebound: Rise of the Necromancer  
**Repository:** https://github.com/hero1230X/Gravebound-Rise-of-the-Necromancer  
**Record date:** 2026-12-15  
**Purpose:** Consolidated project specification, approved decisions, implementation history, build status, verification boundary and outstanding work. This document is the navigation point; linked technical records remain authoritative for exact source-level details.

> **Truth rule:** “Implemented”, “statically validated”, “user-confirmed in Minecraft”, “Blockbench-import verified” and “Minecraft-runtime verified by the assistant” are different states. Never merge them. A static audit does not prove rendering, gameplay, mobile performance or Content Log cleanliness.

---

## 0. Current repository state and source-of-truth warning

The repository contains:
- The main Gravebound source tree under `source/`, including changelogs, build instructions, source code, tests, tools, release gate, Android acceptance checklists, and engineering/design documentation.
- `AGENTS.md`, the mandatory contributor/assistant rules and detailed technical history.
- Immutable/versioned test and release records under `source/docs/` and `source/releases/`.
- The top-level `Gravebound_Rise_of_the_Necromancer_v2.42.14_Source.zip` (14,992,847 bytes in the repository listing).
- A separate latest documented source changelog of v2.42.19 and additional later specialist-character work.

**Important version distinction:** the top-level source ZIP is named v2.42.14, while the tracked source history includes v2.42.19 and later separate Bone Guard / Bastion / Executioner work. Do not call that top-level ZIP the complete latest source snapshot. The most recent full-progression package described in the project records is a P11-derived package at BP/RP version [1,0,11], while specialist presentation packages have their own isolated version lines. These version numbers describe different package tracks and must not be conflated.

The GitHub repository is the persistent source/documentation record. Binary packages and source ZIPs may be delivered separately; do not assume every binary artifact is stored as a GitHub release asset. The current repository root listing does contain the v2.42.14 source ZIP, but it does not establish that the later Pass 03 Executioner binary/source ZIP is archived there.

---

## 1. Product vision and target

Gravebound is a large dark-fantasy necromancy RPG add-on for Minecraft Bedrock Edition, designed for the current 26.70 line (user target: Bedrock 1.26.70.3 / latest 26.70). The user works on Android, is a beginner and does not write code. The development workflow should therefore maximize assistant-side automation: inspect source, implement, validate, package, archive, and provide simple Android import/test instructions. The user performs the actual Minecraft runtime acceptance on Android and reports screenshots/logs.

The add-on is not intended to be a small summon-mob pack. Its identity is a persistent necromancer progression RPG with a growing undead host, distinct species, soul economy, tactical command, rituals, spells, grave infrastructure, exploration and Lichdom.

### Core pillars / intended feature scope
1. Persistent individual undead ownership, identity and progression.
2. Eight soul lineages / soul economy, including soul classification, costs and higher-quality souls.
3. Undead mutations and resonance.
4. A 24-archetype undead legion, with species-specific battlefield roles.
5. Five evolution stages: Standard → Advanced → Elite → Champion → Legendary.
6. Tactical squads, formations and War Table command.
7. Nine spells / Grimoire families and a mobile-friendly nine-slot interface.
8. Independent ritual progression across four ritual tiers.
9. Five functional Graveworks / grave infrastructure orders.
10. Structured/procedural crypt exploration, hostile encounters and rewards.
11. Necromancer progression across seven ranks.
12. Lichdom and endgame progression.
13. Owner-only ally interaction and mobile touch-friendly command controls.
14. Species-specific animation, models, materials and magical signatures.

These are the project's design pillars, not a claim that every pillar is fully implemented or runtime-accepted. Use the source registry, changelogs, tests and acceptance docs for per-feature status.

### Overall architecture retained in the source history
- Behavior Pack and Resource Pack remain separate.
- Scripts and data registries live in the source tree.
- BP entities and RP client entities must use exact matching identifiers.
- Entity, geometry, texture, material, render-controller, animation, particle, item, attachable and loot/equipment references must resolve end-to-end.
- GitHub Actions and local validation are used for source/pack checks; Android Bedrock remains the final runtime acceptance environment.

---

## 2. Locked progression and identity rules

### Evolution stages
The accepted evolution order is:
**Standard → Advanced → Elite → Champion → Legendary.**

Rules:
- Tier is a species evolution stage, independent from the Necromancer's rank.
- Bone Guard is Tier I.
- Individual undead retain persistent identity and meaningful progression.
- Each species evolves according to its own anatomy and battlefield role. Evolution is not a universal recolour or generic armour overlay.
- Standard, Advanced and Elite must remain strategically useful; higher tiers should not invalidate the entire lower roster.
- Champion evolution requires the player to review complete previews of both doctrine paths and explicitly choose one. No automatic evolution before the choice.
- Champion doctrine is a permanent meaningful specialization choice.
- Two persistent mutation slots are part of the accepted evolution architecture.
- The Bone Guard begins as a balanced general-purpose frontline soldier. It is not pre-specialized; specialization is deferred to the Champion doctrine choice.

### Champion / Legendary presentation
- Champion and Legendary forms each require their own magical identity and animation language.
- Legendary must exceed Champion in scale, layering, spectacle and animation uniqueness; it is not a faster Champion or particle-count upgrade.
- Role-specific Champion/Legendary abilities are to be designed as part of the complete species evolution tree, not invented as isolated kits while the rest of the tree is undefined.
- Foundational visual presentation (idle stance, equipment presentation, ambient magic) may be developed before gameplay abilities.
- Effects should be state-driven, readable and bounded for Android/mobile performance.
- Texture colour alone does not establish emissive rendering.

---

## 3. World identity and visual standards

### The Abyssal Legion
The selected overall aesthetic is **Palette Option 2 — The Abyssal Legion**:
- Cold grey-white bone.
- Near-black obsidian armour.
- Dark violet cloth.
- Cold gunmetal.
- Restrained bronze where approved.
- Arcane accents deliberately chosen by lineage/species rather than one universal glow colour.

Each undead species should have its own colour identity while remaining part of one coherent dark-fantasy world. Magical effects use distinct colours according to the eight soul lineages.

### Design constraints
- Preserve approved/frozen designs exactly unless the user requests a change.
- Grounded Bone Guard elites are not spectral, ethereal or soul-energy-bodied.
- Genuine evolution changes silhouette, geometry, armour/equipment craftsmanship and identity.
- Weapons and shields should be separate attachable assets unless the user explicitly requests otherwise.
- Do not waste image generations when the task is source/model/package editing.
- Do not replace a user's approved concept with an assistant-generated alternative.

---

## 4. Core systems and content map

The following is the agreed project architecture. A named system is not automatically complete merely because its design is recorded.

### Necromancer progression
- Seven Necromancer ranks.
- Rank progression is distinct from an undead creature's evolution tier.
- Unlocks, summon access, rituals and higher-level systems should remain coordinated through registries.

### Soul economy and lineages
- Eight soul lineages form the resource and magical identity framework.
- Souls have classifications and quality tiers; summoning costs and rituals consume the appropriate categories.
- Mutations and resonance are linked to individual undead progression.
- Species and abilities must not all share one generic magic colour.

### Undead legion and command
- 24 archetypes form the planned legion roster.
- Units have battlefield roles, ownership, follow/guard behaviour and formation dimensions.
- War Table provides tactical squad/legion command.
- Touch interaction must be owner-filtered; other players and wild entities must not command another player's undead.
- Ally visibility must remain reliable; temporary effects must not leave allied units invisible after their cue ends.

### Spells, Grimoire and rituals
- Nine spell families / Grimoire families.
- Mobile-first nine-slot interface.
- Four independent ritual tiers.
- Ritual progression is separate from the Necromancer's rank and should have clear unlock/cost dependencies.

### Graveworks, crypts and Lichdom
- Five Graveworks orders / functional grave infrastructure systems.
- Structured/procedural crypt exploration and hostile encounters.
- Lichdom is the major endgame transformation/progression pillar.
- The exact feature-level completion status must be read from the live source registries, changelogs and tests; do not infer it from this high-level scope record.

---

## 5. Roster and species history

### Original roster and Warbound Court
The project preserved the original 24 archetype concept and expanded specialist roles in waves. The Warbound Court v2.42.12 first wave records:
- **Dread Cavalier:** heavy shock cavalry; barded spectral destrier, broad shield and soul-lanced charge.
- **Grave Lancer:** pursuit/flanking cavalry; faster narrower mount, forward lance and pennon.
- **Grave Arcanist:** offensive mage; shulker-bullet soulfire and weakening pulses.
- **Soulweaver:** flying support mage; regeneration, resistance and absorption wards.

The second wave was reserved rather than added as empty summon entries:
- Soul Reaver — mounted executioner / wounded-target hunter.
- Crypt Chariot — mobile siege platform / artillery and area disruption.
- Plague Hierophant — contagion priest / area debuffer.
- Archlich — high-tier flying hexer / magical commander.

### Sepulchral Host v2.42.13
Four specialist undead were added to the existing 20-unit roster without replacing existing identifiers:
- **Soul Reaver:** single composite mounted executioner (rider + spectral steed), scythe and chained soul reliquary; hunts wounded targets.
- **Crypt Chariot:** one composite siege entity with two spectral draft steeds, coffin-armoured carriage, wheels, driver, banner and necrotic ballista; avoid separate horse/carriage entities that fragment ownership.
- **Plague Hierophant:** asymmetric plague-cult priest with beaked mask, bells, censer and plague-standard; clustered poison/weakness/slowness role.
- **Archlich:** floating four-armed sovereign mage with soul core, crown, broken halo, orbiting crystals and staff; high-tier magical commander.

The roster documentation specifies summoning costs, unlock rank/ritual tier, battlefield roles and implementation contracts. Refer to `source/docs/SEPULCHRAL_HOST_ROSTER_v2.42.13.md`.

### Low-tier species visual line — v2.42.14 record
The v2.42.14 changelog describes model work for:
- Skeletal Thrall.
- Crypt Stalker.
- Crypt Guardian.

However, the associated low-tier remodel batch is explicitly marked **superseded / rejected / not approved for release**. Do not treat the first-pass models as approved final designs:
- Crypt Stalker approved target is a low elongated six-limbed insectoid Ossuary Hunter, with three differentiated limb pairs, narrow skull, split jaw, backward horns, cyan soul sensors, segmented spine/abdomen, dark membranes and dorsal blades.
- Crypt Guardian approved target is a towering bipedal Tombbound Colossus, with a narrow skull inside an ossuary arch, broken crown/chains, huge rib cage around a floating soul heart, articulated arms/hands and legs/feet. The first-pass quadruped ram-shell is rejected.
- Skeletal Thrall proposed Gravebound Warden concept: fallen soldier with elongated skull/strong jaw, partial corroded funerary helmet, burial cloth, asymmetrical iron/leather armour, bronze necromantic seal, one armoured gauntlet, wrapped skeletal arm and Grave Cleaver. This written proposal still awaits explicit approval; do not build it as final without approval.

### Bone Guard progression and proven equipment architecture
Bone Guard begins as balanced frontline infantry. Its approved evolution architecture is player-directed at Champion.

**Copied-host-skeleton / parented-item-bone attachable method**
This is the proven path for separate equipment:
- Immutable Test 02: user-confirmed static Standard Bone Guard body + separate main-hand sword.
- Test 03: user-confirmed static off-hand shield.
- Test 04: user-confirmed separate sword + shield together and animated arm-following on one Standard Bone Guard.
- Test 05 Advanced and Test 06 Elite: user-confirmed working in the combined add-on; user explicitly confirmed Elite sword flourish worked.
- The assistant did not personally launch Minecraft for these confirmations; they are user-reported runtime success. Exact Bedrock version and detailed Content Log/clipping observations were not supplied.
- Preserve Tests 02/03/04/05/06 as immutable references.

Implementation rules:
- Copy the exact intended host skeleton, not another tier's assumed rig.
- Equipment mesh bone is first and may intentionally forward-reference a parent anchor later in the bone array; do not impose universal parent-before-child ordering.
- Parent equipment mesh bone to the actual `rightItem` or `leftItem` anchor.
- Rebase every cube origin and per-cube pivot by the exact anchor vector, preserving dimensions and face UVs.
- Keep the host client entity's `enable_attachables: true`.
- Verify item ID, attachable ID, attachable description item, wearable slot, hand flags, loot assignment, render-controller aliases, materials/textures, geometry references and manifests as one chain.
- Do not use raw `"rightItem"` / `"leftItem"` Molang binding strings. Do not substitute a single-root binding where the proven copied-skeleton method is required.
- Test both hands, animated arms and direct item assignment separately from loot-table auto-equipment.

### Elite Bone Guard design evolution
- Test 07's antlered/dark armour redesign was rejected by the user as an awkward incomplete evolution. Do not revive it.
- Test 08 direction: disciplined fully armoured Legion Captain, grounded Bone Guard, enclosed tapered greathelm, narrow eye slits, no exposed skull/antlers/horns, deep-violet front/back tabard, no cape, complete overlapping armour.
- Test 09 corrected rear-neck coverage and manufactured armour language; user approved pale silver-steel armour. It adds a continuous rear neck shell/gorget/yoke and cheek/temple plates. Test 09 is static-only, not runtime verified.
- Test 13 developed the Cult Knight candidate: silver-white manufactured plate, dark blood-red rear cape and short front lappets, closed knightly helm, teal skull heraldry on chest and separate shield.
- **Test 13 design was user-approved and frozen on 2026-12-14.**
- Test 14 integrates that approved Cult Knight into the full five-entity progression package. Test 14 static validation passed (55 JSON files, 14 geometries, five BP/client entity matches, nine attachable/item chains, rig/UV/manifest/archive checks; zero static audit errors). It is **not runtime verified**. The user's reported 42 Content Log warnings remain undiagnosed because the actual log was not provided. Do not claim them fixed.

Production Elite IDs in Test 14:
- Entity: `gravebound:bone_guard_elite_preview`
- Sword: `gravebound:bone_guard_elite_sword`
- Shield: `gravebound:bone_guard_elite_shield`
- Host rig: exact P11 69-bone skeleton.
- Hand anchors: rightItem [5.32, 10.633000000000001, -0.22000000000000003]; leftItem [-5.5440000000000005, 11.01275, -0.6050000000000001].
- Separate attachables each contain mesh-first + copied 69-bone host skeleton (70 bones total).
- Advanced, Standard, Bastion and Executioner assets were byte-identical to P11 baseline in Test 14.

---

## 6. Dread Bastion — Champion Path A

### Approved body (frozen)
- Champion Path A: defensive frontline guardian.
- Approved body baseline: Refinement 11 / Armoured Warlord.
- Preserve near-black obsidian/cold-gunmetal segmented armour, restrained bronze trim, tall multi-spired crown helm, narrow Warding Teal eye slits and vertical face channel, central Warding Teal chest ward, broad spiked pauldrons, split violet cloth/tabard/cape.
- Body geometry ID: `geometry.gravebound.dread_bastion_base`.
- Preview entity: `gravebound:dread_bastion_base_preview`.
- R11 baseline: 29 bones (27 body + rightItem/leftItem), 401 visible body cubes, 512×512 RGBA texture, approx. 44.0475 model units tall, X bounds approx. ±13.539.
- Do not redesign or recolour the approved body.

### Separate equipment
- Great Bulwark Shield: left hand.
- Bastion Maul: right hand.
- Equipment must remain separate attachables, not baked into body geometry.
- Maul geometry: `geometry.gravebound.dread_bastion_maul`, 28 cubes.
- Shield geometry: `geometry.gravebound.dread_bastion_bulwark_shield`, 27 cubes.
- Exact anchors: rightItem [7.55,11.25,-2.72] parent `bastion_right_gauntlet`; leftItem [-7.55,11.25,-2.72] parent `bastion_left_gauntlet`.
- Use copied Bastion host skeleton and parented item bones; rebase every cube origin and pivot to the exact anchor. Do not use Bone Guard pivots or old single-root attachment method.
- A former leftItem Y=13.7 draft was wrong.

### R12 locator extension
R12 is locator-only extension of the approved R11/P11 body. It contains 29 bones, 401 visible cubes and 16 invisible locators. Removing locator metadata should reproduce the original body geometry. The 512×512 atlas is unchanged.
- Geometry hash: `f35691993fbcd04425d2cb22f52c1507cfaa5f20fac514a237366f2f74839242`.
- Texture hash: `cba1750b4af57e66fb22a41d0be81a229bdfa1798a201ca92c7e86e7604a1f89`.
- Locators include eye wards, helm aura, chest ward/pulse/shelter origin, belt ward, shoulder wards, boot ground wards, ground center, low/high aura centers, shield-front ward and maul-ground contact.
- Keep the locator rig/body/equipment anchors unchanged unless explicitly instructed.

### Champion presentation
- Near-motionless sentinel stance; no body bob, breathing, torso sway, foot shifting or repeating limb motion.
- Shield presented as a defensive wall with readable sigil.
- Maul head planted beside the Bastion in showcase idle while the gauntlet retains the haft.
- Live entity must carry the maul normally; do not make it walk with a planted weapon.
- Warding Teal: #58BFA8, pale highlight #A2E4CE.
- Keep model glow, dedicated tiny model-orb particles, and separate shield-originating full-body ward veil distinct.
- Veil should be close-fitting and subtle, not a giant bubble, one-sided wall, neon outline, dense fog, random lightning or fireballs.
- Shield-originating pulse direction: shield sigil → left arm/chest → helm/shoulders/back/lower body → fade near feet.
- A particle-glyph veil is not a continuous geometric forcefield or emissive shader.
- Champion abilities/combat moves remain deferred until the full Bone Guard evolution tree is profiled.

### Bastion release history / status
- Pass 04 was runtime-failed/rejected after the user reported the Bastion spawned without its weapon. Its aliases, particle Molang, binding and knockback-resistance issues must not be repeated.
- Pass 05 corrected Bone Guard enchanted aliases, Bastion equipment attachment architecture, knockback resistance and particle Molang variables. Static validation passed; no Blockbench app import or Bedrock runtime test.
- Pass 06 animation refinement: sampled maul plant/lift, shield settle, one-shot cape settle, stable near-motionless idle. Static checks: 100 recovery + 54 animation-specific checks, zero failures. Not runtime verified.
- Pass 07 introduced shield enlargement and a full-body veil; static build record described 15 checks. Treat any claims as static unless exact user runtime feedback exists.
- Pass 08 corrected `minecraft:emitter_lifetime_loop` to `minecraft:emitter_lifetime_looping`; BP/RP v1.0.6. User later reported Bastion looked great and confirmed installation. This is user-reported in-game acceptance of the visible Bastion result, not assistant-run test or proof of all edge cases.
- Pass 08 GitHub source/docs are under `source/releases/dread_bastion_r12_pass_08/`.
- Earlier Pass 06 GitHub commit: `a6d21329ad5f358d84c8fa80a51f1bc8a844dab6`.

---

## 7. Dread Executioner — Champion / Blood Omen

### Frozen body and weapon direction
- Champion entity: `gravebound:dread_executioner_champion_preview`.
- Approved/frozen body: Concept 30. Do not redesign or recolour it.
- Separate Dread Executioner Halberd attachable.
- Two-handed hold: main-hand/right hand is the item anchor; left hand supports the shaft.
- Approved diagonal halberd orientation: Z rotation -31.09731°.
- Halberd is one main-hand item, not two separate weapon items.
- Preserve the body/weapon separation. Do not bake the weapon into the body model.

### Pass 01 — presentation foundation
- Based on full progression P10 v1.0.9.
- Preserved Concept 30 body and atlas byte-identically.
- Preserved separate 44-cube halberd and approved diagonal orientation.
- Tightened culling bounds to 2.4×2.0, offset [0,-0.05,0].
- Added restrained 2.8-second looping idle affecting only four cloth/mantle bones: left cloth tail, right cloth tail, rear mantle and front war tabard.
- Arms, hands, body stance and halberd remain static to preserve grip.
- BP/RP v1.0.10; 25/25 static checks passed.
- GitHub text/docs archived under `source/releases/dread_executioner_presentation_pass_01/`.
- Pass 01 was built and statically validated; no Blockbench app import or Minecraft runtime test.

### Blood Omen palette and effect intent
- Executioner Crimson #681D2B.
- Blood Red #A93643.
- Pale Bloodlight #E18A83.
- Blackened Garnet #21171D.
- Body aura: close-fitting crimson wisps and subtle embers, strongest around shoulders/hands/upper body; restrained pulse, not a bubble/fog/neon outline.
- Halberd: faint translucent crimson coating around the entire attacking head, brighter cutting-edge accents; shaft/grip untouched.
- Swing trail is deferred until an actual attack animation exists.

### Pass 02 — initial Blood Omen implementation
- Added body aura emitter (entity AABB surface, 12 particles/s, max 20).
- Added weapon effect on four front-side blade-head locators; 2.2 particles/s and max four per anchor.
- Added controller state cycling based on `query.anim_time`; later review found this unnecessary for looping emitters.
- Added four locator groups to native Blockbench source.
- BP/RP v1.0.11.
- Static checks passed after correction to 29/29; no Blockbench app or Minecraft runtime test.
- Pass 02 GitHub docs/config history exists under `source/releases/dread_executioner_blood_omen_pass_02/`.

### Pass 03 — current latest Executioner presentation package
- Stable single-state body presentation controller; removed unnecessary controller state cycling.
- Stable single-state halberd controller; starts all eight locator effects once.
- Expanded weapon effect locators from four front-side to eight paired front/rear anchors.
- Rear locator aliases point to the same Blood Omen particle effect; shaft/grip remains clear.
- Per-anchor weapon emitter: 1.1 particles/s, max two particles; eight anchors, configured total maximum 16 weapon particles.
- Weapon billboard widened slightly to [0.085,0.15].
- Body aura remains 12 particles/s, max 20, using entity AABB surface emission.
- Native Blockbench halberd source includes the four rear locator groups.
- BP/RP v1.0.12; BP/RP dependency synchronized.
- 58 production JSON files parsed; 34/34 static assertions passed.
- ZIP CRCs passed; MCADDON embedded BP/RP match standalone packs byte-for-byte.
- Concept 30 body geometry/atlas, 44 visible halberd cubes, weapon texture, diagonal orientation, dynamic item-slot binding and cloth idle preserved.
- **Not Blockbench application import verified; not Minecraft runtime verified.**
- Known theoretical concern: body aura is emitted from entity AABB; collision width 1.6 blocks is wider than visible model approx. 1.055 blocks, so motes may appear outside the armour silhouette. This is a possible visual mismatch, not an observed defect.
- Attachables/locators still need target-version runtime confirmation; static references do not prove locator rendering.
- Coating is particle-based, not a continuous solid shell or emissive shader. No swing trail until attack animation.
- Pass 03 GitHub folder: `source/releases/dread_executioner_blood_omen_pass_03/`.
- Pass 03 MCADDON SHA-256: `04645a3c7c7cfa90a07b612f652772da82373f900e67557998f961684557ad55`.
- BP SHA-256: `b82916c7325b59841ef423a6beb1392606a7f3a47262738cc9b36bd43c3d1a74`.
- RP SHA-256: `9b935d10154118cff64a5b97d348bf78b58fe472690f916ab8abfc3b9dd574d2`.
- Source ZIP SHA-256: `c337c31b7ff54219aad156122975bda6d1c8b021b1a3d6601bc6f7e20706cf28`.
- These binaries/source ZIP were delivered through verified chat artifacts, but are not recorded as binary GitHub release assets here.

---

## 8. Engineering standards and failure prevention

### Source and design preservation
- Start from the latest known-good approved source package; never reconstruct from memory.
- Keep immutable checkpoints; experiment in isolated test packs with unique identifiers.
- Never overwrite the last known-good package.
- Inspect exact files/logs before fixing reported faults.
- Make isolated, traceable changes rather than mixing unrelated model, transform, manifest and gameplay changes.
- Preserve approved assets and user decisions.

### Equipment / attachable validation
Before editing, inspect host client entity, geometry, bone hierarchy, item definition, wearable slot, loot/equipment table, attachable, render controller, textures and manifests.
Validate the complete chain:
item ID → attachable ID → attachable description.item → geometry ID → material/texture/render aliases → host entity → slot → loot/equipment assignment.
Bone names are case-sensitive. Check actual anchors and parent graph; parent graph must resolve and be acyclic. Check grip pivot, coordinate space, orientation, scale, culling, ground clearance and animation transforms.
Do not infer transforms from another creature/tier.
Test main hand and off hand separately, direct equipment assignment separately from loot auto-equipment, and animated arms as well as idle.

### Manifests and packaging
- BP declares dependency on RP header UUID and matching version; RP must not declare reverse dependency.
- Client entity belongs in RP and identifier must exactly match BP entity identifier.
- Increment header/module versions when re-importing updated packs with reused UUIDs; synchronize BP dependency version.
- Re-open and audit the final outer MCADDON bytes, not just staging folders.
- Resolve all geometry, texture, animation and script references.
- Check JSON, UUIDs, paths, duplicate IDs, archive integrity and CRCs.

### Release gate
The release gate is stricter than JSON parsing. It checks manifests, UUIDs, dependencies, script entry points, entity IDs, startup banner version, Molang allowlist/context, duplicate IDs, bone hierarchy, animation compatibility across all model forms, textures, paths, ZIP safety, Creator Tools warnings, scripts and final archive.
The exact reviewed warning baseline is version-controlled. New warnings block release until reviewed.
Static release automation cannot prove Android rendering, AI, attack timing, touch UI, locator behaviour or performance.

### Required verification labels
- **Static validation passed:** name exact static checks.
- **Blockbench import verified:** only if exact geometry imported in Blockbench.
- **User-confirmed Minecraft runtime:** user tested exact package and reported observed behaviour.
- **Minecraft runtime verified by assistant:** only if assistant actually ran the exact package in Minecraft (normally unavailable).
- **Not runtime verified:** no claim about in-game rendering/behaviour is allowed.

### Required delivery for every build
1. Complete editable source ZIP (mandatory).
2. Installable MCADDON.
3. Separate BP/RP MCPACKs when applicable.
4. README with changes, install steps and limitations.
5. SHA-256 checksums for every delivered package.
6. Static audit and exact verification boundary.
7. GitHub commit for source/docs/config/model inputs when feasible; binary assets are separate unless uploaded successfully.
8. Verify exact files exist and checksums match before sharing links.

---

## 9. Android workflow and acceptance

The user's environment is Android-only, Minecraft Bedrock 1.26.70.3 / current 26.70. The user does not code. Keep test instructions simple and use separate command blocks where commands are needed.

### General Android acceptance
- Test in a COPY of the world, not the only world save.
- Enable matching BP and RP together and check pack versions/dependencies.
- Summon each target entity; verify visibility, ownership, follow, guard position, targeting, movement, attack, hurt, equipment and animations.
- Inspect every model/evolution form and all texture/geometry references.
- Inspect front, side and rear views for equipment grip, clipping, floating and ground contact.
- Test owner touch interaction and ensure non-owners cannot command units.
- Inspect Content Log after import and after representative actions.
- Record exact Bedrock version, device, pack version, Content Log warnings/errors and screenshots.
- Report runtime results as user-reported unless the assistant actually ran the client.

### Current known runtime confirmations
- Bone Guard Test 02: user-confirmed static main-hand sword attachment.
- Test 03: user-confirmed static offhand shield attachment.
- Test 04: user-confirmed sword + shield together and animated arm-following.
- Test 05 Advanced + Test 06 Elite: user-confirmed working in combined add-on; Elite sword flourish explicitly confirmed.
- Dread Bastion Pass 08: user reported Bastion looks great and confirmed installation.
- These confirmations do not prove other models, new remodels, later integrations or every gameplay edge case.

### Current runtime-unverified items
- Bone Guard remodelled Elite Test 14 package and the 42 reported Content Log warnings (actual log absent).
- Dread Bastion specific transform/animation/effect edge cases beyond user's general Pass 08 acceptance.
- Dread Executioner Blood Omen Pass 03 body aura silhouette, attachable locator rendering, particle placement/density, grip under animation and mobile performance.
- Low-tier remodel redesign targets and any new models not specifically user-confirmed.
- Full RPG gameplay pillar acceptance across all systems.

---

## 10. Known source records and navigation index

### Mandatory contributor instructions
- `AGENTS.md` — full preservation, attachment, manifest, release, runtime and collaboration rules; includes detailed Bone Guard tests and Bastion R12 history.
- `source/docs/ASSISTANT_FAILURE_LOG_AND_PREVENTION.md` — concrete prior regressions and prevention checks. Read before model/attachable/manifest/packaging/design changes.

### Core project / systems
- `source/BUILD_INSTRUCTIONS.md`
- `source/RELEASE_GATE.md`
- `source/UI_STYLE_GUIDE_v2.41.0.md`
- `source/UI_MOBILE_TEST_CHECKLIST.md`
- `source/P1_GRIMOIRE_PROTOTYPE.md`
- `source/P1_UI_COMPATIBILITY_AUDIT.md`
- `source/Gravebound_Android_Acceptance_v2.42.13.md`
- `source/Gravebound_Android_Acceptance_v2.42.14.md`
- `source/docs/ENGINEERING_AUDIT_v2.42.14.md` through `ENGINEERING_AUDIT_v2.42.19.md`
- `source/CHANGELOG_v2.42.0.md` through recorded later v2.42.x changelogs.

### Roster / creature docs
- `source/docs/WARBOUND_COURT_ROSTER_v2.42.12.md`
- `source/docs/SEPULCHRAL_HOST_ROSTER_v2.42.13.md`
- `source/docs/LOW_TIER_REMODEL_BATCH_1_v2.42.14.md` (explicitly superseded/rejected; contains target redesign specifications)
- `source/docs/BONE_ARCHER_VISUAL_PILOT.md`
- `source/docs/BONE_ARCHER_REVENANT_MODEL_LINE_v2.42.10.md`

### Bone Guard attachment / Elite docs
- `source/docs/SKELETON_PARENT_OFFHAND_SHIELD_TEST_03.md`
- `source/docs/SKELETON_PARENT_DUAL_ATTACHMENT_ANIMATION_TEST_04.md`
- `source/docs/SKELETON_PARENT_ADVANCED_DUAL_ATTACHMENT_TEST_05.md`
- `source/docs/SKELETON_PARENT_ELITE_DUAL_ATTACHMENT_FLIP_TEST_06.md`
- `source/docs/ELITE_BONE_GUARD_REMODEL_TEST_07.md`
- `source/docs/ELITE_BONE_GUARD_LEGION_CAPTAIN_TEST_08.md`
- `source/docs/ELITE_BONE_GUARD_CAPTAIN_TEST_09.md`
- `source/docs/ELITE_BONE_GUARD_CULT_KNIGHT_TEST_13.md`
- `source/docs/ELITE_BONE_GUARD_CULT_KNIGHT_TEST_14.md`

### Dread Bastion
- `source/docs/DREAD_BASTION_CHAMPION_R12_BODY_LOCATORS_AND_MAGIC_DESIGN.md`
- `source/docs/DREAD_BASTION_R12_EQUIPMENT_AUDIT.md`
- `source/releases/dread_bastion_r12_pass_05/`
- `source/releases/dread_bastion_r12_pass_06/`
- `source/releases/dread_bastion_r12_pass_07/`
- `source/releases/dread_bastion_r12_pass_08/`

### Dread Executioner
- `source/releases/dread_executioner_presentation_pass_01/`
- `source/releases/dread_executioner_blood_omen_pass_02/`
- `source/releases/dread_executioner_blood_omen_pass_03/`

---

## 11. Current status ledger (as of 2026-12-15)

| Area | Latest recorded state | Verification |
|---|---|---|
| Core RPG architecture | Scope and source history established; feature completion varies by subsystem | Inspect registries/tests per feature |
| Seven Necromancer ranks | Planned/recorded architecture | Do not infer full runtime completion |
| Eight soul lineages | Core design pillar | Per-system verification required |
| 24 undead archetypes | Roster architecture preserved and expanded | Per-entity/runtime acceptance required |
| Five evolution stages | Locked architecture | Species tree completion varies |
| Champion choice | Permanent player-selected doctrine after full previews | Design decision |
| Two mutation slots | Locked progression decision | Implementation status must be checked in source |
| War Table / squads | Core pillar and source implementation history | Runtime acceptance required |
| Nine spells / Grimoire families | Core pillar; prototype/UI records exist | Mobile acceptance required |
| Four ritual tiers | Core pillar | Feature-level audit required |
| Five Graveworks | Core pillar | Feature-level audit required |
| Crypt exploration | Core pillar | Feature-level audit required |
| Lichdom | Core endgame pillar | Feature-level audit required |
| Bone Guard Test 04 attachment | User-confirmed working | Runtime reported by user |
| Advanced Test 05 / Elite Test 06 | User-confirmed working in combined add-on | Runtime reported by user |
| Elite Cult Knight Test 14 | Integrated into Approved Legion 1.0.12 with Test06 animations | Static integration passed; runtime not verified; 42 warnings unresolved |
| Dread Bastion R12 | Approved Pass08 body/equipment/presentation preserved byte-identically in Approved Legion 1.0.12 | User-confirmed general result; consolidated runtime still requires Android test |
| Dread Executioner Pass 03 | ACTIVE animation workstream baseline; next: inspect Pass 01–03 animation/controller files and define/author the next Executioner animation; preserve Concept 30 and separate halberd | 58 JSON / 34 assertions; CRC and byte checks passed; not Blockbench-import or Minecraft-runtime verified |
| Android v2.42.14 low-tier models | First-pass remodels superseded/rejected | Do not release as approved; redesign targets documented |
| Latest top-level source ZIP | v2.42.14 named archive | Not a complete snapshot of v2.42.19 and later specialist work |

---

## 12. Open work / no-gap checklist

### Immediate source hygiene
- [ ] Reconcile the top-level v2.42.14 source ZIP with later tracked v2.42.19 source history and later specialist releases. Do not overwrite historical archive; create a clearly versioned current complete source snapshot when build tooling is available.
- [ ] Ensure every current specialist release has source/config/docs in GitHub; binaries remain separately delivered unless binary release upload is actually performed.
- [ ] Link this master record from repository root README and keep it updated after every material project decision/build.
- [ ] Review the full failure log before any model, attachable, manifest or package edits.

### Bone Guard
- [ ] Import and runtime-test exact Test 14 package on Android.
- [ ] Obtain and diagnose the actual Content Log containing the reported 42 warnings; do not assume they are harmless or resolved.
- [ ] Confirm Cult Knight rear cape, front lappets, silver-white armour, teal skull heraldry, separate sword/shield grip, brace and flourish in game.
- [ ] Continue the species-wide evolution tree only with full preview comparisons and explicit user approval.

### Dread Bastion
- [ ] Retain frozen R11/R12 body, atlas, locators, separate maul/shield and exact anchors.
- [ ] Runtime-check front/side/rear equipment grip, planted-maul contact, shield presentation, cape settle, ward effects and Content Log if a specific issue remains.
- [ ] Do not modify approved body to solve an effect/attachment issue.

### Dread Executioner
- [ ] Test Pass 03 in Bedrock 1.26.70.x.
- [ ] Confirm separate halberd grip in both hands, including arm movement.
- [ ] Confirm all eight front/rear locators render and effects remain on the halberd head, not the shaft/grip.
- [ ] Evaluate whether AABB body aura motes float beyond the visible silhouette; only then decide whether to replace it with locator-based coverage.
- [ ] Inspect particle density/performance on Android.
- [ ] Add a swing trail only after a real attack animation is designed and connected.
- [ ] Import the native Blockbench source and record whether the exact body/weapon projects open correctly.

### Core RPG
- [ ] Maintain per-pillar implementation status in source registries and tests; distinguish design, source implementation, static checks and Android runtime acceptance.
- [ ] Verify eight-lineage soul economy, individual persistence, mutations/resonance, squads/War Table, spell families, ritual tiers, Graveworks, crypt progression and Lichdom end-to-end.
- [ ] Complete mobile UI acceptance for the nine-slot Grimoire and touch command interaction.
- [ ] Continue species roster visual work using approved concepts; do not revive rejected low-tier models or unapproved Thrall proposal.

---

## 13. How to maintain this record

After each meaningful decision or build:
1. Update the relevant detailed technical document first.
2. Update the status ledger here without erasing historical outcomes.
3. Record exact entity/item/geometry/animation IDs, pack versions, source baseline, package hashes and verification level.
4. Mark superseded/rejected experiments explicitly; never delete the history needed to avoid repeating failures.
5. Fetch the current GitHub blob SHA before updating any existing file.
6. Commit the source/docs and then fetch them again to verify the saved contents.
7. For each build, deliver the editable source ZIP, MCADDON, BP/RP packs as applicable, README, checksums and audit.
8. Do not label the project “fully complete” until every required system and acceptance gate has evidence.

**This record is comprehensive as a project map and consolidated decision/status ledger, but it does not replace the exact source files, technical audits, full failure log, or future runtime acceptance evidence. Where a detailed linked document contains exact hashes, transforms, costs or implementation specifics, that document remains the authoritative record.**


## Dread Executioner animation source audit — 2026-12-15
The active animation plan is documented in `source/docs/DREAD_EXECUTIONER_ANIMATION_PLAN.md`. Pass 03 contains only the 2.8-second cloth-only idle. The frozen Concept 30 body rig is 32 bones / 410 cubes; Pass 03 geometry matches the archived Concept 30 geometry exactly at parsed-object level. Main-hand `rightItem` pivot is [1.85, 19.2, -3.72]; support-hand pivot is [-1.95, 12.9, -3.72]. The user's approved animation identity is intimidating idle, halberd flourish and heavy overhead execution. Author in that order; preserve the separate halberd and two-hand grip; defer swing trail until attack motion exists. See the timeline for milestone status.


## Dread Executioner Animation Pass 04 — 2026-12-15
Pass 04 adds the first authored animation layer: `animation.gravebound.dread_executioner_intimidating_idle`, a 2.8-second loop with subtle torso breathing, neck counter-motion and lowered watchful head. The original cloth idle remains unchanged and is played alongside it. Arms/hands/halberd remain still in the approved two-hand ready pose. No geometry, texture, UV, weapon pivot/grip, attachable binding, locator or particle files changed. BP/RP/dependency advanced to 1.0.13. Static audit: 58 production JSON parsed; body remains 32 bones / 410 cubes; halberd remains 44 cubes at -31.09731°; new bone references resolve; BP/RP dependency matches; nested MCADDON packs match standalone bytes; CRC checks passed. **Blockbench import and Bedrock runtime are not verified.** Deliverables: `Gravebound_Dread_Executioner_Animation_Pass_04.mcaddon`, separate BP/RP MCPACKs and complete source ZIP; hashes in the Pass 04 release record. Next: user runtime review of idle, then halberd flourish and overhead execution. See `source/releases/dread_executioner_animation_pass_04/` and `source/docs/DREAD_EXECUTIONER_ANIMATION_PLAN.md`.


## Dread Executioner Pass 05 — hand-anchored halberd repair (2026-12-15)
- Pass 04 runtime defect reported by user: halberd appeared underground. Exact Pass 04 source archive inspection found the attachable geometry contained only a single `root` bone with `binding: q.item_slot_to_bone_name(context.item_slot)`, rather than an explicit copied Executioner host skeleton and parented item mesh bone.
- Exact frozen Concept 30 host: 32 bones / 410 cubes; `rightItem` is parented to `dread_right_hand`, pivot `[1.85,19.2,-3.72]`. The 44-cube halberd is authored around local origin and retains approved bone rotation `[0,0,-31.09731]`.
- Pass 05 converts only the attachable geometry to the user-confirmed Test 02–04 pattern: first-listed mesh bone `dread_executioner_halberd_mesh` parented to `rightItem`, mesh pivot equals the exact anchor, all cube origins and explicit cube pivots rebased by the same anchor, and the exact 32-bone host skeleton appended with host cubes removed. Cube dimensions, UVs, rotations, texture, locators and frozen body are preserved. Weapon locators remain grip-relative local offsets.
- BP/RP header/module/dependency versions advanced together from 1.0.13 to 1.0.14 under existing pack UUIDs.
- Static checks passed on final nested packages: JSON parse, 32-bone copied skeleton + mesh, parent resolution and acyclic graph, 44 cubes, identifier/reference chain, manifest/dependency alignment, ZIP CRC and embedded BP/RP byte equality. Hashes are in `source/releases/dread_executioner_animation_pass_05/SHA256SUMS.txt`.
- Blockbench application import and Minecraft Bedrock runtime are NOT verified. Do not call the underground weapon issue fixed until the user tests Pass 05 and confirms hand grip, support hand, ground clearance, particle placement and Content Log.


## Dread Executioner Pass 06 — user-approved crescent halberd redesign (2026-12-15)
- Pass 05 runtime feedback: weapon now appears in the hand, but its attacking head is obscured by/inside the chest or seems absent. User approved a longer, more fantastical sweeping crescent halberd direction.
- Pass 06 replaces only the separate halberd mesh and texture with a 61-cube extended dark-forged polearm: large crescent execution blade, hooked tip, rear counter-spike, reinforced socket, pale steel edge, oxblood haft inlay and restrained violet rune detailing.
- Frozen body geometry/texture, exact 32-bone copied host skeleton, mesh-first parented item bone, rightItem anchor [1.85,19.2,-3.72], weapon rotation [0,0,-31.09731], eight Blood Omen locators, equipment chain and animation assets preserved.
- BP/RP header/module/dependency versions synchronized at 1.0.15. Static checks passed: JSON, geometry/anchor/locator preservation, archive CRC, duplicate-entry, nested BP/RP byte identity and checksums.
- Not Blockbench-import or Bedrock-runtime verified. The new weapon's in-game blade clearance and natural two-hand hold require user confirmation. Pass 06 binary packages/source archive are delivered in chat; GitHub release folder contains documentation/manifests/checksums only.


## Pass 06 user review — weapon head depth and face clearance (2026-12-15)
- User says the crescent curve is good and weapon is visible, but the blade has no substantial back/body and looks like only a curved outline. Weapon sits too close to the Executioner's head and visually glitches/clips with the face.
- Pass 06 is not visually accepted. The next pass must retain the approved crescent silhouette while giving the head a broad, solid forged body, visible rear face, meaningful thickness, defined spine and reinforced socket. Adjust weapon position/pose to clear the face without compromising natural right-hand and left-hand support.
- Inspect exact Pass 06 mesh, host hand anchors, pivots and front/side/rear views before changing transforms. No arbitrary offsets. Frozen body/armour/texture stay untouched; weapon remains a separate attachable.
- Required acceptance: blade depth reads as a real three-dimensional weapon; no head/face clipping; both hands contact the haft naturally; weapon clears ground and remains stable during idle; Content Log and Android runtime reviewed. Do not proceed to flourish or execution animation until user accepts the weapon.
- Documentation-only feedback update. No source geometry, texture, package or checksum was changed; Pass 06 remains the latest delivered build.


## Approved Legion Asset Collection — GitHub staging (2026-12-15)
A real asset collection now exists at `source/releases/approved_legion_asset_collection/`. It contains six Bone Guard Standard/Advanced/Elite sword/shield attachable definitions, Dread Bastion preview entity definition, Bastion maul/shield geometry, Bastion Pass 06 presentation animation/controller, and Pass 08 ward particle. Files were copied by Git blob identity and key files fetched back for verification. This is **partial source staging, not an installable add-on**: complete current body geometry/textures and referenced Bone Guard equipment geometry are not yet assembled there. Executioner attack animations are not included; weapon refinement remains pending. Do not claim full model-set integration or runtime validation.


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
- PR #56 makes extracted source reviewable on GitHub. It is not yet merged into main; no unified four-model MCADDON, separate MCPACKs, or complete editable consolidation ZIP has been built. No new Bedrock runtime test has occurred.


## 2026-12-15 — Approved Legion consolidation: Test14 merged / Bastion R12 body reconciliation
- PR #56 merged to `main` at `03871f1647e58855f33113146d9819a8e8b843b1`; Test14 source is now repository source at `source/imports/test14/`.
- The five-entity Test14 archive remains an import baseline; the consolidated deliverable scope is only Bone Guard Standard, Advanced, Elite and Dread Bastion. Executioner assets are not to be copied into the release pack.
- Materialized and inspected the approved Dread Bastion R11 source ZIP, Equipment_01 source ZIP, body atlas and body-with-item-anchors geometry. Parsed R12 anchor geometry equals the R11 geometry object exactly: 29 bones and 401 cubes. The R12 locator audit separately specifies 16 invisible locator maps and confirms the locator-only extension; approved item anchors are rightItem `[7.55,11.25,-2.72]` and leftItem `[-7.55,11.25,-2.72]` with their approved gauntlet parents.
- SHA-256 checkpoints: R11 source ZIP `243adc59b92be52e3596eb35b0cf89a0cd4ec7c049053883346d9cfee05a0d5a`; Equipment_01 source ZIP `29fdde017f240946100f8d8fd7f29634909691d48fe0e4ce95407580543c9acb`; body atlas `cba1750b4af57e66fb22a41d0be81a229bdfa1798a201ca92c7e86e7604a1f89`.
- Remaining blocker: the inspected body-with-item-anchors file does not contain the 16 R12 locator maps; the separate locator audit is the exact source for them. The Pass08 binary pack/source archive is not present in GitHub text records. The exact R12 copied-skeleton maul/shield, Pass06/07 animation/controller, and Pass08 ward-particle source must be assembled from their immutable inputs and pass records before a unified pack can be built.
- Status remains source integration in progress; no consolidated MCADDON/MCPACK/source ZIP has been created, and no new runtime verification has occurred. Test14's 42 reported Content Log warnings remain unresolved.


## 2026-12-15 — Consolidation correction: Bastion R12 already finished
- Dread Bastion R12 Pass08 was already the approved, completed endpoint before work moved to Dread Executioner. Its body, separate maul/shield, animations/controllers, Warding Veil and particle correction are not open development tasks.
- The later local locator-hash cross-check was redundant verification only. It did not constitute a new Bastion build, and the audit file is not a replacement for the existing completed Pass08 deliverable.
- The only Bastion task in this workstream is to integrate its frozen completed R12 Pass08 assets into the four-model Legion package alongside Bone Guard Standard/Advanced/Elite. Do not modify the approved Bastion model or reapply its passes.
- No consolidated package has yet been built.


## 2026-12-15 — Approved Legion 1.0.12 consolidated release

The approved four-entity Legion milestone is now assembled. Bone Guard Standard, Advanced and Elite Cult Knight use the exact Test14 source archive. Dread Bastion Champion uses the exact R12 Pass08 source archive recovered from the user's Library. The earlier claim that Pass08 source was inaccessible was incorrect; the archive was present and has now been recovered and used.

### Scope and preservation
- Included: Bone Guard Standard, Bone Guard Advanced, Bone Guard Elite Cult Knight, Dread Bastion Champion.
- Excluded: Dread Executioner.
- All 21 Bastion production assets overlaid from R12 Pass08 were byte-compared against the source and are unchanged. No Bastion body, equipment, animation/controller, particle or texture redesign occurred.
- R12 body geometry SHA-256: `5a4e398c75ee09edc1c45b2de5a7355e4190e9ae42718c7eeb74d88571df95a3`; approved body atlas SHA-256: `cba1750b4af57e66fb22a41d0be81a229bdfa1798a201ca92c7e86e7604a1f89`.

### Package and static verification
- Version 1.0.12; BP/RP versions and BP dependency synchronized.
- Four BP entities/client entities; eight items/attachables; four loot tables; 12 geometry files; 52 production JSON files.
- 21,257 static checks passed, zero failures. JSON, identifiers, geometry/texture/render-controller/animation/particle references, item slots, loot links, skeleton hierarchy, UV bounds, texture dimensions, manifests, ZIP CRC and nested pack byte identity were checked.
- MCADDON SHA-256: `8627327d283e10d1cb12d95d5f6d7db87c46007564f1098fc7add8b9f920c6e3`. BP MCPACK: `7f2936e1809aa812fd9fb517d67f800ddf0ae458e50419a2e40a2d94544ba281`. RP MCPACK: `2a6070ab6075957dd9e62606ad531c1956449050a6c5c7790478c69720f01380`. Complete editable source ZIP: `10138e4f0ddb3e13224bcd23612bdb6a5f8bc3c52a547d51978ca2ebdc5ac01a`.
- Deliverables were produced in the conversation; GitHub stores the text audit/build notes/checksums, while binary packages are not uploaded by the available connector.

### Verification boundary / next gate
Static validation passed. Blockbench application import and Minecraft Bedrock runtime are NOT TESTED. The user's reported 42 Content Log warnings remain undiagnosed pending the actual log. Next step is user-side Android import/runtime testing; do not claim runtime success based on this audit.


## Dread Executioner Halberd Pass 07 — weapon-only review candidate (2026-12-15)
- Exact Pass06 source ZIP recovered from Library: `Gravebound_Dread_Executioner_Halberd_Pass_06_Source.zip`. Pass06 remains immutable.
- Pass07 preserves the approved crescent silhouette and shaft/grip. Only the blade arc is shifted (local +1.5 X, -1.0 Y); one throat bridge and four enlarged/deepened backing plates are added. Final weapon geometry: 66 cubes.
- Frozen data: Executioner body geometry and atlas; copied host skeleton; rightItem parent/pivot `[1.85,19.2,-3.72]`; weapon root rotation `[0,0,-31.09731]`; left support hand anchor; eight Blood Omen locators; texture atlas; BP/RP item/attachable/loot chain; particles/controllers/animations.
- Pack version 1.0.16. Static validation covers 58 production JSON files, geometry bone/parent/pivot/rotation, UV bounds, unchanged body texture SHA-256, ZIP CRC and exact nested BP/RP byte identity. See `source/releases/dread_executioner_halberd_pass_07/`.
- Review candidate only. No Blockbench app import or Minecraft Bedrock runtime test. The source ZIP includes corrected production geometry JSON and texture plus historical Pass01 native project; it does not claim a Pass07 native `.bbmodel`. User can import the corrected Bedrock geometry into Blockbench.
- No animation work is authorized until user approves the weapon. Next required gate: Android import/runtime review of front/side/rear clearance, natural two-hand grip and Content Log.


## Dread Executioner Halberd Pass 08 — position-only review candidate (2026-12-15)
Pass07 was rejected by the user because the crescent still crowded the Executioner's face. The corrective hypothesis is depth placement: move the entire attached weapon forward relative to the frozen body, not reshape the crescent or enlarge it. Pass08 changes only the separate weapon mesh bone pivot Z from -3.72 to -6.0 (2.28 units forward). X/Y pivot and rotation remain unchanged, preserving the shaft's two-hand alignment in the front plane. Weapon mesh remains 66 cubes; body geometry/texture, host rig, rightItem and left-hand anchors, Blood Omen locators and equipment chain are untouched. BP/RP version 1.0.17. Static package checks and checksums passed. Runtime face clearance and hand grip remain unverified; do not proceed to animation until user approves.


### Pass 08 recheck — package metadata correction
A user-requested recheck found the initial BP manifest dependency still pointed to RP 1.0.16 despite the RP being 1.0.17. This was corrected to 1.0.17 and all Pass08 packages/source ZIP/checksums were rebuilt. Recheck confirms 58 JSON files parse, ZIP CRCs pass, MCADDON nested packs match standalone packs byte-for-byte, BP/RP header/module/dependency versions are synchronized at 1.0.17, and all SHA-256 entries verify. Runtime face clearance/grip remains untested.


## Dread Executioner Halberd Pass 09 — coordinate-space correction candidate (2026-12-15)
Deep inspection corrected the Pass08 diagnosis: the attachable geometry was expressed in absolute entity-space coordinates while being rendered as an item attached at rightItem. Pass08's pivot-only Z change could not provide the intended translation because root rotation was around Z only. Pass09 subtracts frozen rightItem anchor [1.85,19.2,-3.72] from 66 cube origins, all cube pivots present, and eight Blood Omen locator offsets. Geometry root is now named root at [0,0,0], no external parent; root rotation remains [0,0,-31.09731].

The 66-cube design, dimensions, UVs, rotations, silhouette, texture, body geometry/atlas, item identifiers and separate-asset architecture are preserved. BP/RP/dependency synchronized at 1.0.18. Static JSON, archive CRC, embedded-pack identity and SHA-256 checks pass. Runtime/Blockbench import, face clearance, two-hand grip, particle alignment and Android performance remain untested. Do not author attacks/flourishes until user approves.



## Dread Executioner Halberd Pass 10 — attachment architecture correction (2026-12-16)
Pass09 did not have a valid attachment architecture. Its weapon geometry contained a root bone with neither binding nor parent, while retaining 32 empty copies of the Executioner skeleton. This was a hybrid of the two Bedrock attachable methods. It also incorrectly subtracted the frozen entity rightItem anchor from the eight Blood Omen locator offsets, which were already weapon-bone-local. The Pass09 runtime failure is therefore not evidence that the crescent mesh itself needs another arbitrary pivot change.

Pass10 corrects the structure using documented model binding. The sole weapon root uses q.item_slot_to_bone_name(context.item_slot) under geometry format 1.16.0; the item is in slot.weapon.mainhand, and the Executioner's rightItem bone is the right-hand anchor at [1.85,19.2,-3.72]. The copied skeleton is removed from the attachable geometry. All eight locators are restored to their original local offsets. The weapon's 66 cube origins, sizes, UVs, per-cube pivots/rotations, crescent silhouette, root rotation [0,0,-31.09731], texture, identifiers and separate-asset architecture are preserved. The approved Executioner body geometry and base texture remain unchanged.

Mathematical check: the left-hand anchor [-1.95,12.9,-3.72] transforms into weapon-local coordinates approximately [-0.00000037,-7.35730929,0], placing the left hand on the shaft centreline while the right hand is at the bound root. The restored Blood Omen locators transform to the blade region. An oriented-box separating-axis test found zero weapon/head, weapon/jaw or weapon/antler intersections for the intended static pose. This is stronger than broad AABB overlap testing, which can falsely flag diagonal boxes.

Pass10 BP/RP/dependency version 1.0.19. Static checks: 58 production JSON files parse; root binding and hierarchy pass; 66-cube geometry fields preserved; eight locators restored; manifest/dependency consistency, ZIP CRC and four SHA-256 checks pass. Deliverables and hashes are recorded under source/releases/dread_executioner_halberd_pass_10/.

Verification boundary: Blockbench application import and Minecraft Bedrock runtime are NOT TESTED. Engine-side attachment behavior, actual in-game face clearance, particle placement, Content Log and Android performance still require runtime validation. This is a mathematically checked candidate, not an approved weapon. Do not add attack/flourish animations before user approval.


## Dread Executioner Pass 13 — complete-source archive integration (2026-12-16)

The Pass 13 MCADDON was added to a new additive source archive together with both fully extracted editable packs. The archive preserves the original v2.42.14 full-source baseline and adds the immutable Pass 13 package under `specialist_workstreams/dread_executioner_halberd_pass_13/`; it does not overwrite the base project's production `src/BP` or `src/RP` assets. It contains the original MCADDON, standalone BP/RP MCPACKs, extracted BP/RP source trees, README, static audit and SHA-256 manifest. The Pass 13 package includes the Dread Executioner Champion body and separate halberd geometry/textures, attachable/item/equipment chain, preview entity, render controller, Blood Omen particles/controllers and presentation animations. Summon command: `/summon gravebound:dread_executioner_champion_preview`.

Integration checks: outer MCADDON and nested MCPACK CRCs pass; all 58 JSON files in the two Pass 13 packs parse; BP/RP versions and BP dependency UUID/version match at 1.0.22; required Executioner assets exist; checksums are recorded. Pass 13 includes the cloth idle, intimidating idle and static two-hand halberd guard pose. It does NOT include the halberd flourish or heavy overhead execution animation. Blockbench import, Minecraft runtime, actual in-game grip/clearance, particles, Content Log and Android performance remain unverified. This is source integration, not runtime approval.

**Archive-baseline limitation:** the delivered additive archive is based on the 14,992,847-byte v2.42.14 source ZIP. The GitHub repository records later project/source changes beyond that ZIP; this archive must not be represented as a byte-for-byte snapshot of every later GitHub source-tree change. A fully current repository-wide source snapshot remains a separate consolidation task. Delivered archive: `Gravebound_Complete_Source_v2.42.14_plus_Dread_Executioner_Pass_13.zip` (16,297,167 bytes; SHA-256 `d8e7c09a343d79b7b6da5d56c94d49e90649c526f22ec68653d4bf15538160b1`).


## Dread Bastion Legendary — Sovereign of the Last Gate (2026-12-16)

The user approved the Sovereign of the Last Gate concept as the Legendary evolution of Dread Bastion Champion Path A. Identity: The Unbreached Sovereign, an Imperial fortress brought to life; a defensive formation anchor and battlefield guardian. Preserve the R12 Champion as frozen parent reference. Do not alter gravebound:dread_bastion_base_preview, geometry.gravebound.dread_bastion_base, the Champion's R12 body/atlas, Great Bulwark Shield, Bastion Maul, animations, effects or controllers.

### Pass 01 historical checkpoint
Pass01 created a distinct preview entity gravebound:dread_bastion_legendary_preview, new body geometry/atlas and separate Last Gate Aegis / Imperial Verdict attachables. It is preserved as an immutable first candidate in the complete source archive.

### Pass 02 current model candidate
- Name/title: Sovereign of the Last Gate / The Unbreached Sovereign.
- Preview entity: gravebound:dread_bastion_legendary_preview.
- Summon command: /summon gravebound:dread_bastion_legendary_preview.
- BP/RP version: 1.0.14; declared minimum engine: [1,26,60] so it does not exclude the previously reported Bedrock 1.26.66.1 client. This declaration alone does not prove runtime compatibility.
- Body: 40 bones / 457 cubes; retains the Champion host rig and introduces the Imperial Keystone, layered Last Gate crown, and open braced Citadel Mantle. Height measured from geometry cube extents: Champion 44.0475 units, Legendary 49.1502 (+11.58%).
- Last Gate Aegis: separate off-hand attachable, 30 bones / 41 cubes.
- Imperial Verdict: separate main-hand attachable, 30 bones / 43 cubes.
- Both equipment meshes retain separate item geometries and parented mesh-first copied-host-skeleton architecture on the exact leftItem/rightItem anchors. They are not baked into the body.
- Pass02 replaces the first rectangular-post Mantle with an open braced gate silhouette, facets the Imperial Keystone, refines the Crown of the Last Gate, reshapes the Aegis crest/lower point and gives Imperial Verdict a thicker volumetric hammer head.
- The preview plays the one-shot Citadel Unfurl on spawn, then uses the showcase idle. Ability logic (Oath of the Unbreached, Raise the Last Gate, Imperial Reprisal, Dominion of the Last Gate) remains design-only and is not implemented.
- Static checks: 18 BP/RP JSON files parse; bone names/parent graphs, cube UV bounds, animation references, equipment parent anchors, texture sizes, BP/RP dependency versions and nested ZIP byte identity pass.
- Offline front/rear/side projection is included but is not a Minecraft screenshot or a full shaded render.

### Verification boundary / release status
Pass02 is a source-validated design candidate, not a final approved model or production evolution. Blockbench application import, retail Bedrock model/attachable rendering, hand grip, collision/face clearance, actual animation and particle playback, Content Log, Android performance and gameplay balance are not tested. Do not mark runtime approval or merge this preview into Approved Legion 1.0.12 until those gates are met. The approved Champion is unchanged.

### Deliverables
- Gravebound_Dread_Bastion_Legendary_Sovereign_Pass_02.mcaddon
- Standalone BP/RP MCPACKs
- Gravebound_Dread_Bastion_Legendary_Sovereign_Pass_02_Source.zip
- Gravebound_Complete_Source_2026-12-16_with_Sovereign_Legendary_Pass_02.zip
- Offline orthographic review, design record, static audit and SHA-256 manifest are included in the pass source.
- Full archive is additive: it preserves v2.42.14 source baseline, Executioner Pass13, Approved Legion 1.0.12 including R12 Champion, and Sovereign Pass01/Pass02 as separate workstreams. It is not a byte-for-byte snapshot of every later change on current GitHub main.


## Dread Executioner Legendary — The Dread Lord (2026-12-16)

The user approved a Legendary direction combining regal sovereign and monstrous beast-warrior. Locked decisions: crown-integrated branching antlers; ornamental segmented armour; hybrid armoured shoulders / flowing rear mantle / split front tabard; silver filigree primary, carved bone secondary and restrained crimson Blood Omen focal details. Preserve the Champion beast skull, hinged jaw and antler identity. Target approximately 15–20% greater height while remaining proportionate. The Legendary halberd is a separate equipment asset and must not be fused into the body.

**Base Body Pass01:** created as an additive static preview candidate from the Pass13 Champion source. 51 bones / 524 cubes, including 19 new bones / 110 new cubes; 15% vertical and 10% horizontal scale; dedicated 512×512 atlas. Preview: `gravebound:dread_lord_legendary_preview`; summon: `/summon gravebound:dread_lord_legendary_preview`. Offline structural, UV, texture, manifest/dependency and archive CRC checks passed. Blockbench GUI import and Minecraft runtime remain untested. No weapon, attack animation, abilities or progression integration are included.

Design record: `source/docs/DREAD_EXECUTIONER_LEGENDARY_DREAD_LORD_DESIGN.md`. Pass01 release record: `source/releases/dread_executioner_legendary_dread_lord_pass_01/README.md`.


## Dread Lord Pass01 rejection and clean reconstruction (2026-12-16)
Pass01 is rejected following the user's Blockbench inspection. It retained Champion torso/limb geometry and used rectangular armour overlays; inherited hand/forearm pivots caused poor hand presentation. Static structural checks were insufficient. Do not treat Pass01 as accepted or use it as the new model foundation. Pass02 was also superseded because its first clean-body draft remained too blocky.

Pass03–Pass06 were successive fresh body iterations retaining only the Champion skull/jaw/antler identity. Pass07–Pass09 further refine the body. Pass09 is the current design iteration (40 bones / 281 cubes): faceted pectoral shells and sternum insignia, sloped shoulder shells, articulated hip/thigh/greave/foot armour, widened split tabard, separate hands and the rebuilt head/neck/crown integration. Offline JSON, hierarchy, cube and UV checks pass. Previews remain offline geometry diagnostics only.

**Pass09 remains a design iteration, NOT APPROVED.** Blockbench GUI import and Minecraft Bedrock runtime are NOT TESTED. The Legendary halberd remains separate and must not be attached until the base body is visually accepted. Acceptance requires a convincing Legendary silhouette, clear hands, coherent anatomy, refined armour and cloth, all four views and Blockbench GUI import.


Pass10 tested a narrower tapered torso but produced gaps and detached-looking chest plates in the offline preview; it is rejected as a visual direction. Pass11 restores the full Pass09 torso volume and rebuilds the chest surface with a continuous foundation, faceted pectoral plates, overlapping ribs and a central sternum keel. Secondary overlays are simplified and proven gorget proportions are restored. Pass11 is the latest iteration (40 bones / 275 cubes); offline structural checks pass, but the previews are diagnostics only. Pass11 is NOT APPROVED; Blockbench GUI import and Minecraft runtime are NOT TESTED. The halberd remains separate and deferred.


Pass12–Pass16 are successive body-only visual iterations. Pass12 introduced paired sloped pectorals, sternum keel, rib lames and reduced shoulder mass. Pass13 refined skull scale, gorget and arm segmentation. Pass14 fixed a root depth issue where front-facing armour was embedded behind the torso/limb cores. Pass15 replaced the monolithic torso mass with tapered volumes and lateral rib contours but exposed an upper chest/gorget continuity gap. Pass16 adds a layered upper-chest foundation, angled clavicle transitions and side-seam connections. Pass16 is current (40 bones / 293 cubes); offline structural and package checks pass, but previews are diagnostics only. **Pass16 is NOT APPROVED**: the chest still reads too slab-like in the offline hero view. Blockbench GUI import and Minecraft runtime are NOT TESTED. The halberd remains separate.


Pass17 is the latest iteration: it replaces remaining broad torso masses with stepped upper-thorax, pectoral, lower-rib and waist volumes and sloped lateral transitions (40 bones / 296 cubes). Offline structural and package checks pass, but the offline hero preview still reads blocky. Pass17 is NOT APPROVED; Blockbench GUI import and Minecraft runtime are NOT TESTED. Halberd remains separate.


Pass18 is the latest iteration (40 bones / 306 cubes): narrower faceted pectoral shells, vertical Blood Omen chest seal, refined pauldron crest rails and tabard hems, and subtle etched material-tile details. Offline structural and package checks pass, but the offline hero preview still reads too blocky. Pass18 is NOT APPROVED; Blockbench GUI import and Minecraft runtime are NOT TESTED. Halberd remains separate.


Pass19–Pass22 are body-only iterations. Pass19 replaced oversized torso slabs with stepped ribcage/mid-torso/waist volumes, lateral contours, paired pectorals and rib lames. Pass20 improved chest readability with brighter steel shells, inset plates, silver ridges, clavicle accents and an engraved steel tile. Pass21 modestly enlarged the Champion-derived skull/jaw and rebuilt the pauldrons as tapered sloped shells. Pass22 added restrained facial bone structure and paired gorget wings. Pass22 is current (43 bones / 307 cubes); offline structural, UV, texture, pack-reference and ZIP checks pass. Preview images are offline cuboid diagnostics only. **Pass22 is NOT APPROVED**; Blockbench GUI import and Minecraft runtime are NOT TESTED. The halberd remains separate.


Pass23 retains Pass22's torso, chest, skull and gorget, then tapers thigh/greave cores through knee and ankle, adds articulated knee caps and shaped toe caps, and strengthens the separate hands with knuckle guards and short skeletal claw tips. Pass23 is current (43 bones / 339 cubes); offline structural, UV, texture, pack-reference and ZIP checks pass, but previews are offline cuboid diagnostics only. **Pass23 is NOT APPROVED**; Blockbench GUI import and Minecraft runtime are NOT TESTED. Halberd remains separate.


## Dread Lord Legendary Base Body — Pass26 rejection and Pass27 candidate (2026-12-16)

- **Pass26 is rejected.** User identified dangling white facial blocks, gaps between leg armour and overall unrefined presentation. Do not return to Pass26 or describe its geometry as ready for review.
- Pass27 is a body-only rebuild. It reuses the exact preserved Pass13 Champion skull and jaw cube geometry (with UVs remapped to the Dread Lord atlas), removes tiny facial fragments that appeared to hang from the face, adds dark inset eye sockets and cheek/muzzle integration, repositions antler root geometry and adds overlapping crown-root collars, widens the neck/gorget bridge, reshapes the tapered torso and layered pectoral/rib cuirass, and rebuilds leg cores/knee/greave/boot as overlapping contiguous forms. Hands, antlers, split tabard and rear mantle remain separate geometry/bones. No halberd/equipment is attached.
- Pass27 geometry: 43 bones / 241 cubes; geometry ID `geometry.gravebound.dread_lord_legendary_base_pass27`; preview summon `/summon gravebound:dread_lord_legendary_preview`; BP/RP version 1.0.32.
- Static checks and package integrity passed as recorded in `source/releases/dread_lord_legendary_base_pass_27/STATIC_AUDIT.json`. This is not Blockbench GUI import or Minecraft runtime verification. User must review the exact model in Blockbench before the halberd work begins.
- Complete source ZIP contains the Pass26 checkpoint, Pass27 build script, BP/RP editable trees, geometry, texture, previews and docs; it is archived in the ChatGPT Library. The GitHub release record documents the verified package hashes; binary assets have not been committed to GitHub.


## Dread Lord Legendary Base Body — Pass28 candidate (2026-12-16)

- Pass26 remains rejected for dangling facial blocks, leg armour gaps and poor refinement. Pass27 was an intermediate rebuild; Pass28 is the current candidate.
- Pass28 further integrates antler roots into forward-facing crown sockets, shortens the muzzle, reshapes the stepped/tapered thorax and waist, increases the visible silver pectoral armour, and refines upper-arm/forearm shells. It retains the rebuilt continuous leg assemblies, separate hands, hinged jaw, split tabard and rear mantle. The halberd remains separate.
- Geometry: 43 bones / 231 cubes; `geometry.gravebound.dread_lord_legendary_base_pass28`; BP/RP 1.0.33; summon `/summon gravebound:dread_lord_legendary_preview`.
- Static audit passed 63 JSON files, hierarchy, cube/UV checks, manifest dependency, geometry reference and package CRC. Both leg assemblies have positive core overlaps at thigh/knee/greave/boot transitions; antler-root/crown-socket AABB overlap also passes. These are structural checks only.
- Blockbench GUI import and Minecraft runtime are NOT TESTED. Pass28 is not approved until the exact geometry and texture are reviewed in Blockbench. Complete source ZIP with immutable Pass27 checkpoint and Pass28 build script is archived in Library. Binary package uploads were throttled by Library after the source ZIP succeeded; local package files are verified and delivered separately.


## Dread Lord Legendary Base Body — Pass29 (surgical repair candidate)

- Pass28 was explicitly rejected and was not used as a source. Pass27 was recovered from the Gravebound Library and is the immutable repair baseline, not an approved design.
- Pass29 was built directly from Pass27. Exactly one existing bone changed: `dl_sovereign_waist`. Exactly three overlapping pelvis/hip under-armour cubes were added to bridge the waist, hip tassets and upper-thigh assemblies. Every other Pass27 bone and all pre-existing waist cubes are unchanged.
- Geometry: 43 bones / 244 cubes; `geometry.gravebound.dread_lord_legendary_base_pass29`; BP/RP 1.0.34.
- Summon: `/summon gravebound:dread_lord_legendary_preview`.
- Static validation: 63 JSON files parse; hierarchy, cube dimensions, UVs, matching source/model geometry, RP geometry reference, BP/RP dependency, textures and package CRCs pass. Strict geometry diff confirms only three cubes appended to `dl_sovereign_waist`.
- Offline cuboid previews are diagnostics only and do not apply hierarchical bone transforms. Blockbench GUI import and Minecraft runtime are NOT TESTED. Pass29 is NOT APPROVED until the user reviews it in Blockbench and in-game.
- Complete editable source ZIP includes the immutable Pass27 source checkpoint and reproducible repair script. MCADDON and separate BP/RP MCPACKs are verified local deliverables; GitHub stores the release documentation/audit/checksums, not the binary packages.
- Release record: `source/releases/dread_lord_legendary_base_pass_29/`.



## 14. Legendary Executioner v63 B — Primal Sovereign Pass 01 (2026-12-18)

The user selected v63 B Primal Sovereign as the definitive Legendary Executioner candidate. Preserve the v60 body and v63 Greatblade. Pass 01 builds an isolated Bedrock preview with a separate Greatblade attachable and the first Sovereign idle.

- Preview entity: `gravebound:primal_sovereign_legendary_preview`; summon `/summon gravebound:primal_sovereign_legendary_preview ~ ~ ~`.
- Item/attachable: `gravebound:primal_sovereign_greatblade_v63`, mainhand.
- Character: 49 bones / 262 cubes, 512×512. Greatblade: 8 mesh bones / 762 cubes, 512×512.
- Attach geometry includes the exact 49-bone host skeleton; 57 bones / 1,024 cubes total. Weapon mesh root first references the later copied `rightItem` bone, child of `calamity_right_hand`, pivot [7.7,18.3,-3.4]. Weapon cube origins and explicit pivots are rebased by the exact hand anchor.
- Idle: 3.6-second loop across 12 torso/head/jaw/mantle/rear-cloth/tail bones; arms/hands/rightItem remain untouched.
- Grip correction: the selected left-hand pivot [-7.4,18.3,-1.8] cannot naturally reach the short Greatblade grip at the right-hand anchor. Pass 01 uses a right-hand carry. Do not force a two-hand reach or alter the frozen candidate.
- Static validation passed: 15 JSON files; IDs/paths; BP→RP dependency; parent resolution/cycle; unique bones; 1,024 cube count; dimensions/finite coordinates; UV bounds; original texture byte preservation; animation/controller references; nested archive CRC.
- MCADDON SHA-256: `0b97b1b0bfdb526f565dbd09cb05c21ad62ceb7b4c3a01739b50eb396e4edce5`. Source ZIP SHA-256: `8becd7f62427085edd5f0f8a5794897df87c271f2b84891861e7269e84ca481f`.
- Not tested: Blockbench GUI import, Bedrock runtime, actual hand-following, grip/culling/clipping, Content Log, Android performance. User-side Android review is next. After that: walk/run; sweep; Sovereign's Sentence; hurt/death; optional flourish/effects.
- Release documentation and text configs: `source/releases/legendary_executioner_primal_sovereign_v63_pass_01/`. Full progress: `PROJECT_PROGRESS_2026-12-18.md`.



## 15. Primal Sovereign v63 Pass 02 — visible idle and arcane effects correction (2026-12-18)

The user reported that Pass 01 animation did not visibly play and that magical model effects were missing. Pass 02 addresses both.

- The previous idle was called only through a controller-to-animation alias chain, and its rotations were mostly sub-degree values. Bedrock rotations are degrees, making those movements almost imperceptible. Pass 02 invokes the raw idle directly in `scripts.animate` and keeps the aura in a separate controller.
- Idle animates 20 bones, including the right shoulder, upper arm, forearm and hand; the attached Greatblade now follows a restrained idle sway.
- Added chest-core, left-eye, right-eye and hilt locators; ambient aura and timed particles use vanilla identifiers: obsidian glow dust, evoker spell, end rod and dragon breath trail.
- GitHub files: `source/releases/legendary_executioner_primal_sovereign_v63_pass_02/` (README, animation JSON, controller JSON, client entity wiring, audit).
- Local build: `Primal_Sovereign_v63_Pass_02.mcaddon`; source ZIP: `Primal_Sovereign_v63_Pass_02_Source.zip`.
- Static validation passes JSON parsing, animation-bone and particle-locator resolution, script aliases and archive CRC. Actual Bedrock/Android playback, particles, weapon sway/clipping, Content Log and Blockbench GUI import remain untested. Do not call Pass 02 runtime-approved until user verifies it in-game.



## 16. Primal Sovereign v63 Pass 03 — Sovereign Presence foundation (2026-12-18)

- Preserved the chosen v60 B Primal Sovereign body and v63 Greatblade geometry/textures.
- Added a 5.2-second body presence animation across 21 existing bones, a separate 2.6-second Greatblade soul-channel pulse, and seven custom particle emitters for chest motes/core pulse, crown wake, eye cinders, foot grave ash, blade wisps and sparks.
- Added five custom 64×64 particle sprites. Static validation passed source geometry, parent hierarchy, particle emitters and texture preservation. Bedrock runtime was not tested.
- Pass 03 was superseded after its chest animation fired the short alias `core_pulse` without registering that alias on the client entity. See Pass 04 correction below.

## 17. Primal Sovereign v63 Pass 04 — Legendary Presence refinement and alias closure (2026-12-18)

- Added the missing body client-entity particle alias `core_pulse: gravebound:primal_sovereign_core_pulse`, fixing the Pass 03 chest heartbeat event's unresolved short name.
- Strengthened the 5.2-second, 21-bone Sovereign Presence loop (torso/chest breathing, head authority, jaw, shoulders/forearms/hand, mantle and articulated tail counterbalance) while preserving the character geometry, Greatblade mesh and source textures.
- Increased the chest-core scale pulse to 1.13 and clarified the expanding Blood Omen ring. Crown wisps, soul motes, eye cinders and Greatblade soul-channel wisps were modestly enhanced, with steady emitter maximum-capacity sum 21.
- Kept the weapon as a separate copied-host-skeleton attachable parented to `rightItem`; the left-hand grip constraint remains unchanged.
- BP/RP version 1.0.3; summon: `/summon gravebound:primal_sovereign_legendary_preview ~ ~ ~`.
- Static audit: 24 JSON files; manifest/dependency, entity/item/attachable chain, geometry/bone graph, positive dimensions/finite coordinates/UV bounds, animation target bones, complete particle alias closure across timelines/controllers, particle locators, 64×64 sprite dimensions, original texture hashes and package CRC pass.
- MCADDON SHA-256: `765247a63defdd143243fc8fb8121d34b907b882230da3c15b19c250669e95b3`. Source ZIP SHA-256: `c17b86094bd599965fdaa3c205d6bd11f5140cfbc8cfa7a855ed568ae801b763`.
- GitHub release record: `source/releases/legendary_executioner_primal_sovereign_v63_pass_04/`.
- Not tested: Blockbench GUI import, Minecraft Bedrock playback, particle appearance, weapon follow-through, clipping/culling, Content Log or Android performance. Pass 04 remains a static-pass runtime-review candidate until user confirms the in-game result.



## 2026-12-20 — Approved Legion 1.0.13: Primal Sovereign integrated

The approved Primal Sovereign v63 Pass21 model and separate Greatblade were added as model five to the frozen Approved Legion 1.0.12 four-model baseline. Existing Standard, Advanced, Elite Cult Knight, and Dread Bastion R12 Pass08 production content is preserved byte-for-byte (59/59 files). Integrated release version 1.0.13; 145 static checks passed, zero failed. Runtime and Blockbench GUI import remain untested. Release record: `source/releases/approved_legion_asset_collection/RELEASE_1.0.13.md`.


## 2026-12-20 — Approved Legion 1.0.14: Champion restoration

Corrected the previous omission: the Dread Executioner Champion is a distinct Champion-stage design, and Primal Sovereign is its Legendary-stage evolution. Both now belong in the Approved Legion. Release 1.0.14 restores the Pass10 Champion body, separate two-handed halberd, BP entity/item/loot chain, RP client entity/attachable, animation controllers, Blood Omen particles, geometry and textures. Champion summon: `/summon gravebound:dread_executioner_champion_preview`.

The merge is additive. Existing 1.0.13 production files (excluding intentionally versioned BP/RP manifests) were checked byte-for-byte unchanged. Static audit: 117 passed, 0 failed. No Blockbench GUI import or Minecraft runtime test was performed. The weapon attaches to the right-hand item bone; left-hand alignment is geometric only. See `source/releases/approved_legion_asset_collection/RELEASE_1.0.14.md`.
