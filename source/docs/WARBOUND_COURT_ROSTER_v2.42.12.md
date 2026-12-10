# Warbound Court — roster expansion

## First wave implemented in v2.42.12

| Unit | Battlefield office | Signature |
|---|---|---|
| Dread Cavalier | Heavy shock cavalry | Barded spectral destrier; broad shield and soul-lanced charge |
| Grave Lancer | Pursuit / flanking cavalry | Narrower, faster mount; forward lance and pennon |
| Grave Arcanist | Offensive mage | Hooded soul-caster; shulker-bullet soulfire and weakening pulses |
| Soulweaver | Flying support mage | Floating veil-mystic; regeneration, resistance and absorption wards |

Each unit is an independent entity, with a unique model rig and material palette, four physical rank meshes, seven geometry-based personal evolution meshes, a dedicated movement/idle/attack/hurt animation set, its own client definition and its own behavior definition. Existing unit identifiers remain unchanged.

## Second wave reserved for a later release

| Unit | Proposed role | Visual and tactical identity
|---|---|
| Soul Reaver | Elite mounted executioner | Ghostly black charger, scythe-like reaper polearm, soul-harvest marks and fear aura |
| Crypt Chariot | Siege / mobile command platform | Bone-and-iron war cart with spectral draft team, shielded driver and mounted artillery seat |
| Plague Hierophant | Area denial / curse mage | Tall plague mitre, sealed reliquaries, hanging vials, necrotic cloud and clustered weakening hexes |
| Archlich | High-tier arcane commander | Crowned lich with a levitating spell-ring, multi-stage casting, rift control and large but telegraphed area magic |

These second-wave names are design commitments, not implemented entities in this build. They are intentionally not added as empty summon entries.

## Technical guardrails

- Cavalry are one owned Bedrock entity with a composite horse-and-rider geometry rig. This avoids splitting ownership, follow commands, and combat attribution across separate mount and rider entities.
- The Soulweaver uses the same native flying-component pattern already present on existing Gravebound aerial entities.
- The Grave Arcanist reuses a vanilla homing projectile rather than introducing a custom projectile experiment requirement.
- Static geometry, UV, reference, package and script checks do not prove Minecraft's in-client model rendering, AI navigation, projectile launch or animation playback. Those remain Android runtime acceptance checks.
