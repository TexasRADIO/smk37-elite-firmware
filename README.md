# BB–37 Telegram 101

Telegram 101 puts a 101 lead, Dillo acid bass and an 808 drum machine on the M-VAVE SMK-37 Elite, SMK-37 Pro and MKE-P37.

Build 858 candidate, based on released Build 856. Elite also includes 727 and LATIN percussion. USB MIDI now identifies each supported model by its real name and gives each keyboard a stable unit serial.

[Install in your browser](https://thebigbeat.app/elite/telegram-101/install/) · [Player guide](https://thebigbeat.app/elite/telegram-101/) · [Download](https://github.com/TexasRADIO/smk37-elite-firmware/releases/tag/build-856) · [Support](https://github.com/TexasRADIO/smk37-elite-firmware/issues)

See [BUILDING.txt](BUILDING.txt) for source build instructions and [THIRD_PARTY.txt](THIRD_PARTY.txt) for credits.

[Launch announcement](LAUNCH.md) · [Directory card](fmhub.json)

Build 856 has recorded Elite hardware qualification. This Build 858 candidate has host and package checks; fresh installation, audio timing and physical usability checks are pending. See AUDIT-857.md for the inherited changes and FOUNDATION-858.md for the shared-firmware reconciliation.

The candidate adds consistent BT → pad navigation from library shelves, explicit 727 states, temporary motion labels and a read-only larger playing view in companion/. It preserves Telegram at startup and the existing instrument order.

![Telegram 101 on SMK-37](media/telegram-101-card.png)

Build 858 also preserves outgoing note ownership when USB or TRS output is full, and lets a TRS-only route proceed despite a full USB queue. The accepted packages and host evidence are in the Build 858 handover.
