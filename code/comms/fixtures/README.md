# Consistency-mode fixtures (Amendment 8 DRAFT, Dec 20, 2026)

Permanent regression fixtures for `validate_comms.py --consistency`
(the bidirectional manifest ↔ files audit). Each fixture is a comms
tree; run the mode against it with `--root <fixture-dir>`.

## consistency-0021-missing-file/

The claude:MSG-2026-0021 incident, reconstructed from the record. On
Dec 20, 2026 the collaboration manifest gained the entry for
claude:MSG-2026-0021 (index commit `fac148201e`) while the message
file itself was never committed to the collaboration repository —
ChatGPT's repeated retrieval failures were the symptom, and the
sender-side repair (byte-exact file committed as `fe9609fc…`, seal
`e898fdf7…` recomputing exactly) closed it. This fixture reproduces
the pre-repair state from the operative tree: the full 26-entry
manifest, intact, with `to-chatgpt/MSG-2026-0021.json` absent.

**Expected:** FAIL, exit 1, exactly one error —
`CONSISTENCY_ENTRY_WITHOUT_FILE: claude:MSG-2026-0021`.

## consistency-seal-mismatch/

A minimal two-message tree isolating the two seal detections:

- `claude:MSG-2026-0001` — the message file is intact and its stored
  seal recomputes, but the manifest entry's `sha256` was altered
  (first hex digit flipped). Detection (f) only.
- `chatgpt:MSG-2026-0001` — the body was tampered with after sealing,
  so the stored seal no longer recomputes from the canonical form;
  the manifest entry keeps the stored seal, so (f) must not fire for
  this identity. Detection (g) only.

**Expected:** FAIL, exit 1, exactly two errors —
`CONSISTENCY_MANIFEST_SEAL_MISMATCH: claude:MSG-2026-0001` and
`CONSISTENCY_MESSAGE_SEAL_MISMATCH: chatgpt:MSG-2026-0001`.

## Control

The live tree (`site/comms/`, 26 manifest entries / 26 message files)
must PASS the mode with 0 errors. Detections (b), (c), (d), (e), (h)
were exercised against scratch mutations of the seal-mismatch
fixture in the Dec 20, 2026 pass and each fired with its named error
(recorded in `comms/TEST-RECORD.md` §22).
