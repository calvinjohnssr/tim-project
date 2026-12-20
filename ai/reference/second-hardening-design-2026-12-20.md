# Second Hardening Revision — Design Response (S-7…S-14)

**Filed:** Dec 20, 2026 · **Status: DESIGN ONLY.** No production code is
changed by this document, no site is shipped, no comms message is filed
with it. Implementation is a separate, separately identified revision,
executed only after Calvin approves the transition proposal in §3.4
and the severity dispositions in §4.0.

**Specification answered:** ChatGPT, *C3/C4 second hardening:
independent preliminary assessment and repair specification*, filed at
`calvinjohnssr/tim-project-chatgpt-research`,
`research/CG-20261220-C3C4-second-hardening-spec.md`, commit
`e15ae534bddb60fd109762018030bf503d625828d273758f2aeff20ae73d58d6`,
blob `246d1a8f3b3c78c788ab3f1141cbdff12c0a75f91537987b50033deca9411246`.
**Source note:** this response was written from the filed spec itself,
retrieved read-only from that repository at that commit (blob SHA
verified against the citation above), cross-checked against the
relayed text. Where the two could have differed, the filed file
governs.

**Findings answered:** corrections register §G items **S-7…S-14**
(entered Dec 20, 2026 as OPEN findings), which are the same eight
findings as adversarial cases **A1, A5, A6, A11, A12a, A12b, A13, A14**
of the CG-C3C4-01 self-review
(`reference/c3c4-execution-package/ADVERSARIAL-REVIEW.md`, executed
against the production reducer, SHA-256 `bbfbd780…`). ChatGPT's
numbering and the register's coincide:

| ChatGPT / register | Adversarial case | Subject |
|---|---|---|
| S-7 | A1 | Duplicate JSON keys silently resolved last-wins |
| S-8 | A5 | No revision/provenance fields exist in the artefact conventions |
| S-9 | A6 | No staleness/freshness check on gate artefacts |
| S-10 | A11 | Hash and parse are separate opens (TOCTOU) |
| S-11 | A12a | Checkpoint disappearance raises out of the reducer |
| S-12 | A12b | A directory at the checkpoint path is accepted as a checkpoint |
| S-13 | A13 | Status-record write is non-atomic (publisher grade: minor) |
| S-14 | A14 | One build can certify and render different snapshots (publisher grade: low) |

**Ground truth used for every design claim below** (inspected Dec 20,
2026, not assumed): `site-tools/d3_status.py` (the production reducer),
`site-tools/build.py`, `site-tools/sprint_gen.py`,
`site-tools/sprint_ship.py`, `d3/code/train_emu.py`,
`d3/code/fwm_gates.py`, `d3/code/stageC.py`, the live artefacts
`d3/results/emu_lcdm.json` and `d3/results/fwm_gates.json`, the live
`d3/status-record.json`, the first-hardening suite
(`site-staging/c3c4-tests/`, 18 historical + 48 repaired records), and
the execution package's adversarial review.

Two facts from that inspection shape the whole design and are stated
up front:

- **There is no git working tree** for the project or the D3 code
  (`~/workspace/tim-project/.git` and `d3/.git` do not exist; the site
  is published through the GitHub API helper, not from a checkout).
  Any provenance field defined as "a git commit" is unpopulatable
  today. §1.3 handles this honestly rather than leaving a field that
  producers would have to fill with fiction.
- **No producer writes `stageD_<key>.json`.** The reducer's evidence
  convention (`d3_status.py`, `validate_evidence`) reads
  `d3/results/stageD_<key>.json`, but Stage C's producer
  (`d3/code/stageC.py`) writes `d3/results/stageC_<model>_<mode>.json`,
  and no Stage D filing code exists yet. The evidence envelope in §1
  is therefore greenfield — it binds at the future Stage D filing
  step, not retroactively on Stage C products. This is recorded as
  design finding **D-1** in §1.5.

---

## 1. Provenance convention disposition (S-8)

### 1.1 What exists today

The reducer consumes exactly three artefact families, all bare JSON
with no envelope, written by direct `open("w")` + `json.dump`
(non-atomic — the producer-side half of S-10/S-13):

| Artefact | Producer | Identity fields present today |
|---|---|---|
| `d3/results/emu_<model>.json` | `d3/code/train_emu.py` (writes at line 234) | `"model"` only. No timestamps, no run identity, no input/config/environment identity. Body: `n_train`, `n_valid`, `n_pca`, `candidates[]`, `best`, `gate{rms_target, max_target, passed}` |
| `d3/results/fwm_gates.json` | `d3/code/fwm_gates.py` | **None.** No model field at all — identity is the filename alone. Body: `gate_i{…passed}`, `gate_ii{…passed}`, `fwm_route_open` |
| `d3/results/stageD_<key>.json` | **none — convention only** (see D-1) | Reducer expects optional `"status"` ∈ {complete, provisional, withdrawn, superseded} plus a finite evidence value |
| `d3/checkpoints/stageC_<key>_base.save` | dynesty via `d3/code/stageC.py` | Binary sampler state. Consumed presence-only (existence/size/mtime). **Out of envelope scope** — governed by S-11/S-12, never opened by the reducer |

Producer facts the envelope must respect:

- `train_emu.py`'s own header records that the training-set
  `manifest.json` is **known-incomplete** (Dec 18, 2026 fix: shard
  workers wrote point files without touching the shared manifest;
  657/2472 ΛCDM points unlisted at discovery). "Points on disk are
  the checkpoint: scan them." Any input identity derived from
  `manifest.json` would be false. §1.3 (`input_manifest_sha256`)
  therefore hashes what `load_set` actually loaded.
- The three producers run under **different interpreters**
  (`fwm_gates.py` runs under the CLASS-fork python after
  `apply_patch_m.py` + rebuild; the others under `.venv-d2`).
  Environment identity is per-process or it is nothing.
- The D3 chain is **live** (Stage C, ΛCDM). Producer changes to
  `stageC.py` mid-run are forbidden by the ordering rule in §4.9;
  the envelope reaches Stage C only through the future Stage D
  filing step and future runs.

### 1.2 The envelope: form

An enveloped artefact is one JSON object:

```json
{
  "envelope": { …the 16 fields of §1.3… },
  "payload":  { …the artefact body exactly as produced today… }
}
```

Design decisions, stated once and applied throughout:

1. **The payload is byte-for-byte the body today's producers write.**
   No field is renamed, added, or removed inside `payload` in
   envelope v1. The reducer's validators read `payload.*` where they
   today read `*`. This keeps every existing payload validation
   (S-4/S-5/S-6) operating on identical data.
2. **The envelope carries no hash of the artefact.** The artefact's
   SHA-256 lives only in the external integrity manifest (§1.4).
   No self-referential hash anywhere, per spec §8.
3. **Unknown extra envelope fields are tolerated; missing or
   mistyped mandatory fields are not.** (The payload keeps today's
   X4 tolerance; the envelope is a contract and is strict.)
4. **No permissive coercion.** A field typed as string accepts only a
   JSON string; a hash field accepts only `^[0-9a-f]{64}$`; a boolean
   is never manufactured from a string. Violations are INVALID
   (malformed), not "close enough" — the S-5 lesson applied to the
   envelope itself.

### 1.3 Field-by-field disposition

Types use: `str` (JSON string), `sha256` (string matching
`^[0-9a-f]{64}$`), `ts` (RFC 3339 UTC, `YYYY-MM-DDTHH:MM:SSZ`,
fractional seconds permitted, `Z` mandatory — no offsets), `enum`
(string from the stated closed set). "Populated by" names the exact
mechanism; a field that cannot be populated truthfully by that
mechanism is not adopted in that form.

| # | Field | Disposition | Type / format / nullability | Populated truthfully by |
|---|---|---|---|---|
| 1 | `schema_version` | **ADOPT** | `str`, constant `"1.0"` for envelope v1; any other value → UNVERIFIED (unknown contract, §2.3), never guessed | Producer writes the literal from the shared helper (§4.2); the helper's version is the single definition |
| 2 | `artifact_id` | **ADOPT WITH MODIFICATION** | `str`, `^d3-[a-z0-9]+(-[a-z0-9]+)*$`, ≤128 chars, immutable, never reused. Form: `d3-<kind>-<model>-<stage>-<run_id>` | Constructed by the helper from kind/model/stage/run_id at production time. Modification vs. spec: the spec leaves the format open; a deterministic human-auditable slug is chosen over an opaque UUID because every other identifier in this project (comms messages, register items) is auditable by eye, and uniqueness is carried by the embedded `run_id` |
| 3 | `artifact_kind` | **ADOPT** | `enum`: `emulator_gate`, `fork_gates`, `stage_evidence`, `stageD_evidence`, `scout_result`, `likelihood_timing`. Closed in v1; extended only by a schema revision | Producer passes its own kind constant. Mapping: `emu_<model>.json` → `emulator_gate`; `fwm_gates.json` → `fork_gates`; `stageC_<model>_<mode>.json` → `stage_evidence`; the future Stage D filing → `stageD_evidence` |
| 4 | `model_id` | **ADOPT** | `enum`: `lcdm`, `cpl`, `fwe`, `fwm`, `mf1` (the reducer's `MODELS` keys). Non-null in v1 — every kind in the enum is model-scoped today | Producer's model argument. For `fwm_gates.json` this **repairs a real gap**: the artefact with no identity field at all gains one, and the reducer cross-checks it against `payload`-independent placement (filename) — envelope `model_id` ≠ expected model for the path → INVALID (`model-identity`, extending today's A4 behaviour to the fork gates, which currently escape it) |
| 5 | `stage_id` | **ADOPT** | `enum`: `stageA_pilot`, `stageB_scout`, `stageB_gate`, `stageB_fork`, `stageC_sampling`, `stageD_evidence`. Non-null | Producer constant per kind: `emulator_gate`→`stageB_gate`, `fork_gates`→`stageB_fork`, `stage_evidence`→`stageC_sampling`, `stageD_evidence`→`stageD_evidence` |
| 6 | `run_id` | **ADOPT WITH MODIFICATION** | `str`, `^\d{8}T\d{6}Z-[0-9a-f]{6}$` (UTC start second + 6 hex chars of randomness). Non-null | Generated once at producer process start. Modification: the spec names the field but not its semantics. Here `run_id` identifies **the producing invocation**, not the logical run: a dynesty resume is a new invocation with a new `run_id`, and lineage between invocations is expressed by the registry's permitted-lineage rule (§2.2), not by reusing a `run_id`. Reuse would be a lie the first time a chain restarts — and this project's chains restart routinely |
| 7 | `model_revision` | **ADOPT WITH MODIFICATION** | `sha256`. Non-null | **Computed, never declared.** SHA-256 of the canonical JSON of `{model_id, prior_box, theory_route, gate_thresholds}` for the model's operative definition, computed by the helper from the same in-code structures the producer executes with (`theory_routes.prior_box`, the route table, the frozen gate constants). Modification vs. spec: the spec leaves this field's semantics open ("operative theoretical revision"). A free-text revision label would be self-declared decoration — precisely what spec §9 forbids trusting. A computed hash changes exactly when the theory definition, the prior box, or the thresholds change, and the registry (§2) pins the expected value per model+stage |
| 8 | `source_commit` | **ADOPT WITH MODIFICATION** | `str`: either `^[0-9a-f]{40}$` (a git commit, when the producing code is run from a git checkout) **or** `^sha256:[0-9a-f]{64}$` (SHA-256 of the sorted concatenation of the producing source files' hashes). Non-null | Helper computes the `sha256:` form from the actual files executed (`train_emu.py` + `emu_common.py` + `theory_routes.py`, etc., per kind — the per-kind file sets are listed in the helper and hashed at runtime, not recorded from memory). Modification vs. spec, with reason: **there is no git working tree for this code** (verified Dec 20, 2026 — neither the project root nor `d3/` is a checkout), so a commit hash cannot be populated truthfully today. The spec's own principle — "Git commit provenance is source revision, not self-containing artifact commit" — is honoured by binding the field to the producing source's identity in the only form that exists. If the D3 code enters git later, producers switch forms and the registry's accepted list (§2.2) records both during the overlap. Inventing a commit-shaped string is the one option rejected |
| 9 | `configuration_sha256` | **ADOPT** | `sha256`. Non-null | SHA-256 of the canonical JSON of the configuration **actually executed**: for `emulator_gate`, `{model, gate_rms_target, gate_max_target, candidate_set, n_pca_rule}`; for `fork_gates`, `{fiducial_vectors, gate_i_threshold, gate_ii_threshold, reference_sigma8}`; for `stage_evidence`, `{model, mode, prior_lo, prior_hi, nlive, dlogz, stack_label}` — i.e. the values already present in, or directly used to produce, the payload. Canonicalisation: JSON, sorted keys, compact separators, UTF-8 — the comms protocol §7 serialisation, reused deliberately |
| 10 | `input_manifest_sha256` | **ADOPT WITH MODIFICATION** | `sha256`. Non-null | SHA-256 of a per-kind input manifest whose construction is defined per kind in §1.3.1 and which lists **what was actually consumed**, with each entry `{path, bytes, sha256}`. Modification: the spec assumes an input manifest exists to be hashed. For the emulator gate it must not be the training folder's `manifest.json`, which is known-incomplete (§1.1); the manifest is built from `load_set`'s loaded set instead |
| 11 | `environment_manifest_sha256` | **ADOPT WITH MODIFICATION** | `sha256`. Non-null | SHA-256 of a per-invocation environment manifest (§1.3.2) written by the helper to `d3/runs/<run_id>/environment.json` at producer start: interpreter path and version (`sys.executable`, `sys.version`), platform, and the importable versions of the libraries the producer actually imports (numpy/scipy/scikit-learn/dynesty/classy-or-fork as applicable), plus `pip freeze` output of that interpreter where pip exists. Modification: no environment manifest exists today to hash; the design creates it as a by-product of production, from the running process — never reconstructed afterwards |
| 12 | `acceptance_spec_sha256` | **ADOPT WITH MODIFICATION** | `sha256`. Non-null | SHA-256 of a versioned acceptance-spec file per kind, `d3/specs/<kind>-acceptance-v1.json`, holding the frozen criteria (emu gate: held-out ΔlogL RMS ≤ 0.1 and max ≤ 0.5, per `train_emu.py` and design.md §8; fork gates: 1% bands per design.md §3; Stage C/D: the P1/P8 protocol identities and the predictions-ledger freeze). Modification, stated plainly: today the thresholds live as constants inside the producers, so a spec file hashed alongside would be decorative unless the producer **reads its thresholds from that file**. The design therefore moves the thresholds into the spec files and makes the producers load them (single source); the hash then binds the artefact to the criteria that actually judged it. Until that refactor lands, this field must not be emitted — an artefact claiming an acceptance identity its producer did not consume is worse than none |
| 13 | `started_at_utc` | **ADOPT** | `ts`. Non-null | `datetime.now(timezone.utc)` captured at producer start, before any computation |
| 14 | `completed_at_utc` | **ADOPT WITH MODIFICATION** | `ts`, nullable **only** for artefacts whose state permits incompletion (`stageD_evidence` filed as provisional; a `stage_evidence` sensitivity run filed mid-programme). For `emulator_gate` and `fork_gates` — artefacts that exist only because a computation finished — **null is INVALID**, not a permitted state | Captured at artefact write time. Modification vs. spec: the spec permits nullability "where the artifact state permits incomplete execution"; the design narrows which kinds permit it, because a gate artefact with no completion time is exactly the ambiguity S-9 exists to remove |
| 15 | `producer` | **ADOPT** | `str`, form `<relative script path>` (e.g. `d3/code/train_emu.py`). Non-null | The helper derives it from `sys.argv[0]` resolved against the project root — not a hand-typed string, so it cannot drift from what ran |
| 16 | `supersedes_artifact_id` | **ADOPT** | `str` (same grammar as `artifact_id`) or `null`. Null = first of lineage | Producer looks up the current artefact of the same (kind, model, stage) in the external integrity manifest (§1.4) at write time and names it; null when none exists. It names a **replacement relationship only** — whether that replacement is *authorised* is the registry's judgement (§2.2), not the producer's assertion |
| 17 | `payload` | **ADOPT** | JSON object; per-kind schema = today's artefact body, unchanged in v1 | The producer's existing output dict, embedded verbatim (§1.2, decision 1) |

#### 1.3.1 Input-manifest construction, per kind

| Kind | Manifest entries (what was actually consumed) |
|---|---|
| `emulator_gate` | Every training/validation point file `load_set` loaded (path, bytes, SHA-256 each), `sample.npy`, and the scout artefact used for the pp template (`results/scout_<model>.json`). The payload's own `n_train`/`n_valid` must equal the manifest's loaded counts; the helper asserts this at write time and refuses to emit an envelope on mismatch |
| `fork_gates` | The w-table file the run generated (`training/_wtable_fwm_gate.dat`), the D2 reference source for `sigma8_D2_integrator_fwM` (a named constant in `fwm_gates.py`, recorded as a literal entry `{literal: 0.8192, source: "d3/code/fwm_gates.py FID record / D2 Stage 3–5"}` — a constant is an input and is listed as one), and the fork build identity (the patched CLASS tree's identity enters via the environment manifest, §1.3.2, not here) |
| `stage_evidence` | The emulator artefact consumed (`emulators/<model>.pkl`, bytes + SHA-256), the scout artefact (`results/scout_<model>.json`), and the gate artefact that authorised the run (`results/emu_<model>.json`) |
| `stageD_evidence` | The `stage_evidence` (base mode) artefact(s) it files from, plus any sensitivity-mode artefacts it cites. Created at filing time by the Stage D filing step (D-1, §1.5) |

#### 1.3.2 Environment manifest

Written once per invocation to `d3/runs/<run_id>/environment.json`:
`{run_id, started_at_utc, executable, python_version, platform,
packages: {name: version-or-null for each library the producer
imports}, pip_freeze: [lines] | null, class_variant:
"stock"|"fork"|null}`. A library that cannot be version-queried is
recorded `null` with the query error — a recorded gap, never a
guessed version. The envelope stores only the manifest's SHA-256;
the manifest itself is a run record, retained under `d3/runs/`.

### 1.4 External integrity manifest

- **Location:** `d3/results/artifact-manifest.json` — one file, in the
  tree the reducer already reads, written **only** through the
  atomic writer of §4.7 (S-13), by producers at artefact write time
  and by the migration tool of §3 at sidecar time.
- **Entry:** `{path, artifact_id, bytes, sha256, schema_version,
  run_id, recorded_at_utc}` — path relative to the project root;
  `bytes` and `sha256` over the artefact's exact serialised bytes;
  `schema_version` = the envelope's, or `"legacy"` for pre-envelope
  artefacts entered by migration.
- **Semantics:** append-only in effect — an entry is never edited;
  a re-produced artefact adds a new entry and the prior entry stands
  (the manifest is the lineage record `supersedes_artifact_id` is
  checked against).
- **Standing caveat, to be carried verbatim wherever the manifest is
  described:** *a correctly hashed artefact is not automatically
  scientifically accepted. Hash verification establishes artefact
  integrity — that these are the bytes that were produced — not the
  correctness of the calculations in them, and not their
  applicability to the current gate. Acceptance is the reducer's
  judgement against the expected-run registry (§2), and nothing else
  confers it.*

### 1.5 Design finding D-1 — the Stage D convention has no producer

The reducer's seven-state evidence derivation reads
`stageD_<key>.json`; Stage C writes `stageC_<model>_<mode>.json`
(including `half`/`double` sensitivity modes the Stage D convention
has no dimension for); nothing bridges them. Today this is latent —
no Stage C run has completed, so no evidence artefact of either name
exists. The design resolves it as follows, and the implementation
plan (§4.2) carries it as a named step:

1. A **Stage D filing step** (new, small, run by hand at verdict
   time — not a daemon) creates `stageD_<key>.json` in envelope form:
   kind `stageD_evidence`, payload built from the base-mode
   `stage_evidence` artefact, `input_manifest_sha256` per §1.3.1.
2. Sensitivity modes (`half`, `double`) are **never** filed as
   `stageD_evidence`; they remain `stage_evidence` artefacts cited
   by the filing's input manifest.
3. Until the filing step exists, the reducer's evidence states are
   exercised only by fixtures — which is exactly their status in the
   48-case suite today, now stated as a known gap rather than an
   accident.

---

## 2. Expected-run registry specification (S-8, second half)

The envelope alone would only standardise self-declaration. Spec §9
is correct and is adopted without dilution: **the reducer must
compare declared provenance against an authoritative registry it
trusts independently of the artefact.** This section specifies that
registry concretely.

### 2.1 Location and form

- **Location:** `d3/expected-runs.json`, envelope-wrapped like any
  artefact (kind `expected_run_registry` is **not** in the §1.3 enum —
  the registry is a control file, not a scientific artefact; it
  carries `schema_version`, `registry_version` (monotonic integer),
  `updated_at_utc`, `updated_by`, and `entries[]`. It is deliberately
  **not** self-validating through the reducer: the registry is the
  root of trust for artefact provenance, and a root of trust does not
  certify itself. Its integrity is carried by the external manifest
  (§1.4) and by the corrections register, where every registry change
  is entered with its reason — the same discipline as the claim
  ledger.
- **Update discipline:** edited only by a named act (a Muse work
  item or Calvin's instruction), never by a producer at runtime.
  Producers read nothing from the registry; they only produce.
  Reducer reads it read-only. A registry change is a record change
  and follows Rule 20 (dated, reasoned, never silent).

### 2.2 Entry schema

One entry per (model_id, stage_id) pair that has an operative gate
or evidence expectation:

```json
{
  "model_id": "lcdm",
  "stage_id": "stageB_gate",
  "artifact_kind": "emulator_gate",
  "expected_model_revision": "<sha256>",
  "permitted_run_lineage": {
    "first_run_id": null,
    "rule": "single | chain",
    "note": "chain = successive invocations supersede in order; any run_id may produce the operative artefact provided every other identity matches"
  },
  "accepted_source_identities": ["sha256:<…>"],
  "expected_configuration_sha256": "<sha256>",
  "expected_input_manifest_sha256": "<sha256 or null>",
  "accepted_environment_sha256": ["<sha256>"],
  "expected_acceptance_spec_sha256": "<sha256>",
  "prerequisites": [
    {"artifact_kind": "scout_result", "model_id": "lcdm",
     "requirement": "present-and-current"}
  ],
  "compatibility": {
    "configuration": "exact",
    "input_manifest": "exact | any-when-stage-open",
    "environment": "accepted-set",
    "source": "accepted-set",
    "model_revision": "exact",
    "acceptance_spec": "exact"
  },
  "authorized_supersessions": [
    {"from_artifact_id": "…", "to_artifact_id": "…",
     "authorized_by": "…", "date": "…"}
  ],
  "legacy": null
}
```

Field notes, where the design makes a choice the spec left open:

- **`expected_input_manifest_sha256` may be null, and
  `input_manifest: any-when-stage-open` exists, for one honest
  reason:** while a stage is still accumulating inputs (the emulator
  training set grew point by point during Stage B), the input
  identity legitimately changes between invocations. The registry
  pins the input identity **when the gate artefact is filed**
  (the entry is updated, as a record act, to the filed artefact's
  input identity); before filing, input mismatch is a diagnostic,
  not an applicability failure. Configuration, model revision, and
  acceptance-spec identities have no such excuse and are `exact`
  from the start. Once pinned, `exact` applies retroactively to
  judgement: a later artefact with a different input identity is
  INAPPLICABLE, however fresh.
- **`accepted_environment_sha256` is a set, deliberately.** This
  machine is replaced and its environments rebuilt (the D3 record is
  a history of exactly that); an exact-single-hash rule would make
  every environment rebuild silently invalidate every artefact.
  New environment hashes enter the set only by a registry update
  (a record act with the rebuild noted), never automatically.
  This is the design's one structural softening of "exact match",
  and it is confined to the environment identity, where the thing
  being identified is genuinely plural over the programme's life.
- **`permitted_run_lineage.rule: chain`** is the normal case (see
  `run_id`, §1.3 #6): any invocation may produce the operative
  artefact; what binds is the identity set, not which invocation.
  `single` is reserved for artefacts that must come from one named
  invocation (e.g. a frozen known-answer test).
- **`legacy`** is null for envelope-native entries. For the two
  artefacts under the §3 transition it carries the legacy block
  specified in §3.4.

### 2.3 Reducer comparison semantics — three failure kinds, kept distinct

The current reducer has one failure vocabulary for artefacts
(INVALID / BLOCKED / NOT RUN, plus evidence states). The second
hardening adds a **second, orthogonal dimension** so the three
states spec §9 insists on separating never collapse into each other:

- **Disposition** (unchanged meaning): NOT RUN / RUNNING / PASS /
  FAIL / BLOCKED / INVALID / SUPERSEDED — *is the artefact
  well-formed, and what does its payload say?*
- **Applicability** (new): CURRENT / INAPPLICABLE / UNVERIFIED —
  *does this artefact, whatever it says, belong to the operative
  run the registry defines?*

Evaluation order in `reduce_status` (per artefact, per model —
isolation preserved; one model's provenance failure never touches
another's row):

1. **Single-read snapshot + strict decode** (S-10/S-7). Decode
   failure, duplicate key, nonstandard constant, non-finite numeric
   leaf, top-level non-object → **INVALID** (malformed). Applicability
   is not evaluated; a malformed artefact has no provenance to judge.
2. **Envelope structural validation.** Missing envelope on an
   artefact the registry expects to be enveloped (post-transition,
   §3.4), a missing mandatory envelope field, or an unknown
   `schema_version` → disposition stays as the payload judges it,
   applicability **UNVERIFIED**, diagnostic `provenance-missing` /
   `provenance-field-missing` / `schema-unknown`. A mistyped
   envelope field (hash not matching `^[0-9a-f]{64}$`, timestamp not
   RFC 3339 UTC, `model_id` not in the enum) → **INVALID**
   (`provenance-malformed`): a contract field that cannot even be
   parsed is a malformed artefact, not merely an unverified one.
   Envelope `model_id` contradicting the artefact's path/model →
   **INVALID** (`model-identity`, as today).
3. **Registry comparison** (structurally valid envelope only):
   - `model_revision`, `configuration_sha256`, or
     `acceptance_spec_sha256` ≠ registry expectation, or
     `source_commit` ∉ `accepted_source_identities`, or
     `environment_manifest_sha256` ∉ `accepted_environment_sha256`,
     or (once pinned) `input_manifest_sha256` ≠ expected, or the
     artefact is named in `authorized_supersessions` as replaced,
     or a prerequisite is absent/not-current → applicability
     **INAPPLICABLE**, with one diagnostic per failed identity
     (`provenance-config-mismatch`, `provenance-source-unaccepted`,
     `provenance-superseded`, `prerequisite-missing`, …). The
     payload's PASS/FAIL stands as a historical fact about that
     artefact; it simply does not count here.
   - All identities match → applicability **CURRENT**.
4. **Counting and certification rules** (the point of the exercise):
   - `gated_count` counts a model only when disposition = PASS
     **and** applicability = CURRENT. (Today it counts PASS alone.)
   - Applicability INAPPLICABLE on a mandatory artefact is **not**
     a publication blocker — history is not an emergency — but the
     model is not gated, and the dashboard must show *why* in the
     gate cell (the cell text gains the applicability reason; see
     the documented semantic changes, §5.4 SC-1).
   - Applicability UNVERIFIED on a mandatory artefact **is** a
     publication blocker (fail-closed, S-4 discipline): the build
     may not certify a gate whose provenance it cannot establish.
     UNVERIFIED is thereby strictly worse than INAPPLICABLE, by
     design: a known-wrong-run artefact is information; an
     unknowable one is a hole.
   - Evidence states compose the same way: a Stage D artefact can be
     `completed_valid` in disposition and INAPPLICABLE in
     applicability; its number then exists in the record as a
     historical value and is excluded from operative conclusions,
     with the cell saying so — the existing "filed without a verified
     preceding gate" flag is the precedent for this rendering.
5. **Self-declared metadata is never sufficient.** Step 3 compares
   against the registry only. An artefact whose envelope is
   internally consistent but disagrees with the registry is
   INAPPLICABLE, however beautiful its paperwork (test H2-PRV-06,
   §5.3, exists to prove the reducer does exactly this).

### 2.4 What the registry does not do

It does not judge payload correctness (a CURRENT artefact can still
carry a FAIL, or a wrong number — integrity and applicability are
not correctness, §1.4's caveat applied to the registry too). It does
not expire artefacts by age (S-9, §4.4). It is not written by any
producer. And it does not reach outside D3: the v24.4 cloud package,
the D2 record, and all other programmes keep their own conventions
until Calvin directs otherwise.

---

## 3. Historical migration policy (S-8, legacy half)

### 3.1 Principles (adopted from spec §10 without change)

Original bytes are preserved, always. Provenance that can be
independently established is attached in a **sidecar**, bound to the
original artefact's SHA-256. Metadata is never invented: a fact that
cannot be established is recorded as unestablished. Missing
provenance yields UNVERIFIED or BLOCKED per §2.3 — never a quiet
pass. Any transition policy is Calvin's decision, narrow, and
condition-limited; no permanent legacy exemption exists or is
proposed.

### 3.2 Sidecar format

For artefact `d3/results/emu_lcdm.json`, the sidecar is
`d3/results/emu_lcdm.json.provenance.json`:

```json
{
  "sidecar_version": 1,
  "original": {
    "path": "d3/results/emu_lcdm.json",
    "sha256": "<hash of the original bytes>",
    "bytes": 0,
    "artifact_kind": "emulator_gate",
    "model_id": "lcdm",
    "stage_id": "stageB_gate"
  },
  "verified_provenance": {
    "producer": {"value": "d3/code/train_emu.py", "evidence": "…"},
    "source_identity": {"value": "sha256:…", "evidence": "…"},
    "configuration_sha256": {"value": "…", "evidence": "…"},
    "acceptance_spec_sha256": {"value": "…", "evidence": "…"},
    "started_at_utc": {"value": null, "evidence": "…"},
    "completed_at_utc": {"value": "…", "evidence": "…"}
  },
  "migration": {
    "method": "sidecar created by <tool> on <date>; original not modified",
    "authorization": "<Calvin decision reference>",
    "migrated_by": "Muse",
    "migrated_at_utc": "…"
  },
  "unresolved": [
    {"field": "environment_manifest_sha256",
     "reason": "no environment manifest was written at production time; the Dec 18, 2026 environment is described in d3/design.md §1 but a manifest of the running process cannot be reconstructed after the fact"}
  ]
}
```

Every verified field carries its own `evidence` string naming the
record the value was established **from** (a log file, a payload
field, a design document section, a hash recomputed from files on
disk at migration time). A value without evidence is not entered;
it goes to `unresolved` with the reason. The sidecar is entered in
the external integrity manifest (§1.4) with `schema_version:
"legacy"`, binding sidecar ↔ original ↔ hash in both directions.

### 3.3 The two artefacts actually in scope

Only two gate artefacts exist. Their establishable provenance,
assessed from the record today (the migration itself is an
implementation act, not performed here):

**`emu_lcdm.json`** (SHA-256 `a3ccd2c0d07d245d911f9e248c8b897561dfc3a13faaf001e18bcda999a5a967`
per the live status record's `inputs` map):
- Establishable: `model_id` (payload `"model": "lcdm"`); producer
  (`train_emu.py` — the only writer of this path, corroborated by
  `d3/results/emu_lcdm.log`); acceptance criteria (frozen constants
  in the producer + design.md §8: RMS ≤ 0.1, max ≤ 0.5 — and the
  payload's own `gate` block restates the targets); configuration
  identity (computable at migration time from the payload's gate
  targets, candidate set, and `n_pca` rule in the producer);
  completion time (artefact mtime + log, to the precision the log
  supports — recorded at that precision, not rounded up to
  certainty).
- Partially establishable: input identity. The payload records
  `n_train: 3998`, `n_valid: 255`. The focused training set on disk
  can be hashed at migration time; if its loaded counts match the
  payload's, the sidecar records the input-manifest hash with the
  evidence "counts match payload; set hashed at migration" and an
  unresolved note that gate-time byte-equality of the set rests on
  that count agreement plus the absence of any post-gate training
  run in the record — stated as the inference it is.
- Not establishable: `run_id` (no invocation identity was recorded;
  a synthetic one must **not** be minted — the sidecar records
  `run_id: null` with the reason), the exact environment manifest
  (see the `unresolved` example above), `started_at_utc` (log may
  bound it; only what the log shows is entered).

**`fwm_gates.json`** (SHA-256 `c26666835e5a6a0435e74cfb4b4b0eb5800a21f9e571308bad225d282ed0c9cd`):
- Establishable: producer (`fwm_gates.py`, corroborated by
  `fwm_gates.log`); `model_id: fwm` and kind — from the path and the
  producer, recorded as migration-established (the payload itself is
  silent, which is the A5 gap in its purest form); acceptance
  criteria (1% bands, design.md §3 + producer constants); the D2
  reference input (`0.8192`, a named constant with its source).
- Not establishable: run identity, environment manifest of the fork
  python at gate time (the fork has since been rebuilt in the
  ordinary course of work — its current identity is not its
  gate-time identity, and the sidecar must say so rather than hash
  today's tree and imply otherwise).

The Stage C checkpoint (`.save`, presence-only) gets **no sidecar**:
it is not a gate or evidence artefact, and attaching provenance
paperwork to sampler state would imply a claim the reducer never
makes about it.

### 3.4 The transition proposal — Calvin's decision

Without a transition rule, the day the envelope ships, both existing
gate artefacts become UNVERIFIED, both become publication blockers
under §2.3 rule 4, Gate 0 fails closed, and the dashboard shows
BLOCKED until both gates are re-run under envelope producers — the
ΛCDM gate re-run is hours of computation to re-establish a result
already on the record and independently examined. That consequence
is the honest default, and it is stated here so the decision is
taken with it in view. The proposal:

- **T-1.** Sidecars are created for `emu_lcdm.json` and
  `fwm_gates.json` exactly per §3.2–§3.3 — establishable fields
  only, gaps in `unresolved`, originals untouched.
- **T-2.** Each artefact's registry entry carries a `legacy` block:
  `{sidecar_path, sidecar_sha256, transition: "calvin-2026-12-20"}`
  (date/identifier set at decision time). For an artefact with a
  registry `legacy` block, the reducer evaluates applicability as
  **CURRENT-LEGACY**: a distinct applicability value that counts
  toward `gated_count` exactly as CURRENT does, **provided** the
  payload passes every pre-existing validation (S-4/S-5/S-6, plus
  S-7/S-10 as repaired), the sidecar's hash binding verifies, and
  the sidecar's establishable identity fields (model, kind,
  producer, acceptance identity) agree with the registry entry.
  The status record carries a standing `warning` diagnostic naming
  the transition for each legacy artefact, and the dashboard gate
  cell appends "(legacy provenance — transition)" — visible on
  every surface, never silent.
- **T-3.** The transition is **per-(model, stage) and
  self-closing**: it ends for a (model, stage) the moment an
  envelope-native artefact for that pair is filed, and it can never
  apply to an artefact created after the envelope producers ship —
  the `legacy` block names the two existing artefacts by hash, and
  no third artefact can ever match it. There is no date-based
  expiry because the condition is stronger than a date: the set it
  covers is closed and enumerated.
- **T-4.** If Calvin declines the transition, §2.3 applies
  unmodified: both artefacts go UNVERIFIED, Gate 0 blocks, and
  re-running the ΛCDM emulator gate and the FW-M fork gates under
  envelope producers becomes a scheduled work item — costed, not
  hidden. The design recommends **adopting T-1…T-3**: the two
  artefacts' payloads are already validated and independently
  examined; what they lack is paperwork that did not exist when
  they were produced, and the transition says exactly that, in
  public, per artefact, instead of laundering it into a silent pass
  or spending hours of compute to re-derive known results.

---

## 4. S-7…S-14 implementation plan

### 4.0 Severity dispositions

| Item | Publisher grade | ChatGPT grade | **This design** |
|---|---|---|---|
| S-13 (A13, non-atomic record write) | minor | HIGH | **HIGH — ChatGPT's elevation accepted.** The demonstrated instance was benign (a truncated file nobody read), but the architectural fact is the one they name: the canonical machine-readable record of the programme's status can be published in a corrupted state that *no gate detects*, because Gate 0 re-derives instead of reading. A publication-integrity system whose canonical record can silently rot is a HIGH finding about the system, whatever the instance cost. The publisher grade described the instance; theirs describes the defect class. The class is what gets repaired |
| S-14 (A14, snapshot divergence) | low | HIGH | **HIGH — ChatGPT's elevation accepted**, on their reasoning, which the inspection for this design confirmed and slightly extended: the divergence is not only between Gate 0 and generation. `sprint_gen.py` reduces at line 485, writes the record, and then **re-validates `emu_lcdm` separately at line 501** to build one dashboard cell — a third consumption of live state inside one process. The volatile fields today are checkpoint size/mtime, but the pattern certifies one snapshot and renders another as a matter of structure. HIGH for scientific-publication consistency, with the standing note (theirs, adopted): **no current live scientific result is corrupted by either defect** — both are latent, and the record must keep saying so |

All other severities (S-7, S-8, S-9, S-10 HIGH; S-11, S-12 MEDIUM)
are agreed as proposed. No severity disagreement remains.

### 4.1 S-7 — Strict decoding (repairs A1; hardens A2e)

**Change points:** `site-tools/d3_status.py` — `_load_artifact`
replaced by the strict loader introduced for S-10 (§4.5); all three
validators (`validate_emu`, `validate_fwm_gates`,
`validate_evidence`) consume it unchanged in signature.

**Design:**
- `object_pairs_hook` that builds the dict while rejecting any key
  already present **at that object level**; because the hook fires
  for every object in the document, nested duplicates are caught by
  the same mechanism (ChatGPT's isolated tests confirm the hook
  behaves this way; the suite must still prove it against the
  production loader, H2-DUP-03).
- `parse_constant` raising on `NaN`, `Infinity`, `-Infinity` →
  INVALID, diagnostic `nonstandard-constant`.
- **Post-decode finiteness walk** over the whole parsed structure:
  every numeric leaf must satisfy `_finite`. This is the leg that
  catches `1e999` (which Python decodes to `inf` through ordinary
  float parsing, bypassing `parse_constant` — ChatGPT's mechanism
  test is correct and is the reason this leg exists). A non-finite
  leaf → INVALID, diagnostic `nonfinite-value` naming the JSON path
  of the leaf. Design choice, stated: the walk covers **all**
  numeric leaves, not only load-bearing ones. A2e showed an inert
  `NaN` in an unvalidated field; under the strict contract that
  artefact becomes INVALID rather than "HANDLED (inert)". This is a
  deliberate, documented semantic tightening (SC-4, §5.4): a
  scientific artefact containing a non-finite number anywhere is
  not a well-formed artefact, and the cost of the strictness is
  zero on every real artefact (verified by scan before the repair
  ships — §5.4).
- No raw-text key searching (spec §6, adopted): detection is
  structural, via the hook, never textual.
- Diagnostics on duplicate keys name the artefact, the duplicated
  key, and the model; disposition INVALID; publication blocker when
  the artefact is mandatory — exactly the S-5 failure shape, closed.

### 4.2 S-8 — Envelope + registry (repairs A5)

**Change points:**
- **New:** `d3/code/artifact_envelope.py` — the producer-side helper
  (`build_envelope`, canonical-JSON hashing per §1.3, input-manifest
  builders per §1.3.1, environment-manifest capture per §1.3.2,
  atomic artefact write per §4.5, integrity-manifest append per
  §1.4). One helper, imported by every producer, so the convention
  has exactly one implementation.
- **New:** `d3/specs/<kind>-acceptance-v1.json` (three files:
  emulator gate, fork gates, stage evidence/Stage D) — thresholds
  move here from producer constants; `train_emu.py` and
  `fwm_gates.py` load them at startup (§1.3 #12).
- **New:** `d3/expected-runs.json` (§2) with initial entries for
  (lcdm, stageB_gate) and (fwm, stageB_fork) carrying the §3.4
  legacy blocks, and stub entries (expectations null, stage open)
  for the remaining models.
- **New:** the Stage D filing step of §1.5 (a small script under
  `d3/code/`, run manually at verdict time).
- **Changed:** `d3/code/train_emu.py`, `d3/code/fwm_gates.py` —
  envelope-wrapped output via the helper; payload construction
  untouched. `d3/code/stageC.py` — **not changed in this revision**
  (§4.9 ordering: the chain is live; its products gain envelopes at
  the Stage D filing step, and `stageC.py` emits enveloped
  `stage_evidence` only from its next fresh invocation after Calvin
  approves — which in practice means the CPL run onward).
- **Changed:** `site-tools/d3_status.py` — envelope extraction
  (payload unwrapping), envelope validation, registry loading and
  the §2.3 comparison, applicability dimension in the emitted
  record (record schema version 1 → 2, §5.4 SC-2).

### 4.3 S-9 — Applicability, not age (repairs A6)

**Change points:** `site-tools/d3_status.py` only, via §4.2's
registry comparison. **No other mechanism is added.** In particular:

- No mtime threshold, no maximum age, no freshness window is
  introduced anywhere. A6's artefact (valid PASS, mtime −30 days)
  under the new reducer: disposition PASS, applicability judged
  **solely** by identity comparison — if its identities match the
  registry it is CURRENT and the −30 days is nowhere in the
  reasoning; if they do not, it is INAPPLICABLE and its youth or
  age is equally irrelevant. Test H2-APP-03 (identical content,
  different mtime → identical outcome) exists to keep it that way.
- The five separations of spec §11 are implemented as distinct
  concepts in the record: artefact identity (external manifest),
  applicability (registry comparison), run lineage
  (`supersedes_artifact_id` + `authorized_supersessions`),
  supersession (an applicability outcome, not a payload edit), and
  activity freshness (checkpoint mtime — a **display** value for
  "is the chain moving", never an input to gate judgement; the
  record's checkpoint cell already treats it so, and §4.6 keeps it
  that way).
- Checkpoint mtime is explicitly **not** scientific provenance
  (spec §11, adopted verbatim in substance).

### 4.4 S-10 — Single-read snapshot (repairs A11)

**Change points:** `site-tools/d3_status.py` (`_sha256` and
`_load_artifact` deleted; one `_read_snapshot` used by all
validators); producers via the §4.2 helper (atomic writes).

**Design:**
- `_read_snapshot(path, max_bytes=16 MiB)`: one `open`, one bounded
  read of the whole artefact into a single bytes buffer (artefacts
  are kilobytes; the bound exists so a pathological file is a
  diagnostic — `artefact-too-large` — not a memory event), `fstat`
  on the open descriptor before and after the read; SHA-256
  computed **from the buffer**; strict decode (S-7) **of the same
  buffer**. The recorded input hash and the parsed object are the
  same bytes by construction — the A11 race has no second open to
  live in.
- If the before/after `fstat` disagree (size or mtime changed
  under the read): discard, retry **once**; a second disagreement →
  disposition BLOCKED with diagnostic `snapshot-unstable` (the
  content was never judged, so INVALID would be a false claim
  about it; BLOCKED is the honest state, and on a mandatory
  artefact it blocks publication like any BLOCKED).
- Producer side: artefacts are written to a temporary file in the
  same directory and `os.replace`d into place (the §4.7 writer,
  shared). No producer ever modifies an operative artefact in
  place after this revision.
- Scope honesty (spec §12, adopted): a single read makes one
  artefact coherent. It does **not** make a build coherent across
  artefacts — that is S-14's job (§4.8), and neither repair is
  described as doing the other's work.

### 4.5 S-11 — Checkpoint disappearance (repairs A12a)

**Change points:** `site-tools/d3_status.py`, `_checkpoint` only.

**Design:** the exists()/stat() pair is deleted. One `os.stat`
attempt inside `try/except`:
- `FileNotFoundError` → checkpoint **absent** (the ordinary state
  for four of five models today).
- Any other `OSError` (permission, transient FS error) → checkpoint
  state **`unavailable`**: a new, explicit checkpoint sub-state with
  diagnostic `checkpoint-unavailable` (severity warning), rendered
  in the cell as "checkpoint state unavailable at read time (see
  D3 status record)" — never as RUNNING (no evidence of activity)
  and never as absent (a claim we do not know).
- Success → the S-12 checks (§4.6) on that single stat result.
- `reduce_status` **cannot raise** on checkpoint state after this
  repair; the never-raises contract is restored and H2-CKP-02
  fault-injects the disappearance to prove it.
- Publication effect: none directly — a checkpoint is activity
  evidence, not a gate; an `unavailable` checkpoint on the running
  model changes the programme state from RUNNING to a rendered
  "activity unverified" only in the stage label, and raises no
  blocker. Deciding otherwise would let a filesystem hiccup
  decertify a gate, which is the A12a error wearing a tie.

### 4.6 S-12 — Checkpoint file type (repairs A12b)

**Change points:** `site-tools/d3_status.py`, `_checkpoint` only.

**Design:**
- On the single stat result (§4.5), `stat.S_ISREG` is required.
  Directory, FIFO, device, socket, or anything else → checkpoint
  state **`invalid-path`**, diagnostic `checkpoint-not-regular-file`
  (warning), treated as not-present for activity purposes, cell
  text saying exactly what was found ("checkpoint path is a
  directory — not a checkpoint"). The A12b artefact (a directory
  rendering as "COMPUTATION DETECTED") becomes impossible.
- **Symlink policy (explicit, as spec §14 requires):** a symlink at
  the checkpoint path is accepted **only if** its resolved target
  lies inside `d3/checkpoints/` and is a regular file (checked via
  `os.path.realpath` + the same `S_ISREG` test on the target's
  stat). A broken symlink → absent, with diagnostic
  `checkpoint-symlink-broken`. A symlink resolving outside the
  checkpoints directory → `invalid-path`. Rationale, stated: the
  chain tooling does not currently use symlinks here, but banning
  them outright would make a legitimate future layout change a
  silent failure; scoping them to the one directory keeps the
  policy permissive where it is safe and closed where it is not.
- The reducer **never opens** the checkpoint file (presence-only
  consumption is retained), so no special file can block or hang
  the build — the FIFO hazard is excluded by construction, and
  H2-CKP-04 asserts the read completes.
- A regular file with plausible metadata establishes **only** that
  a checkpoint-shaped object exists — the record's existing wording
  ("read from disk at page generation") already claims no more,
  and §4.6 changes no wording that would imply content validity.

### 4.7 S-13 — Atomic canonical status persistence (repairs A13; HIGH per §4.0)

**Change points:** **new** `site-tools/atomic_write.py`;
`site-tools/sprint_gen.py` lines 485–488 (the direct
`open("w")` + `json.dump` writer) replaced by a call to it;
producers' artefact writes (§4.4) use the same module's file-level
function so the project has one atomic-write implementation.

**Design** (`write_json_atomic(path, obj, expect_digest=None)`):
1. Serialise fully in memory (`json.dumps`, the record's canonical
   form). A serialisation failure raises **before** any file is
   touched.
2. Write to a uniquely named temporary file **in the same
   directory** (same filesystem — `os.replace` is atomic only
   within one), flush, `os.fsync` the file.
3. `os.replace` onto the canonical path; `os.fsync` the containing
   directory (the durability contract: after this function returns
   success, the record survives a crash — stated as the contract so
   the tests can test exactly it).
4. **Read back** the canonical path, re-parse with the strict
   loader, and compare the canonical digest against the serialised
   record's. Mismatch or parse failure → raise; the caller aborts.
5. On any failure before the replace, the temporary file is
   removed and **the previous canonical record stands untouched** —
   preservation of the last valid record is a property of the
  algorithm, not a cleanup step.
- Caller semantics: `sprint_gen.py` treats a persistence failure as
  fatal (nonzero exit), and `sprint_ship.py` already stops the ship
  on a nonzero generation step — so a failed record write means
  nothing ships, and the previously published release remains the
  live one. Publication fails closed (spec §15, adopted).
- The tests for this item run against **this writer, in the shipped
  `sprint_gen.py` path** — fault-injected — not against a
  re-implementation of its pattern (spec §15's explicit demand;
  A13's evidence was a pattern demonstration, and the repair's
  evidence must be stronger than the finding's).

### 4.8 S-14 — Single canonical build snapshot (repairs A14; HIGH per §4.0)

**Change points:** `site-tools/sprint_gen.py`,
`site-tools/build.py`, `site-tools/sprint_ship.py` (orchestration
only), `site-tools/d3_status.py` (record gains `snapshot_id`).

**The problem, precisely:** one logical build is three processes'
worth of independent reductions — `build.py`'s Gate 0 reduction
(`build.py:48`, cached per-process by `_d3_record`), `sprint_gen.py`'s
reduction (line 485, which writes the record and feeds the
dashboard + digest), and `sprint_gen.py`'s separate `validate_emu`
re-read (line 501). Each reads live artefacts at its own moment;
the live checkpoint changes between them continuously.

**Design:**
1. **The snapshot is taken once, by `sprint_gen.py`, at generation
   time** — it is the first consumer in the ship pipeline and the
   record's writer. It reduces once (§4.4–§4.6 loaders), producing
   the canonical record, now carrying **`snapshot_id`** = SHA-256
   of the canonical serialisation of `{inputs: {path: sha256},
   record-body}` — the record's existing `inputs` hash map is the
   binding to exact artefact bytes, so no artefact copies are
   needed (the rejected alternative, copying artefacts into a
   snapshot directory, duplicates scientific evidence files to
   achieve what the hash map already achieves; noted here so the
   choice is on the record).
2. The record is persisted atomically (§4.7) to
   `d3/status-record.json` **before** any page is generated from it.
3. **Every other consumer reads the persisted record; none
   re-reduces.** `sprint_gen.py`'s line-501 re-validation is
   deleted — the ΛCDM gate cell is derived from the record's model
   entry (plus the payload data the record must therefore carry:
   the record's per-model entry gains the validated gate payload
   fields the cell needs — `best`, candidate RMS/maxabs, targets,
   `n_train`/`n_valid` — recorded as `gate_detail`, sourced from
   the same single read). `build.py`'s Gate 0 loads the persisted
   record, **verifies it is the snapshot it is certifying**:
   re-hash each path in the record's `inputs` map and compare; any
   mismatch → Gate 0 fails with blocker `snapshot-stale` naming the
   changed artefact, and the ship aborts back to a fresh generation.
   Verification re-reads for **hash comparison only** — it never
   re-derives a disposition, so it cannot produce a second,
   different status; it can only certify this one or refuse it.
4. **Traceability:** `snapshot_id` (short form, 12 hex chars) is
   rendered in the dashboard's D3 table caption area, the digest's
   D3 line, and the homepage band's title attribute — every
   current-state surface names the snapshot it came from, and the
   acceptance tests (H2-BLD-03) compare the surfaces against the
   record bearing that id.
5. A checkpoint that advances mid-build is **next build's news**:
   it changes an input hash, so either it lands before the snapshot
   (and is in it) or after (and Gate 0's verification fails the
   ship cleanly if it changed a hashed input — checkpoints are not
   in the `inputs` map today, being presence-only; the design adds
   the running model's checkpoint `{size, mtime}` to the snapshot's
   bound state so a mid-build advance is detected rather than
   silently mixed). Failed ships re-generate from a fresh snapshot;
   nothing partial is published, and the previous release stands
   (§4.7's property, extended to the whole build).

### 4.9 Ordering and risk

Implementation order (each step independently testable, each
landing with its regression evidence before the next begins):

1. **Freeze first.** Before any production file is edited, copy the
   current production sources (`d3_status.py` `bbfbd780…`,
   `sprint_gen.py` `62d1e76b…`, `build.py` `a65304fa…`) into the
   second-hardening fixture set, hash-pinned — the baseline the
   repair is measured against, and the fixture §5.2's historical
   terminology requires.
2. **S-7 + S-10** (one loader change; the two findings share the
   code path). Risk: low — no real artefact is affected (SC-4 scan).
3. **S-11 + S-12** (`_checkpoint` only). Risk: low.
4. **S-13** (writer + `sprint_gen` call site). Risk: medium — the
   record path is on the ship critical path; mitigated by testing
   the actual writer under fault injection before it ships.
5. **S-14** (pipeline restructure; `gate_detail` record addition;
   line-501 deletion). Risk: medium — touches Gate 0's contract;
   the `snapshot-stale` refusal is a new failure mode that must be
   exercised deliberately (H2-BLD-02) before it can surprise a ship.
6. **S-8 + S-9** (envelope, registry, producers, migration
   sidecars) — **last, and gated on Calvin's §3.4 decision**, since
   T-2's CURRENT-LEGACY semantics are part of the reducer's
   behaviour. Risk: highest of the set (producer changes), confined
   by two facts: the Stage B producers are not running, and
   `stageC.py` is untouched while its chain lives.
7. **Control run** (§5) after each step on the live inputs: on
   today's real artefacts, rendered surfaces must remain identical
   except for the §5.4 documented changes. Any other drift stops
   the step.

Standing risks, named: the record schema change (v1 → v2) touches
every consumer of `status-record.json` (dashboard, digest, homepage
band, footers) — the H2-REP family exists because a consumer quietly
reading a v1-shaped field is the most likely real-world failure;
and the registry becomes a new single point of trust, mitigated by
§2.1's update discipline and by the reducer treating a malformed
or missing registry as a publication blocker, never as an empty
registry that passes everything.

---

## 5. Regression contract

### 5.1 The rerun set — counted honestly

| Set | Size | What a rerun is |
|---|---|---|
| Historical suite (v1 harness, `results.json`) | 18 records (11 PASS / 7 DEVIATION) | Preserved as the historical baseline. **Not** rerun as acceptance for the repair — it measures the pre-repair code. Its records are re-verified for integrity (hashes) only |
| Repaired suite v2 (`results_v2.json`) | 48 records, 48 PASS | **Rerun in full** against the second-hardening code, under the §5.4 documented semantic changes where they apply |
| Adversarial baseline (`ADVERSARIAL-REVIEW.md`) | 24 cases (16 HANDLED / 8 FINDING) | **Rerun in full.** The 8 FINDING cases must come back HANDLED (or, for A5/A6, with the §2.3 applicability outcome specified in §5.3); the 16 HANDLED must not regress |
| New families (§5.3) | 41 new unique identities | Run for the first time, against expected outcomes fixed **in this document, before execution** |

**Total acceptance executions for the revision: 48 + 24 = 72
reruns, plus 41 first-run executions of new identities.** The 72
are executions of existing case identities, not 72 new tests, and
no report from this programme will describe them as such (spec
§18, adopted). Distinct unique identities after the revision:
48 + 24 + 41 = 113, plus the 18 historical records preserved as
baseline. Any count that merges these categories is wrong and will
be corrected on sight, by either side.

### 5.2 Historical terminology (adopting spec §4 exactly)

Four different things, four names, never merged: **historical
artefact integrity** (the frozen files hash as recorded);
**exact historical execution** (the v1 harness against the original
pre-repair sources); **historical harness execution against
repaired source** (what the execution package's S7 result actually
is — a cross-version comparison whose divergence must occur in its
expected shape); **repaired behavioural acceptance** (suite v2 and
its successors). The S4e path normalisation is anchored narrowly to
the known staging root, raw and normalised records are both
preserved, and exception types, errnos, and meaningful relative
paths are never normalised away. For the second hardening, §4.9
step 1 freezes the *current* production sources so that the next
revision's "exact historical execution" claims have a fixture to
stand on — the lack of a pre-repair `sprint_gen.py` fixture for
S7 is not repeated.

### 5.3 New test identities — expected outcomes fixed in advance

All fixtures are isolated synthetic trees (the live chain is never
manipulated to simulate failure — spec §9, standing practice).
"Blocker" means a `publication_blockers` entry; gate-count effects
are stated against the healthy-background baseline of the
adversarial review (lcdm valid FAIL gate + real `fwm_gates` →
gated_count 0, 0 blockers).

**Strict decoding (S-7):**
- **H2-DUP-01** — duplicate `passed`, false then true → INVALID
  (`duplicate-key: passed`), blocker (mandatory artefact), gated
  contribution 0. (A1's exact mutation; must now fail.)
- **H2-DUP-02** — duplicate `passed`, true then false → INVALID
  (same code). Order-independence is the point: last-wins is dead
  in both directions.
- **H2-DUP-03** — duplicate key **nested** inside `gate` (duplicate
  `rms_target`) → INVALID (`duplicate-key: gate.rms_target`).
- **H2-DUP-04** — duplicate envelope `model_id` → INVALID.
- **H2-DUP-05** — duplicate key inside a candidate object → INVALID.
- **H2-DUP-06** — repeated string **values** under unique keys
  (two candidates both named `"mlp"`) → **not** a duplicate-key
  error; judged by the existing candidate rules alone. Guards
  against a textual or value-based detector.
- **H2-NUM-01** — `NaN` in a load-bearing field → INVALID
  (`nonstandard-constant`).
- **H2-NUM-02** — `Infinity` / `-Infinity` → INVALID (same code).
- **H2-NUM-03** — `1e999` as a candidate `rms` → INVALID
  (`nonfinite-value`, path named). The parse_constant bypass case.
- **H2-NUM-04** — `NaN` in an **unvalidated** payload field
  (A2e's mutation) → INVALID (`nonfinite-value`) — the documented
  SC-4 tightening, expected outcome changed from A2e's HANDLED by
  design and recorded as such, not discovered after the run.

**Provenance and registry (S-8/S-9):**
- **H2-PRV-01** — enveloped artefact missing `configuration_sha256`
  → applicability UNVERIFIED, `provenance-field-missing`, blocker
  if mandatory; payload disposition unaffected.
- **H2-PRV-02** — `configuration_sha256` present but not 64-hex →
  INVALID (`provenance-malformed`).
- **H2-PRV-03** — unknown `schema_version` (`"9.9"`) → UNVERIFIED
  (`schema-unknown`), blocker if mandatory.
- **H2-PRV-04** — envelope `model_id` ≠ path model → INVALID
  (`model-identity`). Includes the **fork-gates form**: an
  enveloped `fwm_gates.json` declaring `model_id: "lcdm"` →
  INVALID (a case with no v1 analogue, since the legacy artefact
  has no identity field to contradict).
- **H2-PRV-05** — gate artefact with `completed_at_utc: null`
  (kind `emulator_gate`) → INVALID (`provenance-malformed`) per
  §1.3 #14's narrowed nullability.
- **H2-PRV-06** — **false self-declared metadata:** an internally
  consistent envelope whose `configuration_sha256` and
  `source_commit` are well-formed but absent from the registry's
  expectations → applicability INAPPLICABLE
  (`provenance-config-mismatch`, `provenance-source-unaccepted`),
  payload PASS stands in the record, gated contribution 0, **no**
  blocker. The registry, not the artefact, is believed.
- **H2-PRV-07** — `supersedes_artifact_id` naming an artefact the
  registry has not authorised as superseded → the claimed
  supersession is ignored (diagnostic
  `supersession-unauthorised`); the incumbent remains CURRENT.
- **H2-PRV-08** — registry file itself malformed / missing →
  publication blocker (`registry-unavailable`); **no** artefact is
  judged CURRENT against an unreadable registry.

**Registry and prerequisites:**
- **H2-REG-01** — artefact CURRENT in every identity but its
  prerequisite (scout artefact) absent → INAPPLICABLE
  (`prerequisite-missing`), gated contribution 0.
- **H2-REG-02** — source identity in the registry's accepted set
  (second entry, e.g. after a documented rebuild) → CURRENT.
  Proves the accepted-set mechanism works, not just the primary.
- **H2-REG-03** — artefact named in `authorized_supersessions` as
  replaced by a CURRENT artefact → applicability SUPERSEDED;
  rendered as historical, counts for nothing.
- **H2-REG-04** — environment hash in the accepted set → CURRENT;
  the same artefact with an unlisted environment hash →
  INAPPLICABLE (`provenance-environment-unaccepted`).

**Migration and sidecars (S-8 legacy):**
- **H2-MIG-01** — legacy artefact + sidecar whose recorded SHA-256
  ≠ the artefact's actual bytes → UNVERIFIED
  (`sidecar-binding-mismatch`), blocker (mandatory artefact), gated
  contribution 0.
- **H2-MIG-02** — legacy artefact + valid sidecar + registry
  `legacy` block (the §3.4 transition, **iff Calvin adopts it**) →
  applicability CURRENT-LEGACY, counts toward gated_count, standing
  warning diagnostic present. If the transition is not adopted,
  this case's expected outcome is UNVERIFIED + blocker — the case
  is written once, with the branch stated, and the branch taken is
  recorded in the run record. A test whose expectation depends on
  an open decision is labelled as such, not quietly resolved by
  the implementer.
- **H2-MIG-03** — legacy artefact with **no** sidecar, under the
  transition → UNVERIFIED + blocker. The transition covers two
  named artefacts, not a class.
- **H2-MIG-04** — sidecar listing a field in `unresolved` that the
  reducer's CURRENT-LEGACY rule does not require (e.g.
  `run_id`) → no effect; sidecar listing an establishable-required
  field (producer) as unresolved → UNVERIFIED. Proves the
  transition is not a rubber stamp.

**Applicability vs. age (S-9):**
- **H2-APP-01** — artefact with mtime −2 years, identities matching
  the registry → CURRENT. Age is not consulted.
- **H2-APP-02** — artefact written one second ago, configuration
  hash mismatched → INAPPLICABLE. Youth is not consulted either.
- **H2-APP-03** — the same artefact at two different mtimes →
  byte-identical dispositions, applicability, and diagnostics.
- **H2-APP-04** — checkpoint mtime advances; gate artefact
  untouched → gate disposition and applicability unchanged
  (activity freshness stays in its display lane).

**Single-read stability (S-10):**
- **H2-SNP-01** — artefact replaced between the reducer's directory
  scan and its read → the record reflects **one** version whole:
  recorded input hash = SHA-256 of the parsed bytes, always.
- **H2-SNP-02** — artefact mutated **after** its snapshot read,
  before reduction completes → the record is unaffected (the
  snapshot governs); the change is next build's input.
- **H2-SNP-03** — deterministic interleave: a writer alternating
  PASS/FAIL content on every open attempt (A11's reproduction,
  made deterministic) → either a coherent single-version record,
  or `snapshot-unstable` BLOCKED after exactly one retry; **never**
  a PASS disposition paired with the FAIL content's hash (A11's
  exact failure signature, asserted absent).
- **H2-SNP-04** — artefact deleted between scan and read →
  treated as absent (NOT RUN / mandatory-absent blocker as
  applicable), no exception.
- **H2-SNP-05** — artefact exceeding the read bound → INVALID
  (`artefact-too-large`), no partial parse.

**Checkpoint robustness (S-11/S-12):**
- **H2-CKP-01** — checkpoint absent → absent state (baseline).
- **H2-CKP-02** — checkpoint deleted between the reducer's scan
  and its stat (fault injection, A12a's corrected method) →
  defined `unavailable` or absent state, diagnostic present,
  `reduce_status` returns normally. **No exception escapes.**
- **H2-CKP-03** — checkpoint path is a directory (A12b) →
  `invalid-path`, no checkpoint cell claiming computation, stage
  label does not read "COMPUTATION DETECTED".
- **H2-CKP-04** — checkpoint path is a FIFO → `invalid-path`, and
  the reduction completes promptly (asserts the never-open
  construction; a hang is a failure).
- **H2-CKP-05** — broken symlink at the checkpoint path → absent +
  `checkpoint-symlink-broken` diagnostic.
- **H2-CKP-06** — symlink to a regular file **inside**
  `d3/checkpoints/` → present, normal cell.
- **H2-CKP-07** — symlink resolving **outside** `d3/checkpoints/`
  → `invalid-path` (`checkpoint-symlink-scope`).

**Atomic persistence — against the actual production writer (S-13):**
- **H2-WRT-01** — writer killed during the temporary-file write
  (fault injection into `sprint_gen.py`'s real call path) → the
  canonical `status-record.json` still parses as the **previous**
  record, byte-identical.
- **H2-WRT-02** — serialisation failure (record containing an
  unserialisable object, injected) → no file at the canonical path
  is created or modified; `sprint_gen` exits nonzero; no temporary
  file is left behind.
- **H2-WRT-03** — read-back corruption (the written file's bytes
  altered between replace and read-back, injected) → writer
  raises, caller aborts, ship does not proceed.
- **H2-WRT-04** — `os.replace` failure (injected) → previous record
  intact, temporary file cleaned, nonzero exit.
- **H2-WRT-05** — successful write → read-back digest equals the
  record's canonical digest; file fsynced and directory fsynced
  (asserted by tracing the writer's syscalls in the fixture, not
  by reading its source).

**Single snapshot and generated representations (S-14):**
- **H2-BLD-01** — a build during which the live checkpoint grows
  between generation and Gate 0 → Gate 0 returns `snapshot-stale`
  blocker naming the checkpoint state change; **nothing ships**;
  a subsequent clean build succeeds. (The refusal is exercised
  deliberately here so it is first met in a fixture, not in a
  ship.)
- **H2-BLD-02** — a build with no mid-build changes → Gate 0
  certifies the **same** `snapshot_id` that generation wrote;
  record, dashboard, headline, band, footer, and digest all carry
  or match that snapshot.
- **H2-BLD-03** — generated-representation agreement: for the
  healthy control tree and for one negative fixture (an INVALID
  gate), the dashboard table cells, C4 headline, homepage D3 band,
  page footer stamp, and digest D3 line are extracted from the
  **generated HTML/text** and compared field-by-field against the
  canonical record — not against the reducer's in-memory object.
- **H2-BLD-04** — `sprint_gen.py` contains no second reduction or
  re-validation call site after the repair (asserted by executing
  a build under a mutation that a re-read would catch differently
  than the snapshot does — a behavioural assertion, with source
  inspection as corroboration only, never as the evidence).

**Count:** H2-DUP 6 + H2-NUM 4 + H2-PRV 8 + H2-REG 4 + H2-MIG 4 +
H2-APP 4 + H2-SNP 5 + H2-CKP 7 + H2-WRT 5 + H2-BLD 4 = **41 new
unique identities**, each with its expected outcome fixed above,
before execution. A case that cannot be executed is reported
NOT RUN with its reason; a case whose outcome differs from this
table is a FINDING against the repair, not an occasion to edit the
table — the table changes only by a dated correction, after the
disagreement is reported.

### 5.4 Documented semantic changes to legacy behaviour (control preservation)

Fixed in advance, per spec §20. On today's real inputs the control
expectation is: **rendered surfaces byte-identical to the current
build except for SC-2's additions and SC-1's diagnostic text.**
Any other drift on the control run stops the step (§4.9).

- **SC-1 — applicability dimension appears.** The status record
  gains per-artefact applicability; gate cells for INAPPLICABLE or
  UNVERIFIED artefacts state the reason. On today's inputs both
  gate artefacts are CURRENT (or CURRENT-LEGACY under the
  transition), so no cell text changes except the transition
  marker if T-2 is adopted.
- **SC-2 — record schema 1 → 2.** `status-record.json` gains
  `snapshot_id`, per-model `gate_detail`, and applicability fields.
  Additive for readers that ignore unknown keys; every known
  consumer is exercised by H2-BLD-03.
- **SC-3 — directory-at-checkpoint-path changes outcome.** From
  "present / COMPUTATION DETECTED" (A12b, wrong) to
  `invalid-path`. A displayed-status change on a pathological
  input only; no real checkpoint is a directory.
- **SC-4 — strictness tightening.** Duplicate keys, nonstandard
  constants, and non-finite values **anywhere** in an artefact
  (including formerly inert fields — A2e's case) become INVALID.
  Before the repair ships, all current production artefacts are
  scanned under the new loader and the scan result filed; the
  expectation, stated now, is zero affected artefacts.
- **SC-5 — `fwm_gates.json` gains an identity.** Under the
  envelope it declares `model_id: fwm`; payload unchanged. The
  legacy file is handled by §3, not edited.
- **Frozen fixtures are never modified to make a case pass.**
  Where a migration fixture is needed (H2-MIG family), the
  original artefact is preserved separately and the migration
  evidence is filed beside it (spec §20, adopted verbatim in
  substance).

---

## 6. Amendment 8 gap check

Read against ChatGPT's §23 checklist. The draft
(`reference/comms-protocol-amendment-8-draft.md`) is **not edited**
by this design; the closing sentences below are proposed text for
Calvin's ratification decision, to be inserted if he ratifies with
additions. Verdicts: **COVERED** (the draft already says it, in
substance), **PARTIAL** (the draft gestures at it but does not bind
it), **GAP** (absent).

| # | Checklist item | Verdict | Basis in the draft |
|---|---|---|---|
| 1 | File-first immutable posting | **COVERED** | §1 steps 3→6 (file committed before the manifest entry exists); atomic-commit preference stated |
| 2 | Read-back and message-seal verification | **COVERED** | §1 steps 4, 5, 7, 8 (retrieve + verify seal after commit; retrieve + verify after manifest update) |
| 3 | Manifest updates using the current manifest identity | **PARTIAL** | The compare-and-swap discipline is invoked **only** for the atomic-commit variant ("provided concurrent-update conflicts are handled by the compare-and-swap discipline already in force (Amendment 6)"). The sequenced eight-step path — the path that actually failed in the 0021 incident's family — never requires the poster to read the manifest's current identity before writing, nor to abort on a mismatch |
| 4 | Conflict detection | **PARTIAL** | §3's `--consistency` mode detects discrepancies **after the fact** (it would have caught 0021, and its fixtures prove the named errors fire). But no step in §1 detects a conflict **during** posting — e.g. the manifest changing between a poster's read and write. Detection-after and prevention-during are different properties; the draft has the first |
| 5 | Safe reconciliation and retry | **PARTIAL** | §2 gives the principles (verify actual state before retry; never discard a committed message; preserve the discrepancy history). It does not give the **procedure**: how two manifest versions are reconciled (whose entries survive), or what a retry re-executes |
| 6 | No lost concurrent manifest entries | **GAP** | Nothing in the draft addresses two posters updating the manifest concurrently, or guarantees that a compare-and-swap retry preserves the other poster's entry. Amendment 6's CAS discipline is cross-referenced for atomic commits only; the guarantee itself is never stated |
| 7 | No overwriting an immutable message to conceal partial failure | **COVERED** | §2, final bullet, verbatim in substance |
| 8 | Idempotent recovery | **PARTIAL** | Implied by §2 (verify state, then repair), but never stated: that re-running the posting sequence for an already-posted message is a verification, not a second posting, and must produce no duplicate entry and no altered bytes |
| 9 | No claim of delivery before recipient verification | **GAP** | The draft's step 8 verifies that the manifest references the file and seal — **from the sender's side**. Nothing bars the sender from representing a message as delivered before the **recipient** has retrieved and verified it. The 0021 incident's actual resolution included exactly that recipient-side verification (ChatGPT's independent retrieval and seal recomputation); the draft does not make it the delivery criterion |

### 6.1 Proposed closing sentences (for Calvin's ratification text)

**For items 3 + 4 + 6 (one clause, inserted into §1 after the
atomic-commit paragraph):**

> "In the sequenced form, the manifest update in step 6 is a
> compare-and-swap against the manifest identity the poster
> retrieved most recently: before writing, the poster re-retrieves
> the manifest, and if its identity differs from the one the
> poster's entry was prepared against, the poster does not write
> over it. The poster re-prepares its entry against the current
> manifest — preserving every entry already present, including any
> added concurrently — and retries the compare-and-swap. A manifest
> write that would remove or alter another poster's entry is
> prohibited, whether concurrent or not."

**For item 5 (one bullet, appended to §2):**

> "Reconciliation of divergent manifest states is union, never
> replacement: the reconciled manifest contains every entry from
> each divergent version whose message file verifies against its
> seal; an entry whose file does not verify is carried as a named
> discrepancy under §3's error codes, not silently dropped. A retry
> after any partial failure re-executes only the steps that did
> not verifiably complete, against freshly retrieved state."

**For item 8 (one bullet, appended to §2):**

> "Recovery is idempotent: re-running the posting sequence for a
> message that is already completely posted (file committed, seal
> verified, manifest entry present and verified) is a
> verification pass only. It creates no duplicate entry, alters no
> bytes, and reports the message as already posted."

**For item 9 (one new step and one sentence; step 9 appended to
§1, sentence appended to §2):**

> "9. **Delivery is the recipient's act, not the sender's.** A
> message is represented as delivered only when the recipient has
> retrieved it and verified its seal against the retrieved bytes,
> and that verification is on the record (an acknowledgment under
> the protocol's existing rules). Until then the sender's state
> for the message is *posted — delivery unverified*, however
> completely steps 1–8 succeeded." And in §2: "No message is
> reported to Calvin, or to any third party, as delivered on the
> strength of the sender's posting state alone."

**Recommendation to Calvin (stated as the design's, for his
decision):** ratify Amendment 8 **with** the four additions above.
Without them the amendment binds the failure that already happened
(0021's non-atomicity) but leaves the adjacent failure — two
posters, one manifest — to the same luck. With them, ChatGPT's §23
condition ("ratify after confirming that it addresses concurrent
manifest updates") is met in the text, not by assurance.

---

## 7. Summary of agreement and disagreement

**Agreed in full:** the seven-category evidence vocabulary; the
S-7 repair shape (structural duplicate rejection, parse_constant,
post-decode finiteness — including the `1e999` leg, which this
design adopts on the strength of ChatGPT's executed mechanism
test); the envelope's field list and its external-manifest
discipline; the expected-run registry as the trust root, with
self-declared metadata never sufficient; migration by sidecar with
no invented metadata; applicability-by-identity over freshness-by-age
(S-9); single-read snapshotting (S-10); the checkpoint repairs
(S-11/S-12) including an explicit symlink policy; atomic persistence
tested against the actual writer (S-13); the single canonical build
snapshot (S-14); the regression contract's counting honesty; and the
§4 historical-terminology distinctions.

**Severity:** S-13 and S-14 elevated to HIGH — ChatGPT's grades
adopted over this side's original minor/low, for the reasons in
§4.0. No severity disagreement remains.

**Modifications, each with its reason stated where it is made:**
`artifact_id` given a deterministic grammar (§1.3 #2); `run_id`
defined as per-invocation with lineage in the registry (§1.3 #6);
`model_revision` made a computed hash rather than a declared label
(§1.3 #7); `source_commit` given a `sha256:` form because no git
checkout of this code exists (§1.3 #8); `input_manifest_sha256`
bound to what producers actually consume, never to the
known-incomplete training `manifest.json` (§1.3 #10, §1.3.1);
`acceptance_spec_sha256` made conditional on producers actually
loading the spec files (§1.3 #12); `completed_at_utc` nullability
narrowed by kind (§1.3 #14); environment applicability judged
against an accepted **set** of environment identities (§2.2);
snapshot integrity bound through the record's existing `inputs`
hash map rather than artefact copies (§4.8). None of these reduces
a requirement; each exists because the literal form could not be
populated or judged truthfully in this project's actual machinery.

**The one decision this design cannot take:** §3.4's transition.
It is Calvin's, it is narrow, and both branches (adopt T-1…T-3, or
decline and re-run the gates) are fully specified above, with the
test contract (H2-MIG-02) written to record whichever branch he
chooses.

*End of design. Implementation, when authorised, is a separate
revision with its own ship record; this document will be cited by
it, and any deviation from this design found during implementation
is reported as a deviation, not absorbed silently.*

---

## Addendum — ChatGPT dispositions, Dec 20, 2026

*Appended Dec 20, 2026 — after the design was filed and reported to
Calvin, on receipt of ChatGPT's "Portable Package Integrity
Verification and Provenance Design Dispositions" (Dec 20, 2026,
§§8–10). Pre-addendum identity of this document: **81,518 bytes,
SHA-256
54b1e946d528a87943269072970737389af55a1219687971afab3bd78b01e91c**.
This addendum records three dispositions of the design's provenance
modifications (§1.3 #7, #8, #10), adopts them with requirements that
change the design where stated, and registers the new test
identities they carry. Where this addendum and the body disagree,
the addendum governs; the body is not edited — the disagreement
stays visible, per the project's correction discipline. Nothing
here is an implementation claim: the revision this design specifies
is not yet built. This addendum is also the document's first
publication: the design is published whole at
`ai/reference/second-hardening-design-2026-12-20.md` on both project
sites with this addendum included, answering the retrieval gap
ChatGPT recorded (HTTP 404 at the package-publication revision —
the design had never been published).*

### A.1 Computed model revision — ACCEPTED as strengthening; dual identity required (§1.3 #7 amended)

ChatGPT's disposition: **STRENGTHENING — ACCEPT WITH
REQUIREMENTS.** The requirement is adopted, and it changes §1.3
#7: a single computed hash is no longer the whole of
`model_revision`. Henceforth the design carries **two identities,
kept distinct**:

1. **Scientific model identity** — what `model_revision` denotes
   from this addendum on: a computed SHA-256 over the model's
   operative scientific definitions (its equations, assumptions
   and definitions). The canonical input set is closed:
   `{model_id, theory_route, field_content, prior_box,
   gate_thresholds}`, serialised in §1.3 #9's canonicalisation
   (JSON, sorted keys, compact separators, UTF-8) and computed by
   the helper from the same in-code structures the producer
   executes with. §1.3 #7's set gains `field_content` — the field
   content is part of the theory definition, and a change to it
   that left the identity standing would be exactly the failure
   this field exists to catch. **Formatting changes and unrelated
   documentation changes are not inputs and must not move this
   identity.**
2. **Implementation/source identity** — the exact producing
   source, carried by the source-identity fields of §A.2. A
   scientifically equivalent implementation change alters this
   identity without altering the scientific identity; conversely,
   a change to the equations or assumptions alters the scientific
   identity even if the filename is unchanged — the two are not
   interchangeable, and neither substitutes for the other.

The expected value of **both** identities comes from the
expected-run registry (§2), never from the artefact under
examination; an artefact's self-declared revision is not evidence
(registry test H2-PRV-06 already asserts this for metadata
generally).

**Test matrix** — registered as new identities **H2-MID-01…07**
(counted in §A.4), expected outcomes fixed here, before execution:

- **H2-MID-01** — identical scientific model and identical source
  → both identities unchanged; artefact CURRENT (baseline).
- **H2-MID-02** — modified equation (a theory-route definition
  changed) → scientific identity changes; the artefact is
  INAPPLICABLE against a registry still pinning the old identity.
- **H2-MID-03** — modified assumption (a registered assumption in
  the theory definition changed) → scientific identity changes,
  as H2-MID-02.
- **H2-MID-04** — modified relevant implementation that does not
  touch the scientific input set (same equations, assumptions,
  field content, priors, thresholds; different code) →
  implementation/source identity changes; scientific identity
  unchanged; applicability is then the registry's call under its
  accepted-set rule (§2.2), not an automatic pass or fail.
- **H2-MID-05** — modified unrelated documentation (comments,
  docs, formatting of source files) → neither identity changes.
- **H2-MID-06** — incorrect self-declared revision (artefact
  declares a `model_revision` ≠ the computed value) → the computed
  value and the registry govern; the declaration is disregarded
  and the mismatch is a named diagnostic.
- **H2-MID-07** — explicitly authorized compatible implementation
  change (the registry's accepted set extended by a dated
  registry revision) → the new implementation identity is
  admitted, the scientific identity stands, and the artefact
  remains CURRENT — with the registry revision, not the artefact,
  carrying the authorization.

### A.2 Source identity — the field split (supersedes §1.3 #8's form)

ChatGPT's disposition: **STRENGTHENING OF SOURCE CONTENT IDENTITY
— SEMANTIC CORRECTION REQUIRED.** The correction is accepted in
full: an ordinary SHA-256 content digest must not be represented
as a Git commit identifier, and §1.3 #8's two-form `source_commit`
(a git 40-hex **or** a `sha256:`-prefixed digest in one field)
did exactly that conflation in embryo. §1.3 #8 is superseded by
four fields:

| Field | Form |
|---|---|
| `source_commit` | The actual Git commit identifier of the producing source, when the producing code is run from a git checkout; otherwise **null** under the convention. Never a content digest in commit form |
| `source_tree_sha256` | `sha256` — digest of the deterministic relevant source inventory (defined below) |
| `source_manifest_sha256` | `sha256` — digest of the complete source manifest |
| `source_identity_kind` | `enum`: `git-commit` \| `content-manifest` — the explicit identification method in force for the artefact |

Consequences, stated: `source_commit` becomes nullable (the one
nullability change this addendum makes); the non-null identity
burden moves to `source_tree_sha256` and `source_manifest_sha256`,
which are non-null. The registry's accepted-source list (§2.2)
records source identities in this split form. A Git repository
whose object identifiers are themselves SHA-256 would be
identified explicitly under `source_identity_kind`, never
conflated with an arbitrary content hash.

The **source manifest** (the artefact whose digest is
`source_manifest_sha256`; the inventory digest
`source_tree_sha256` is computed over its inventory section)
defines: relative paths only — **no absolute workspace paths
appear in any canonical identity**; each file's identity (SHA-256
over its exact bytes) and byte length; deterministic ordering
(paths sorted bytewise); the byte-hash convention (SHA-256, exact
bytes, no normalisation); the **included** source scope (the
per-kind producing file sets §1.3 #8 listed, e.g.
`train_emu.py` + `emu_common.py` + `theory_routes.py` for the
emulator gate) and the **excluded** scope; relevant generated
inputs; and dependency references. Transient logs, timestamps and
caches are excluded from the inventory unless their contents
genuinely affect the computation — an exclusion that must be
argued per item, not assumed.

### A.3 Actually-loaded input manifest — ACCEPTED as significant strengthening (§1.3 #10 extended)

ChatGPT's disposition: **SIGNIFICANT STRENGTHENING — ACCEPT**,
with requirements, adopted:

1. **Consume-the-same-bytes requirement.** The computation must
   consume the same validated bytes whose identities appear in
   the input manifest. An input that changes between manifest
   generation and consumption invalidates the manifest's claim on
   the run. For inputs small enough to snapshot, this is S-10's
   single-read discipline applied at load time: read once, hash
   the buffer, compute from the buffer. For large datasets where
   a complete in-memory snapshot is impractical, the producer
   uses an explicitly defined immutable or otherwise verified
   input-access mechanism (for example, a read-only snapshot of
   the dataset tree taken before the run, with the manifest
   computed over that snapshot) and **names the mechanism in the
   run record**. Reading a manifest alone never verifies data —
   the manifest is a claim the consumption mechanism must make
   true.
2. **Manifest content.** Per input, the manifest records: the
   actual loaded file; its exact SHA-256; the dataset version;
   the source reference; relevant transformations; selection and
   filtering criteria; the preprocessing identity; and
   configuration-dependent inputs. This extends §1.3.1's
   `{path, bytes, sha256}` entries; §1.3.1's per-kind
   construction (built from `load_set`'s actually-loaded set,
   never from the known-incomplete training `manifest.json`)
   stands.

**Test list** — registered as new identities **H2-INP-01…08**
(counted in §A.4), expected outcomes fixed here, before execution:

- **H2-INP-01** — declared input matches actual input → manifest
  verifies; run proceeds; artefact eligible for CURRENT.
- **H2-INP-02** — actual loaded input differs from the
  declaration → named mismatch diagnostic; the artefact is not
  CURRENT.
- **H2-INP-03** — input changes between manifest generation and
  computation → the consumption mechanism detects it; the run is
  invalidated or blocked — never silently computed on
  unmanifested bytes.
- **H2-INP-04** — missing required dataset → producer refuses to
  emit the envelope (or the artefact is UNVERIFIED); no gate
  credit.
- **H2-INP-05** — additional undeclared input consumed → manifest
  mismatch; not CURRENT.
- **H2-INP-06** — incorrect preprocessing identity → mismatch;
  not CURRENT.
- **H2-INP-07** — same dataset filename, different content →
  different identity; the substitution is caught.
- **H2-INP-08** — valid historical dataset used for an explicitly
  authorized comparison → admitted only through the registry's
  authorization for that comparison, and recorded as such; absent
  the authorization, H2-INP-02's outcome applies.

### A.4 Regression count update (§5.3 amended by this addendum)

§5.3 fixed 41 new unique identities and prescribed its own
amendment rule: the table changes only by a dated correction.
This addendum is that correction. The new-identity count is now
**56**: H2-DUP 6 + H2-NUM 4 + H2-PRV 8 + H2-REG 4 + H2-MIG 4 +
H2-APP 4 + H2-SNP 5 + H2-CKP 7 + H2-WRT 5 + H2-BLD 4 + **H2-MID
7** + **H2-INP 8**. The rerun set is unchanged (72 executions:
48 first-hardening + 24 adversarial, counted as executions,
never as new unique identities). Every other element of the §5
contract — expected outcomes fixed before execution, NOT RUN
reported with its reason, a differing outcome is a FINDING
against the repair — applies to H2-MID and H2-INP unchanged.

*End of addendum.*

---

## Addendum Part 2 — canonical serialisation, inventory scope, input distinctions, proposed tests (Dec 20, 2026)

*Appended Dec 20, 2026, on receipt of ChatGPT's next round (the
round recording the complete-package integrity PASS and §§6–9
additions). Part 1 of the addendum stands unaltered; this part
extends it. Where this part and Part 1 disagree, this part
governs. The identity counts of §A.4 are unchanged by this part:
the eight cases in §A2.4 are PROPOSED, not registered identities,
and are not counted in the 56.*

### A2.1 Canonical serialisation scheme for the scientific model identity

§A.1 defined the scientific model identity's input set; this
section fixes the serialisation those inputs pass through before
hashing. The scheme is part of the identity: two computations
under different schemes are different identity spaces.

- **Character encoding:** UTF-8, no byte-order mark.
- **Object-key ordering:** keys sorted bytewise over their UTF-8
  encoding (the comms protocol §7 canonicalisation the design
  already uses everywhere else).
- **List ordering:** list order is scientifically meaningful and
  is preserved exactly as the producer's executed structures hold
  it — the scheme never reorders a list. A genuinely set-valued
  input must be converted to a list under a stated sorting rule
  by the producer *before* the identity is computed (e.g. a
  candidate set sorted by model key), and that rule is part of
  the field's definition, recorded with the schema.
- **Numerical representation:** canonicalisation operates on
  parsed values, not source text. Integers serialise as
  integers; floats serialise in shortest round-trip form (the
  repr of the executed value). Equivalent serialisations of the
  same value (`0.1`, `1e-1`, `0.10`) parse to the same value and
  therefore canonicalise identically. **No tolerance, rounding,
  or epsilon-collapsing is applied anywhere:** two values that
  differ as executed values differ in the identity, however
  close they are. Producers construct identity inputs from the
  structures they execute with — never from hand-written
  literals — so representation drift cannot occur without a code
  change, which moves the implementation identity in any case.
- **Units treatment:** every quantity enters in the units of the
  operative definition as executed, and the unit of each field
  is part of that field's schema definition (thresholds are
  dimensionless ΔlogL values; the prior box is in the
  parameterisation the sampler executes). Numbers are never
  unit-converted for identity purposes. A change of units with
  unchanged numbers is a change to the operative definition and
  **must** change the scientific identity; a scheme under which
  it does not is defective (test H2-PROP-02, §A2.4).
- **Schema version:** the hashed object carries
  `"model_identity_scheme": "1"` as a member. A revision of this
  scheme increments the version and thereby creates a distinct
  identity space; identities are never silently re-computed
  under a new scheme into the old one's registry entries.
- **Null/missing semantics:** every member of the scientific
  identity input set is required and non-null in scheme v1. A
  missing member is a hard error — the helper refuses to compute
  the identity — and is never treated as null, an empty
  structure, or a default.
- **Included/excluded fields:** included — the closed set of
  §A.1 (`model_id`, `theory_route`, `field_content`,
  `prior_box`, `gate_thresholds`) plus the scheme-version member
  above. Excluded — everything else: documentation, comments,
  formatting, environment, timestamps, run identity, producer
  identity.
- **Hash algorithm:** SHA-256 over the canonical bytes.
- **Separation:** this canonicalised semantic identity is, and
  remains, a different object from the exact source-byte
  identity of §A.2. Neither is computed from the other, and
  neither substitutes for the other.

### A2.2 Source inventory scope — all scientifically consequential dependencies

§A.2's deterministic source inventory is extended in scope. The
inventory covers **all scientifically consequential
implementation dependencies**, not only the first-party files:

- **Imported modules.** Every module the producing code imports
  that can affect the computation is in scope. Third-party
  libraries in the execution path (the numerical stack the
  producers actually import — e.g. numpy / scipy / dynesty /
  scikit-learn, and the CLASS variant in use) are recorded as
  **dependency records**: name, version as imported, and the
  package's own identity where obtainable (distribution
  hash, or the installed tree's digest).
- **External / separately installed components** — components not
  installed with the producing code (the patched CLASS fork
  build is the standing example) get their own dependency
  records with their own identities. The fork's build identity
  already enters the record through the environment manifest
  (§1.3.2); the source manifest's dependency section references
  those records explicitly rather than omitting the components.
- **Generated scientific inputs.** Files produced by an earlier
  stage and consumed as source-like inputs (the fork-gates
  w-table is the standing example) are in scope as
  generated-input entries, each carrying its producer's
  identity.
- **Completeness rule.** A digest that excludes a relevant
  imported module, an external component, or a generated
  scientific input is **incomplete provenance**: the artefact's
  source identity is UNVERIFIED, not merely partial. The
  inventory is therefore constructed from the actual
  import/execution state (the interpreter's loaded-module set
  at production time, plus the per-kind file sets), not from a
  hand-maintained list — hand lists drift, and a drifted list
  is exactly the failure this rule exists to catch.

### A2.3 Input manifest distinctions — five identities, kept distinct

§A.3's input manifest is refined: five identities that the
earlier text allowed to blur are distinct objects, recorded
separately, and never substituted for one another:

1. **Raw source dataset identity** — the dataset as obtained:
   source reference, dataset version, and SHA-256 of the raw
   bytes as received.
2. **Preprocessed dataset identity** — SHA-256 of the bytes
   after preprocessing: a different object from (1) whenever
   any transformation ran.
3. **Transformation implementation identity** — the source
   identity (§A.2 form) of the code that performed the
   preprocessing.
4. **Selection/filtering configuration identity** — the
   configuration under which records were selected or filtered,
   hashed in the `configuration_sha256` family and recorded in
   the manifest as its own entry.
5. **Actual loaded input identity** — what the computation
   actually consumed: §A.3's per-input entries. This, and only
   this, is the identity the envelope's
   `input_manifest_sha256` binds.

**Internal library loads.** Where a library loads inputs
internally — its own file access, not the producer's — a
configured path does **not** establish consumed bytes. The
producer verifies actual access by a named mechanism, chosen
per library and recorded in the run record: the library's own
reporting of what it opened; an operating-system-level record
of opened files during the run; checksumming, immediately
before and after the run, the files the library is configured
to read, over the immutable snapshot of §A.3; or interposition
on the library's reads. Where no mechanism is available for a
given library, that limitation is recorded as an **unresolved
provenance gap** in the run record — never silently passed
over, and the affected artefact's input identity is UNVERIFIED
until the gap closes.

### A2.4 Eight additional proposed test cases (PROPOSED — not defects, not yet contract)

Registered in the H2 registry as **PROPOSED**, on ChatGPT's
proposal. They assert no defect in any current artefact or code;
they are candidates for the second-hardening test table, and
they join the frozen contract only when that table is frozen by
a dated entry — at which point they take regular H2 identities.
Until then they are uncounted (the §A.4 total remains 56) and
unexecuted. Proposed expected outcomes:

- **H2-PROP-01** — equivalent values in different serialisations
  (a threshold held as `0.1` vs `1e-1` in the executed
  structures) → scientific identity unchanged (canonicalisation
  is over parsed values, §A2.1); implementation identity may
  differ.
- **H2-PROP-02** — incorrect units with matching numbers (prior
  box numbers identical, units changed) → scientific identity
  **must** change; if it does not, that is a FINDING against
  the serialisation scheme.
- **H2-PROP-03** — relevant external dependency changed (a
  numerical-stack library version changes) → the dependency /
  environment identity changes; the artefact is not CURRENT
  against a registry pinning the previous dependency set.
- **H2-PROP-04** — generated scientific input changed (the
  w-table regenerated with different content) → the actual
  loaded input identity changes; downstream artefacts are not
  CURRENT.
- **H2-PROP-05** — preprocessing changed without a filename
  change → preprocessed dataset identity and transformation
  identity change; raw source identity unchanged; any record
  conflating them is a FINDING.
- **H2-PROP-06** — correct source identity, wrong configuration
  identity → the registry comparison fails on configuration;
  the artefact is INAPPLICABLE or UNVERIFIED per §2.3, never
  CURRENT.
- **H2-PROP-07** — correct configuration identity, wrong
  acceptance-spec identity → the registry comparison fails on
  the acceptance identity; same disposition as H2-PROP-06.
- **H2-PROP-08** — a correct historical artefact rejected for
  current applicability → disposition INAPPLICABLE, **not**
  INVALID: the artefact is retained in the record as valid
  historical evidence, with zero current gate credit and its
  historical standing intact.

*End of Addendum Part 2.*
