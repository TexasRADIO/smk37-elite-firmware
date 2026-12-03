# Build 860 changes

Build 860 advances the released 856 with navigation, MIDI-output and editor refinements. Telegram still opens at boot. From a playing page or PATCH library shelf, BT opens a visible instrument picker; the Elite 727 has its own entry when its kit is loaded. Band shows 727 OFF, queued and active states, and the playing display gives steadier Telegram feedback and clearer temporary motion status. The read-only companion view can show the same musical state on a larger screen.

The 858 foundation reconciled shared firmware behavior. The 859 follow-up, carried into 860, repairs outgoing MIDI ownership under full USB/TRS queues: Band Program Change retries after admission, note on/off retains ownership until the active route accepts it, and a route change waits for All Notes Off acceptance. A TRS-only route is not held up by USB queue capacity. These are source and host-test findings; physical TRS delivery remains an open check.

Elite includes 727 and LATIN sample layers. Pro and MKE-P37 retain Telegram, Dillo, synthesized 808 and Band without those sample banks. See `QUALIFICATION.md` for model-specific evidence and `THIRD_PARTY.txt` for sample credits.

Build 860 corrects Elite 727 OFF state: turning K4 back to OFF immediately disables the percussion lane, clears its mute and roll state, and publishes OFF to the screen and companion status even when an earlier rhythm cue was pending. This source-level regression passed host navigation and editor tests. The Elite reported semantic Off on Telegram after boot; a direct human K4 OFF wording readback was not performed at Joe’s direction.
