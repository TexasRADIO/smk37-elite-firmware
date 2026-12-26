# Build 874 qualification · 26 December 2026

Firmware source: `b9d06a4b40d83d398c97fd928f3d280569467e20`. The firmware differs from Build 872 in one check: saving and updating also accept flash chip `0xB36014` (UC25HQ80).

| Model | Package identity | SHA-256 | Package verification | Run on a keyboard |
| --- | --- | --- | --- | --- |
| Elite | `SMK-37 Elite_3737874` | `fddead4c9d4b6fccde475cb93043f1b5147109861b8ce3c534468871fa648f17` | Passed | No |
| Pro | `SMK-37 Pro_3737874` | `a2428bcdaf9ac288f40df8c181c6ae940818db7e89844afe02fc9b4044dfe161` | Passed | No |
| MKE-P37 | `MKE-P37_3737874` | `82f7b1455b8ce0b189a95da68f1939d94acd08548306e83ad8f5a69106b061fb` | Passed | No |

## On a computer

- In an emulator set to the newer chip, Build 872 showed STORAGE UNAVAILABLE and wrote nothing. Build 874 saved a sound on Elite, Pro and MKE-P37, and the Elite result was the same on both chips.
- The update code accepted the packages of Builds 860 and 872 and refused FM-1 packages, on simulated flash. A save cut off at 328 different points kept the previous library.

## On one physical Elite, with Build 872

- Normal update from 860, two saves, undo, a saved sound after switching off and on, the 727 mute, screen, keys and sound.
- Playback with no audio fault, a restart, and a normal return to 860.

## Not checked

- Any keyboard with the newer chip. We do not have one.
- MIDI notes sent from the keyboard, and TRS MIDI output.
- Pro and MKE-P37 hardware. No other maker's SMK-37 firmware has been tried.
