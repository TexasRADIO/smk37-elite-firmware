# Build 874 changes

**Newer keyboards**

- Works with the newer flash chip (UC25HQ80) reported in SMK-37s sold since late 2026. On those keyboards Build 872 plays, but shows STORAGE UNAVAILABLE instead of saving, and refuses the next normal update. If your keyboard saves sounds, it has an earlier chip, and nothing changes from 872.

The rest came with Build 872.

**Saving**

- A power cut in the middle of a save no longer stops later saves. In Build 860, a cut at the wrong moment could leave the keyboard refusing every save after it.
- Undo the last save. In SOUNDS or PHRASES press SEQ REC, then hold GLOBE and press <. The library returns to the save before it; the sound you are playing stays. Do the same again to bring the last save back.

**Changing firmware**

- A normal update can now replace BB-37 with other SMK-37 firmware that carries its own loader. Build 860 took only its own and M-VAVE's. FM-1 packages are still refused.

**Screen and controls**

- Message cards on the Telegram home page stay up long enough to read, and the GLOBE help card appears when you hold the button.
- The home page's SOUND and BANK knobs, and K7 and K8 on Band, no longer open the wrong card. ARP held with a key shows its whole card.
- On the Elite 727's page, PARA mutes the 727. It used to mute the 808.

The sounds, drums and MIDI are as in Build 860. Elite includes the 727 and LATIN sample layers; Pro and MKE-P37 do not. See `QUALIFICATION.md` for what was checked and `THIRD_PARTY.txt` for sample credits.
