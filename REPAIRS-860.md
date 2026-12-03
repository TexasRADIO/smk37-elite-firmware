# Build 860: Elite 727 OFF state

The 859 Elite played the selected 727 rhythm, but after K4 returned the Band row to OFF, companion status still reported Muted. The lane retained `enabled` and set `muted`, so the label reflected actual internal state rather than a presentation typo. Build 860 sets `enabled = 0`, clears `muted` and rhythm-entry/roll state immediately, and makes screen and protocol state prioritize disabled before a pending cue. Host navigation and editor assertions cover the transition. Fresh physical 860 verification is pending.
