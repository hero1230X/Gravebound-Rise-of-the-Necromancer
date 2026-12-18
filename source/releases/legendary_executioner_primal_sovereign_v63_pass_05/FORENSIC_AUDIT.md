# Pass 04 forensic audit and Pass 05 correction

## User-observed failure
Pass 04 was imported into Minecraft. The user reported that the Greatblade remained idle, body movement was not substantially visible, only a faint intermittent sphere/pulse near the leg was noticed, and effects looked glitchy/unrefined. Pass 04 is rejected as a visual presentation result.

## Root causes established from source
1. **The attachable architecture was not the problem to redesign.** Pass 04 has the exact copied 49-bone host skeleton, Greatblade mesh root parented to rightItem, the frozen [7.7,18.3,-3.4] anchor, and exact anchor-relative cube/pivot rebasing. This matches the user-confirmed Test 02–04 architecture. Preserve it.
2. **The authored motion was too weak.** The body idle's right upper arm peaked at 2.2° and right hand at 0.7°. The Greatblade-specific animation only scaled blade_soul_channel by 7.5%; it did not produce a visible whole-weapon flourish.
3. **The body had only one subtle idle loop.** It lacked a one-shot reveal/presentation sequence. Counting 21 animated bones did not establish visible motion.
4. **Particle quantity and size were not sufficient evidence of readability.** The old steady-emitter cap was 21, but the user's result showed that this budget produced effects too faint/sparse. The source alone cannot prove which exact particle produced the reported leg pulse.
5. **Blade particles relied on attachable locators.** Pass 05 moves their emission to three locators on the host entity's rightItem bone, which follows the same hand transform as the attached weapon.

## Pass 05 correction
- One-shot 2.4-second reveal, driving the right shoulder, upper arm, forearm and hand together.
- 5.2-second weighted presence loop after reveal.
- Stronger soul-channel pulse.
- Three metadata-only rightItem locators: guard spark, soulflow and tip wake.
- Blade particle emission moved to the host entity/controller, with a new 64×64 tapered violet/cyan sprite.
- Steady particle budget remains bounded at 27.
- Body and weapon visible cube data, pivots, UVs and original textures are preserved; no two-handed grip is introduced.

## Verification
40 static checks passed, 0 failed. Exact chain, skeleton, anchors, coordinate rebasing, animation target references, loop seam, intro-to-idle continuity, particle aliases/locators, base texture identity, pack dependency, nested archive CRC and SHA-256 were checked.

## Not established
No Blockbench GUI import or Minecraft Bedrock runtime was available in this work cycle. Reveal playback, actual weapon follow-through, particle renderer behavior, hand/clipping clearance, Content Log and Android performance are unverified. Pass 05 remains a static-pass candidate until the user tests the exact package.
