# Pass 05 static audit

- R12 Bastion body: 29 bones / 401 visible cubes; stripping only locator maps reproduces the approved v1.1 host geometry.
- Approved body atlas and equipment atlas are byte-identical to the baseline.
- Maul: 28 cubes preserved; all origins and existing pivots rebased by [7.55,11.25,-2.72]; inverse translation restores exact original cube data.
- Shield: 27 cubes preserved; all origins and existing pivots rebased by [-7.55,11.25,-2.72]; inverse translation restores exact original cube data.
- Each Bastion attachable: 30 bones (mesh-first + copied 29-bone host hierarchy); host cubes stripped, locators retained, parent refs resolve, graph acyclic.
- Six Bone Guard attachables have enchanted aliases mapped to default resources.
- Knockback resistance removed; intended physics, health, collision, persistence and equipment remain.
- Particle variables corrected to documented underscore identifiers.
- BP/RP versions [1,0,3], dependency aligned.
- 57 JSON documents parsed; 100 assertions passed, 0 failed.
- Final outer MCADDON and nested MCPACK CRC/JSON checks passed; source ZIP CRC passed.

No Blockbench application import or Minecraft runtime test was performed.
