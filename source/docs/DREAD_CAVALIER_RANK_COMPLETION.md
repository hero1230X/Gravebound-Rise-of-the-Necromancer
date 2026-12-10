# Dread Cavalier — rank and progression completion

## Grimemore summon

The Dread Cavalier is a standard recruitable Grimemore shock-cavalry unit, not an exotic encounter unlock. It requires Necromancer Rank 2 / Ritual Tier 2 and costs 110 mana, 5 Warrior Souls, 4 Beast Souls and 2 Ancient Souls. It remains a bound allied undead with owner-follow support.

## Rank progression

| Rank / form | Health | Attack | Movement | Appearance |
|---|---:|---:|---:|---|
| Standard | 186 | 23 | 0.3100 | No persistent aura |
| Elite | 238 | 26 | 0.3224 | No persistent aura |
| Champion | 307 | 31 | 0.3348 | Lance-tip soul motes |
| Legendary | 391 | 36 | 0.3472 | Spectral wake behind the mount |

The Ravager and Oathbreaker ascension forms retain their dedicated Champion and Legendary variants. Both use 324 health / 31 attack / 0.259 movement at Champion and 436 health / 38 attack / 0.274 movement at Legendary. Their doctrine identity stays separate from the unit's personal evolution marks.

## Signature cavalry pulse

The normal pulse accelerates the unit, damages up to four nearby hostiles in an eight-block radius and applies Slowness. Champion and Legendary ascended pulses extend the reach and target cap; Legendary deals the stronger hit and raises the speed effect. Pulse damage uses the Dread Cavalier as the damaging entity so combat attribution remains attached to the owned undead.

## Shared necromancer kill progression

Player kills and kills by owned undead now use the same soul-reward construction and grant path. This means an owned undead kill contributes the same classified soul and necromancer rank XP as a player kill, once per death. Projectile damage is attributed to its actual owner before the kill is credited. Owned temporary and boss entities also credit their owner when they carry the normal ownership marker; only permanent legion units receive the separate persistent unit-kill and individual combat-XP record.

When the owner is offline, the soul reward is queued by soul category and applied on the owner's next spawn. Exotic encounter discovery continues to accept either the player or an owned legion entity as the credited killer.

## Verification boundary

Regression tests cover summon registration, ownership/follow, rank and doctrine stats, signature pulse scaling, shared player/undead kill-credit routing and offline credit restoration. Existing rank-effects tests cover the Champion/Legendary particle aliases, animation events, texture assets and locators on all rank/evolution meshes. CI and Android package validation are static checks; in-game Bedrock Android testing is still required for mounted pathing, pulse timing, particle placement and mobile performance.
