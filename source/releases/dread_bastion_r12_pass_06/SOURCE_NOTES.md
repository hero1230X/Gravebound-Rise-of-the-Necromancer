# Pass 06 source notes

The editable BP/RP source and exact binary release archives are in the delivered Pass 06 source ZIP. This GitHub release folder archives the changed animation JSON, controller JSON, audit, and package checksums.

To rebuild the delivered packages from the source ZIP, extract it and run:

```sh
python tools/validate_pass06.py
python tools/build_package_pass06.py
```

The animation-only transform record is `tools/refine_pass06.py`; it is included in the source ZIP. Do not run it on already-refined files.
