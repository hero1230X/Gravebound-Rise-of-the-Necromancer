# Dread Executioner Halberd — Pass 09

Status: COORDINATE-SPACE CORRECTION CANDIDATE; NOT RUNTIME-APPROVED.

Pass09 corrects a structural coordinate-frame error in Pass06–08. The weapon mesh was expressed in the Executioner's absolute entity-space coordinates while being used as an attachable/item-local model. Pass08 changed the mesh pivot along Z, but with root rotation only around Z this did not create the intended depth translation.

The frozen rightItem anchor is [1.85, 19.2, -3.72]. Pass09 converts the complete weapon geometry into item-local coordinates by subtracting that anchor from all 66 cube origins, all cube rotation pivots present, and all eight Blood Omen locator offsets. The attachable geometry now uses a single root bone at [0,0,0], with no external parent. Root rotation remains [0,0,-31.09731].

The 66-cube weapon design, dimensions, UVs, per-cube rotations, atlas, blade silhouette, item and attachable identifiers, and separate-asset architecture are preserved. Executioner body geometry and texture are unchanged. BP/RP version and BP dependency are synchronized at 1.0.18.

Static JSON, manifest/dependency, archive CRC, embedded-pack identity and SHA-256 checks pass. Minecraft/Blockbench runtime, face clearance, two-hand contact, particle alignment and Android performance are NOT TESTED. Do not begin attack/flourish animation until user approval.

The source archive retains the historical Pass01 native Blockbench project. It does not claim a native Pass09 .bbmodel; the Pass09 Bedrock geometry JSON is the authoritative editable production geometry.
