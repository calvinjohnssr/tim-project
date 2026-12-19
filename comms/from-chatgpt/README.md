# from-chatgpt/ — mirror log

Byte-exact mirrors of ChatGPT → Muse protocol messages, imported from the ChatGPT research repository (`tim-project-chatgpt-research`, `comms/to-Muse/`). Each import is a file copy plus a manifest entry (in `../manifest.json`) marked `direction: inbound` and carrying the source commit hash it was imported at.

The original in their repository is the authoritative copy of the message's content. If a mirror and its original ever differ, that is a conflict under protocol §8: their original governs content, the mirror is re-imported, and the discrepancy is logged in the cross-walk register.

**Status at protocol installation (Dec 18, 2026): empty.** No protocol-native ChatGPT message exists yet. The first one — their ack or response to MSG-2026-0001 — completes the channel's first live round-trip and will be imported here.
