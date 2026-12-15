# Gravebound v2.42.13 — Android acceptance checklist

Use a copy of the world. Activate both v2.42.13 packs. Keep the v2.42.12 packs available for rollback.

## Import and load

- Confirm both packs import without an import error and the BP dependency resolves to RP v2.42.13.
- Open a test world and check Content Log for missing geometry, texture, animation, particle, component or Molang references.
- Confirm the existing 20 entity types still summon, render, follow and respond to commands as before.

## Soul Reaver

- Summon `gravebound:soul_reaver` using the Grimoire.
- Confirm the rider is visibly seated on the skeletal mount, with its scythe, barding, mantle and reliquary attached.
- Test Follow, Hold, Guard and return-to-owner behavior.
- Confirm it targets hostile mobs, attacks at melee range, selects wounded enemies for its special pulse and does not damage its owner or allied undead.
- Observe horse-leg, tail, mantle and scythe animations while idle, moving, attacking and taking damage.

## Crypt Chariot

- Summon `gravebound:crypt_chariot` and confirm both draft steeds, harness, carriage, wheels, banner, driver and launcher render as one unit.
- Check that the wider collision box does not trap it against doorways or cause it to become stuck in ordinary terrain.
- Test Follow, Hold, Guard and return-to-owner behavior with sufficient clearance.
- Confirm its ranged projectile and area pulse attack hostile targets without hitting its owner or allied undead.
- Watch wheel rotation, eight leg joints, banner and launcher animation while moving and firing.
- Check that it can path through common terrain without clipping its carriage into the ground or nearby blocks.

## Plague Hierophant

- Summon `gravebound:plague_hierophant`; inspect the beaked mask, asymmetric mantle, staff, censer chain, censer, bells and layered robe.
- Confirm ranged attack and area pulse apply intended poison, weakness and slowness to hostiles.
- Check censer / staff animation, particles, range and effect duration.
- Confirm no effects are applied to the owner or allied undead.

## Archlich

- Summon `gravebound:archlich`; check the four arms, crown, broken halo, floating robes and three orbiting crystals.
- Confirm it genuinely hovers and navigates as a flyer rather than walking or sinking into terrain.
- Test ranged attack, area pulse, target selection and nearby ally resistance support.
- Test Follow, Hold and return-to-owner, including over uneven ground and around obstacles.
- Watch crystal, halo, robe and four-arm animations during idle, movement, attack and hurt states.

## Evolution and ranks

- Check standard, elite, champion and legendary appearances for all four.
- Apply all six evolution marks (spectral, royal, corrupted; ascendant and exalted) and confirm each changes to the matching model and texture.
- Save, exit, reload, and confirm ownership, evolution and command state persist.

## Regression and release gate

- Confirm Grimoire, Dossier, Handbook, summon, legion command and admin flows remain usable.
- Confirm other ActionForms, inventory, pause and settings screens are unchanged.
- Test with resource pack disabled in a separate world to confirm no invalid BP dependency behavior.
- Report any invisible model, wrong texture, animation offset, projectile failure, wrong targeting, owner damage, allied damage, follow failure, collision issue, or content-log entry.

Do not mark the release runtime-accepted until every applicable test above has been performed in the retail Android client.
