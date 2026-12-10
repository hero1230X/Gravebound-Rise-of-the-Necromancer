# Soul Colossus — rank completion

## Role and unlock
The Soul Colossus is a Grimemore bulwark and siege monolith, not an encounter-discovery exotic. It is available at Necromancer Rank 4 / Ritual Tier 4 for 225 mana, 10 Ancient Souls, 7 Void Souls and 3 Sovereign Souls. It remains part of the ordinary owned-undead legion and follows its owner.

## Signature ability — Ground-Shattering Pulse
The Colossus releases a close-range ground pulse that damages and slows hostile targets around it. Champion and Legendary ranks expand the pulse radius and target cap; Legendary also applies weakness. The ability is an owned-undead combat contribution, not a player spell.

## Rank progression
| Rank | Health | Attack | Movement | Visual effect |
|---|---:|---:|---:|---|
| Standard | 360 | 29 | 0.180 | No persistent aura |
| Elite | 497 | 35 | 0.187 | No persistent aura |
| Champion | 655 | 43 | 0.194 | Violet soul motes from the rune cage |
| Legendary | 882 | 53 | 0.205 | Spectral gravity shimmer between rune core and crown |

Bastion and Grave Sentinel Champion/Legendary appearances retain their dedicated meshes and receive the matching rank effect. All other doctrine aliases continue to use the approved rank geometry.

## Validation boundary
Automated tests cover summon registration, ownership classification, rank stats, signature-pulse wiring, geometry locators, particle assets and rank selectors. Package and source CI validate static Bedrock assets. Particle alignment, combat cadence, pathing and Android rendering still require live Minecraft Bedrock testing.
