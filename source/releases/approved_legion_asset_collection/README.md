# Approved Legion Asset Collection — staging snapshot

This folder contains real source assets copied by Git blob identity from existing release files. It is a **partial source collection, not a complete installable add-on**.

## Included assets
- Standard, Advanced and Elite Bone Guard sword/shield attachable definitions (six JSON files).
- Dread Bastion Champion preview entity definition.
- Dread Bastion maul and Bulwark Shield geometry assets.
- Dread Bastion presentation animation and animation controller (Pass 06).
- Dread Bastion Warding Veil particle definition (Pass 08).

## Not yet included
The latest Standard, Advanced, Elite, Dread Bastion and Dread Executioner body geometry/texture assets are not all available as individually tracked source files in the current Git release tree. The six Bone Guard attachable definitions do not include their referenced geometry. The Dread Executioner body is frozen/approved, but the current halberd presentation is still being corrected; no Executioner attack animations have been authored. No Executioner animation is included here.

## Animation scope
Dread Bastion presentation animation/controller are included. Dread Executioner animation is intentionally excluded. Do not proceed to Executioner attack animation until the halberd is visually accepted.

## Verification
The copied assets were verified in the Git tree by path and blob identity. This is not a complete Bedrock pack build, dependency integration, Blockbench import, or Minecraft runtime test. Do not import this folder as an add-on. A complete consolidated add-on still requires the authoritative latest progression source package and missing body geometry/texture assets to be assembled and audited together.
