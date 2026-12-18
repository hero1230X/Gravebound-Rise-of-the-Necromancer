# Primal Sovereign v63 — Pass 05

**Status: static validation passed; Minecraft runtime not tested.**

Pass 05 follows the user's runtime rejection of Pass 04. It preserves the approved v60 B body and v63 Greatblade and corrects the animation/effect presentation.

## Forensic findings
- The separate Greatblade attachment architecture is the proven copied-host-skeleton / parented-item-bone pattern from user-confirmed Test 02–04. Keep the mesh root parented to rightItem at [7.7, 18.3, -3.4].
- Pass 04's body animation only moved the right upper arm by 2.2° and the right hand by 0.7°. Its weapon-specific animation scaled only the soul-channel bone by 7.5%. This was not a meaningful whole-weapon presentation animation.
- Particle output was too restrained and blade particles depended on attachable locators. Pass 05 drives blade effects from three host-entity locators on rightItem.

## Changes
- 2.4-second Sovereign Reveal, then a 5.2-second weighted presence loop.
- The reveal animates the host right shoulder/upper-arm/forearm/hand chain, so the separate Greatblade follows the animated host hand.
- Stronger Greatblade soul-channel pulse.
- Three host rightItem locators: guard spark, soulflow, tip wake.
- Blade particles moved to the host client entity/controller; new 64×64 tapered violet/cyan blade-wisp sprite.
- Particle readability increased while keeping the maximum steady-emitter budget at 27.

## Preserved
- Body: 49 bones / 262 cubes.
- Greatblade: 8 mesh bones / 762 cubes.
- Both original body and weapon textures are byte-identical to the selected source.
- All visible body and weapon cube data, pivots, UVs and the right-hand-only carry remain unchanged. Only three non-rendering locator metadata entries were added to the host rightItem bone.
- No two-handed pose is forced.

## Preview
`/summon gravebound:primal_sovereign_legendary_preview ~ ~ ~`

## Verification boundary
An independent release-integrity recheck passed 24 grouped checks with 0 failures. See PASS_05_STATIC_AUDIT.json for the exact check list. This includes the entity/item/attachable/geometry/render-controller chain, copied skeleton fields, anchor rebasing, parent graph, animation targets, idle loop seam, reveal-to-idle continuity, particle aliases/locators, source texture identity, BP→RP dependency, nested archive CRC and SHA-256.

Not tested: Blockbench GUI import, Minecraft Bedrock playback, actual Greatblade follow-through, particle appearance, clipping/culling, Content Log or Android performance. Do not call Pass 05 runtime-approved until the exact package is imported and reviewed in Bedrock.


## Release recheck
The source ZIP was cleaned to remove stale Pass 04 archives and audit files. An independent release-integrity recheck passed 24 grouped static checks with 0 failures. Minecraft runtime and Blockbench GUI import remain untested.
