# Build 872 source and packaging

The packages are built from `8797714574cd14e970760f0abf6913b5b3483415`, the `firmware_source_commit` in `RELEASE.json`. The release tag points to a later commit that changes only documents and installer files.

The source archive includes `LICENSE`, `THIRD_PARTY.txt`, exact 872 installer policy and embedded assets. `node_modules` and generated `compiled` output are excluded. The offline `Install.html` and `Return.html` contain the compiled installer, with separate rendered controls checked in Chrome. The three FWSC packages carry exact model identities. Elite-only sample assets are credited in `THIRD_PARTY.txt` and `Percussion/ATTRIBUTION.txt`.
