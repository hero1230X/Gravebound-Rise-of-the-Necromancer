# Eclipse Abomination completion and rank effects

## Grimoire contract
Eclipse Abomination is a Grimoire-native Unique summon at Rank 4 / Ritual Tier 4. Its ritual requires 360 mana, 2 cores, 1 heart, 12 Ancient Souls, 10 Arcane Souls, 14 Void Souls, 8 Sovereign Souls and 2 Refined Souls. It is classified as Void, uses the Hexer combat role for legion doctrine coordination, and is registered as an ownable permanent undead.

The shared necromancer kill-credit path applies to its kills exactly as it does to every owned undead: the necromancer receives classified soul progression whether the necromancer or an owned undead lands the kill. Offline owner rewards are queued. Individual permanent-undead combat XP remains separate.

## Native combat and rank stats
The base entity remains a heavy six-limbed melee fusion beast with 420 health, 32 attack and 0.24 movement. It retains its six-legged gait, plated carapace, exposed maw and rupture tail.

| Rank | Health | Attack | Movement | Variant |
|---|---:|---:|---:|---:|
| Base | 420 | 32 | 0.24 | 0 |
| Elite | 580 | 39 | 0.25 | 1 |
| Champion | 764 | 47 | 0.259 | 2 |
| Legendary | 1029 | 58 | 0.274 | 3 |

## Hexer doctrines
Champion Soul Harbinger and Plague Oracle use variants 20 and 21. Legendary Soul Harbinger and Plague Oracle use variants 40 and 41. Each specialist retains its matching rank's health, attack and movement values. Rank and appearance events clear competing doctrine groups before applying the selected form. The RP selectors include native and doctrine variants.

## Combat signatures and ascended pulses
The base Eclipse signature creates a close-range eclipse burst: up to ten nearby hostile targets are damaged and poisoned, with a ring, burst and Abyssal Eye/Blood Hex visual cues.

Champion/Legendary ascended pulses expand the reach and target cap, increase damage and poison duration/strength, apply weakness, and preserve the eclipse ring and visual burst. All damage is credited to the Abomination as the damaging entity. The normal ascended pulse dispatch and mutation pulse remain in the shared ability loop.

## Rank effects and evolution visuals
- Standard and Elite: no persistent rank aura.
- Champion: violet soul motes pulse from carapace and maw.
- Legendary: eclipse-like spectral sigils pulse between carapace, maw and tail.

Champion variants 2, 20 and 21 and Legendary variants 3, 40 and 41 are covered. Three locators are present on all 4 base-rank meshes, 7 evolution meshes and 4 specialist meshes: 15 meshes / 45 placements. Particle identifiers, texture paths and animation anchors are covered by regression tests.

## Verification boundary
Automated regression tests cover summon costs and rank, Void classification, Hexer role, ownership and shared owner kill progression, all rank stats, doctrine event cleanup, client selectors, the three pulse tiers, locators, animation anchors, particle IDs and textures. CI source/package validation remains required. Live Bedrock Android verification must still confirm combat cadence, area targeting, doctrine visuals, particle anchors and mobile performance.
