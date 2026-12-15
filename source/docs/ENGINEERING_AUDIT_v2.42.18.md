# Gravebound v2.42.18 — owner-bound persistence follow-up

The audit found four tameable undead that intentionally retain natural despawn rules: Ashen Revenant, Crypt Stalker, Soul Devourer and Void Revenant. When used as owner-bound allies (including Crypt King, Hollow King and Abyssal Colossus reinforcements), their instances now receive `minecraft:persistent` through an owner-binding event. Their base definitions keep `minecraft:despawn`, so wild instances retain natural despawn behaviour.

The script startup banner now reports v2.42.18. All v2.42.17 locomotion, follow, Bone Archer rig and Thrall atlas work is preserved.

Automated tests verify the four owner-persistence events, preserve wild despawn, and validate pack version alignment. Minecraft client runtime testing is still required.
