# Gravebound — New Visual and Creature Design Standard
Version 1.0 · Fresh roster foundation · 11 December 2026

## Status
This is the governing design standard for the new roster. It does not approve any geometry, texture, animation, entity implementation, or reuse of legacy creature identities. All previous creature names and designs are non-binding.

## Creative identity
Gravebound is a dark-fantasy necromancer army builder. Its undead should feel summoned, bound, awakened, or reshaped by death magic—not like a collection of ordinary skeletons wearing different helmets.

The visual identity is built from:
- Distinct silhouettes readable at Minecraft gameplay distance.
- A restrained, dark material foundation with deliberate magical accents.
- Strong shape language: broad vs. narrow, grounded vs. floating, smooth vs. jagged, compact vs. towering.
- Creature-specific anatomy and locomotion. Not every unit is humanoid, bipedal, armoured, or bone-based.
- Evolution that adds craftsmanship and supernatural presence without merely scaling the same model or covering it in particle effects.

The inspiration is the feeling of commanding a diverse necromantic army in a progression fantasy. Do not copy recognisable characters, costumes, symbols, names, or signature weapons from existing media.

## Colour and material language
Core palette:
- Void charcoal: #17171D — deep structural shadow.
- Void purple: #211B2A — primary dark foundation.
- Ancient amethyst: #49305F — restrained primary magical material.
- Royal purple: #65418A — high-rank authority and crafted enchantment.
- Spectral lavender: #A995D6 — spirit energy, translucency, highlights.
- Corrupted violet: #382044 — unstable, bruised magic.
- Aged bone: #C9BDA2 — occasional exposed relic, tusk, mask, or inlay; never a universal body material.
- Tarnished silver: #777080 — old metal.
- Grave bronze: #66513D — ritual fittings.
- Wine shadow: #70434D — rare blood-oath accent.
- Decay green: #777E52 — only for rot, mire, and plague concepts.

Rules:
1. A creature normally uses 2–4 dominant material families, not the entire palette.
2. Purple is a magical language, not a full-body paint bucket. Place it where the magic originates or is channelled.
3. Bone is an accent or a creature-specific anatomy choice, not the default skeleton for the roster.
4. Black must retain readable value separation; avoid models that collapse into one dark silhouette.
5. Rank upgrades enrich material quality, trim, shape, and magical construction—not just saturation or particle count.

## Four distinct magic expressions
- Dark violet: contained, disciplined necromancy; stable cores, seams, runes, and controlled channels.
- Royal purple: command, lineage, mastery; clean geometry, deliberate symmetry, refined metal or stone fittings.
- Spectral lavender: spirit, phase, memory; translucent planes, trailing forms, soft emission, and light-weight silhouettes.
- Corrupted purple: unstable power; asymmetry, fractures, uneven growth, leaking energy, and controlled visual noise.

These are visual expressions, not four mandatory skins for every creature. A creature may use one, combine two with a clear hierarchy, or have no visible magic at its base rank.

## Silhouette and anatomy requirements
Every creature brief must specify:
- Primary silhouette in a one-line description.
- Height/width/mass class and expected camera readability.
- Head/face focal point.
- Locomotion and ground/air relationship.
- Distinctive anatomy or construction feature.
- Weapon or attack delivery, if any.
- What makes it recognisable when rendered as a flat black shape.

Do not reuse a shared humanoid template as the default. The roster should intentionally mix humanoid, quadruped, serpentine, floating, winged, crawling, and constructed forms where gameplay and performance allow.

## Combat identity requirements
Every creature must have:
- One primary battlefield job.
- One secondary contribution at most.
- A clear counterplay or vulnerability.
- A signature action that is visually legible and mechanically distinct.
- A target-selection policy that explicitly excludes allied Gravebound entities and the owner.
- A movement profile suited to its role.

Avoid redundant units that differ only in damage, health, weapon size, or colour. If two concepts occupy the same battlefield space, redesign or remove one.

## Progression and evolution
Progression has two independent axes:
1. **Base unlock rank:** Initiate → Adept → Ascendant → Exalted → Sovereign. This determines when a creature becomes unlockable and its starting complexity/power budget. It does not change through battle.
2. **Battle evolution rank:** Common → Advanced → Elite → Champion → Legendary. This is the strength progression gained through battle. Mythic is not a rank and must not appear in the evolution ladder.
3. **Magical aspect:** a separate optional visual expression where the creature supports it. Aspects are not assumed to be available to every creature and must not be confused with battle-evolution rank.

Creature-specific stage titles may differ from the global battle ranks. For Bone Guard, the visual sequence is Bone Guard → Bone Captain → Bone Knight → Bone Champion → Bone General, corresponding respectively to Common → Advanced → Elite → Champion → Legendary. These titles describe visual evolution of one underlying entity, not five separate summonable entities.

Evolution must preserve the creature's core anatomy, role and recognisability while introducing a meaningful structural change: a new mantle, altered armour architecture, expanded crest, changed limb profile, floating relics, or a transformed magic organ. Never make a higher rank a different unrelated creature.

Common is restrained and recruitable; Advanced improves field equipment and discipline; Elite introduces a complete specialist silhouette; Champion introduces a major physical and magical signature upgrade; Legendary adds a memorable command-level transformation. Keep effects economical on mobile.

## Minecraft Bedrock production rules
- Build for Bedrock geometry and animation constraints, not desktop-only assumptions.
- Establish a canonical rig per creature family only when anatomy is genuinely shared.
- Use explicit bone hierarchy, stable pivots, sensible cube counts, and locators with required child rotation data.
- Keep weapon/held-item locators aligned to the actual grip and attack pose.
- Collision dimensions must cover the complete intended model and evolution envelope.
- Every animation must reference existing bones; every client entity must reference valid geometry, texture, material, render controller, and animation identifiers.
- No orphaned geometry, texture, animation, particle, or controller references.
- Avoid unnecessary unique render controllers and excessive per-entity particle emitters.
- Validate geometry JSON, locator schema, bone references, client-entity references, texture dimensions, atlas registration, and package budgets before any in-game test.
- Mobile readability and stable frame time take priority over invisible detail.

## Mandatory design review gates
A creature cannot move to modelling until its brief passes all checks:
1. Unique silhouette test against the whole roster.
2. Role overlap and counterplay review.
3. Materials and magic hierarchy review.
4. Base/Elite/Champion/Legendary evolution plan.
5. Rig and animation feasibility review.
6. Bedrock/mobile performance estimate.
7. Naming and lore fit.
8. Explicit approval of the concept.

## Quality bar
The goal is not a larger roster. The goal is a smaller set of memorable creatures with clear jobs and excellent execution. Add a creature only when it contributes a silhouette, mechanic, or fantasy the roster does not already have.
