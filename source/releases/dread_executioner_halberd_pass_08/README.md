# Dread Executioner Halberd — Pass 08

Status: POSITION-ONLY REVIEW CANDIDATE; NOT APPROVED.

Pass 08 corrects the weapon's depth placement rather than reshaping its crescent. The entire separate halberd child bone is moved 2.28 model units forward (negative Z) relative to the unchanged right-hand item anchor. The blade mesh, shaft, XY grip line, root rotation, Blood Omen locators, Executioner body geometry/texture, and identifiers are otherwise preserved.

Old mesh pivot: [1.85, 19.2, -3.72]. New mesh pivot: [1.85, 19.2, -6.0]. Root rotation remains [0, 0, -31.09731]. Mesh remains 66 cubes.

Recheck found and corrected an initial package metadata defect: the BP dependency version was 1.0.16 while the RP was 1.0.17. The rebuilt package has BP header/module/dependency and RP header/module all synchronized at 1.0.17.

This is intended to place the weapon in front of the face/body depth plane instead of intersecting the owner's face. It has not been tested in Blockbench or Minecraft; confirm in-game that the weapon clears the face and both hands still appear to grip the shaft.

The native Blockbench project in the source archive remains historical Pass 01. The production Bedrock geometry JSON and texture are authoritative; import the updated geometry JSON for editing.
