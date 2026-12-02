# BB–37 Build 857: source and firmware audit

2 December 2026 · Duke · Candidate, not a released or physically qualified build

## Result

The Elite application is **540,824 bytes**, leaving **32,616 bytes** in its 573,440-byte slot. Released 856 used 572,424 bytes and left 1,016. The candidate recovers **31,600 bytes net**, preserves the musical catalogues and 100-step user format, improves navigation and display feedback, and fixes two concrete state/bounds defects. Runtime audio sources, clock code, processor configuration and vendor provenance are unchanged.

The reference source is `a7959b7ad8ee9764a809b54c19dd0a7147f57c0e`; the public 856 source snapshot is `96efe8147188ba6889020007438d543fa06a8164`. Rebuilding the reference produced the exact published Elite package SHA-256 `04d7b3f857ab4324f46eded5ad9de6d1cdca2a265f841a86d8c34d8941594c19`. Candidate branch: `loudoun-hq/bb37-857-refinement`. This is SMK/BB–37 857, separate from FM-1 857 and The Big Beat.

## Measured space work

| Elite stage | Application bytes | Change from 856 |
| --- | ---: | ---: |
| Reproduced 856 | 572,424 | — |
| Compact immutable lead bank | 545,272 | −27,152 |
| Also optimise three foreground drawing routines for size | 539,720 | −32,704 |
| Integrated candidate, fixes and status protocol | **540,824** | **−31,600** |

All 329 immutable factory lead phrases fit sixteen steps, but each occupied the full 100-step saved-phrase structure. Their unused zero padding consumed 27,636 bytes. The compact format expands into a zeroed full phrase only at a foreground cue, then uses the existing synchronous pattern-copy path. Decoder cost makes the measured net saving 27,152 bytes. User saves still support 100 steps. Every expanded name, length, gate and all 100 step bytes were compared against the independent retained catalogue under address/undefined-behaviour sanitizers. The 1,136 Dillo phrases and 1,056 Band entries remain present; their musical include content is unchanged.

`draw_instrument_page`, `view_tel_stage` and `view_footer` now favour size using the compiler's existing supported `minsize/noinline` attributes. This saves a further 5,552 application bytes. The audio interrupt routines and DSP optimisation settings were not altered. Physical display responsiveness still needs measurement.

The binary audit covered linked function/data symbols, separate RAM regions, identical constants, build flags, generated banks, recovery assets and source-manifest coverage. `-ffunction-sections`, `-fdata-sections` and linker `--gc-sections` already remove unreachable sections. Removing dormant source text cannot be counted as a firmware saving. Unused picker role tables were removed, with no separate binary-saving claim.

One pair of 44-byte empty-pattern constants was identical. An actual shared-constant build removed the duplicate but **increased** the Elite application by 160 bytes through changed code generation. That experiment was rejected and its build retained as `build/review-elite`; the smaller accepted package is `build/final-elite`. This is why the audit measures linked results rather than counting source lines.

### RAM and remaining avenues

| Elite region | 856 | Candidate | Allocation |
| --- | ---: | ---: | ---: |
| RAM code | 22,752 | 22,752 | 24,576 |
| Data/BSS region | 85,732 | 85,748 | 98,304 |
| Pool | 335,084 | 335,084 | 344,064 |
| Noinit | 96 | 96 | 15,664 |

The candidate adds sixteen bytes to the measured data/BSS region. These regions are not interchangeable; spare linker capacity is not a runtime stack high-water measurement.

The two 115,200-byte frame buffers serve different purposes: current drawing and last-sent pixels for dirty-strip comparison. Deleting one would require a display architecture change and could increase LCD traffic. The 16,384-byte storage scratch and separate 11,865-byte verified library protect transactional save/readback; they are not redundant copies to discard. The 16,384-byte performance ring and effect/percussion pools remain bounded working audio state. Loader/recovery code is intentionally retained. Factory Dillo bodies (57,618 bytes), Band drums (30,448), Band entries (25,344), Dillo names (18,176) and fonts remain possible future compression studies, with decode cost, random access and readability constraints. No catalogue, sound, sample or recovery capability was removed to hit a size target.

## Playing improvements

- Telegram remains the startup voice. BT followed by the existing top-row pad selects 101, 303, 808, Band or Elite 727. Library shelves now use the same two-tap route. A second BT dismisses the selector to its origin; held BT retains assignments.
- Elite keeps 727 visible when the kit is missing, says KIT NOT LOADED and leaves its destination pad inactive. Pro/MKE do not advertise that instrument.
- The Band row separates percussion state from rhythm identity: OFF, MUTED, READY, PLAYING, NEXT BAR and clock-loss waiting. Muting no longer replaces the selected rhythm name with OFF on that row.
- Temporary motion has explicit ARM/REC/LOOP and TEMPORARY labels. Existing capture, cancellation, pattern-following and sound-load clearing semantics are preserved.
- Decorative control-card animation is limited to roughly 8 Hz; deliberate controls still request immediate redraw. This is not a claim that the entire LCD runs at 8 Hz. Existing stable patch/bank names and bounded pitch display are retained.
- The normal footer gives a Start/Continue instruction after USB clock loss. Clock ownership, 500 ms loss policy and refusal to resume from clocks alone are unchanged.

## Defects found and fixed

**Out-of-bounds pad palette.** Home used a seven-bank sound index to access a four-entry colour table. The deterministic panel test found this under sanitizers. The focused regression also fails against the original 856 `pad_feedback.inc`, at bank 4. Home now wraps colour groups consistently with the PATCH shelf. All factory presets are covered, and the 100,000-event Elite/Pro panel runs pass after the fix.

**Stale editor commits.** A transaction could pass its initial revision check, then overwrite a local knob edit made before commit. The adapter now fingerprints the existing snapshot on editor commands, captures ownership at begin and rejects conflicting commits. Five-second transaction leases and HELLO cleanup prevent abandoned transactions from remaining indefinitely busy. PLAY/STOP require the existing handshake. Model-specific validation rejects Elite-only writes on Pro/MKE. This is edit ownership, not security authentication; edits absent from the old snapshot, and changes that return to an identical snapshot before observation, are outside this fingerprint's coverage.

**Incomplete build provenance.** The build manifest omitted directly included editor, artwork and percussion-loader files. These are now hashed. Accepted model packages match every recorded runtime source hash. Vendor source/board pins remain enforced.

## Larger playing view

`companion/` is a local read-only view using the existing SysEx envelope and a separate status schema. Its decoder consumes a 44-byte state reply, including model/capability, edited instrument, key destination, Telegram patch name, clock, motion and percussion state. It does not stream pixels or claim to mirror the LCD. Existing v0 snapshots remain compatible.

The browser makes four requests per second, one pending at a time; successful firmware replies are capped at five/second. At the normal poll rate that is 40 outbound and 176 inbound SysEx bytes/second before USB framing. Panel edits remain local. No notes, controls, transport or firmware commands are sent by this viewer. Connection loss stops polling and dims stale values. A visibly labelled offline preview supports review without pretending to be a device recording.

Desktop browser rendering and a simulated MIDI connection passed, including four status requests in the observed interval, correct clock-loss presentation, no other message type, and no further requests after disconnect. Real C-generated status packets decode in the JavaScript tests. Physical MIDI traffic and other browser/platform combinations remain unqualified.

## Audio and hardware findings

The Dillo source audit distinguishes the underlying X0X engine from our product controls. `bb_dillo_sound` selects soft drive and exposes drive amount; it does not map our level control to the engine's raw VOLUME parameter. The product mixer already applies ramped gains after its drive stage. Therefore upstream advice to move volume after distortion is not a missing BB–37 mixer feature.

A separate six-case host experiment changes the underlying raw engine volume from 100 to 50 and compares that path with equivalent post-drive scaling. With drive off, RMS differences are about 5e−10; with soft drive they are 0.0064–0.0083; with RAT, 0.19–0.24 in the engine's floating output units. This establishes non-equivalence for that experiment, not a loudness judgement or a measured fault in the product knob. RAT is an engine-level comparison, not a new BB–37 control. No DSP modification was adopted. Drive-amount smoothing remains a listening/timing study for the physical machine.

The SMK flash allowlist remains 0xEB6014/0x856014. Storage setup checks the flash and shows STORAGE UNAVAILABLE when unwritable; failed saves remain explicit. The reported new FM-1 UC25HQ80/LCD revisions do not prove a defect on an SMK. No unverified ID, LCD initialisation, USB BSP, processor-voltage or second-core change was imported. Elite stub and loader digests match 856 exactly; package identity, application layout and checksums pass. A new device install still requires exact target identification and the applicable return/recovery check.

## Qualification and limits

Passed: all three model builds and package verifications; catalogue expansion; 18 retained host regression targets covering clock, persistence, Dillo, 808/727, conductor, mixer, USB reconnect and MIDI; standalone panel and motion tests; Elite/Pro navigation; 100,000 random panel events per model with periodic actual display rendering; 10,000 malformed/unknown editor requests per tested model; C-to-JavaScript status decoding; browser preview and simulated connection/disconnect.

The clock suite covers 480,000 edges, 30/110/118/300 BPM, timestamp/generation wrap, loss/reconnect, all six Continue phases and all 16,384 song positions. Extended host rehearsals rendered 5,381,760 frames (122.04 seconds) on internal and simulated USB clocks, with zero rail samples and retained single-808 behaviour. These host rehearsals exercise 101/303/808; 727 has separate host entry/downbeat and engine tests. They are **not** physical two-minute dense-727 timing results.

The retained full 808 panel fixture initially expected the old one-press library Back behaviour. Its six navigation contexts were updated explicitly to check selector entry, buffered-strike suppression and return without changing notes/cues. The adaptation is retained as tools/host-fixture-857.patch. The complete updated suite and the isolated motion test pass. Initial test-harness dependency/include issues were resolved and are not represented as firmware failures.

The parent Studio `pnpm test`/`pnpm run build` commands encountered absent dependencies and failed registry resolution. Direct Node execution passed 39 tests; eight could not load TypeScript. No Studio application code was changed. These checks are not claimed green.

No Elite is currently enumerated on the connected Mac; only the separate FM-1 is visible. No firmware was installed and no release was published in this work. Next: identify the connected Elite, confirm its recovery/return path, install the exact candidate, verify boot/storage/kit, repeat the dense two-minute 727 tests on both clocks with companion polling, then film navigation and display readability. Pro/MKE physical coverage must remain separately labelled.

## Evidence

Detailed reports, source hashes, build metadata, logs and rejected experiments are retained under `build/`. `tools/audit_footprint.py` regenerates the size/symbol report. `tools/run_host_audit.py` records the explicit fixture origin and hashes while compiling candidate runtime files. The handover contains the accepted firmware, companion, source bundle and selected QA evidence. The November report and accepted proposal remain unchanged in the parent research directory; no upstream implementation or additional engine was copied.
