# Bone Guard — Five-Stage Visual Production Specification
Version 1.0 · 11 December 2026
Status: concept direction approved; five-stage geometry and texture implementation drafted in source. Final visual approval remains pending in-game review.

## 1. Creature identity

**Display identity:** Bone Guard  
**Underlying entity identity:** one Bone Guard entity across every battle-evolution stage. The names below are visual stage titles, not five different summonable creatures.  
**Battlefield role:** frontline defensive melee infantry.  
**Equipment signature:** one short sword in the right hand and one practical shield on the left arm.  
**Anatomical lineage:** recognisably skeletal in every stage: skull, rib cage, spine, pelvis, and exposed bone joints remain visible.  
**Base unlock rank:** I — Initiate. This is separate from battle evolution and never changes when the creature evolves.

The visual goal is a cool, disciplined, dark-fantasy skeletal soldier—not a generic vanilla skeleton, not a fully armoured knight at Common, and not a pile of purple particles. Its identity must read from the skull, broad ribcage, sword-and-shield posture, and compact shield silhouette even when textures and effects are removed.

## 2. Shared art direction

### Palette

| Material | Target | Use |
|---|---|---|
| Aged bone | `#C9BDA2` | Primary anatomy; warm ivory, worn rather than clean white |
| Void charcoal | `#17171D` | Deep armour recesses, straps, shadow |
| Void purple | `#211B2A` | Cloth foundation and dark magical channels |
| Ancient amethyst | `#49305F` | Restrained base-rank magical accents |
| Royal purple | `#65418A` | Champion/Legendary command trim and magic |
| Spectral lavender | `#A995D6` | Highest-intensity magical highlights and spectral flame |
| Tarnished silver | `#777080` | Dark iron edge wear, rivets and worn metal |
| Grave bronze | `#66513D` | Sparse high-rank fittings only |

Use a tight subset of these per tier. Bone remains the body material for this creature; it is not a rule for the rest of the roster. Purple is a signal for necromancy, not an all-over body colour. Keep black, bone and metal separated in value so the model remains readable at gameplay distance.

### Shape language

- Compact humanoid infantry silhouette with a slightly broad shoulder line, sturdy ribcage, narrow waist and grounded stance.
- The skull remains the face focal point: angular cheek planes, readable jaw, deep eye sockets and small violet eye-light. Do not hide the skull behind a closed helmet.
- Skeleton anatomy should be stylised and block-built, with deliberate bone masses and visible joints; avoid a thin stick-figure skeleton.
- Armour is built from fitted slabs, plates and straps with readable gaps. It must not merge into one dark mass.
- Use chipped corners, restrained asymmetry and hand-forged irregularity. Do not add random spikes or excessive skull ornaments.
- Fabric is muted charcoal/plum funerary cloth, used as a short waist sash at low stages and a controlled mantle at high stages.

### Weapons and shield

- **Sword:** short, single-handed dark-iron infantry blade with a clean tapered profile, compact crossguard, wrapped grip and simple pommel. It should read as a sword at Minecraft scale, not a knife or oversized greatsword.
- **Shield:** practical forearm-mounted heater/rounded-rectangular shield with clipped corners. The Common shield has a worn plank core and modest iron rim; later tiers progressively gain a metal face, stronger boss and a tier-specific Gravebound sigil.
- Keep the sword in the right hand and shield on the left arm in every stage. Maintain the same grip axes and hand pivots through all evolutions.

## 3. Five battle-evolution appearances

### Common — Bone Guard

**Read:** dependable infantry raised from an old battlefield.

- Keep the body lean but sturdy: clearly visible rib cage, broad clavicles, solid upper arms and legs, exposed joints.
- Bare skull; no full helmet, horns, crown or oversized shoulder armour.
- One small battered dark-iron shoulder plate, simple forearm wraps/bracers, a narrow belt and a short muted-plum waist sash.
- Plain short sword with a worn edge and small crossguard.
- Modest plank-and-iron-rim shield with a few visible rivets; no large glowing crest.
- Magic is limited to a small deep-violet eye-glint. No body aura, flame trail, floating runes or large particles.
- The base must feel intentionally simple and recruitable, not already like a veteran knight.

### Advanced — Bone Captain

**Read:** seasoned squad leader with better-fitted equipment and a recognisable command mark.

- Preserve Common body proportions and the same uncovered skull.
- Add a fitted dark-iron chest harness/partial sternum plate, improved forearm guards and one slightly enlarged shoulder plate.
- Add a compact captain brow-crest or narrow brow guard that frames, but does not cover, the skull.
- Upgrade the shield rim and add a small, non-emissive Gravebound insignia at its centre.
- Refine the sword grip, crossguard and pommel; do not simply lengthen the blade.
- Add a short, controlled purple cloth tab at the belt or shoulder.
- Eyes become more visible; magic remains confined to tiny seams or a single low-intensity insignia glint. No aura or burning sword.

### Elite — Bone Knight

**Read:** fully trained heavy infantry, still recognisably the same soldier.

- Add a shaped partial cuirass over the upper chest while leaving ribs visible at the sides and lower torso.
- Add balanced shoulder protection, articulated knee/shin plates and a more complete open-faced helm/brow guard.
- The helm silhouette must be distinct from the Captain's small crest, but the skull and violet eyes stay visible.
- Upgrade the shield into a sturdy iron-faced shield with a recessed centre emblem and reinforced corners.
- Sword becomes a properly forged, slightly longer knightly side sword with a stronger guard and defined fuller.
- Add a few small, precise amethyst runes at the shield boss and selected armour seams only.
- Magic is deliberate and low-volume: no continuous aura, no large sword flame.

### Champion — Bone Champion

**Read:** a battlefield hero whose physical craftsmanship and necromantic power have both crossed a threshold.

- Make a strong silhouette change without changing species or role: a pronounced champion crest, heavier but articulated shoulder profile and a short layered funerary mantle.
- Add layered dark-iron plates with royal-purple insets and restrained grave-bronze fasteners; retain visible bone at the face, ribs, elbows and knees.
- Give the shield a clearly readable, luminous Gravebound sigil that is part of the shield's design—not a detached particle cloud.
- The sword gains controlled royal-purple/spectral-lavender necromantic flame along the blade edge and tip. Keep the blade outline visible through the flame.
- Add a contained violet aura around the upper body and shoulders, plus a small number of deliberate spectral motes.
- The champion must look noticeably more powerful than the Knight at thumbnail size. Magic should enhance the armour silhouette, not obscure it.

### Legendary — Bone General

**Read:** the definitive commander of the Bone Guard line; unmistakably above the Champion.

- Preserve the same skull, ribcage, limb structure, sword hand and shield hand. The upgrade is authority and mastery, not a different creature.
- Give the helm a distinctive three-part general's crown/war crest rising from an open-faced brow frame. The skull remains exposed and readable.
- Add ornate but functional command-grade war-plate: layered chest and shoulder plates, deliberate engraved borders, bone inlays and sparse grave-bronze fittings.
- Add a short commanding mantle with a compact spectral standard attached behind one shoulder. Keep it close to the body and below a practical ceiling envelope; no giant pole or wide cape.
- Upgrade the shield to a taller, grander command shield with a bright, clean royal-purple/lavender sigil and multiple restrained runic channels.
- The sword is the signature magical object: a strong dark-iron blade surrounded by a controlled spectral flame sheath. The blade itself must remain legible.
- The aura is more structured than the Champion's: a stable crown-like arc or restrained runic halo behind the upper body, with a few controlled motes. It should convey command and mastery rather than visual noise.
- The silhouette must differ clearly from the Champion through the crown, command mantle/standard, richer armour architecture and grand shield—not just extra size or brighter effects.

## 4. Cross-stage consistency matrix

| Feature | Common | Advanced | Elite | Champion | Legendary |
|---|---|---|---|---|---|
| Skull/lineage | Exposed | Exposed | Exposed | Exposed | Exposed |
| Main armour | Scraps/bracers | Harness/plates | Partial cuirass | Layered champion plate | Command war-plate |
| Head silhouette | Bare skull | Brow crest | Open helm | Champion crest | Three-part crown |
| Shield | Plank + iron rim | Reinforced rim | Iron-faced | Luminous sigil shield | Grand command shield |
| Sword magic | None | None | Tiny runes only | Blade-edge flame | Full controlled flame sheath |
| Aura | None | None | None | Upper-body aura | Structured command aura |
| Cloth | Short waist sash | Short command tab | Minimal funerary cloth | Layered mantle | Command mantle + compact standard |

Never remove the defining sword-and-shield silhouette. Never make Champion or Legendary into a caster, boss, mounted unit or two-handed fighter.

## 5. Bedrock implementation contract

The final deliverable is native Minecraft Bedrock geometry, not a high-poly GLB wrapped in a texture. A generated concept image is a visual reference only; it does not become the in-game model automatically.

- Five independent geometry definitions now exist in the Bone Guard geometry family, one per battle-evolution stage, with five corresponding 128×128 texture atlases.
- The shared animation rig uses identical pivots in all five forms. Core animated bones are `root`, `body`, `head`, `right_arm`, `left_arm`, `right_leg`, and `left_leg`; attached equipment bones are `sword` and `shield`; rank-specific additions use `armor`, `crest`, `mantle`, and `standard`.
- Idle and walk tracks now target only shared core bones. The five-form render controller selects geometry and texture using the battle-stage `minecraft:variant`.
- Keep sword and shield attached to the correct hand bones; verify the grip visually in idle, walk, guard and attack poses. Add explicit hand/item locators only when required by the final implementation; every locator must include both offset and rotation data.
- Keep every evolution's core pivots identical so one animation set can drive all five. Rank-only pieces must not require new animation tracks.
- Use a shared pixel-art UV layout across the five tier textures where practical. Target five stage atlases at 128×128 or 256×256, selecting the smallest size that preserves face, bone, metal and rune readability. No high-resolution texture dependency.
- Prefer crisp pixel-art shading, a limited palette, baked metal edge wear and painted emissive-looking purple details. Keep high-rank aura/flame effects separate from the body atlas where possible.
- Target a compact geometry budget: start around 45–60 cubes for Common and add only meaningful stage-specific pieces; set a hard review ceiling of 90 cubes for Legendary unless profiling proves more is safe. Avoid invisible internal cubes, overlapping duplicate surfaces and tiny detail that disappears in-game.
- Keep the General's standard and all accessories within a reviewed vertical envelope so it does not clip ordinary ceilings or require a disproportionate collision box.
- Do not assume the current legacy `skeletal_thrall` client entity is a valid visual foundation. It currently has texture keys but no geometry, animation or render-controller mapping. The clean rebuild must explicitly register all five geometry/texture stages and valid render controllers.
- Battle evolution uses `gravebound:battle_rank` values Common 0, Advanced 1, Elite 2, Champion 3, Legendary 4. The older `gravebound:rank` remains a compatibility tier for existing combat and doctrine systems; Common/Advanced map to legacy 0, Elite to 1, Champion to 2, Legendary to 3. BP stage events, Forge progression, client render-controller mapping and static tests now use the five-stage value.
- Do not use unsupported `query.is_variant()`. Validate the actual supported Molang query and render-controller expressions with the packager and Mojang Creator Tools.
- Use only supported Bedrock locator schema, including required `offset` and `rotation` children. Validate the complete geometry JSON rather than relying on visual inspection alone.
- The creature collision box must be brought into agreement with the final base and Legendary envelope. Do not keep the legacy 1.15 × 1.35 collision dimensions without a measured fit check.
- Keep particle counts low and event-driven. The Champion and General should still read correctly when particles are disabled or off-screen.
- No Android testing until geometry, UVs, client mappings, render-controller references, rig/locator validation, scripted evolution selectors, package budgets and static release gates all pass.

## 6. Review gates before modelling is considered complete

1. One five-stage lineup review: identical camera, pose, scale and lighting; all silhouettes independently legible.
2. Common model remains recruit-level and is not over-armoured.
3. Captain, Knight, Champion and General each have a distinct silhouette milestone.
4. Champion and Legendary magic is visually powerful but does not obscure the blade, shield, skull or hands.
5. Sword and shield grips remain correctly placed in all poses.
6. Core skeleton names/pivots match across all five geometry definitions.
7. Every geometry, texture, locator, render-controller and animation reference resolves.
8. Creator Tools reports no geometry or locator errors; static tests and package gates pass.
9. Only after the final concept is approved should the geometry be locked and the first implementation merged into the active creature source.

## 7. Current implementation state

- Working branch: `rebuild/all-models-reset`; all changes are being prepared on this branch, not `main`.
- Five Bone Guard geometry files and five matching 128×128 texture atlases have been drafted. Their cube counts are 45, 47, 52, 61 and 67 respectively.
- `gravebound:skeletal_thrall` remains the persistent behavior-pack identifier. The summon/display identity is Bone Guard; the former Warden concept is not used.
- The client entity now maps all five geometry/texture forms, shared idle/walk animations and the five-stage render controller.
- Other creature client entities remain intentionally unmapped until their own new models are rebuilt. The full add-on release/package gate must remain closed while those mappings are incomplete.
- Legacy texture assets and old atlas tooling still require a separate reference/cleanup audit; they are not approval to reuse the old Thrall art.
- The current Bone Guard geometry is an implementation draft, not a final art approval. Verify scale, collision envelope, sword/shield grip, armour readability and particle visibility in a proper Bedrock preview before calling the model finished.

This specification supersedes the earlier first-unit Warden visual direction. The Bone Guard is the first-unit visual identity.
