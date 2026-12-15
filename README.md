# Approved Legion Asset Collection — staging snapshot

This folder contains real, reusable source files copied from the repository's existing release blobs. It is a **partial source collection, not yet a complete installable add-on**.

## Included actual assets

- Standard, Advanced and Elite Bone Guard sword/shield attachable definitions (six JSON files).
- Dread Bastion Champion preview entity definition.
- Dread Bastion maul and Bulwark Shield geometry assets.
- Dread Bastion presentation animation and animation controller (Pass 06).
- Dread Bastion Warding Veil particle definition (Pass 08).

## Explicit exclusions / missing source assets

This snapshot does not pretend to contain complete body models or a ready-to-import pack. The current Git tree does not expose the latest Standard, Advanced, Elite, Dread Bastion and Dread Executioner body geometry/texture files as individually reusable source assets in the relevant progression release folders. The Bone Guard attachable definitions alone do not supply their referenced geometry. The Dread Executioner Champion body is frozen, but its current halberd presentation is still under correction; its attack animations have not been authored. No Executioner attack animations are included.

## Animation scope

The Dread Bastion presentation animation/controller are included. No Dread Executioner animation files are included in this collection. The Executioner remains pending weapon visual acceptance before animation work.

## Verification status

Files are copied by Git blob identity from their existing repository release assets; this does not constitute a new Bedrock pack build, dependency integration, Blockbench import, or Minecraft runtime test. Do not import this folder as an add-on. A complete consolidated add-on still requires the authoritative latest progression source package and the missing body geometry/texture assets to be assembled and audited together.
