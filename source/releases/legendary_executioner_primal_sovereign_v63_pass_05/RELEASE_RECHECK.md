# Pass 05 release recheck — 2026-12-18

The installable MCADDON and its standalone BP/RP MCPACK files were independently reopened and CRC-tested. Both pack manifests are version 1.0.4 and the BP dependency exactly matches the RP UUID/version. Entity and attachable item identifiers resolve. The copied 49-bone host rig, 57-bone attachable rig, rightItem anchor, host blade locators, animation aliases, particle aliases and locator references all pass static closure checks.

The original source archive accidentally included stale Pass 04 audit and binary files alongside Pass 05. Those stale entries have been removed from this cleaned source ZIP. The installable Pass 05 MCADDON and standalone Pass 05 MCPACK files were not modified by this cleanup.

24 grouped static release-integrity checks passed; 0 failed. See PASS_05_STATIC_AUDIT.json and SHA256_MANIFEST.json.

Minecraft Bedrock runtime, Blockbench GUI import, actual reveal playback, weapon follow-through, particle rendering/placement, clipping, Content Log and Android performance remain unverified. Static checks do not establish visual or runtime correctness.
