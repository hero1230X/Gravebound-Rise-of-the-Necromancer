# Gravebound v2.42.14 — Engineering audit

## Source inventory
- The expanded Git tree contains 577 entries under the repository.
- The source defines 24 Behavior Pack entities and matching Resource Pack client entities.
- The three low-tier entity definitions were checked alongside their client render definitions, base geometry and shared animation bindings.

## Model batch 1 is not accepted
The existing low-tier generator and geometry do not match the approved creature briefs. Do not treat its preview or models as accepted designs.

- **Crypt Stalker:** the base rig has eight leg bones (four pairs), despite the builder comment calling it six-limbed. The approved direction is a low, elongated six-limbed ossuary hunter with a small narrow skull, split mandibles, soul sensors, segmented abdomen and three differentiated pairs of limbs.
- **Crypt Guardian:** the base rig has six leg bones and a shell / ram-skull / tail-mace body plan. The approved direction is the bipedal Tombbound Colossus: suspended skull in an ossuary arch, exposed rib cage and floating soul heart, massive articulated arms and hands, articulated legs, stone slabs and chains.
- **Skeletal Thrall:** the existing base uses a compact four-limbed humanoid rig. It does not yet implement the proposed Gravebound Warden details (funerary helmet, asymmetrical armour, burial cloth and executioner weapon). Its revised concept still needs explicit approval before geometry changes.

The existing generator constructs material swatches programmatically and adds rank/evolution geometry. It must be replaced rather than lightly recoloured. Stalker and Guardian animation tracks must be updated with their new rigs; rank and seven evolution forms must each receive deliberate anatomical changes.

## Ownership and visual issue investigation
- Skeletal Thrall and Crypt Guardian Behavior Pack definitions contain tameable components and a follow-owner component group/event pair.
- The script's owner-sync function attempts to tame the entity, toggles the follow-owner event and returns failure on exception. The spawn path treats a failed owner bind as fatal. This is a concrete failure path to test with Android logs; source assertions alone do not prove runtime ownership.
- The particle helper catches particle-spawn exceptions and logs the particle identifier. That helper itself does not remove or kill an entity, so it does not alone explain the reported post-particle disappearance.
- The shared render controller selects rank geometry/texture by `query.variant` and the evolution overlay by `query.mark_variant`. Validate both channels in-game after any rig changes.
- No Minecraft Android runtime test has been performed from this source audit. Visibility, interaction, targeting, owner-follow and spell effects remain unverified at runtime.

## Build tooling
The checked-in build instructions still describe v2.42.8. The available audit and package scripts are pinned to v2.42.13 and explicitly reject the current v2.42.14 manifests. Do not use those older packaging scripts for v2.42.14. A version-aligned audit/package pipeline is still required.


## Approved-model integration audit — full-body evolution correction

The generated Skeletal Thrall, Crypt Stalker and Crypt Guardian evolution geometries are complete replacement bodies. The shared legacy evolution controller rendered them in addition to the normal rank body, and its Standard slot also rendered a second full body. This was a source-level integration defect even though the geometry JSON itself passed structural checks.

The Resource Pack now gives these three entities a dedicated full-body controller pair:
- The rank body keeps using `query.variant`, but its texture becomes transparent whenever `query.mark_variant` is nonzero.
- The full evolution body keeps using `query.mark_variant`, and its Standard slot is transparent so the base body is the only visible model when no evolution is active.
- All six evolved forms continue to use their existing geometry and the matching Spectral, Royal or Corrupted texture atlas.

The generator now writes the controller and transparent-texture references back into the client entity definitions, preventing a future regeneration from restoring the duplicate-body setup. A regression test checks controller wiring and the transparent asset. Android Minecraft rendering and progression behavior still require an in-game test.
