# Gravebound v2.42.6 — owner safety, following, and summon spacing

## Fixed
- Removed unrestricted hurt-by retaliation from the 12 summonable/allied undead. They retain monster-family target acquisition and continue attacking hostile mobs.
- Preserved ordinary retaliation for the four natural hostile Gravebound types. When those entities are converted into boss-bound allied reinforcements, their component-group override restricts retaliation to monsters and explicitly disallows owner harm.
- Added script-controlled taming ownership for all 16 supported Gravebound entity types. Native `minecraft:behavior.follow_owner` is enabled only while an owned unit's command is Follow; Guard and Assault remove that behavior group.
- Removed the competing script formation impulses from Follow mode. Guard and Assault retain their existing squad movement steering.
- Kept distant safe recovery as a failsafe and terrain-aware impulse steering as a fallback if native ownership binding cannot be established.
- Replaced the shared fixed summon coordinate in both normal and administrative summoning with a terrain-aware placement search. It checks ground/air clearance, support, known hazards, player distance, and nearby entity spacing. When no safe location exists, summoning fails and normal summon transactions roll back costs.
- Existing loaded owned entities are reconciled to their current owner's tame state and command on the legion update loop.

## Validation boundary
- Static regression tests, source-wide JSON parsing, asset-reference audits, and nested archive checks are performed for this build.
- v2.42.5 was player-tested enough to confirm that undead now render, but the screenshot shows several summons overlapping at the shared spawn point. It does not establish the correctness of one isolated model.
- v2.42.6 has not yet been tested inside Minecraft on Android. Native follow-owner and owner-retaliation behaviour must be confirmed in the user's client before those issues are considered player-tested.
