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


## Exact Pass 05 package checksums
- MCADDON: `efdc776556a97903cf57b666cb574475eace9bfeea5085b63f78d64c82a5af46`
- Behavior Pack MCPACK: `068f7ca7e2107819785080cf9211fb91cd93e8d21db69b413741d599ff93004b`
- Resource Pack MCPACK: `5b70c2e84289fb803fae2f08cfa14d83b9cc38d4e60526b912a4729711a126e4`
- Complete editable source ZIP: `5710722e257188c96a2241d7178945b5a2316177afd6c49126e6237e13721438`
