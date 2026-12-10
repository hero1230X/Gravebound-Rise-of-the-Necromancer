# Ashen Revenant — The Cinder Bastion

## Discovery and summoning contract

The Ashen Revenant is an exotic, encounter-acquired permanent legion recruit. Its knowledge is unlocked by defeating the **Warden of the Ashen Sepulchre** at a style-2 crypt site. The necromancer may deal the final blow personally or an owned undead may defeat the warden; projectile ownership is resolved before attribution. If the owner is offline, the discovery is queued and committed to the owner's Grimoire profile on their next spawn.

Discovery grants **knowledge only**. It does not spawn a free Ashen Revenant. After discovery, the Grimoire exposes the recruit subject to the normal rank, ritual, mana, soul, capacity and summoning checks:

- Rank 3 / Ritual Tier 3.
- 185 mana.
- 8 Warrior Souls, 7 Ancient Souls and 3 Void Souls.
- Permanent legion slot; normal owner binding, command, follow and persistence behavior.
- Exotic recruits cannot be called as temporary reinforcements.

## Combat identity

The Ashen Revenant is a **Bulwark**, not a Hexer. Its Champion and Legendary doctrines are **Bastion Warden** and **Grave Sentinel**. Both doctrines preserve the rank's combat statistics while changing its tactical identity and appearance.

| Form | Health | Attack | Movement |
|---|---:|---:|---:|
| Base | 96 | 15 | 0.250 |
| Elite | 133 | 18 | 0.260 |
| Champion | 175 | 22 | 0.270 |
| Legendary | 236 | 27 | 0.285 |

- Bastion Warden uses Champion/Legendary variants 12/32.
- Grave Sentinel uses Champion/Legendary variants 13/33.

## Signature — Ashen Bulwark

The Cinder Bastion anchors its position and projects a defensive ash ward. It strengthens its own resistance, shares resistance with nearby owned undead, and at higher rank grants allied absorption. Hostiles caught inside the ward are slowed, weakened, damaged and briefly ignited. Radius, duration, ally protection and hostile suppression scale with rank. The ward uses bone-ward, grave-rune and necrotic-ash effects.

The doctrine passives then specialize its protection: Bastion Warden hardens the bearer and cohort, while Grave Sentinel prioritizes interception and shielding of vulnerable allies.

## Models and personal evolution

The resource pack exposes all 15 rank, doctrine and evolution geometry definitions. Four named locator anchors—cinder_core, cinder_crown, ash_ward_left and ash_ward_right—are present in each definition (60 placements). The six personal-evolution marks remain separate from the rank/doctrine variant values.

## Verification boundary

- test_ashen_revenant_exotic.py retains the original discovery and signature checks.
- test_ashen_revenant_rank_completion.py covers discovery gating, offline owner unlock persistence, rank costs/stats, Bulwark doctrine compatibility, ash-ward behavior, all geometry anchors and personal-evolution marks.
- Source Validation and Android package CI validate source, JSON, Creator Tools compatibility and the installable package. They do not replace live Bedrock gameplay verification on Android.
