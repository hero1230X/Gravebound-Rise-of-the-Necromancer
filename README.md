# Gravebound: Rise of the Necromancer

A dark-fantasy necromancy RPG add-on for Minecraft Bedrock Edition.

## Start here
- [Project Timeline](PROJECT_TIMELINE.md) — **read first**; chronological work history, active task, all relevant file trails and forward plan.
- [Master Project Record](PROJECT_MASTER_RECORD.md) — full project architecture and technical record.
- [Project Progress Snapshot](PROJECT_PROGRESS_2026-12-15.md) — concise dated summary.
- [Mandatory contributor instructions](AGENTS.md) — preservation, engineering, packaging and verification rules.

## Other project references
- [Build instructions](source/BUILD_INSTRUCTIONS.md)
- [Release gate](source/RELEASE_GATE.md)
- [Failure log and prevention](source/docs/ASSISTANT_FAILURE_LOG_AND_PREVENTION.md)

## Recent workstreams (historical references; not task routing)
- [Dread Executioner Animation Pass 04](source/releases/dread_executioner_animation_pass_04/) — intimidating idle implementation (static validation only).\n- [Dread Executioner Blood Omen Pass 03](source/releases/dread_executioner_blood_omen_pass_03/)
- [Dread Bastion R12 releases](source/releases/)
- [Bone Guard Cult Knight Test 14](source/docs/ELITE_BONE_GUARD_CULT_KNIGHT_TEST_14.md)

## Important
Static validation is not Minecraft runtime verification. See the master record and the relevant release audit for exact status. Binary packages/source ZIPs are not assumed to be GitHub release assets unless explicitly uploaded.


## Latest Dread Executioner attachment repair

Pass 05 replaces the unverified single-root item-slot binding with the user-confirmed copied-host-skeleton / parented-item-bone method. The exact release audit, manifests and checksums are archived at [source/releases/dread_executioner_animation_pass_05](source/releases/dread_executioner_animation_pass_05/). Pass 05 is statically validated; Blockbench import and Minecraft runtime still require user verification.


## Latest Dread Executioner weapon redesign
Pass 06 replaces only the separate halberd mesh/texture with the user-approved extended crescent fantasy design. The release documentation, static audit, manifest version records and checksums are archived at [source/releases/dread_executioner_halberd_pass_06](source/releases/dread_executioner_halberd_pass_06/). Static checks passed; Blockbench import and Minecraft runtime still require user verification. Binary packages and complete editable source ZIP are delivered in the conversation, not uploaded to GitHub.


## Pass 06 review — revision required
User confirms the crescent curve is good and weapon is visible, but reports insufficient blade body/back and face clipping from the weapon being too close to the head. Pass 06 is not visually accepted. The next task is a thick, fully three-dimensional crescent blade with a visible rear face/spine and corrected weapon placement for head clearance and natural two-hand grip. Frozen body remains untouched. No new build has been produced; Pass 06 remains unchanged. See the latest task notes in PROJECT_TIMELINE.md.
