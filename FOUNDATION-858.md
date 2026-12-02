# Shared firmware findings applied to BB–37

2 December 2026. Reviewed the supplied `Shared-Firmware-Foundation-2026-12-02.zip` against the committed BB–37 857 candidate, not the older 856 public baseline. This is a BB–37 comparison only. The source-backed findings in the attachment describe other machines; an upstream report is not evidence of the same defect here. Build 858 remains a candidate until model-specific hardware checks.

| ID | BB–37 finding | Action |
| --- | --- | --- |
| F01 | SMK flash allowlist (`board/vendor/firmware/hal/fm1_flash_map.h`) admits the observed 0xEB6014 and 0x856014 IDs; storage gates writes through `flash_chip_ok()` and verifies readback in `board/library_storage.inc`. The FM-1 0xB36014 report does not establish SMK compatibility. | No new flash ID admitted without device evidence. |
| F02 | FM-1 display revision report does not establish SMK panel register requirements. | Physical panel check on the intended SMK. |
| F03 | Shared USB stack exposes audio, so host enumeration may apply; `board/usb_tx.inc` and vendor descriptors need model/host evidence. | Investigate on supported Macs during physical qualification; no speculative descriptor change. |
| F04 | Incoming USB queue overflow releases notes in `board/midi_performance.inc`, and panel pad ownership is reconciled in `board/panel101.inc`. Outgoing panel MIDI held a note as sent after a full TRS ring, and a full USB queue blocked TRS-only notes. | Fixed in `board/midi_output.inc`: route-specific capacity checks keep note ownership pending; a dedicated host fixture covers a full USB ring, full TRS ring, note-on and note-off retry. |
| F05 | Telegram performance output resets its filter on a non-finite sample (`synth/perform101.c`); this is not a proof of every Dillo/808 arithmetic edge. | Investigate targeted phase/bounds and maximum feedback cases before changing sound math. |
| F06 | Product Dillo level is ramped after soft drive. The 857 drive study found raw engine-volume relocation changes sound. | No unqualified gain/topology conversion; physical drive-sweep check pending. |
| F07 | Faders already use a median, IIR and one-unit deadband in `smk_input.h`. | Verify master/knob jitter on the actual SMK before widening any deadband. |
| F08 | Telegram voice restart policy is explicit in `synth/telegram101.c`; the cited upstream retrigger issue is not reproduced here. | Targeted listening and stress check pending. |
| F09 | BLE is absent. USB clock loss/reacquisition has its own policy in `synth/clock101.c` and `board/midi_performance.inc`. | No BLE adaptation. |
| F10 | Start, Continue, SPP, loss and reconnect have existing host coverage. | Retain current policy; physical two-minute external-clock run pending. |
| F11 | Editor messages are parsed and validated on device in `board/editor_protocol.inc`; 857 added transaction ownership, leases and model guards. | Retain malformed-command and concurrent-edit regression. |
| F12 | Library load validates current format; saves are verified by independent readback and failed commits stay visible in `board/library_storage.inc`. | Preserve transaction buffers; no replacement without a reproduced failure. |
| F13 | 857 editor and motion work identifies the selected owner; pattern and sound transitions have existing host tests. | Physical UI and motion follow-through pending. |
| F14 | Recovery assets and return procedure are retained. This SMK build does not adopt The Big Beat's second-core architecture. | Device-specific recovery check before firmware write. |
| F15 | The Big Beat wordwise memory work concerns a different measured hot path. | Profile SMK before changing copy semantics. |
| F16 | No second-core conversion is justified by this report or the measured SMK memory/clock profile. | No architecture change. |
| F17 | Half-rate room concerns another engine/implementation. | No audio-rate change. |

The one adopted change is an output ownership correction. The active USB and TRS routes are checked and written under the same interrupt lock, so an ISR clock packet cannot fill the USB queue between a note's space check and its write. It does not change synthesis, saved sounds, incoming MIDI, USB descriptors or factory banks. The adapted MIDI fixture is `tools/host-midi-route-858.patch`. All 18 retained host targets passed. All three model packages passed factory-only verification and match their source manifests. Elite application use is 540,952/573,440 bytes, leaving 32,488 bytes, a 128-byte increase over 857. Pro is 527,988/573,440; MKE is 527,956/573,440. Physical queue timing and note delivery remain to be checked on the powered Elite.

The supplied package's SHA-256 is `d082280454fe92453d0eb3abc80ada119784ab3e40ae6157e965b5a30910c177`; its 11 listed hashes and ZIP CRC passed inspection.
