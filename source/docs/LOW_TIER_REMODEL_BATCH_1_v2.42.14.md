# Low-tier remodel batch 1 — superseded / rejected

**Status: Not approved for release.** The current models and preview are retained as source history only. They must not be treated as satisfying the accepted creature directions.

## Findings in the current source
- **Skeletal Thrall:** compact humanoid, built from a generic torso, skull, four limbs and spine details. The current geometry does not yet express the proposed Gravebound Warden identity or include its executioner weapon.
- **Crypt Stalker:** the base geometry has eight leg bones (four bilateral pairs). The builder comment incorrectly calls it six-limbed.
- **Crypt Guardian:** the base geometry is a six-legged shell creature with a ram skull and tail mace. This is not the approved Guardian concept.

## Approved redesign targets

### Crypt Stalker — Ossuary Hunter
A low-profile, elongated six-limbed insectoid crypt predator. Use a small narrow skull (no pig snout), split jaw with needle teeth, backward horns and cyan soul sensors. Give it a long segmented spine and abdomen, distinct rib sections, dark membranes and dorsal blades. The three limb pairs must have different functions and silhouettes: hooked front hunting claws, middle stabilizers and powerful rear jumping limbs. Hide strips and bone plates should support the anatomy, not replace it.

Its evolution forms must change anatomy: spectral limbs and exposed soul channels, an expanded carapace and dorsal crown, and corrupted asymmetric growths.

### Crypt Guardian — Tombbound Colossus
A towering bipedal undead tomb construct, not a quadruped, chest-with-legs or ram beast. Suspend a narrow skull inside an architectural ossuary arch, with a broken crown and chains. Build a huge exposed rib cage around a floating soul heart. Use a segmented spine, stone slabs and two massive articulated arms with oversized articulated hands, plus thick articulated legs and stone feet. An ossuary back-frame, chains and tomb fragments complete the silhouette.

Its evolution forms must change anatomy: floating rib segments and spectral joints, an expanded cathedral-like skeletal crown and reinforced structure, and corrupted core growths and asymmetric mutations.

### Skeletal Thrall — proposed Gravebound Warden
The latest written proposal is an ancient fallen soldier raised by necromancy, with an elongated skull and strong jaw, partial corroded funerary helmet, burial cloth, asymmetrical iron/leather armour, a bronze necromantic seal, one armoured gauntlet, a wrapped skeletal arm and a Grave Cleaver executioner weapon. This concept is still awaiting explicit approval; do not implement its geometry before approval.

## Implementation gate
Replace the first-pass meshes rather than recolouring them. Update the corresponding idle, movement, attack and hurt animation tracks to match each new rig. Build distinct standard, elite, champion and legendary forms, plus seven evolution forms with real anatomical differences. Preserve entity identifiers, Behavior Pack gameplay, rank/doctrine aliases and the existing separate rank/evolution render channels.

A generated geometry preview is not proof of Bedrock rendering. Complete the Android acceptance checklist in a copied world before claiming runtime success.
