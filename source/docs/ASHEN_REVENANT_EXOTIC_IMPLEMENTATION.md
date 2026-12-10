# Ashen Revenant — Exotic Encounter and Cinder Bastion

## Encounter and discovery

The recruitable Ashen Revenant is unlocked by defeating the named **Warden of the Ashen Sepulchre** in the existing natural crypt encounter. The implementation reuses the crypt generator, keybearer, sealed reliquary and final warden; it does not add a duplicate structure or a generic roaming unlock.

The discovery is awarded only when the final Ashen Revenant crypt warden dies and the credited attacker is either the player directly or an entity tagged gb_owned whose gravebound:owner is the player. Projectile damage resolves through the projectile owner when Bedrock exposes it. The owner receives a persistent exoticDiscoveries entry. The encounter remains hostile and is not automatically tamed or recruited.

## Grimoire binding

After discovery, Ashen Revenant appears in Legion Summoning. It requires Reaper rank (rank 3), Ritual Tier 3, 185 mana, 8 Warrior Souls, 7 Ancient Souls and 3 Void Souls. It is a permanent summon and cannot occupy a temporary reinforcement slot.

## Signature ability — Ashen Bulwark / Cinder Bastion

The recruited Ashen Revenant periodically anchors a defensive ash field around itself:
- It grants itself Resistance and nearby owned allies Resistance.
- At Legendary rank, nearby allies also receive Absorption.
- Hostiles in the field are damaged, slowed, weakened and briefly ignited.
- Radius, duration and impact scale with Elite / Champion / Legendary rank.
- Existing bone_ward, grave_rune and necrotic_ash particles provide the visual tell; a ring pulse marks the field boundary.

The ability runs through the existing owned-legion ability scheduler and credits damage to the Ashen Revenant entity. The wild encounter guardian does not receive owner-side legion support behavior.

## Validation boundary

Static regression assertions cover discovery gating, player/owned-undead kill attribution, summon restrictions and the signature pulse. JSON parsing and repository CI are still required; Minecraft Bedrock runtime and Android visual/combat verification remain outstanding.
