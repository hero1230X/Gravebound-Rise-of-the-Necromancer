# Gravebound — Project Progress Snapshot
Updated: 2026-12-15

This is a project-state record, not a claim that every listed feature is complete or runtime-tested.

## Project direction
Gravebound is a dark-fantasy necromancy RPG add-on for Minecraft Bedrock. Its planned pillars include persistent individual undead progression, eight soul lineages, mutations/resonance, a 24-archetype legion, tactical squads and War Table command, spells, independent ritual progression, functional graveworks, crypt exploration, hostile encounters, Lichdom and a mobile-friendly nine-slot interface.

## Visual standard
- Overall visual language: The Abyssal Legion.
- Core palette: cold grey-white bone, near-black obsidian armour, dark violet cloth, cold gunmetal and restrained arcane accents.
- Each undead species has its own colour identity; magic colours are lineage-specific.
- Evolution tiers are Standard → Advanced → Elite → Champion → Legendary. Higher tiers should be genuine evolved forms, not recolours.

## Dread Bastion — Champion
- Approved body baseline: Refinement 11 / Armoured Warlord. Preserve its broad obsidian/gunmetal segmented armour, bronze restraint, multi-spired crown helm, Warding Teal eye slits and chest ward, spiked pauldrons and split violet cloth.
- Equipment is separate from the body: Great Bulwark Shield (left hand) and Bastion Maul (right hand).
- R12 is a locator-only extension; visible body geometry, texture and equipment anchors are intended to remain unchanged.
- Pass 05 corrected Bone Guard enchanted aliases, Bastion equipment binding architecture and the knockback-resistance issue; particle Molang variables were corrected.
- Pass 08 corrected the particle emitter component identifier to `minecraft:emitter_lifetime_looping`.
- User reported the Bastion looked great and confirmed installation. The exact in-game visual state is user-confirmed, not independently reproducible in this repository record.
- Do not redesign the approved body or equipment without explicit direction.

## Dread Executioner — Champion
- Approved body: Concept 30. Preserve its body model and atlas.
- Weapon: separate Dread Executioner Halberd attachable, held diagonally in a two-handed pose. Approved rotation: -31.09731°. Weapon is a single main-hand item; the other hand supports the shaft.
- Pass 01: tightened weapon culling bounds and added restrained cloth-only looping idle; body/weapon separation retained.
- Pass 02: introduced Blood Omen crimson aura and blade-head effects, but its presentation controllers cycled states unnecessarily and weapon effect anchors covered only the front side.
- Pass 03: replaced cycling with stable single-state controllers; expanded blade-head anchors to eight front/rear locators; retained the separate attachable, grip, body and approved weapon orientation. Body aura cap is 20; weapon effect is capped at two particles per anchor, eight anchors total.
- Pass 03 static record: 58 production JSON files parsed, 34/34 assertions passed, package CRC checks passed, and embedded BP/RP matched standalone packs.
- Pass 03 is not Blockbench-app-import-tested or Minecraft-runtime-tested. The AABB-based body aura may extend beyond the visible body silhouette because the collision width is wider than the model.

## Engineering and delivery rules
- Preserve approved/frozen designs. Do not silently redesign.
- Inspect actual source and logs before fixing reported faults.
- Distinguish static validation, Blockbench import and Minecraft runtime validation.
- For every build, deliver complete editable source ZIP, MCADDON, separate BP/RP packages when applicable, README, and SHA-256 checksums. Verify files and links before claiming delivery.
- Commit text/config/source documentation to GitHub when feasible. Binary packages and source archives are delivered separately; do not claim they are stored in GitHub unless actually uploaded as repository assets.
- Avoid claiming runtime success based on JSON parsing or static assertions.
