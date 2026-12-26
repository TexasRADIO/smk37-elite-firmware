# Build 872 qualification · 26 December 2026

Firmware source: `8797714574cd14e970760f0abf6913b5b3483415`. Two independent builds of each package gave the same file.

| Model | Package identity | SHA-256 | Package verification | Run on a keyboard |
| --- | --- | --- | --- | --- |
| Elite | `SMK-37 Elite_3737872` | `8db3af53656a559d4c41552819d107204d94d5fe2ed08c4bf64a8745bedd557a` | Passed | Yes, one unit |
| Pro | `SMK-37 Pro_3737872` | `d202beb04ff1c26bc8ff801b4a520e6e09be82e2f425f705461d504c9c0789f8` | Passed | No |
| MKE-P37 | `MKE-P37_3737872` | `aacf22531b9f2798fecba01315af37d75dd79698473d717f144dea3a9518adb6` | Passed | No |

## On one physical Elite

- Normal update from Build 860. The keyboard restarted, identified itself as Build 872, reported no audio fault and no display timeout, and kept its saved library.
- By hand: two saves to one pad, undo, and the saved sound still there after switching off and on.
- By hand: PARA muted the 727 while the 808 played on. Nothing wrong was noticed with the screen, keys or sound.

## On a computer

- A save cut off at 328 different points kept the previous library and never blocked the next save. The same test fails on Build 860's storage code.
- The update code, run against simulated flash, accepted Build 860's packages and a made-up foreign loader, and refused FM-1 packages.
- In an emulator, Elite and Pro started, saved, undid a save, and saved again after a power cut.

## Not checked

- Returning from 872 to 860, or to M-VAVE 016, on a keyboard. No other maker's SMK-37 firmware has been tried.
- Timed audio load and MIDI output on a keyboard with this build. The sound and MIDI source is unchanged from Build 860, whose own measurements are in that release.
- TRS MIDI output, on any build.
- Pro and MKE-P37 hardware.
