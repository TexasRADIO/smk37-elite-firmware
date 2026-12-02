# BB–37 Build 859: outgoing MIDI follow-up

Review of the 858 candidate found two further ways output state could outrun delivery.

* A Band Program Change advanced `midi_pc_seen` before the queue accepted the packet. Under a full output queue, the next poll therefore never retried it. `board/midi_output.inc` now advances the sequence only after the active route accepts the message. The off route keeps its prior no-send behavior.
* Switching USB/TRS routing cleared held-note ownership after attempting All Notes Off, even if the old route's queue was full. `board/main.c` now defers the route switch and note-state reset until all affected channels accept All Notes Off. Partial acceptance can repeat that idempotent command on retry; it cannot start new notes on the new route during the wait.

The 858 note-on/off fix remains. A single interrupt lock checks active-route capacity and publishes each packet, including MIDI clock competition from the audio interrupt. TRS reservation now uses the actual packet length: two bytes for Program Change and three for note/control messages. A TRS-only route does not depend on USB queue space.

The retained MIDI host fixture tests a full USB queue, a full TRS queue, deferred note-on, deferred note-off and a Program Change retry. All three model packages passed factory-only verification, and the recorded runtime source hashes match. Elite application use is 541,048/573,440 bytes, leaving 32,392 bytes; Pro uses 528,148 bytes and MKE uses 528,116 bytes. The complete retained host suite and package checks are recorded in the Build 859 handover. Route-switch timing and actual USB/TRS byte delivery still require a powered Elite. These changes do not alter synthesis, patch storage, factory content or the 727 layer.
