**BB-37 Telegram 101 · Build 872**

For M-VAVE SMK-37 Elite, SMK-37 Pro and MKE-P37.

[Install in your browser](https://thebigbeat.app/elite/telegram-101/install/) · [Player guide](https://thebigbeat.app/elite/telegram-101/) · [Support](https://github.com/TexasRADIO/smk37-elite-firmware/issues)

**Saving**

- A power cut in the middle of a save no longer stops later saves. In Build 860, a cut at the wrong moment could leave the keyboard refusing every save after it.
- Undo the last save. In SOUNDS or PHRASES press SEQ REC, then hold GLOBE and press <. The library returns to the save before it; the sound you are playing stays. Do the same again to bring the last save back.

**Changing firmware**

- A normal update can now replace BB-37 with other SMK-37 firmware that carries its own loader. Build 860 took only its own and M-VAVE's. FM-1 packages are still refused.

**Screen and controls**

- Message cards on the Telegram home page stay up long enough to read, and the GLOBE help card appears when you hold the button.
- The home page's SOUND and BANK knobs, and K7 and K8 on Band, no longer open the wrong card. ARP held with a key shows its whole card.
- On the Elite 727's page, PARA mutes the 727. It used to mute the 808.

The sounds, drums and MIDI are as in Build 860.

**What was checked.** On one SMK-37 Elite, this build installed over 860, started, and passed hand checks of saving, undo, switching off and on, and the 727 mute. It has not run on a Pro or an MKE-P37. Going back to 860 or to M-VAVE's 016 from this build has been checked only on a computer, not on a keyboard. See `QUALIFICATION.md`.

To install without the website, extract `BB-37-Telegram-101-Build-872.zip` and open `Install.html` in desktop Chrome or Edge with one keyboard connected by USB. Back up your work first.

Customer ZIP SHA-256: `6053d2974e93db72df65568563c15aee761b64ac55a1753655bfd4b25d607c54`.
Firmware source: `8797714574cd14e970760f0abf6913b5b3483415`; the release tag adds only documents and the installer.
