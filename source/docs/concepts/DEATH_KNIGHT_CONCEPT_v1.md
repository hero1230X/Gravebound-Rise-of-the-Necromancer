# Death Knight — New Visual Concept Brief v1

**Status:** Concept proposal for review. Not approved geometry.  
**Entity:** `gravebound:death_knight`  
**Retained gameplay role:** Grimemore frontline executioner / Warrior.  
**Signature:** Reaping Strike.  
**Visual foundation:** `GRAVEBOUND_VISUAL_DESIGN_BIBLE_v1.md`

## Design goal

Create a new, unmistakable humanoid executioner-knight for Gravebound. The Death Knight should feel like a veteran champion raised and bound by a necromancer: disciplined, deliberate, heavily armoured, and dangerous. It must not resemble a generic skeleton, a mounted knight, a wolf/dog-like creature, or a recoloured vanilla mob.

Its threat should come first from posture, armour construction, weapon silhouette, and controlled supernatural details. Bone is optional and, if used, should be a small relic or trim rather than the main body material.

## Proposed silhouette

- Tall, upright humanoid proportions with a grounded, heavy stance.
- Strong shoulder line and armoured forearms, balanced by a narrower waist so it does not become a rectangular walking block.
- A sealed, angular executioner helm with a narrow recessed visor; no exposed dog-like muzzle, horse skull, or oversized bare skull.
- One deliberate asymmetric shoulder plate or mantle feature to make the silhouette identifiable from the side and rear.
- A long split tabard or burial mantle that adds movement without hiding the legs or weapon.
- A two-handed execution greatblade with a broad, forward-weighted blade profile. It must be visually distinct from the Soul Reaver's hooked scythe and the Grave Knight's heavy cleaver.

## Material and colour proposal

| Surface | Treatment |
|---|---|
| Main armour | Blackened steel with controlled edge wear |
| Secondary plates | Forgotten silver / tarnished iron |
| Underlayer | Void-purple or near-black flexible material |
| Cloth | Deep wine or muted royal-purple split tabard |
| Visor and seams | Very restrained dark-violet soul light |
| Weapon | Blackened iron blade with selective amethyst channels |
| Rare ornament | Small ancient-bone or bronze seal; never bone-plated from head to toe |

The base form should not glow continuously. The weapon and armour should remain readable when all particles are disabled.

## Face and focal point

The helm is fully sealed or heavily shadowed. A narrow violet eye slit provides the main face focal point. A small recessed soul seal may sit at the sternum or belt line, but it should read as a contained relic rather than a large exposed glowing chest cavity.

## Rank progression

The four physical ranks preserve the same recognisable Death Knight identity:

- **Standard:** Functional but incomplete executioner armour; one shoulder more heavily protected; restrained cloth and a plainly forged blade.
- **Elite:** Better-fitted plates, reinforced forearms, a more deliberate helm and improved weapon finish.
- **Champion:** A distinctive helm crest or rear mantle structure, engraved armour seams, and a focused magical accent along the weapon.
- **Legendary:** Prestigious craftsmanship, a more authoritative silhouette, selective royal-purple detailing, and a subtle spectral afterimage during movement or Reaping Strike.

Rank changes should add construction and craftsmanship, not simply increase the model's scale or attach more spikes.

## Personal evolution direction

These are visual themes, not final geometry instructions:

- **Spectral:** Parts of the blade and mantle become partially incorporeal; pale lavender soul trails appear only during movement or attacks.
- **Royal:** More ceremonial authority—refined plate edges, a controlled crown-like helm treatment, and richer purple fabric. Avoid turning it into the Crypt King.
- **Corrupted:** Asymmetric armour deformation, darkened metal, wine-red fractures, and unstable violet-black energy. Keep the form readable rather than covering it with random spikes.

Ascendant and Exalted should deepen the chosen evolution language while preserving the base Death Knight silhouette.

## Animation identity

The Death Knight is heavy and deliberate, not slow or clumsy:

- Idle: controlled breathing, slight weapon weight shifts, cloth settling.
- Walk: grounded armoured gait with believable shoulder and weapon counterbalance.
- Run: a committed forward advance with the blade safely carried; not a sped-up walk loop.
- Reaping Strike: readable anticipation, a strong two-handed sweep, a short impact hold, then a deliberate recovery.
- Hurt: compact armour reaction without detached or intersecting plates.
- Death: a heavy collapse or a brief contained soul-release, chosen after testing against the final rig.

Champion and Legendary forms may add a brief attack flourish, but the combat read must remain clear in third-person gameplay.

## Rig and locator requirements

The final rig must be authored for the model, not inherited from an earlier mesh. Expected functional anchors include:
- Left- and right-hand grip references.
- Weapon attachment / alignment reference.
- Blade impact or spell-effect reference.
- Optional sternum/soul-seal effect reference.
- Feet/grounding references only where required by animation or effects.

Every locator must have a valid parent bone, offset, and explicit rotation. Weapon alignment must be checked in idle, walk, run, attack, and hurt poses. The weapon must remain correctly held through the complete Reaping Strike—not merely look correct in the static idle pose.

## Technical target

- Default texture atlas: 128×128.
- Complexity: Advanced / Elite humanoid rig.
- Separate animated bones only where armour, weapon, mantle, or body parts need independent motion.
- Preserve the existing entity identifier, combat role, rank values, doctrine compatibility, personal evolution state, summoning, ownership, and Reaping Strike gameplay.
- Geometry, animation, texture, client entity, and render-controller references must be validated as one complete visual unit.

## Approval gate

This brief defines a proposed visual direction only. Before geometry begins, review:
1. Humanoid executioner silhouette and sealed helm.
2. Two-handed execution greatblade as the signature weapon.
3. Blackened steel / wine-purple materials with restrained violet magic.
4. Rank and Spectral / Royal / Corrupted progression.

No old Death Knight geometry is to be restored, adapted, or used as a hidden base.