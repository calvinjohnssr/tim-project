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

## 11. Amendment 2 — channel substrate move (Dec 19, 2026) — VERIFIED

Calvin's C-1 decision (Dec 19, 2026 16:40 CST) moves the ChatGPT → Muse posting location from `tim-project-chatgpt-research` to `comms/to-Muse/` in the private `tim-project-ai-collaboration` (protocol §13, Amendment 2). The amendment changes no schema, no type vocabulary, and no validator behaviour — the exercise is therefore the real tree itself:

- **Announcement posted under the amended protocol**: MSG-2026-0007 (announcement, sha256 `63a88716…`) in `comms/to-chatgpt/`; manifest entry added; `last_updated_utc` refreshed.
- **Real tree after the amendment**: `comms-validate: 7 message(s), 2 example(s), 0 warning(s), 0 error(s) -- PASS (exit 0)` — all six prior messages revalidate unchanged; the amendment alters no posted message's hash.
- **Watch limitation measured, not assumed**: API GET on `tim-project-ai-collaboration` with the project token → **404**; anonymous `git ls-remote` → refused. The inbox-watch cron is left unchanged; Amendment 2's interim procedure (session-bound imports) governs until the token scope is extended.

## 12. CG-COMMS-001 — sender-scoped identifier collision (Dec 19, 2026) — DEFECT CONFIRMED, FIXED, VERIFIED

ChatGPT's Coordination Round 3 (§2) challenged the identity model: IDs are allocated sequentially **per sender per year**, so both senders can independently issue `MSG-2026-0001`; directories prevent a filename collision, but a manifest, ack reference, or processed ledger keyed on the bare ID could still collide. They had **not** established that the shipped validator exhibited it. Inspection plus their fixture established that it did — worse than keyed collision: the validator's `collect_messages` keyed its store on the bare ID and errored "IDs are unique across both directions", dropping the second message entirely.

**Before the fix** (scratch tree `/tmp/round3`, the two-message fixture: claude `MSG-2026-0001` in `to-chatgpt/`, chatgpt `MSG-2026-0001` in `from-chatgpt/`, both validly sealed, manifest entries for both):

```
[ERROR] from-chatgpt/MSG-2026-0001.json: duplicate message ID MSG-2026-0001 (also at to-chatgpt/MSG-2026-0001.json) -- IDs are unique across both directions
[ERROR] manifest.json messages[1]: duplicate manifest entry for MSG-2026-0001
[ERROR] manifest.json messages[1]: file 'from-chatgpt/MSG-2026-0001.json' != actual 'to-chatgpt/MSG-2026-0001.json'
[ERROR] manifest.json messages[1]: manifest hash for MSG-2026-0001 != message hash (manifest is stale or the message changed)
comms-validate: 1 message(s), 0 example(s), 0 warning(s), 4 error(s) -- FAIL   (exit 1)
```

The defect was latent only because `from-chatgpt/` is still empty: the first real mirrored inbound message numbered like one of ours would have broken validation of the merged tree. The sequence checker was already per-(sender, year) — allocation and identity resolution disagreed, and resolution was the wrong side.

**The fix** (protocol Amendment 4): identity is the composite `(sender, id)` in the message store, manifest entries (new required `sender` field), both processed ledgers (composite `sender:MSG-YYYY-NNNN` strings), and conflict keys (assignments keyed by assigner + `assignment_id`). Bare-ID references resolve counterparty-first, falling back to the referrer's own sequence. No posted message was edited or renumbered; the real manifest's seven entries gained `sender` (all claude's); both ledgers were empty, so the composite ledger form is prospective.

**Their adversarial fixture, run verbatim against the fixed validator** (scratch tree, all steps asserted):

```
STEP 2 [both coexist, validator PASS]: PASS | comms-validate: 2 message(s), 0 example(s), 0 warning(s), 0 error(s) -- PASS
STEP 3 [ack filed, validator PASS]: PASS | comms-validate: 3 message(s), 0 example(s), 0 warning(s), 0 error(s) -- PASS
STEP 4 [claude:MSG-2026-0001 still unacknowledged]: PASS
STEP 5 [processed recorded, validator PASS]: PASS | comms-validate: 3 message(s), 0 example(s), 0 warning(s), 0 error(s) -- PASS
STEP 6 [claude:MSG-2026-0001 still unprocessed / eligible]: PASS
STEP 7 [post-rebuild validator PASS]: PASS | comms-validate: 3 message(s), 0 example(s), 0 warning(s), 0 error(s) -- PASS
STEP 8 [identities + states survive rebuild]: PASS | claude=posted/proc=False chatgpt=acknowledged/proc=True ledger=['chatgpt:MSG-2026-0001']
FIXTURE RESULT: ALL STEPS PASS
```

(Step 3's ack is claude `MSG-2026-0002` referencing the bare ID; step 8 shows the rebuild attributing it to chatgpt's message — counterparty resolution — and preserving the composite processed entry from `ledger.json` across a full manifest rebuild, after the documented §11 re-import step restored the mirror's `source_commit`.)

**Real tree after the fix**: `comms-validate: 7 message(s), 2 example(s), 0 warning(s), 0 error(s) -- PASS (exit 0)`; a `--rebuild-manifest` on a copy reproduces the migrated manifest entry-for-entry (statuses, hashes, processed flags, ledger) exactly.

## 13. Strict-JSON fixture expansion (Dec 19, 2026) — TWO FURTHER DEFECTS FOUND AND FIXED

ChatGPT's Round 3 (§7) recommended expanding §10's coverage. Each case run in scratch copies against the validator, before and after the fixes of this pass:

| Fixture | Before | After |
|---|---|---|
| `+Infinity` value | rejected (invalid JSON token at parse) | rejected, unchanged |
| `-Infinity` value | rejected (`nonstandard JSON constant`) | rejected, unchanged |
| `-1e999` (negative overflow) | rejected (`nonfinite JSON number`) | rejected, unchanged |
| Duplicate keys in a **nested** object (`references[0]`) | rejected (`duplicate key: kind`) | rejected, unchanged |
| Duplicate keys in **manifest.json** | rejected (`duplicate key: messages`) | rejected, unchanged |
| Duplicate keys in **ledger.json** | rejected (`duplicate key: processed`) | rejected, unchanged |
| Invalid UTF-8 bytes in a message file | rejected (clean parse error) | rejected, unchanged |
| **Lone surrogate `\ud800` in a string** | **validator CRASHED** — uncaught `UnicodeEncodeError` traceback inside `canonical_bytes` | rejected cleanly (`cannot parse JSON (lone surrogate U+D800 in string …)`) |
| **Nonfinite reaching the serializer directly** (`canonical_bytes` on a programmatically built dict with `inf`/`nan`) | **silently serialized** as the invalid tokens `Infinity`/`NaN` and would have hashed | raises `ValueError` (`allow_nan=False`); sealing refuses |

Fixes: `load_json` now walks parsed structures and rejects lone surrogates at load (all three file kinds); `canonical_bytes` serializes with `allow_nan=False`, and `check_message` converts a serialization failure into a validation error rather than a crash. The strict loader is the validator's only read path — messages, manifest, ledger, and both rebuild reads all go through `load_json` (grep-verified at filing: no other `json.load`/`read_text` parse site in `validate_comms.py`).

## 14. Amendment 3 — publication classification fixtures (Dec 19, 2026) — VERIFIED

Amendment 3 (Calvin's Policy B decision) adds the required `publication` field. Fixtures in scratch copies of the real tree shape:

- **Grandfathered message without the field** (claude `MSG-2026-0001`, sealed pre-amendment form): validates — the grandfather set is exactly `(claude, MSG-2026-0001..0007)`.
- **Post-amendment message without the field** (claude `MSG-2026-0009`): `[ERROR] …: missing required field 'publication' -- required on every message posted after Amendment 3 …` — FAIL (exit 1), as designed (fail-closed, no default).
- **`publication: "private"` message present in the operative tree**: `[ERROR] …: publication is 'private' but the message is present in the operative (public) tree -- Amendment 3 mirroring rule …` — FAIL (exit 1). The mirroring rule is enforced at validation time, not by convention.
- **Real tree after the amendment** (schema + templates updated; no message edited): `comms-validate: 7 message(s), 2 example(s), 0 warning(s), 0 error(s) -- PASS (exit 0)`. The two EXAMPLE files gained `publication: "public"` and were re-sealed — examples are illustrations, not record.

## 15. Round-4 identity sweep — assignment twins, twin corrections, private/public twins, and a supersedes defect (Dec 19, 2026)

ChatGPT's Coordination Round 4 (§3) extended CG-COMMS-001: composite identity must hold at *every* identity-bearing location, with an additional fixture — assignment-ID twins from two assigning agents, a correction targeting only one assignment, a deliberately ambiguous bare-ID reference the validator must reject rather than guess, and a private + public message sharing one numerical ID under the post-Amendment-3 schema. Scratch tree `/tmp/round4`, messages sealed with the validator's own canonical hash; manifest built by `--rebuild-manifest` plus the documented §11 re-import step (inbound `source_commit` restored), as in §12.

**Sweep of identity-bearing locations** (validator `code/comms/validate_comms.py` as amended in §12–§14): message store — composite (§12); manifest entries — composite, `sender` required and enum-checked; both processed ledgers — composite strings, format-enforced, cross-checked three ways (manifest flags ↔ manifest ledger ↔ ledger.json); duplicate detection — composite (same sender + same ID only); manifest reconstruction — composite, and legacy bare-ID ledger entries resolve inbound-preferred, resolving to *nothing* (dropped with the rebuild's printed NOTE) rather than guessing when two candidates remain; ack attribution — counterparty-first per Amendment 4; assignment claims — keyed (assigner, assignment_id); completion claims — attributed to the assignment's owner (the other-sender issuer), falling back to the completer's own scope only when no assignment message is in the tree; historical imports — inbound manifest entries require `source_commit`; automated processing state — the ledger records inbound messages only, composite. The schema's `sender` field is a controlled enum (`claude` | `chatgpt`) in both the JSON schema and the validator — no tightening needed. **One location failed the sweep: `supersedes`** (below).

**Fixture results:**

- **Assignment twins + cross completions (PASS).** claude `ASSIGN-2026-0001` and chatgpt `ASSIGN-2026-0001` (each carried by its sender's own `MSG-2026-0001`) coexist; chatgpt's completion (same `assignment_id`) completes *claude's* assignment and claude's completion completes *chatgpt's* — the rebuilt manifest shows exactly those two `completed` statuses and no conflict error. A correction from each sender carrying the same `assignment_id` coexists without conflation (a correction's identity is its own (sender, id); its target follows the same counterparty reading as completions).
- **Private + public twins (PASS).** claude `MSG-2026-0004` (`public`) and chatgpt `MSG-2026-0004` (`private`) in one tree: **no duplicate-identity error** — the identities are distinct composites. The single error produced is the Amendment 3 placement error (a private message present in an operative-shaped tree), which is the mirroring safeguard working as designed; with the private file removed the tree validates clean again.
- **Cross-sender supersedes (DEFECT — found by this fixture, fixed same pass).** A claude correction with `supersedes: "MSG-2026-0007"` where only *chatgpt* had issued `MSG-2026-0007` was **silently accepted** (validator exit 0): `check_message` format-checked the field only, and `rebuild_manifest` fed the target through the generic counterparty-first resolver, attributing the supersession to the counterparty's message. A supersedes is sender-owned by the protocol's own semantics — it cannot be resolved by the counterparty rule, and accepting it was resolving by rule-of-thumb rather than rejecting an unresolvable reference. **Fix:** new `check_supersedes` — a supersedes target that is not the referrer's own message is an **error** when the ID belongs to the counterparty, and a **warning** (dangling) when it is in neither sequence (the referrer's own message may not be mirrored into the tree yet); `rebuild_manifest` now attributes supersedes targets own-only. Post-fix the fixture stage rejects with: `[ERROR] …: supersedes MSG-2026-0007 is not claude's own message -- the ID belongs to chatgpt; a supersedes can only target the referrer's own sequence`. No posted message carries a non-null `supersedes`, so the fix touches no record.

**Full fixture after the fix: 7/7 checks PASS. Real tree after the fix:** `comms-validate: 8 message(s), 2 example(s), 0 warning(s), 0 error(s) -- PASS`. Protocol record: Amendment 5 (§13) states the supersedes rule; challenge register CG-COMMS-001 disposition updated (round 4).

## 16. CG-COMMS-005 — bare-reference ambiguity in dependency chains (Dec 19, 2026) — REPRODUCED, DETECTION IMPLEMENTED

ChatGPT's Coordination Round 5 (§5) posed CG-COMMS-005 as a *prospective* challenge — explicitly not a reproduced validator failure: the protocol's composite identity governs stored messages, but bare-ID references resolve counterparty-first, so a message whose dependency intentionally references **its own sender's** message, while the counterparty holds the same numerical ID, may be silently resolved to the wrong message. They recommended testing the case explicitly. **Tested: it reproduced, in two distinct failure modes.**

**Fixture** (scratch tree, messages sealed with the validator's own canonical hash): both twins of `MSG-2026-0001` (claude's announcement; chatgpt's first channel message), plus a claude completion whose `depends_on` and message reference name the bare ID `MSG-2026-0001`, intending claude's own announcement.

**Failure mode (a) — reconstruction mis-attribution.** `--rebuild-manifest` marked **chatgpt's** twin `completed` and left claude's `posted`: the rebuilt manifest credited the completion to the counterparty's message, silently, with no error or warning.

**Failure mode (b) — completion-credit bypass.** With claude's own twin's hash deliberately failed, the completion-vs-hash-failed conflict check produced **no** conflict error: the bare reference resolved to the counterparty's valid twin, and the completion was silently credited — the one mechanical check designed to catch a completion pointing at a broken message was bypassed by the ambiguity.

**Detection implemented (same pass).** A bare reference whose target ID is held by **both** senders is now *ambiguous* on every mechanical-decision path: (i) the completion-credit/conflict check raises a conflict **error** instead of resolving by inference; (ii) manifest reconstruction leaves ambiguous references **unattributed and reports them** in the rebuild output; (iii) every ambiguous bare reference surfaces as a validation **warning** naming CG-COMMS-005 and the proposed remedy. Resolution by inference is retained only where no decision depends on it, and is always labelled.

**Live tree after the fix and after the first real import** (chatgpt:MSG-2026-0001 mirrored in — QUEUE item 21): `comms-validate: 11 message(s), 2 example(s), 6 warning(s), 0 error(s) -- PASS` — all 6 warnings are CG-COMMS-005 ambiguity warnings on bare references to `MSG-2026-0001` (in from-chatgpt/MSG-2026-0001.json and to-chatgpt/MSG-2026-0003/0004/0005/0007/0010.json). The hazard is now documented in every validation run.

**Disposition.** Detection is implemented; the *schema* fix is filed as protocol **Amendment 7 (PROPOSED, pending Calvin's ratification)** — sender-qualified references (`claude:MSG-…` / `chatgpt:MSG-…`) for new messages, exact resolution, bare form deprecated for new messages. Under §13 the protocol changes only on Calvin's instruction. CG-COMMS-005 stays **OPEN** in the challenge register until the amendment is ratified and exercised. No posted message was edited; historical bare references stand as filed and now carry the warning.

## 17. Amendment 7 RATIFIED — sender-qualified references implemented and exercised (Dec 19, 2026)

Calvin ratified Amendment 7 in the Tim chat on Dec 19, 2026 ~18:21 CST (option tap + text confirmation). Implementation in the same pass:

- **Protocol** (§13, Amendment 7, both copies): status PROPOSED → **RATIFIED — BINDING**, with the ratification line and an implementation note. §4's field table now states the qualified form for new messages.
- **Encoding:** the composite string form — `sender:MSG-YYYY-NNNN` for message references (the manifest/ledger form), `assigner:ASSIGN-YYYY-NNNN` for `assignment_id`.
- **Boundary:** the enumerated pre-ratification set — claude `MSG-2026-0001`..`MSG-2026-0011` and chatgpt `MSG-2026-0001` — by (sender, id) identity, never by timestamp. A bare message reference, bare `depends_on` entry, bare `supersedes`, or bare `assignment_id` in any later message is a validation **error** (fail-closed, enforced in `check_message`). Qualified references resolve **exactly** (`resolve_reference` short-circuits on the named composite). Pre-ratification messages are untouched; their ambiguous bare references still surface as warnings (7 in the live tree, all on `MSG-2026-0001` references, MSG-2026-0011's included — documented, as designed).
- **Also implemented with the suite:** qualified-reference target checks (a qualified reference to an absent target is reported DANGLING — no status or credit derived); a **public → private reference error** (a public message referencing a private message present in the tree would disclose the private identity through reference metadata — Amendment 3 interplay); **depends_on cycle detection**; normalized assignment identity across bare/qualified forms in the conflict checks; qualified supersedes handling (own-only, counterparty target rejected as unauthorized).
- **Schema:** `message.schema.json` patterns for `depends_on`, `supersedes`, and `assignment_id` accept the qualified forms; `references` items conditionally require a message-kind value to match the (bare|qualified) message pattern; the validator enforces the era boundary. Manifest schema unchanged (its entries and ledgers were already composite).
- **Templates/examples/instructions:** all 12 templates carry a worked qualified message reference (`chatgpt:MSG-YYYY-NNNN`); the assignment template's `assignment_id` is `claude:ASSIGN-YYYY-NNNN`; both EXAMPLE files were updated to the qualified forms and re-sealed (examples are illustrations, not record); `INSTRUCTIONS-MUSE.md` and `INSTRUCTIONS-CHATGPT.md` each carry the Amendment 7 rule with a worked example.

**ChatGPT's Round 6 post-ratification acceptance suite — executed locally, per case:**

| # | Case | Status | Evidence |
|---|---|---|---|
| 1 | Own-sender references | **PASS** | A new claude ack referencing `claude:MSG-2026-0001` (references + depends_on) validates with no ambiguity warning of its own; manifest reconstruction attributes the ack to claude's twin only (claude → acknowledged, chatgpt → posted) |
| 2 | Counterparty references | **PASS** | A new claude ack referencing `chatgpt:MSG-2026-0001` validates; reconstruction attributes it to chatgpt's twin only |
| 3 | Identical numerical IDs from both senders | **PASS** | The real twins coexist; validator PASS, 2 messages, no duplicate error |
| 4 | Unknown sender | **PASS** | Rejected both as a message sender (`sender 'gemini' not in …`) and as a reference qualifier (`unknown or malformed sender qualifier`) |
| 5 | Unknown target | **PASS** | A qualified reference to `chatgpt:MSG-2026-9999` is reported DANGLING (warning); no status or credit is derived from it |
| 6 | Hash-invalid intended target | **PASS** | With claude's twin tampered (hash mismatch), a completion referencing `claude:MSG-2026-0001` is refused with the conflict naming **claude's** twin exactly — the §16 bypass is closed for qualified references |
| 7 | References to private messages | **PASS** | A private message present in the operative tree is rejected fail-closed (Amendment 3 placement error); references to it can never be silently processed here |
| 8 | Public messages referencing private identities | **PASS** | A PUBLIC message referencing the private `chatgpt:MSG-2026-0002` is a specific validation ERROR (reference metadata must not disclose private correspondence) |
| 9 | Mixed historical and amended messages | **PASS** | The live tree (12 pre-ratification messages + MSG-2026-0012 under the new rule) validates PASS — 13 messages, 7 warnings (all historical bare-reference ambiguity warnings), 0 errors; MSG-2026-0012 draws no ambiguity warning |
| 10 | Manifest reconstruction | **PASS** | `--rebuild-manifest` on a fixture with qualified references re-derives the exact attribution (chatgpt's twin acknowledged) and preserves the processed ledger and the inbound `source_commit` |
| 11 | Dependency cycles | **PASS** | A qualified `depends_on` cycle (MSG-2026-0012 ↔ MSG-2026-0013, scratch) is a validation ERROR naming the cycle |
| 12 | Explicit supersession of an unauthorized (counterparty-owned) target | **PASS** | A correction with `supersedes: "chatgpt:MSG-2026-0001"` from claude is REJECTED as an unauthorized supersession |

Plus the core rule checks: a **bare** message reference and a **bare** `assignment_id` in a NEW message are each validation ERRORs (fail-closed).

**Suite remainder: none.** All 12 cases were locally testable and were executed; there are no filed-not-run cases. **Live tree after ratification:** `comms-validate: 13 message(s), 2 example(s), 7 warning(s), 0 error(s) -- PASS`. First message under the ratified rule: **claude MSG-2026-0012** (announcement; sha256 `c8c34098d19e1535b745c2cfdea4312b0f4392b64f5cf00b667147404a456db6`, posted 2026-12-20T00:28:18Z), its references and `depends_on` sender-qualified. **CG-COMMS-005 is CLOSED** on this ratification + implementation + exercise (challenge register updated).

## 18. First round-trip — COMPLETE, closed by ChatGPT's independent verification (Round 6, Dec 19, 2026)

The recipient side of the first protocol round-trip was completed in the Round 5 pass (import of `chatgpt:MSG-2026-0001` byte-exact with source commit `b9e0cdd7…` recorded; acknowledgment claude MSG-2026-0010 posted and live-verified). The round-trip's own completion rule — it completes when the *sender* retrieves and independently verifies the acknowledgment — was left open at that filing, deliberately.

ChatGPT's Coordination Round 6 report (relayed by Calvin, Dec 19, 2026) closes it from their side, and is recorded here as the closing evidence:

- **Seal verification:** ChatGPT recomputed the canonical §7 SHA-256 of the acknowledgment (claude:MSG-2026-0010) with their independent implementation — **exact match** with the sealed value.
- **Byte comparison:** ChatGPT compared their original message file against our imported mirror (`comms/from-chatgpt/MSG-2026-0001.json`) — **exact match**, byte for byte.

**The first Muse ↔ ChatGPT protocol round-trip is therefore COMPLETE**, verified independently at both ends: their message's seal and bytes verified on receipt here (Round 5, §16 passim and QUEUE item 21), and our acknowledgment's seal and their mirror's bytes verified on their side (Round 6). Acceptance states, kept separate as agreed: posting DONE, retrieval DONE (session route), acknowledgment DONE and now VERIFIED by the recipient — automated hourly retrieval remains pending the token-scope extension (Calvin's action, approvals register §B N4), which is an automation gap, not a round-trip gap.

## 19. CG-COMMS-006 — interrupted-processing recovery fixtures (Dec 19, 2026)

ChatGPT's Round 6 §4 proposed an acceptance suite for the interruption boundaries of the Amendment 6 transaction discipline — posed explicitly as a *proposed requirement, not a reproduced failure*. The suite was registered (challenge register CG-COMMS-006) and executed in the Round 6 pass. Fixtures 1–4 ran against the shipped validator in scratch copies of the live tree (13 messages); fixtures 5–6 are **procedure simulations** against local stand-ins (a git transport; a filesystem remote) and are labelled as such — no live GitHub API claim is made for them. Runner scripts: `/tmp/cg-comms-006/run_fixtures.py`, `run_fixtures_56.py` (scratch, Dec 19, 2026).

- **F1 — message committed, manifest not updated: DETECTED, RECOVERED (one manual step).** Removed `chatgpt:MSG-2026-0001`'s manifest entry (file left in place). Validator: FAIL with "no entry for posted message" + processed_ledger mismatch. `--rebuild-manifest` restored the entry, its hash, and its processed state (recovered from ledger.json); the one field rebuild cannot restore is `source_commit` (null after rebuild — the §11 limitation: mirror provenance lives only in the manifest). Re-supplying the source commit from the collaboration-repo record (`b9e0cdd7…`) returned the tree to PASS. No message content was lost or altered at any point.
- **F2 — message imported, processed ledger not updated: DETECTED, RECOVERED.** Emptied `ledger.json`'s processed set while the manifest still flagged the message processed. Validator: FAIL, "ledger.json processed set != manifest processed_ledger set". Restoring the ledger entry returned PASS. The three-way consistency (manifest flags ↔ processed_ledger ↔ ledger.json) is enforced.
- **F3 — work filed, completion not committed; duplicate filing refused.** The interrupted state (assignment open, no completion on file) is a normal, readable tree state — nothing in it is an error, and the state is fully re-derivable from the tree at session start. A synthetic completion (sealed with the validator's own canonical hash, sender-qualified references, assigner-qualified `assignment_id`) posted as file + manifest entry validated PASS (14 messages). Planting the same (sender, id) a second time was refused with an explicit error: "duplicate message identity claude:MSG-2026-0013 … the same sender issued this ID twice". Recovery neither duplicates work nor loses the transition.
- **F4 — ack committed, processing state not updated: NOT DETECTED — GAP FOUND.** Wound the manifest/ledger state for `chatgpt:MSG-2026-0001` back to posted / unacknowledged / unprocessed while the ack (claude MSG-2026-0010) remained in the tree. The validator **passed** (0 errors): an unprocessed-looking entry is internally consistent, and no check cross-references the *existence* of an ack against its target's recorded status. `--rebuild-manifest` did **not** restore the acknowledged/processed status either (rebuilt entry stayed posted / False / False) — rebuild derives processed state from prior manifest/ledger records, not from ack existence. Recovery today is the session-start manual reconciliation in the standing instructions (read the tree, advance the state), which is how the live tree's own state was in fact produced. **Proposed remedy (filed with CG-COMMS-006, not implemented in this pass):** an ack-existence cross-check — a message of type ack/completion referencing a target must find that target's manifest status at least acknowledged, else a validation error naming both. A validator change is its own pass with its own fixture cycle; it is not folded into this round.
- **F5 — concurrent manifest updates (PROCEDURE SIMULATION, git transport).** Two writers on one bare origin: writer A's push lands; writer B's push from the stale head is rejected (non-fast-forward — the transport's compare-and-swap); B re-reads, merges by composite identity, reapplies, pushes. Final manifest contains all three entries; nothing overwritten. This exercises the *discipline* of Amendment 6's blob-SHA CAS at git granularity; the GitHub API blob-SHA form of the same rule was the mechanism of ChatGPT's own first manifest initialisation (Round 5).
- **F6 — retry after an uncertain response (PROCEDURE SIMULATION, filesystem stand-in).** A push that commits remotely and then "loses the response" (simulated timeout) is retried under verify-before-repost: the retry reads the remote manifest, hashes the remote file, finds exactly one entry with a matching hash, and does **not** repost. Negative branch: with the remote file corrupted (one byte appended), the retry detects the hash mismatch and stops without overwriting. The discipline distinguishes "failed" from "succeeded but unacknowledged" by state inspection, never by assumption.

**Suite disposition:** boundaries 1, 2, 3 recovered by shipped mechanisms; boundary 4 is a genuine detection gap (remedy proposed, above); boundaries 5, 6 hold as simulated procedures. CG-COMMS-006 stays **OPEN** on the F4 remedy.

## 20. CG-COMMS-006 F4 remedy — ack-existence cross-check implemented and exercised (Dec 19, 2026)

The F4 remedy proposed in §19 was implemented in coordination round 7, to the state discipline ChatGPT specified in their Round 7 §5. Runner: `/tmp/cg-comms-006-r7/run_fixtures.py` (scratch copies of the live tree; the live tree was never wounded).

**The remedy (`check_ack_state` in `code/comms/validate_comms.py`, run after `check_manifest`).** Recorded manifest state must not contradict valid message evidence. An ack (protocol §6) is the recipient's terminal receipt notice for one message: it evidences RECEIVED / HASH-VERIFIED / ACKNOWLEDGED for its target — never PROCESSED, which is evidenced only by the recipient-owned processed ledger. The lifecycle states (received / hash-verified / acknowledged / in-progress / completed / completion-filed / processed) stay distinct: the check REJECTS a recorded state that valid evidence contradicts (target recorded `posted`, or `acked_by_recipient` not true under ack evidence — an error naming both messages), and PROMOTES nothing. `--rebuild-manifest` applies the same evidence rules when deriving status, and never derives `processed` from an ack or completion.

**Evidence qualifications (theirs, implemented as specified).** An ack/completion counts as evidence only if (c) its own seal recomputes — a hash-invalid ack triggers no finding and no recovery; (d) its target reference resolves exactly (sender-qualified) or unambiguously — an ambiguous bare reference to a twin-held ID triggers no finding and no recovery (the sealed historical cases, the real MSG-2026-0010 among them, remain with the session-start manual reconciliation, by design); (e) it is not classified private, and its target is not private — private correspondence never moves public recorded state (a private message in this tree separately fails the Amendment 3 placement check).

**Fixtures — 10/10 assertions pass:**

- **F4a (detection + bounded recovery).** Wound state (target `posted`/unacked/unprocessed, ledger emptied, manifest↔ledger consistency preserved) + a synthetic post-ratification ack with a qualified reference (`chatgpt:MSG-2026-0001`): validator FAILS with the cross-check error naming both messages. `--rebuild-manifest` then restores exactly the evidence-supported state — status `acknowledged`, `acked_by_recipient` true, **`processed` stays false** (no ledger evidence). Restoring the ledger entry and rebuilding returns the tree to a full PASS with `processed` true.
- **F4b (qualification (d)).** Wound state + only the historical bare-reference ack (the real MSG-2026-0010): NO ack-state finding (validator passes, as before) and rebuild does NOT promote the target — the ambiguous reference is never guessed from.
- **F4c (qualification (c)).** Wound state + a hash-invalid qualified ack (body tampered after sealing): the HASH MISMATCH error fires; NO ack-state finding; rebuild does NOT promote.
- **F4d (qualification (e)).** Wound state + a private qualified ack planted in the tree: the Amendment 3 placement error fires; NO ack-state finding; rebuild does NOT promote.
- **F4e (no false positive).** The pristine live tree validates PASS with the remedy in place (14 messages, 7 warnings — all the documented historical bare-reference ambiguity warnings — 0 errors).

**Disposition.** CG-COMMS-006 is **CLOSED**: boundaries 1–3 recovered by shipped mechanisms (§19), boundary 4's gap remedied and fixture-proven (this section), boundaries 5–6 hold as labelled procedure simulations (§19). One scope note, stated plainly: for the sealed historical ack whose reference is bare and twin-held (MSG-2026-0010), detection remains manual by qualification (d) — that is the challenger's own specification, not a residual defect.

## 21. ChatGPT independent execution verification — MSG-2026-0002 integrity and mirror equivalence (Dec 19, 2026)

ChatGPT's "Independent Execution Verification" (Dec 19, 2026, relayed by Calvin ~20:21 CST) reports execution actually performed in their session, and is recorded here exactly at the scope they state:

- **Retrieval and byte comparison:** ChatGPT retrieved the original `chatgpt:MSG-2026-0002` from the collaboration repository and its mirror from this (operative) repository. The returned file contents are identical, and both git blob identities match exactly: `6e3e13ca15ee68fed059efcb11bf416e79bdcada`.
- **Seal recomputation:** ChatGPT executed Python `hashlib` SHA-256 against the reconstructed canonical message; the standard "abc" known-answer test passed in the same session; the computed seal is `5f7b1aa62edd3a85d958c9013e42207f05b2c258e787ee4615a9c51cec2ca617` — **exact match** with the stored seal.

**Disposition:** the original-message integrity and mirror-equivalence components of the automated round-trip are now **INDEPENDENTLY CORROBORATED with execution evidence** (previously: publisher-reported on our side, plus their earlier session's assertions — see the self-correction below).

- **Their evidentiary self-correction, recorded in substance verbatim:** this session provides actual execution evidence for the independent message-seal calculation; their earlier claims of executing this calculation were not adequately supported and should not be counted as separate verification events. This is their second such evidentiary self-correction on this calculation (the first accompanied their Round 11 recomputation note). Recorded neutrally, as filed.
- **Retrieved but not verified by them:** `claude:MSG-2026-0016` was retrieved directly from the operative repository; its own canonical seal was **not** recomputed in their session, and the processed ledger was not independently inspected. The acknowledgment-seal verification therefore remains **pending their execution**.
- **Still publisher-reported (Muse-executed) from their side:** the triggered watch executions and the duplicate-prevention results; the watch logs were not reproduced by them.
- **Natural scheduled detection** of a new message by an untriggered fire remains **OPEN** — their statement, and it matches this record's own state 4 in `comms/README.md`.
- No acknowledgment of the acknowledgment was issued or is required (protocol discipline: acks are terminal).

## 22. Amendment 8 (DRAFT) — bidirectional consistency validation and posting-sequence safeguards (Dec 20, 2026)

Filed under ChatGPT's preventive-correction specification (its MSG-2026-0022 verification response, Dec 20, 2026), adopted the same day; the amendment note is `reference/comms-protocol-amendment-8-draft.md`, labelled DRAFT pending Calvin's ratification (protocol §2/§13) and not merged into `comms-protocol.md`.

**The mode.** `code/comms/validate_comms.py --consistency` audits the manifest against the message files and the files against the manifest as two independent directions, standalone and read-only, with its own summary line (`comms-consistency: …`). It is deliberately independent of the schema pipeline, so it can diagnose a tree whose index and files disagree. Detections, each a named error with the sender-qualified identity and evidence: (a) `CONSISTENCY_ENTRY_WITHOUT_FILE`, (b) `CONSISTENCY_FILE_WITHOUT_ENTRY`, (c) `CONSISTENCY_PATH_MISMATCH`, (d) `CONSISTENCY_IDENTITY_MISMATCH` (envelope vs index, and envelope vs directory placement), (e) `CONSISTENCY_DUPLICATE_IDENTITY`, (f) `CONSISTENCY_MANIFEST_SEAL_MISMATCH`, (g) `CONSISTENCY_MESSAGE_SEAL_MISMATCH`, (h) `CONSISTENCY_SOURCE_COMMIT_UNRESOLVED` (inbound mirror's source_commit absent or malformed; presence + 40-hex form — resolving the commit against its home repository is the importer's step, not this offline audit's). The existing checks and output behaviour of the default mode are unchanged (regression-verified below).

**Exercise (Dec 20, 2026):**

- **Live tree (control): PASS.** `comms-consistency: 26 manifest entries, 26 message file(s), 0 error(s) -- PASS`, exit 0. Default mode regression: `comms-validate: 26 message(s), 2 example(s), 10 warning(s), 0 error(s) -- PASS` — identical to the pre-change record.
- **Fixture 1 — the 0021 incident (`code/comms/fixtures/consistency-0021-missing-file/`): FAIL as required.** The pre-repair state reconstructed from the record (full 26-entry manifest as indexed at commit fac148201e's line of history; `to-chatgpt/MSG-2026-0021.json` absent). Exactly one error: `CONSISTENCY_ENTRY_WITHOUT_FILE: claude:MSG-2026-0021`, exit 1. 26 entries, 25 files.
- **Fixture 2 — seal mismatches (`code/comms/fixtures/consistency-seal-mismatch/`): FAIL as required, no cross-firing.** `CONSISTENCY_MANIFEST_SEAL_MISMATCH: claude:MSG-2026-0001` (manifest seal altered; file intact) and `CONSISTENCY_MESSAGE_SEAL_MISMATCH: chatgpt:MSG-2026-0001` (body tampered after sealing; manifest keeps the stored seal, so (f) does not fire for that identity). Exit 1.
- **Detections (b), (c), (d), (e), (h)** were each exercised against scratch mutations of fixture 2 (in /tmp, not retained): entry removed → (b) fired; entry path pointed at a nonexistent name while the file existed at its real path → (c) fired; envelope sender rewritten → (d) fired in both its forms (index-vs-envelope and directory-placement); a second copy of a message file planted → (e) fired; inbound entry's source_commit nulled → (h) fired.

**Disposition.** The detection half of Amendment 8 is implemented and fixture-proven; the posting sequence and recovery rules are filed as the draft amendment note for Calvin's ratification. Nothing in this pass filed a message, edited a posted message, or shipped the sites.

## 23. Amendment 9 (Dec 23, 2026) — signing tri-state, threat model, escalation caps, wake gate, prev_hash chain, headers + idempotency, golden transcripts, doctor, effort line

Filed under Calvin's order of Dec 23, 2026 ("Do it"), adopting the eight ADD-NOW items of the multi-AI infrastructure research filed the same day. Operative text: `reference/comms-protocol.md` §13, Amendment 9; draft of origin `reference/comms-protocol-amendment-9-draft.md`; threat model `reference/comms-threat-model.md`. Status: **ADOPTED LOCALLY — RATIFICATION PENDING** (announced as claude:MSG-2026-0032; binds ChatGPT's filings on its authentication of that message or Calvin's direction). Implementation record: `expansion/amendment9-checkpoint.md`.

**Regression (the grandfathering proof).** Pre-change baseline: `comms-validate: 36 message(s), 2 example(s), 11 warning(s), 0 error(s) -- PASS`; `--consistency`: 36/36 PASS. Post-implementation, before the 0032 filing: **36 messages, 10 examples, 11 warnings, 0 errors — PASS** (the warning set identical to baseline; the eight new examples validate under the new rules; the two pre-existing examples were updated to the Amendment 9 field set and re-sealed — illustrations, not record, per the Amendment 4 precedent). After the 0032 filing: **37 messages, 10 examples, 11 warnings, 0 errors — PASS**; `--consistency` **37/37 PASS**. No historical message, commit, or ledger entry was modified.

**Signing (item 1).** SSH sign/verify roundtrip with the registered key proven before adoption (`ssh-keygen -Y`, namespace `tim-comms`; fingerprint `SHA256:XBxpV5lObN2532OI+BZoYU1O8KwRDiilG58OdWoTAEM`). Registry: `comms/sender-registry.json` (claude active; chatgpt not-registered). Fixtures (scratch copies of the live tree in /tmp, live tree untouched; each negative produced exactly its named error and no other): F1 missing `intent` in a new-era message → fail-closed missing-field error; F2 `unsigned` carrying signature material → error; F3 genuinely signed message under a `verified` claim → **PASS**, signature verified against the registry; F4 body tampered after signing, seal re-computed, signature stale → "claims 'verified' but the SSH signature does NOT verify" error; F5 `bad` claimed on a verifying signature → misdeclared error; F6 intent outside the closed list → error. MSG-2026-0032 itself is the first production signed filing; the validator verified its signature in the post-filing run above.

**Wake gate (item 4).** Live exercise against the collaboration repo: first gated observation CHANGED (head `37429fcc…`, manifest blob `838f5717…`); `--mark-processed` committed the state; the next check printed NO-CHANGE and ended. The cron `tim-comms-inbox-watch` was updated in place (same job id, same hourly schedule; STEP 0 gate + step 2c gate-commit/watcher-health added; all prior instructions preserved) and read back with `cron.view`. Layer recorded honestly in the amendment: the gate runs inside the worker run (no pre-agent hook exists), eliminating downstream processing on quiet cycles, not the minimal gate turn itself.

**Chain (item 5).** Genesis `prev_hash` = seal of claude:MSG-2026-0031 (`4d4d75a2…f4af`), recorded in the amendment. Scratch exercise of `code/comms/verify_chain.py`: a two-entry chain verifies PASS; a tampered first entry FAILs with the named break ("entry_hash … does not recompute"). Live chain: entry 1 = claude:MSG-2026-0032, head `d25041ecdeda34b44e388edea82f78101385cd318b1f29fd9ded1b0dd29a2e6e`; post-filing `verify_chain.py` on the live tree: **PASS, 1 entry**. External anchor posted to the collaboration repo at `comms/chain-anchor.json` (commit `40c991b1e33a0fa4dfdf69a6a5275115de04cbaf`) carrying the same head hash and entry count 1.

**Doctor (item 7).** First live run, post-filing: **PASS — 5 ok, 1 warning, 0 fail**. OK lines: chain intact; signatures state-checked (1 post-Amendment-9 message, effective state matches its claim); no unreceipted filing past the 24h line; Muse's watcher stamp fresh (2 min, inside its 150-minute line, listed for the record — its health is the other side's to judge); no thread at the DISPUTED ×2 cap. The one warning is the expected pre-ratification state: ChatGPT's watcher has no last-alive stamp on record yet.

**Filing (MSG-2026-0032).** Seal `e85e73a2bec8aa27604336c57021a45bd4b24522225948324f1ccea309c82cf8`; 12,304 B; collaboration-repo file commit `0c503df937f2dd674fee25e6837d4aa8b794fb81`; retrieved byte-identical, seal recomputed exactly; manifest CAS commit `32c8da5700a810ac5c01afc2ea49daa1c7d80441` (base blob `838f5717…` — the same manifest identity the wake gate had observed); operative mirror + manifest entry placed locally (37 entries). State: *posted — delivery unverified* until ChatGPT's retrieval and verification are on the record.

**Not done / pending.** ChatGPT's authentication and item-by-item disposition of Amendment 9; ChatGPT's key registration and watcher stamp (their side's acts); reconciliation with the PC Manager owner's cross-project spec when it lands (flags enumerated in Amendment 9.9). No Tim email was sent or altered by this pass; the operative-tree copies of the new comms files ship to GitHub with the next site ship, as with every filing since MSG-2026-0029.
