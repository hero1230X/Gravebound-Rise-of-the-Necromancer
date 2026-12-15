# Approved Legion Consolidation — source matrix

This is the exact scope of the consolidation workspace. Unrelated similarly named models must not be substituted for approved designs.

| Target | Body model/texture | Equipment | Animation |
|---|---|---|---|
| Bone Guard Standard | Not found in tracked GitHub source tree | Sword/shield attachable definitions staged; referenced equipment geometry not found | Not verified as a self-contained approved animation set |
| Bone Guard Advanced | Not found in tracked GitHub source tree | Sword/shield attachable definitions staged; referenced equipment geometry not found | Not verified as a self-contained approved animation set |
| Bone Guard Elite | Not found in tracked GitHub source tree | Sword/shield attachable definitions staged; referenced equipment geometry not found | Not verified as a self-contained approved animation set |
| Dread Bastion Champion | Authoritative R12 body geometry/texture not found in tracked GitHub source tree | Maul and Bulwark Shield geometry staged | Pass 06 presentation animation/controller and Pass 08 ward veil particle staged |
| Dread Executioner Champion | Frozen body source not yet staged here | Halberd still requires solid rear blade body and face clearance | Excluded; no attack animations have been authored |

## Why similar-looking files were not substituted

The repository contains other crypt_guardian model files, including crypt_guardian_champion_bastion geometry. Inspection showed that file is an 11-bone, 68-cube model, not the approved Dread Bastion R12 body (29 bones, 401 visible cubes). It is therefore deliberately not copied as a replacement. The generic crypt-guardian client entity maps to generic tier geometry and is not the dedicated Dread Bastion preview entity.

## Build gate

A consolidated MCADDON must not be fabricated from attachable definitions with missing referenced geometry or from a similarly named but incorrect body model. The missing authoritative source files listed in CONSOLIDATION_STATUS.json are required before pack integration, dependency wiring, JSON validation, archive/CRC checks and final package creation.
