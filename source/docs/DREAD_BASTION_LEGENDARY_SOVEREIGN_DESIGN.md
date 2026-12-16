# Dread Bastion Legendary — Sovereign of the Last Gate

Lineage: Dread Bastion Champion Path A → Legendary
Title: The Unbreached Sovereign
Preview: gravebound:dread_bastion_legendary_preview
Summon: /summon gravebound:dread_bastion_legendary_preview

## Identity
The Sovereign is an Imperial fortress brought to life: a defensive formation anchor and battlefield guardian. Its strength comes from holding a line, protecting allied undead and punishing attempts to break its formation. It is not permanently invulnerable.

## Frozen parent reference
The approved Dread Bastion R12 Pass08 Champion remains unchanged. Its original body geometry and atlas, Great Bulwark Shield, Bastion Maul, attachments, animations, particles and controllers are preserved. The Legendary is a separate preview entity with its own geometry, atlas, equipment and presentation.

## Approved design
- Near-black obsidian and cold gunmetal; pale silver-steel accents; restrained aged bronze; Warding Teal; deep Imperial violet.
- Crown of the Last Gate: layered architectural crown with a raised central blade and swept side fins.
- Imperial Keystone: recessed, faceted teal crystal with metal braces.
- Citadel Mantle: central spine and two asymmetrical tower buttresses, with diagonal trusses, stepped battlements and open negative space. It is not wings or a halo.
- Organic necrotic anatomy remains visible at selected armour gaps; avoid a robotic or block-pile silhouette.
- Separate Last Gate Aegis off-hand shield and Imperial Verdict main-hand warhammer.

## Proposed abilities (design only)
1. Oath of the Unbreached — bounded ward energy and nearby allied formation defence.
2. Raise the Last Gate — deploy a frontal defensive formation.
3. Imperial Reprisal — stored-Warding counterstrike through the maul.
4. Dominion of the Last Gate — temporary defensive domain with a closing pulse.

No ability logic, combat damage, cooldowns, ranges or evolution unlocks are implemented by Pass02.

## Pass02 technical state
- BP/RP 1.0.14; minimum engine [1,26,60].
- Body geometry: 40 bones / 457 cubes; 49.1502 units high by static cube extent (+11.58% over the Champion reference).
- Aegis: separate attachable, 30 bones / 41 cubes.
- Imperial Verdict: separate attachable, 30 bones / 43 cubes.
- Preview plays the one-shot Citadel Unfurl on spawn, then showcase idle.
- Static geometry, hierarchy, UV, animation-reference, equipment-anchor, texture, manifest/dependency and package checks pass.

## Verification limits
Offline orthographic views are geometry projections, not Minecraft screenshots. Blockbench import, Bedrock runtime, actual grip and clipping, particles, animation playback in retail client, Content Log and Android performance remain untested. Pass02 is a source-validated candidate, not runtime-approved or merged into the Approved Legion release.