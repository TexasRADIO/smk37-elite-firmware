#!/usr/bin/env python3
"""Losslessly compact the immutable factory lead bank; user phrases remain 100 steps.

Run once on a freshly generated bank. Refuse unexpected or overlength input.
The source catalogue and its original include hash remain in the manifest.
"""
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def main():
    bank = ROOT / "build/synth-presets/factory_synth_phrases.inc"
    manifest = bank.with_suffix(".json")
    source = bank.read_text()
    data = json.loads(manifest.read_text())
    digest = hashlib.sha256(bank.read_bytes()).hexdigest()
    assert digest == data["include_sha256"], "Bank provenance mismatch"
    old = "static const tg_saved_phrase factory_telegram_phrases[] = {"
    assert source.count(old) == 1, "Expected uncompressed factory bank"
    lead = source.split(old)[1].split("\n};", 1)[0]
    lengths = [int(x) for x in re.findall(r"\.length = (\d+)", lead)]
    assert lengths and len(lengths) == len(data["entries"]["telegram"])
    assert max(lengths) <= 16
    for steps in re.findall(r"\.steps = \{([^}]+)\}", lead):
        assert len(steps.split(",")) <= 16
    new = ("/* Factory phrases fit one pad row; saved/user phrases retain TG_STEPS. */\n"
           "typedef struct { char name[TG_NAME_BYTES]; uint8_t length, steps[16], gate; } tg_factory_phrase;\n"
           "static const tg_factory_phrase factory_telegram_phrases[] = {")
    bank.write_text(source.replace(old, new))
    data["uncompressed_include_sha256"] = digest
    data["storage_transform"] = "tools/compact_factory.py: factory lead steps 100 -> 16; musical data unchanged"
    data["include_sha256"] = hashlib.sha256(bank.read_bytes()).hexdigest()
    manifest.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    band_manifest = ROOT / "build/band-presets/factory_band_presets.json"
    band = json.loads(band_manifest.read_text())
    band["synth_include_sha256"] = data["include_sha256"]
    band["synth_manifest_sha256"] = hashlib.sha256(manifest.read_bytes()).hexdigest()
    band_manifest.write_text(json.dumps(band, indent=2, ensure_ascii=False) + "\n")
    print(f"Preserved {len(lengths)} lead phrases; removed {len(lengths) * 84} zero-padding bytes")


if __name__ == "__main__":
    main()
