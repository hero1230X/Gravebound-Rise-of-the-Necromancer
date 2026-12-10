# Gravebound v2.42.5

- Fixed invalid Molang references in all 16 client entity definitions: `query.attack_time` is replaced with the entity animation variable `variable.attack_time`.
- Corrected the Behavior Pack startup log version to v2.42.5.
- Bumped Behavior and Resource Pack manifest versions to v2.42.5.
- This specifically addresses the Molang errors reported by the Android Content Log. Spell rendering still requires in-game verification; the supplied log contained no particle-specific errors.
