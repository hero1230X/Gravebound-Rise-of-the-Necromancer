# Dread Bastion Champion — R12 Body Locator Pass & Signature Magic Plan

## Status

**R12 body locator pass — STATIC VALIDATION PASSED; NOT BLOCKBENCH OR BEDROCK RUNTIME VERIFIED.**

The user's approved Dread Bastion Armoured Warlord / Refinement 11 body is frozen and remains the visual baseline. This pass adds only invisible effect locators to the existing model. It is not a new silhouette, armour redesign, recolour, or equipment build.

## Frozen base design

- Broad, imposing obsidian / cold-gunmetal armoured warlord.
- Tall multi-spired crown helm, narrow Warding Teal eyes and vertical face channel.
- Central chest ward, layered spiked pauldrons, restrained bronze reinforcement, split dark-violet cloth.
- Defensive Champion Path A identity. The Dread Bastion protects allied undead and intercepts threats.
- Keep the Bastion Maul and Great Bulwark Shield as separate attachable models. Never bake them into body geometry.

## R12 geometry preservation

- Base: exact Dread Bastion geometry from the approved P11 / Test 14 five-entity source package.
- Geometry ID: geometry.gravebound.dread_bastion_base.
- Bones: 29 (27 body bones + rightItem and leftItem).
- Visible body cubes: 401.
- Texture: exact unchanged 512×512 RGBA Refinement 11 atlas.
- rightItem and leftItem anchors remain unchanged.
- All bone names, parent links, pivots, rotations, visible cube origins, sizes, rotations, face UVs, geometry identifier and visible bounds remain unchanged.
- Only 14 locator entries were added to existing animated bones.

## Added invisible locators

| Bone | Locator | Purpose |
|---|---|---|
| bastion_greathelm | ward_eye_left, ward_eye_right | Narrow eye glow / paired eye pulse |
| bastion_crest | helm_aura | Crown/helm ward motes |
| bastion_torso | chest_ward, chest_pulse | Main ward core and pulse |
| bastion_torso | shelter_origin | Origin for Citadel's Shelter effect sequence |
| bastion_pelvis | belt_ward | Secondary belt rune |
| bastion_left_shoulder | pauldron_ward_left | Left defensive rune |
| bastion_right_shoulder | pauldron_ward_right | Right defensive rune |
| bastion_left_boot | ground_ward_left | Left ground-field anchor |
| bastion_right_boot | ground_ward_right | Right ground-field anchor |
| bastion_root | ground_ward_center | Ground-ring centre |
| bastion_root | aura_center_low, aura_center_high | Lower / upper ward-field reference |

The shield-front, shield-impact, maul-trail and maul-impact locators are deliberately deferred until the separate equipment meshes' final transforms and grips are measured.

## Champion signature magic — Warding Teal

- Ward colour: #58BFA8; pale highlight: #A2E4CE.
- Teal is effect energy only. Do not tint the obsidian armour with teal.
- Visual grammar: crisp angular sigil lines, interlocking ward segments, directional barrier planes, contained impact rings. Avoid generic fireballs, random lightning spam and a permanent huge bubble.

### Passive: Aegis Resonance

The chest crystal is the ward engine. Calm state: slow two-stage chest pulse, then a short face-channel / eye response. Threat state: faster double-pulse, with the nearest pauldron rune answering briefly. Active defence: sustained bright core. This makes state readable while keeping ambient effects restrained.

### Signature ability: Citadel's Shelter

A temporary directional sanctuary for allied undead.

1. **Call (0.0–0.45 s):** chest core brightens from the centre; eye channel drops for a split beat, then relights.
2. **Plant (0.45–1.05 s):** shield arm draws across the body; feet widen; Bastion drives the separate Great Bulwark into a braced, ground-facing pose.
3. **Raise (1.05–1.75 s):** a Warding Teal ground ring expands; angular runic segments rise in sequence into a protective forward arc. Thin ward lines connect chest to shield.
4. **Hold:** Bastion locks into a heavy brace. Barrier segments pulse in order when they absorb damage; small ward flakes peel away and dissolve.
5. **Release (final 0.5 s):** the field collapses into a few geometric motes that return toward the shield and chest; shield lifts and the Bastion returns to guard.

Gameplay identity is protection/interception, not raw area damage. Make the arc's protected direction and edge legible. Do not leave a permanent full-screen barrier.

### Reactive defence: Guardian Intercept

The upper torso turns first, then the left shoulder and shield snap into line. A thin directional hex-plane flashes at the shield. On contact, the plane compresses to one bright point and releases one clean ripple with a few sharp teal fragments. The chest answers with one strong pulse. Target animation length: approximately 0.7–0.9 seconds; deliberate and heavy rather than agile.

### Offensive counter: Siegebreaker

The maul is the controlled counterattack, not the Bastion's primary identity. Right foot plants; maul draws back; torso rotates as a single heavy mass; ward energy channels along the arm to the maul socket. A deliberate overhead/diagonal strike keeps the striking face leading the movement, followed by one sharp teal impact flash, low angular ground ring and a few stone/metal motes. No huge fireball. Recovery absorbs the recoil and returns the head to low guard.

## Unique Champion animation set

- idle_guard — weighted mass shift, restrained helm tracking, core/eye pulse, delayed split-cloak sway.
- walk_heavy — broad foot plants, controlled shoulder counter-sway, shield stable, maul trails with weight.
- turn_guard — torso leads; helm follows; cloak and shoulders settle.
- block_raise, block_hold, block_release — stable defensive brace and measured recovery.
- guardian_intercept — quick upper-body turn and shield snap, brief recoil.
- citadel_shelter — staged plant, ward raise, hold and release.
- maul_windup, maul_siege_strike, maul_recover — anticipation, face-leading strike, impact and weighted recovery.
- heavy_hit — armour absorbs blow, one ward flare, no ragdoll flailing.
- defeat — final core pulse, eye/chest light fades, armour and cloth settle, effects dissipate.

These animations must be authored for the Bastion rig and separately attached equipment. Do not reuse generic Bone Guard sword/attack loops. Validate hand seating and equipment transforms before authoring wide motion arcs.

## Champion vs Legendary rule — global project rule

Champion forms require their own signature ability, named animation set, and identifiable magical visual language. Legendary forms must be a clear step above Champion in scale, layered spectacle, and uniqueness—not simply more particles, a recolour, or the same animation sped up. A Legendary must have its own signature sequence and visual grammar while remaining recognisably descended from its Champion path.

For the Bastion, Champion identity is a directional defensive sanctuary and decisive interception. A future Legendary Bastion should evolve this into a larger battlefield-scale ward architecture and a distinct multi-stage signature sequence. That Legendary design is not part of R12.

## Implementation order

1. **R12 body / locator pass** — complete in this package.
2. **Separate equipment stage** — audit the existing Bastion Maul and Great Bulwark; measure grip and orientation; add shield-front / impact and maul-trail / impact locator points to their separate geometry only after transforms are settled.
3. **Animation stage** — author Bastion-specific locomotion, guard, intercept, shelter and maul sequences against final equipment transforms.
4. **VFX stage** — create custom Warding Teal particles and validated emissive treatment; connect effects to geometry locators through the entity / animation-controller path.
5. **Runtime stage** — test in Bedrock: body, equipment, animations, hand contact, effect positions, ground contact, clipping, Content Log and Android performance.

## Static validation evidence

- Exact P11 / Test14 source body comparison: after removing the 14 newly added locator properties, the R12 geometry object is exactly equal to the source geometry.
- 29 bones; 401 visible cubes.
- All bone names unique; all parent references resolve.
- 14 locator positions are finite three-component vectors.
- Both existing item anchors remain present and unchanged.
- Texture decode: 512×512 RGBA; texture bytes identical to approved R11 / P11.
- Blockbench ZIP archive CRC passed; packaged geometry re-opened and parsed.

### SHA-256

- R12 geometry: 6274e88e02282c1402cf6d818dcaaedbc1ebda397905e556ff29cb24ac155848
- Texture (unchanged R11): cba1750b4af57e66fb22a41d0be81a229bdfa1798a201ca92c7e86e7604a1f89
- Blockbench ZIP: 23ea75609f8265b25e23c1d049defc300040ab1d9dd46825fea2e10f346a04c1
- Locator audit JSON: d6cccd48f59437d52ff3f7edcd868f1712fbb194cbcd693d4203796dc503674f

## Runtime boundary

**STATIC VALIDATION PASSED — NOT BLOCKBENCH IMPORT VERIFIED OR MINECRAFT RUNTIME VERIFIED.**

The R12 package contains locator anchors and a design/implementation plan only. It does not contain active particle systems, emissive materials, animation files/controllers, ability triggers, or AI ability logic. The existing R11 equipment assets remain separate and are not being certified for live grip/orientation in this pass.
