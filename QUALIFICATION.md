# Build 860 qualification · local draft · 3 December 2026

Build 860 corrects the Elite 727 OFF state after K4 turns back past the first rhythm. The source, installer and packages have host checks. The exact Elite installed 860 and independently reported `SMK-37 Elite_3737860`. Both dense 727 clock runs and the eight-stage USB MIDI input check passed. This evidence is specific to the physical Elite. the successful 859 physical report remains historical evidence for the previous candidate and is not carried forward as a 860 pass.

| Model | Package identity | SHA-256 | Host package verification |
| --- | --- | --- | --- |
| Elite | `SMK-37 Elite_3737860` | `1009d07f51170cbd56075aa26e8ea0c7cd9f5594c89698ae1dadbb5612b85712` | Passed |
| Pro | `SMK-37 Pro_3737860` | `5c8f45b1adde5c2617b37b82cae3b77132f19ee17f7a24675ffe8954f0902350` | Passed |
| MKE-P37 | `MKE-P37_3737860` | `af757a80085752ffc7735ac5f954aa13735935f938abcc5d65c0846d1dc04e87` | Passed |

`board/verify.py` passed factory-only verification for all three packages. The source passed factory catalogue and status decoder checks, sanitized Elite navigation and editor protocol checks, and sanitized Pro/MKE navigation. The new Elite host assertions confirm K4 OFF disables the lane, clears mute and rhythm entry, and reports semantic OFF even with a pending cue. The offline installer passed model, digest, Elite content, corruption rejection, return routing and legacy backup validation. In isolated headless desktop Chrome, the rendered Install page exposed Install BB-37 and the rendered Return page exposed the M-VAVE `.fwsc` file selector and Return to M-VAVE firmware control; neither page rendered the other mode’s primary control. A Build 860-specific AddressSanitizer/UndefinedBehaviorSanitizer panel campaign passed 20 fresh seeds × 10,000 gestures on each model (600,000 gestures total); all three model runs visited 17 panel pages.

The Elite’s dense internal-clock 727 run passed in 120.911 seconds across eight activity windows and 120 diagnostic samples. Peak render was 4,422.92 µs, with 1,379.75 µs post-copy margin and 613.33 µs precommit margin. The USB-clock run passed in 121.012 seconds across eight windows and 120 samples. Peak render was 4,602.62 µs, with 1,200.04 µs post-copy margin and 433.58 µs precommit margin. The USB clock delivered all 5,728 of 5,728 pulses at 118 BPM; the clock was restored. Both runs ended stopped with zero audio faults and LCD timeouts. The minimum four-lane window activity was 100% internal and 96.16% USB.

The USB MIDI input check passed eight stages and ended with zero held notes. ARP was set to 0 for the bench and its prior mode 2 restored afterward; the unit finished stopped with fault 0. Raw physical reports are in the adjacent `QA/` folder of this submission handover.

The final human K4 OFF screen wording readback was not performed at Joe’s direction. The source-level K4 OFF regression and a separate physical semantic Off report passed; the visual wording of a direct physical K4 OFF turn is unverified. Analog audio listening and physical TRS delivery were not checked. Physical Pro/MKE-P37 qualification is not established. The 859 record separately proves recovery access on this exact Elite via FADER BANK at power-on, but does not substitute for these 860 checks.
