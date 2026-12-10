# Pre-release security and runtime audit — v2.42.30

## Persistence and reward integrity

- Soul rewards snapshot the complete player profile before mutation. A failed profile write restores the in-memory profile before a retry can be queued.
- Rank advancement messages are emitted only after the profile write succeeds.
- Offline owned-undead kill credits use per-soul monotonic acknowledgement counters committed in the same profile write as the reward. A failed world-queue cleanup cannot pay an already-committed credit twice.
- Exotic encounter discoveries roll back failed profile writes before adding the discovery to the offline retry queue. Offline restoration retains its queue until the profile write succeeds.
- Crypt completion persists its one-way completion flag and recipient list before distributing rewards. Each player reward is committed with a site receipt, then acknowledged in the world ledger. Unclaimed rewards are retried on player spawn; receipts prevent duplicate payment if ledger acknowledgement fails.
- Crypt ledger pruning preserves sites with outstanding reward recipients.

## Bedrock runtime and package integrity

- Geometry locator rotations, animation bone maps, client animation rig references, and supported Molang variant queries are checked by the final preparation and release gates.
- The Skeletal Thrall and Bone Archer active rigs are validated against every geometry selected by their client entities.
- Texture optimization and the hard texture-memory budget remain part of the package pipeline.
- Behavior Pack and Resource Pack versions and their dependency are aligned to 2.42.30.
- GitHub Actions dependencies are pinned to Node 24-compatible releases.

## Verification boundary

Automated validation covers source tests, JavaScript syntax, resource-pack invariants, package/archive integrity, and Mojang Creator Tools validation. It does not prove live Bedrock behavior, Android rendering, touch UI behavior, multiplayer synchronization, or gameplay balance. Those remain the final acceptance tests after the repository and package gates pass.
