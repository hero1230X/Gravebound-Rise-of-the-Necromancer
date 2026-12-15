# Gravebound v2.42.2 — P0 legion response correction

## Changes
- Removed the rank-0 tactical AI early exit so newly summoned units can use baseline target selection.
- Hostile attacks against the owner now create a short-lived focus mark for nearby bound undead.
- Player attacks against hostile entities now create a short-lived owner focus mark for legion assistance.
- Follow command now applies directional steering impulses; recovery teleport is reserved for larger separation.
- Preserved pack UUIDs, identifiers, profile schema, and existing assets.

## Validation limits
- Static source, JSON, archive, geometry and texture-reference checks only.
- Minecraft 1.26.66.1 runtime rendering, interaction, pathfinding and combat tests have not been performed.
- Invisible model symptom remains an open P0 runtime blocker; no claim of rendering fix is made.
