# v2.42.12 — Android Bedrock acceptance checklist

This checklist is intentionally separate from static build validation. Do not mark these checks complete from a geometry preview or Python test.

## Import and registration

1. Import `Gravebound_Rise_of_the_Necromancer_v2.42.12.mcaddon`.
2. Activate both Gravebound Behavior and Resource Packs in a disposable test world. Keep the world backup.
3. Confirm the Grimoire summon list contains Dread Cavalier, Grave Lancer, Grave Arcanist and Soulweaver with the expected soul and mana costs.
4. Summon one of each and confirm all four render on the first spawn, without particles-only disappearance, missing geometry or invisible textures.

## Four unit behaviour checks

- **Dread Cavalier:** confirm horse and rider render as one unit; follow, guard, attack and return orders still work; charge pulse selects hostile targets and never damages the owner or owned undead.
- **Grave Lancer:** confirm its faster mount silhouette, spear and pennon; it pursues hostiles at range, returns to the owner on Follow and respects Hold/Guard.
- **Grave Arcanist:** confirm ranged bolts launch at hostile targets; projectiles do not target the owner or allied undead; target weakness/slow effects occur without rapid repeated damage or excessive sound spam.
- **Soulweaver:** confirm it levitates/flys, follows the owner, does not pursue enemies as a melee attacker, and grants regeneration/resistance to the owner's loaded legion rather than hostile units.

## Model and progression checks

1. Check default, Elite, Champion and Legendary forms at normal gameplay distance.
2. Check all six visual evolution marks (Spectral, Royal and Corrupted; Ascendant and Exalted) using the existing progression flow.
3. Confirm each evolution changes geometry and texture without losing the rider/mount, staff, halo, or veil components.
4. Test idle, movement, attack and hurt animation transitions; observe cavalry gallop leg timing and Soulweaver hover bob.
5. Reload the world and confirm owner binding, Follow and rank/evolution state persist.

## Regression and performance

- Spawn each new unit with one existing unit and then a group; check collision, formation spacing and no spawn overlap.
- Test stairs, doors, water edges and uneven terrain. Mounted cavalry use ordinary entity pathfinding, not a true vanilla horse mount.
- Test a mixed group containing ground undead, cavalry, Bone Archer, Grave Arcanist and Soulweaver; confirm support does not buff enemies and ranged units do not block movement.
- Check Content Log for Molang, geometry, texture, animation, component or script errors.
- Repeat on the target Android device at ordinary render distance; record FPS impact, chunk unload/reload behaviour and any unit that becomes invisible or stuck.

## Release gate

Do not call the additions runtime-approved until all sections above have been tested in the retail Android Bedrock client. Static validation and preview rendering cannot prove Bedrock animation playback, entity AI or UI integration.
