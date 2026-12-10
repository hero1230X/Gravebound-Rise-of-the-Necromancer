# Gravebound — Visual Design Bible v1

**Branch:** `rebuild/all-models-reset`  
**Status:** Foundation decisions approved; creature concepts are a planning draft; no new geometry has been authored.  
**Scope:** Visual identity, model standards, animation standards, Bedrock implementation rules, and the 24-entity design roster.

This document is the working visual contract for the rebuild. It supersedes old visual implementation assumptions. Existing gameplay identifiers, summon contracts, combat roles, rank systems, doctrine channels, evolution state, ownership, and AI are preserved unless separately approved for change.

---

## 1. Core creative direction

Gravebound is a **dark medieval-fantasy necromantic army**. The visual reference is the idea of a necromancer commanding a growing supernatural legion, with the hierarchy, presence, and variety associated with *Solo Leveling*—not a direct copy of its characters, costumes, silhouettes, or effects.

The army must look like one faction without looking like one species.

Undead identity is communicated through some combination of supernatural presence, unnatural anatomy, death-worn materials, shadow, spectral energy, necromantic marks, ritual equipment, corrupted forms, and otherworldly movement. **Exposed bone is optional. It is not the faction's default body plan.**

The roster may include:
- Armoured humanoids, assassins, executioners, knights, archers, and mounted warriors.
- Shadow-bodied or partially incorporeal entities.
- Spectral and floating creatures.
- Beasts, predators, aberrations, and large constructs.
- Bone-based creatures where skeletal anatomy genuinely suits the species.
- Arcane, plague, support, siege, and sovereign undead.

The overall finish is **premium stylised Minecraft fantasy**: readable, recognisably Bedrock-compatible forms with deliberate proportions, layered shapes, and painted material detail. It should not drift into noisy photorealism or generic blocky vanilla mobs.

## 2. Colour system

The palette is dark and purple-led, but it is not a rule that every creature must be purple or glow.

### Faction foundations

| Colour name | Hex | Primary use |
|---|---|---|
| Void Purple | `#211B2A` | Deep shadow, faction darkness, recessed surfaces |
| Ancient Amethyst | `#49305F` | Main purple identity, aged enchanted materials |
| Shadow Black | `#17171D` | Blackened armour, silhouettes, deep recesses |
| Ancient Bone | `#C9BDA2` | Bone, pale organic detail, selected ornament |
| Forgotten Silver | `#777080` | Tarnished metal, engraved trim, fittings |
| Grave Decay | `#777E52` | Rot, moss, sickly organic material |
| Blood Wine | `#70434D` | Rare crimson accents, corruption, old stains |
| Aged Leather | `#493C36` | Straps, belts, worn equipment |
| Weathered Bronze | `#66513D` | Seals, buckles, old ceremonial hardware |

### Four approved magical expressions

| Magic identity | Colour direction | Use |
|---|---|---|
| Dark violet | Deep, smoky violet | Common necromancy, shadow manipulation, restrained magic |
| Royal purple | Rich, saturated purple | Powerful undead, authority, elite and sovereign magic |
| Spectral lavender | Pale lavender and ethereal highlights | Souls, spirits, phasing, spectral movement |
| Corrupted purple | Near-black purple with wine/crimson contamination | Forbidden magic, unstable corruption, dangerous mutations |

All four are part of the faction's visual vocabulary. A creature may use one, combine two, or use none. Cyan, teal, ash, ember, sickly green, or cold white may be used when they communicate a creature's specific origin or ability. They are accents and family identities, not competing faction-wide primary colours.

**Colour discipline:** dark materials establish the body; highlights are selective; magical brightness is reserved for meaningful focal points. Avoid covering every surface with emissive-looking pixels.

## 3. Material language

Different creature families may have substantially different material palettes. The common identity comes from lighting, detail quality, colour discipline, and the supernatural design language—not from forcing every creature into black metal and purple cloth.

Approved material vocabulary:
- Blackened or worn steel.
- Aged iron, tarnished silver, and weathered bronze.
- Royal or decayed fabric, layered cloth, and veils.
- Weathered leather, wraps, straps, and bindings.
- Ancient bone, teeth, horn, and other organic structures.
- Stone, crypt masonry, ash, and mineral growths.
- Shadow, spectral translucency, soul-light, and arcane crystal.

A model should use only the materials that suit its identity. A shadow assassin may have almost no armour. A cavalry knight may use several metal and fabric layers. A plague priest may be defined by stained cloth, ceramic reliquaries, metal bells, and reagents. A beast may rely on hide, chitin, horn, and supernatural growths.

Materials must remain distinguishable in-game at normal viewing distance. Fine scratches and tiny engravings are secondary to clear large-scale material separation.

## 4. Creature silhouette rules

Every creature must be recognisable from its silhouette before its texture, particle effects, or colour variants are considered.

Silhouette is designed from the creature's actual role and identity—not from a rigid class template. A role may suggest a starting shape, but it must not make all members of that role look alike.

Examples of useful silhouette tools:
- Distinct head, crest, horn, mask, crown, or helmet profiles.
- Different shoulder, torso, limb, and back proportions.
- Weapons integrated into the pose and anatomy rather than floating beside the body.
- Cloth, banners, chains, tails, wings, spines, or spectral trails where they support the design.
- Deliberate asymmetry for selected characters, not random decoration.
- Clear separation between body parts when viewed at gameplay distance.

Do not use particle effects to hide a weak silhouette. Do not make every elite simply wider, every assassin thinner, or every boss a scaled-up normal unit.

## 5. Rank and evolution language

Rank progression uses **equipment, craftsmanship, magical presence, and physical design together**. Rank does not simply mean a larger body, more bones, more spikes, or brighter purple.

- **Standard:** readable and restrained. Practical equipment, fewer ornament layers, a strong species identity.
- **Elite:** improved material quality, more deliberate armour or equipment, clearer personal details.
- **Champion:** a distinct visual statement; signature ornament, stronger silhouette accents, and purposeful magical details where suitable.
- **Legendary:** prestigious and unmistakable, with refined craftsmanship and a more developed presence.
- **Personal evolution:** Spectral, Royal, and Corrupted paths must have their own visual logic. They are not merely three colour filters. Ascendant and Exalted should visibly deepen that path.
- **Doctrine forms:** where the gameplay system supports a doctrine appearance, it must remain visually distinct from physical rank and personal evolution.

A low-rank spectral creature can already be mostly supernatural. A high-rank armoured fighter can remain relatively non-magical. Rank increases design sophistication without erasing the creature's identity.

## 6. Texture standards

The approved resolution defaults are:

| Creature complexity | Default atlas |
|---|---:|
| Common / simple | 64×64 |
| Advanced | 128×128 |
| Elite | 128×128 |
| Legendary | 256×256 |
| Boss | 256×256 |

These are art-direction defaults, not automatic quality scores or hard engine limits. A model may use a different dimension when UV layout, readability, memory cost, or actual detail needs justify it.

Texture requirements:
- UV layouts must be planned for the actual geometry, not inherited from a discarded rig.
- No stretched, blurry, or accidentally mirrored details.
- Deliberate separation of materials and values.
- Shading must reinforce volume and shape, not create visual noise.
- Small details must survive normal gameplay viewing distance.
- Rank/evolution atlases must be checked for UV bounds, bleeding, and consistency.
- Keep texture space and file size proportional to the value of the details.

## 7. Geometry complexity and mobile performance

The approved direction is **variable complexity**, combining advanced Bedrock modelling with premium stylised forms.

| Creature class | Geometry target |
|---|---|
| Common | Efficient, clean anatomy and a small number of readable details |
| Advanced | More articulated forms, equipment layers, and species-specific anatomy |
| Elite | Refined proportions, custom anatomy, and distinctive silhouette features |
| Legendary | High-detail but purposeful geometry and signature features |
| Boss | Individually designed silhouettes and exceptional focal details |

Geometry must be built for Minecraft Bedrock, not rendered as an offline-only concept model. Geometry detail is selected for its visible in-game value. Static decoration should be grouped sensibly; animated bones should exist because a part needs to move independently. Avoid excessive cube overlap, hidden geometry, unnecessary bones, and decorative parts that create no visible benefit.

Do not invent one universal bone-count or cube-count ceiling for the whole roster. Establish and record per-model budgets during the pilot, then validate on the target mobile performance envelope. A visually impressive model that causes avoidable frame drops is not acceptable.

### Rig and geometry rules

- Use the modern Bedrock `minecraft:geometry` array structure and the current supported geometry schema; the current Microsoft reference identifies geometry v1.12.0 as the recommended modern format.
- Every bone has a unique name, valid pivot, valid parent reference, and a deliberate purpose.
- Bone names are treated as API contracts because animation files refer to them.
- Locators must be attached to the correct animated bone and have explicit, valid offsets and rotations. Do not omit a locator rotation object/array where the schema requires it.
- Weapon, hand, foot, mount, core, crown, spell, and ability anchors must be aligned to the actual mesh and checked in a rendered preview.
- No orphan bones, invalid parent chains, missing child transforms, or references to deleted bones.
- Hitboxes and visible bounds must suit the physical model, but gameplay collision changes require a separate behaviour review.
- Do not copy an old geometry file as a starting point. New geometry and rigs are authored from the approved concept.

## 8. Animation standards

Animation quality is part of creature identity, not a final polish step.

Baseline movement/action set, adapted to anatomy:
- Idle: subtle breathing, weight shifts, cloth/weapon settling, or restrained supernatural motion.
- Walk: grounded and species-appropriate gait.
- Run: distinct movement, not merely faster walk playback.
- Attack: anticipation, strike/cast, impact, and recovery.
- Hurt: readable reaction without breaking the rig.
- Death: a clear species-appropriate defeat.
- Ability: individual signature action for creatures with special attacks.
- Special locomotion: flight, hovering, crawling, mounted movement, multi-limbed movement, or other species-specific motion as needed.

Elite units receive more individualised timing and pose language. Legendary creatures and bosses receive signature actions and stronger anticipation/recovery. A model must not ship with an animation track that references a missing bone.

Animation clips define movement; animation controllers decide when clips play. Keep those responsibilities separate and explicit. Avoid unnecessary always-running bone animations.

## 9. Magical and visual effects

Effects should clarify what a creature is doing and where its power originates.

- Use the approved purple magic families with selective family-specific colours.
- Anchor effects to locators on the correct bones.
- Telegraph dangerous boss abilities before impact.
- Use a clear hierarchy: subtle idle presence, readable attack tell, impactful hit, restrained aftermath.
- Avoid permanent full-body glow, constant particle spam, or effects that obscure the model.
- Effects must remain readable against dark environments and the creature's own palette.
- Effects must be validated for visual placement, duration, particle count, and mobile cost.

## 10. Technical implementation and acceptance gates

The Behavior Pack defines gameplay; the Resource Pack client entity connects geometry, textures, animations, and render controllers. Every creature must have a complete and internally consistent chain.

Before any Android installation:
1. JSON parse and schema validation for every geometry, client entity, animation, controller, texture reference, and particle reference.
2. Bone uniqueness, parent graph, pivot, locator offset/rotation, and locator-to-mesh checks.
3. Animation-to-bone and controller-to-animation reference checks.
4. Geometry identifiers, texture dimensions, UV bounds, and render-controller selectors checked against the active assets.
5. All 24 Behavior Pack identifiers matched to the intended client entity definitions.
6. Variant, rank, doctrine, and personal-evolution states checked so visual selection does not fall back to another creature or an obsolete mesh.
7. Full source tests, pack build, archive inspection, and Mojang Creator Tools validation.
8. Android Bedrock visual/gameplay/performance test only after the static and package gates are clean.

A geometry preview is not proof of Minecraft client rendering. Static tests do not prove animation playback, AI movement, weapon alignment, particle placement, or mobile performance. Those claims require the relevant runtime test.

### Current hard reset boundary

The active reset branch is expected to remain free of legacy geometry and old model generators. No old geometry is to be restored as a shortcut. Previous written creature briefs may be consulted for gameplay role, lore, and lessons learned, but rejected or unapproved appearances do not become approved designs by virtue of existing in an older document.

---

## 11. Twenty-four-creature design register

The entity names and gameplay roles below are taken from the current roster and retained project design/implementation records. The **visual direction column is a new planning proposal**, not an approved final model. It is intended to produce 24 recognisably different creatures under the shared Gravebound identity.

| Creature | Retained gameplay identity | Proposed visual direction for the new design |
|---|---|---|
| Abyssal Colossus | Ritual boss; grounded aquatic-capable leviathan; Hexer role | Vast abyssal titan with a deep-sea/crypt silhouette, heavy layered hide or mineral armour, a blue-teal soul core, and restrained purple pressure/rift effects. Not a skeleton giant. |
| Archlich | Flying arcane commander; ranged Hexer | Floating sovereign spellcaster with a commanding crown/halo profile, layered separated robes or armour, multiple casting limbs, and orbiting arcane components. |
| Ashen Revenant | Exotic recruit; defensive ash-field bulwark | Ash-forged guardian with cinder-dark surfaces, sealed or hooded head, heat-scarred armour, and a contained ash-heart. Its defensive field should read as a protective ward. |
| Bone Archer | Ranged marksman / artillery | Lean specialist marksman with a clear archer stance, practical ranged kit, quiver, and correctly aligned bow/arrow. Bone may be present but must not dictate a generic skeleton look. |
| Crypt Chariot | Mobile siege / area disruption; composite entity | Distinctive mobile siege platform with a readable carriage silhouette, articulated draft team, protected crew position, and mounted artillery. Treat as one coherent owned creature rig. |
| Crypt Guardian | Heavy guardian / sentinel | A defensive guardian with a unique protective body plan and strong frontal silhouette. Exact anatomy and materials are deliberately open; do not recycle the previously rejected shell/ram-beast or assume the old bipedal proposal is final. |
| Crypt King | Ritual boss; royal melee Bulwark | Monumental royal defender whose crown, armour, and stance communicate authority and protection. A monarch, not just an enlarged standard knight. |
| Crypt Stalker | Pursuit predator / melee flanker | Low, fast, predatory outline with differentiated limbs and a forward hunting posture. Its anatomy may be insectoid or otherwise aberrant, but it must be designed as a distinct species. |
| Death Knight | Frontline executioner; high-tier Warrior | Purpose-built armoured executioner with a disciplined knightly silhouette, a powerful weapon identity, and rich but restrained metal/fabric materials. Completely new model; do not reuse the legacy dog/horse-like geometry. |
| Dread Cavalier | Heavy shock cavalry | Heavy mounted lancer/charger with a broad, armoured mount and a strong rider profile. The mount and rider must read as one coherent composite entity. |
| Eclipse Abomination | Unique Void Hexer; heavy six-limbed fusion beast | Unnatural multi-limbed aberration with a clear central maw/core and layered organic or chitinous surfaces. Its eclipse identity should shape the anatomy, not just add purple particles. |
| Grave Arcanist | Offensive ranged caster; Hexer | More mobile and aggressive than the Archlich: a focused combat mage with a distinct casting silhouette, arcane focus, and readable projectile origin. |
| Grave Knight | Armoured shock unit with a heavy cleaver | A forceful armoured shock fighter with its own cleaver stance and equipment language, deliberately distinct from the Death Knight's executioner identity and the Crypt King's royal bulk. |
| Grave Lancer | Fast mounted pursuit / skirmisher | Narrower, more agile cavalry profile with forward-reaching lance geometry, lighter mount armour, and clear movement language distinct from the Dread Cavalier. |
| Grave Seraph | Unique ritual-bound summon; six-winged aerial warden; Support | A six-winged aerial guardian whose wings may be articulated spectral vanes, layered membranes, or another distinctive structure. Communicate protection and support through its posture and halo/ward language rather than making it a generic angel. |
| Hollow King | Ritual boss; flying spectral monarch; Hexer | A hovering spectral sovereign with an unmistakable crown/void silhouette, a controlled rift motif, and a different shape language from the grounded Crypt King. |
| Plague Hierophant | Ranged area debuffer / contagion priest | Tall asymmetric ritual figure using layered stained robes, sealed vessels, bells/censer, and plague-standard shapes. Its danger is communicated by ritual equipment and contamination, not generic skull decoration. |
| Skeletal Thrall | Common infantry recruit | The roster's simplest infantry silhouette, but not a forced bare-skeleton template. Use worn scavenged equipment, burial remnants, and restrained necromantic marks; the final body plan remains open. |
| Soul Colossus | Heavy grounded Bulwark / siege monolith | Massive, grounded sentinel with a readable rune-cage or soul-core focal point and a deliberate weighty gait. More constructed/monolithic than the organic Eclipse Abomination. |
| Soul Devourer | Exotic recruit; Beast/Vanguard heavy infantry; life-siphon | Predatory vanguard with a strong feeding/siphon anatomy, powerful forward mass, and a distinctive maw or soul-intake feature. Should look dangerous even with effects disabled. |
| Soul Reaver | Mounted executioner / skirmisher; wounded-target hunter | Composite mounted reaper with a recognisable rider-and-steed profile, hooked execution weapon, and soul-harvest details. Keep it distinct from both cavalry lancers. |
| Soulweaver | Floating support mystic | Elegant, non-martial support figure with a floating/veiled silhouette, a clear healing/warding focus, and a restrained halo or orbiting motif. |
| Void Revenant | Exotic recruit; rift skirmisher | Agile veil-walker with asymmetric void features and a strong rift-core/fins/veil silhouette. Its mobility should be visible in the shape, not only in particles. |
| Wraith | Ranged spectral artillery / armoured executioner | Armoured spectral gunner/executioner with a sealed mask, recessed soul core, caster gauntlet, and trailing veil. Clearly spectral, but not a generic exposed skeleton. |

### Roster-specific design safeguards

- The three cavalry/siege silhouettes—Dread Cavalier, Grave Lancer, Soul Reaver, plus the Crypt Chariot—must not collapse into one horse-and-rider template.
- Crypt King and Hollow King must read as separate sovereigns: grounded Bulwark versus airborne spectral Hexer.
- Abyssal Colossus and Soul Colossus must not share a generic giant body: abyssal leviathan versus grounded constructed monolith.
- Death Knight and Grave Knight must have distinct combat silhouettes and equipment language.
- Grave Arcanist, Archlich, Soulweaver, and Plague Hierophant must not all become hooded robes with a staff; differentiate role, body language, equipment, and shape.
- Bone Archer's bow, hands, arrow, quiver, and firing pose require dedicated rig/locator review.
- All creature names, entity identifiers, combat roles, summon categories, and existing progression contracts remain unchanged during visual-only work unless a separate gameplay change is requested and reviewed.

## 12. Production order

1. Finish roster reconciliation and confirm any conflicting legacy design notes.
2. Create concept sheets and front/side/three-quarter silhouette studies for the roster, starting with representative archetypes.
3. Approve the first representative model direction before turning it into geometry.
4. Build one pilot with its texture, rig, locators, animations, client mapping, and visual effects.
5. Complete static checks and a Bedrock preview/validation loop.
6. Only after the pilot's technical and visual standards are accepted, expand to the remaining roster in controlled batches.

**No creature geometry is approved by this document. The roster's gameplay roles are preserved; every new appearance must still pass its own design gate.**

---

## 13. Official Bedrock references

- [Entity Modeling and Animation](https://learn.microsoft.com/en-us/minecraft/creator/documents/entitymodelingandanimation?view=minecraft-bedrock-stable)
- [Visuals Documentation — minecraft:geometry.v1.12.0](https://learn.microsoft.com/en-us/minecraft/creator/reference/content/visualreference/geometry.v1.12.0?view=minecraft-bedrock-stable)
- [Client Entity JSON](https://learn.microsoft.com/en-us/minecraft/creator/reference/content/entityreference/examples/cliententitydocumentation/cliententitydocumentationintroduction?view=minecraft-bedrock-stable)
- [Animations vs. Animation Controllers](https://learn.microsoft.com/en-us/minecraft/creator/documents/animationsvscontrollers?view=minecraft-bedrock-stable)
- [Materials and Material Files](https://learn.microsoft.com/en-us/minecraft/creator/documents/material-files?view=minecraft-bedrock-stable)

The modern geometry reference lists the array-based `minecraft:geometry` structure, bone and locator fields, per-face UV mapping, and v1.12.0 as the recommended format for new content. Bedrock's material guidance cautions that custom materials can be unstable, so the initial rebuild should prefer stable built-in materials unless a specific tested requirement justifies otherwise.
