# Dread Bastion R12 Presentation Pass 05

Recovery build based on the exact user-supplied Pass 04 MCADDON and approved Full Progression v1.1 source archive. This is not a redesign.

## Corrections
- Restored enchanted material/texture aliases on all six production Bone Guard sword/shield attachables.
- Converted Bastion maul and Great Bulwark Shield to mesh-first copied-host-skeleton attachables. Each carries the exact 29-bone Bastion skeleton; maul parents to rightItem, shield to leftItem.
- Rebased every equipment cube origin and per-cube pivot by Bastion's own exact anchors: rightItem [7.55,11.25,-2.72], leftItem [-7.55,11.25,-2.72].
- Removed full knockback resistance while retaining gravity, collision, health, persistence and equipment.
- Corrected particle Molang variables to documented underscore identifiers.
- BP/RP versions advanced to [1,0,3] with exact dependency synchronization.

## Validation
57 pack JSON files parsed; 100 static assertions passed; 0 failed. R12 body, atlas, and original maul/shield cube data were preserved. Final nested archive CRC/JSON checks passed.

**Static validation only. Not Blockbench application-import verified. Not Minecraft Bedrock runtime verified.** Grip, placement, animation following, particle rendering, knockback response, Content Log and Android performance still require in-game verification.

The complete editable source archive is delivered separately. This repository release record contains the human-readable audit and the text configuration corrections; binary model/texture assets are packaged in the source ZIP because the connected GitHub file-writing interface does not provide a binary release-asset upload operation.


## Exact Pass 05 package checksums
- MCADDON: `efdc776556a97903cf57b666cb574475eace9bfeea5085b63f78d64c82a5af46`
- Behavior Pack MCPACK: `068f7ca7e2107819785080cf9211fb91cd93e8d21db69b413741d599ff93004b`
- Resource Pack MCPACK: `5b70c2e84289fb803fae2f08cfa14d83b9cc38d4e60526b912a4729711a126e4`
- Complete editable source ZIP: `5710722e257188c96a2241d7178945b5a2316177afd6c49126e6237e13721438`


## Archived geometry source files
The Bastion maul and shield geometry sources are stored in this release folder as gzip-compressed JSON blobs (`.geo.json.gz`) to preserve exact binary blob bytes through GitHub's available interface. Restore them with:

```sh
python tools/restore_geometry.py
```

The complete source ZIP remains the easiest full editable handoff and includes the full BP/RP trees and immutable input checkpoints.
