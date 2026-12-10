# Gravebound UI Style Guide — v2.42.30

## Information architecture
The Grimoire is the single top-level navigation hub. It exposes six beginner-readable categories:
- Getting Started — a guided first-session path.
- Legion — permanent summons, commands, unit progression, registry and temporary reinforcements.
- Soulcraft — reserves, refining, Soul Core crafting, Resonance fusion and mutation history.
- Rituals — altar-bound unique undead, ritual bosses and tier upgrades.
- Character — profile, school mastery, spell codex and Lichdom.
- Handbook — full reference material.

Do not put every individual action on the Grimoire front page. Keep specialist controls inside their domain hub. Preserve a clear Back / Return action in each nested form.

## Cost and irreversible-action disclosure
- Recipe screens show exact inputs, output, current balances and projected remaining balances.
- A resource-consuming action requires a separate explicit confirmation.
- Irreversible Soul Resonance requires a final review naming the selected bearer, archetype, station, rank, ritual tier and full cost.
- Cancellation must not consume resources.
- Refinement profile-save failure must roll back the ingredient transaction and output.
- No confirmation copy may claim success before the underlying action succeeds.

## Mobile usability
Use concise labels, short descriptions and grouped lists. Keep the important requirement/cost information before the confirm action. Do not introduce global JSON UI overrides without a version-matched Bedrock definition and target-client validation. Native ActionFormData remains the compatibility fallback.
