# BB–37 playing view

A local, read-only semantic view for the Build 857 candidate. It shows the editing instrument, keyboard destination, Telegram sound, clock, temporary motion and Elite percussion state. It is not an LCD mirror. No third-party scripts, network services or sample assets are used.

From the firmware source directory run `python3 -m http.server 8857 --bind 127.0.0.1 --directory companion`, then open `http://127.0.0.1:8857/`. Use a browser with Web MIDI/SysEx support. Choose both ports for the same BB–37 explicitly. The separate FM-1 firmware is not supported by this companion.

`?demo=1` shows visibly labelled example values without a MIDI connection. The only outgoing device message is STATUS (0x75). Polling is four requests/second, with one outstanding request and a one-second timeout. Stale values dim; a cable disconnect stops polling. The firmware limits successful status replies to five/second. This does not make arbitrary hostile MIDI traffic free: hardware timing under concurrent MIDI still needs qualification.

The 44-byte status reply uses the existing editor prefix and a separate status schema version 1. The original 107-byte v0 editor snapshot remains unchanged. New status is additive. Tests: `node tools/test_status.mjs`; the C editor test can export its real reply as a binary fixture for the same decoder.

## Wire schema

| Byte offset | Meaning |
| --- | --- |
| 0–5 | F0 00 22 24 35 05 |
| 6 | 76 (reply to 75) |
| 7–8 | Request sequence, two 7-bit groups, most significant first |
| 9 | Status schema = 1 |
| 10 | Model: 0 Elite, 1 Pro, 2 MKE-P37 |
| 11 | Capabilities: bit 0 = Elite 727 build; bit 1 = kit mounted |
| 12–14 | Panel page; edited instrument (101/303/808/Band/727 = 0…4); keys route (101/303 = 0/1) |
| 15–17 | Clock source (internal/USB); USB state (stopped/waiting/running/lost); conductor running |
| 18–19 | Display tempo in BPM, two 7-bit groups |
| 20–21 | Motion off/armed/recording/looping = 0…3; one-based sound-control ID |
| 22 | 727 unsupported/missing/off/muted/ready/playing/queued/clock-lost = 0…7 |
| 23–24 | Selected Band scene index; selected 727 rhythm index (0 custom, 1…22 factory) |
| 25–40 | Telegram patch name, sixteen printable ASCII bytes, space padded |
| 41–42 | Build number, two 7-bit groups |
| 43 | F7 |

The rhythm label is the selected target while queued, not a second assertion about the currently sounding rhythm. The view labels the sound as **101 sound** even when another instrument page is selected. It does not yet expose a Dillo patch name, active/queued scene pair or all mixer values. Those require a future schema extension.

Editor transactions now detect local changes visible in the v0 snapshot between begin and commit, expire after five seconds when the next editor command arrives, and clear on HELLO. This is optimistic edit ownership, not authentication. A transient local edit that returns to the identical snapshot before another editor request is indistinguishable from no change; fields absent from v0 are not protected by its fingerprint.
