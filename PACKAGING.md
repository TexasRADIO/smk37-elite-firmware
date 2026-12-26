# Build 874 source and packaging

The packages are built from `b9d06a4b40d83d398c97fd928f3d280569467e20`, the `firmware_source_commit` in `RELEASE.json`. The release tag points to a later commit that changes only documents and installer files.

The source archive includes `LICENSE`, `THIRD_PARTY.txt`, exact 874 installer policy and embedded assets. `node_modules` and generated `compiled` output are excluded. The offline `Install.html` and `Return.html` contain the compiled installer, with separate rendered controls checked in Chrome. The three FWSC packages carry exact model identities. Elite-only sample assets are credited in `THIRD_PARTY.txt` and `Percussion/ATTRIBUTION.txt`.
