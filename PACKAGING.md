# Build 860 source and submission provenance

Firmware source base is commit `d823135afad417d6483a1a27726f32069bbd0e16` on `loudoun-hq/bb37-857-refinement`, plus five uncommitted 860 corrections in `board/editor_protocol.inc`, `board/panel101.inc`, `board/view_band.inc`, `tools/test_editor_protocol.c` and `tools/test_navigation.c`. The release-only installer and metadata changes are further packaging edits. The public source branch must receive a reviewed commit before a corresponding-source tag or public release. The current `RELEASE.json` records a draft, not a public source pin.

The bundled `Source.zip` includes `LICENSE`, `THIRD_PARTY.txt`, exact 860 installer policy and embedded assets. `node_modules` and generated `compiled` output are excluded. The offline `Customer/Install.html` and `Return.html` contain the compiled installer. The three FWSC packages carry exact model identities. Elite-only sample assets are credited in `THIRD_PARTY.txt` and `Percussion/ATTRIBUTION.txt`.
