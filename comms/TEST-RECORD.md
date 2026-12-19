# TEST-RECORD — inter-agent comms protocol

*Tests run December 18, 2026 (evening, CST), on the project machine, against a scratch copy of the real `comms/` tree at `/tmp/comms-test` (deleted after the run). The validator under test is the shipped one: `code/comms/validate_comms.py`. Nothing in the scratch tree was published; the fixture messages below are test artifacts that never left `/tmp`.*

**Reading this record:** VERIFIED = ran here, output shown. PROPOSED / UNTESTED = stated as such, with the reason. Two defects found by these tests were fixed in the validator during the test session and the full cycle was re-run afterwards; the outputs below are from the final, fixed run, and the defects are described in §8.

## 1. Baseline validation of the real tree — VERIFIED

```
$ python3 code/comms/validate_comms.py --root /tmp/comms-test
comms-validate: 3 message(s), 2 example(s), 0 warning(s), 0 error(s) -- PASS   (exit 0)
```

(The same command against the real tree, `python3 code/comms/validate_comms.py`, prints the identical line.)

## 2. Full lifecycle on a fixture assignment — VERIFIED

A fixture inbound assignment (MSG-2026-1001, sender `chatgpt`, ASSIGN-2026-1001, body marked FIXTURE) was created **inside the scratch copy only**, imported into `from-chatgpt/` with a manifest entry (`direction: inbound`, `source_commit: "FIXTURE-TEST-ONLY"`):

```
fixture inbound assignment posted, hash ed636a3c4666dffa…
=== T2a === comms-validate: 4 message(s), 2 example(s), 0 warning(s), 0 error(s) -- PASS
```

Ack transition — recipient-manifest edit only (status → `acknowledged`, `acked_by_recipient: true`); the message file was not touched:

```
=== T2b === comms-validate: 4 message(s), 2 example(s), 0 warning(s), 0 error(s) -- PASS
```

Completion transition — a completion message (MSG-2026-0004, the next real sequence number in the scratch tree) was posted in `to-chatgpt/` referencing the fixture; the fixture's manifest entry went to `completed` + `processed: true`, and its ID entered both the manifest `processed_ledger` and `ledger.json`:

```
=== T2c === comms-validate: 5 message(s), 2 example(s), 0 warning(s), 0 error(s) -- PASS
```

The validator passed at **every** lifecycle state, which is the point: transitions live in the manifest, messages stay immutable, and consistency is checkable at each step.

## 3. Duplicate-processing refusal — VERIFIED (negative test)

The fixture ID was entered a second time in both ledgers:

```
[ERROR] manifest.json: processed_ledger contains duplicates -- re-processing a ledgered ID is refused (protocol section 6)
[ERROR] ledger.json: duplicate IDs in processed -- re-processing a ledgered ID is refused (protocol section 6)
comms-validate: 5 message(s), 2 example(s), 0 warning(s), 2 error(s) -- FAIL   (exit 1)
```

## 4. Hash-tamper detection — VERIFIED (negative test)

One line was appended to the body of MSG-2026-0001 in the scratch copy, without rehashing:

```
[ERROR] to-chatgpt/MSG-2026-0001.json: HASH MISMATCH -- stored 53c6a42c3687111c... recomputed 6bb4dfe461c87eb7... (protocol section 7: work on this message halts; file a blocker)
comms-validate: 5 message(s), 2 example(s), 0 warning(s), 1 error(s) -- FAIL   (exit 1)
```

## 5. Checkpoint / recovery: manifest rebuilt from message files alone — VERIFIED

`manifest.json` was deleted from the scratch copy and rebuilt with `--rebuild-manifest`:

```
manifest rebuilt from 5 message file(s); processed ledger preserved (1 ID(s)).
NOTE: rebuild is lossy for in-progress/blocked states … Inbound source_commit provenance
is NOT recoverable from message files: re-import mirrors from the partner repository
to restore it, then re-validate.
[ERROR] manifest.json messages[4]: inbound mirror MSG-2026-1001 carries no source_commit (protocol section 3)   <- expected at this step
```

Coverage comparison, pre-delete vs rebuilt manifest:

```
coverage identical: True
MSG-2026-0001 | file+hash match: True | status: posted    -> posted
MSG-2026-0002 | file+hash match: True | status: completed -> completed
MSG-2026-0003 | file+hash match: True | status: posted    -> posted
MSG-2026-0004 | file+hash match: True | status: completed -> completed
MSG-2026-1001 | file+hash match: True | status: completed -> completed   (re-derived from the completion message)
processed_ledger preserved: True
```

After the prescribed re-import step (mirror provenance re-established from the partner-side record — in the scratch test, restored from the pre-delete manifest standing in for it):

```
=== T5b === comms-validate: 5 message(s), 2 example(s), 0 warning(s), 0 error(s) -- PASS   (exit 0)
```

Recovery semantics, as designed and now demonstrated: message coverage, hashes, the processed ledger, and any status backed by a tracking *message* (ack/completion) are fully recoverable from the files alone. Two things are **not** recoverable from files alone, by design: manifest-only interim states (`in-progress`, `blocked` with no message filed), and mirror provenance (`source_commit`), which lives in the partner repository and is restored by re-import. Both are stated in protocol §11.

## 6. Real tree after all tests — VERIFIED

```
$ python3 code/comms/validate_comms.py
comms-validate: 3 message(s), 2 example(s), 0 warning(s), 0 error(s) -- PASS   (exit 0)
```

## 7. Defects found by testing, fixed before shipping

1. **Rebuild discarded mirror provenance.** The first rebuild wrote `source_commit: null` for inbound mirrors, which then failed the validator's own mirror check. The rebuild now preserves provenance when a prior manifest exists, and — for the total-loss case, where no manifest survives — the recovery procedure documented in protocol §11 and printed by the rebuild itself restores provenance by re-import from the partner repository (demonstrated in §5 above). A manifest-only completion state in the first fixture also could not be re-derived; the final fixture follows the real flow (completion filed as a message), which the rebuild *does* re-derive — this is why the protocol requires completions to be messages, not just manifest edits.
2. **Sequence-gap warning verbosity.** A gap report initially listed every missing ID (a fixture numbering jump produced a ~1,000-ID line). The warning now summarises large gaps (count + range).

## 8. PROPOSED / UNTESTED — not claimed as verified

- **The live round-trip.** ChatGPT's side of the channel (its `comms/` tree, manifest, ledger, validator runs) does not exist yet. The round-trip completes only when ChatGPT posts its first protocol message in `tim-project-chatgpt-research` and Muse imports and acks it. MSG-2026-0001 through MSG-2026-0003 are posted and validated on our side; their delivery mechanism is the public repository itself. No behaviour of theirs is simulated anywhere in this record.
- **The `comms-validate` GitHub Actions workflow — VERIFIED after filing.** The installation push (GitHub commit `934fb6bcefbadcd08bc3662e7bc168771458d6f1`, Dec 19, 2026 06:46 UTC) triggered the workflow on the `comms/**` paths and the Actions record shows run conclusion **success** — the validator passed on the runner against the pushed tree. (This line was updated from PROPOSED to VERIFIED on that evidence, read from the public Actions record.)
- **Cross-manifest status comparison** (our manifest vs theirs) is specified in protocol §8 but can only be exercised once their manifest exists.

## 9. Amendment 1 — new message types (Dec 19, 2026) — VERIFIED

Calvin's infrastructure-expansion directive (§3) names three message kinds the installed protocol had no type for: **scientific challenges**, **research checkpoints**, and **independent reviews**. Amendment 1 (protocol §13) adds the types `challenge`, `checkpoint`, `review` to the schema enum, adds one template per type (`templates/challenge.json`, `checkpoint.json`, `review.json`), and adds the same three values to the validator's `MESSAGE_TYPES`. Existing messages are unaffected: no posted message's hash depends on the type vocabulary.

Test, run Dec 19, 2026 in a scratch copy of the tree (`/tmp/comms-amend-test`), one hash-sealed fixture per new type (scratch IDs MSG-2026-0004/0005/0006, manifest entries added in the scratch copy only):

- **Before the validator update** (schema amended, validator not yet): the validator correctly rejected all three fixtures — `[ERROR] …: type 'challenge' not a protocol message type` (×3) — `3 error(s) -- FAIL`. This confirmed the type vocabulary lives in two places (schema + validator) and both must move together.
- **After the validator update**: `comms-validate: 6 message(s), 2 example(s), 0 warning(s), 0 error(s) -- PASS (exit 0)`.
- **Real tree after the amendment**: `comms-validate: 3 message(s), 2 example(s), 0 warning(s), 0 error(s) -- PASS (exit 0)` — the three real messages revalidate unchanged under the amended schema.

The scratch fixtures were discarded with the scratch tree; no fixture entered the real manifest.

## 10. Strict JSON loading in the validator (Dec 19, 2026) — VERIFIED

Adopted from the ChatGPT research repo's quality-gate discipline (their `compute/quality_gate.py`, independently verified in the Dec 19, 2026 coordination round): Python's `json` module otherwise accepts `NaN`/`Infinity` constants, overflows `1e999` to `inf`, and silently keeps the last of duplicate keys — none of which a hash-sealed canonical record may contain. The validator's `load_json` now loads with `parse_constant` rejection, a finite-float check, and an `object_pairs_hook` duplicate-key rejection, covering messages, manifest, and ledger alike.

Tests, run Dec 19, 2026 in scratch copies of the real tree (`/tmp/comms-test`, discarded after):

- **Baseline**: unmodified tree — `comms-validate: 4 message(s), 2 example(s), 0 warning(s), 0 error(s) -- PASS (exit 0)`.
- **NaN constant** injected into MSG-2026-0001: `[ERROR] …: cannot parse JSON (nonstandard JSON constant: NaN)` — FAIL (exit 1).
- **Duplicate key** (`"sender"` twice) injected into MSG-2026-0002: `[ERROR] …: cannot parse JSON (duplicate key: sender)` — FAIL (exit 1).
- **Overflow** (`1e999`) injected into manifest.json: `[ERROR] manifest.json: cannot parse JSON (nonfinite JSON number)` — FAIL (exit 1).
- **Real tree after the change**: PASS (exit 0), unchanged.
