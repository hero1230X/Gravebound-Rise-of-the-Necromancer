# Gravebound v2.42.3 — conservative entity rendering fallback

## Rendering change
- Replaced the shared render controller’s very long nested Molang expression with a compact selector for default, elite, champion and legendary geometry/texture aliases.
- Doctrine-specific geometry assets remain in the pack but are not selected by this safe fallback controller.
- Intended to eliminate render-controller expression/alias evaluation as a cause of invisible entities; not certified until tested in Minecraft 1.26.66.1.

## Validation limits
- Static JSON, model, texture, animation-reference and package checks are performed.
- Android runtime rendering cannot be simulated in this build environment.
