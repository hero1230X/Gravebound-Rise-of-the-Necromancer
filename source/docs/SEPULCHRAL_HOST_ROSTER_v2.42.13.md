# Gravebound v2.42.13 — The Sepulchral Host

## Release scope

This wave adds four specialist undead to the existing 20-unit roster. It does not replace or rename any existing entity identifiers. Each new species has its own base rig, four rank meshes (standard, elite, champion, legendary), seven evolution meshes (standard plus spectral, royal and corrupted ascendant/exalted forms), four dedicated material atlases, and an idle / movement / attack / hurt animation set.

## Soul Reaver — mounted executioner

**Battlefield role:** skirmisher / wounded-target hunter  
**Summoning cost:** 165 mana; 8 warrior, 6 beast, 4 ancient and 2 void souls  
**Unlock:** rank 3, ritual tier 3

A single composite entity: a hunched reaper rider on a barded spectral steed. The horse is narrow and skeletal, with a long skull, cold soul-eyes and a torn mane. The rider carries a hooked crescent scythe and a chained soul reliquary rather than a lance or shield. It is intended to seek out already-wounded enemies, make a high-impact strike, and recover some vitality through regeneration. It is not a vanilla horse mount with a separate rider entity.

## Crypt Chariot — mobile siege platform

**Battlefield role:** artillery / area disruption  
**Summoning cost:** 210 mana; 9 warrior, 8 ancient, 7 beast and 2 refined souls  
**Unlock:** rank 4, ritual tier 4

A single composite siege entity: two articulated spectral draft steeds pull a coffin-armoured carriage with large spoked wheels, a masked driver, rear war-banner and a mounted necrotic ballista. Its broad collision profile reflects the physical size of the platform. Its scripted pulse disrupts clusters with damage, slowness and weakness; its native ranged shooter provides an additional attack channel. The chariot is deliberately not assembled from separately summoned horses and a carriage, avoiding independent ownership/follow states.

## Plague Hierophant — contagion priest

**Battlefield role:** hexer / area debuffer  
**Summoning cost:** 175 mana; 10 arcane, 4 void and 3 ancient souls  
**Unlock:** rank 3, ritual tier 3

A tall asymmetric plague-cult priest in layered, stained ceremonial robes. The long beaked mask, twin clapper bells, hanging censer, satchel of reagents and forked plague-standard distinguish it from a conventional staff mage. Its pulse spreads poison, weakness and slowness across a group rather than competing with direct-damage casters.

## Archlich — sovereign archmage

**Battlefield role:** flying hexer / elite magical commander  
**Summoning cost:** 290 mana; 15 arcane, 5 sovereign, 8 void and 7 ancient souls  
**Unlock:** rank 5, ritual tier 4

A floating four-armed ruler-mage with layered separated robes, an exposed soul-core, high crown, broken halo, orbiting soul crystals and an authority staff. Its upper hands wield the staff while the lower pair conduct its sigils. It uses the legion flyer registry, ranged attack behavior and a high-tier void pulse that damages and controls enemies while granting nearby allies resistance.

## Shared implementation contract

- Every entity has a matching BP and RP identifier and remains ownable through the existing Gravebound ownership contract.
- Follow-owner command integration is inherited from the existing supported component/event pattern.
- New geometry aliases, texture aliases, animation IDs and animated bone references are validated against the actual source files.
- Species are registered with summoning, soul classification, combat role and formation dimensions.
- The Archlich is registered as a legion flyer. The Chariot is sized for its broad composite silhouette.
- Existing unit IDs and prior source paths are preserved.

## Validation boundary

The release's model preview is rendered from the actual Bedrock geometry JSON and the new PNG material atlases. It is a static geometry preview, not a Minecraft client screenshot. Static source, JSON, image, animation-reference, test and package checks do not prove in-game movement, attack timing, rider/chariot animation, actual particle appearance or mobile rendering. Those require importing both packs and testing the checklist on the target Android Bedrock version.
