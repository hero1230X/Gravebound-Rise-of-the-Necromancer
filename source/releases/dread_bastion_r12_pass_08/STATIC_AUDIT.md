# Pass 08 Static Audit

- Fixed component identifier: minecraft:emitter_lifetime_loop → minecraft:emitter_lifetime_looping.
- Verified against Microsoft Learn particle component reference: https://learn.microsoft.com/en-us/minecraft/creator/reference/content/particlesreference/examples/particlecomponents/emitter_lifetime_looping?view=minecraft-bedrock-stable
- Preserved active_time=1.28, sleep_time=0.0, spawn_rate=22, max_particles=36.
- Preserved entity AABB surface emitter, particle lifetime, motion, billboard, tint gradient, spin, texture and identifier.
- Synchronized BP/RP manifest versions to 1.0.6.
- Static validation: all pack JSON parsed; ZIP CRC passed; no duplicate archive entries.
- Not tested in Minecraft runtime. The Content Log and rendered veil still require user confirmation.
