# Status Glossary — Tim Project

**Extracted/compiled from:** `PROJECT-RULES.md` (Rules 11, 16, 24, 30), `reference/project-bible.md` (§§0.1, 2, 4, and the claim-ledger status vocabulary), `reference/nasa-cern-benchmark.md` tagging as summarised in the Bible and cross-walk, `reference/chatgpt-research-crosswalk.md`, `QUEUE.md` items 8, 10, and `reference/comms-protocol.md` §§4–5 on 2026-12-19
**Update discipline:** append-only with date + source; statuses change only with a filed source

> Extraction only — no new facts. Definitions below are drawn from the record's real usage; the "Used in" line cites where each status actually appears. A status describes only what it says — never imply a higher status from a lower one.

## 1. The evaluation ladder

A claim sits at one rung without implying any higher rung. The ladder is compiled here from the distinctions the record actually enforces (mathematical checks, physical/derivation checks, data comparisons, evidence comparisons, independent reproduction, and registered-prediction scoring are treated as separate achievements throughout the Bible, cross-walk, and QUEUE).

| Rung | Definition (crisp) | What it does NOT imply | Used in |
|---|---|---|---|
| 1. Mathematically consistent | The equations/arithmetic are internally coherent: dimensions check, algebra and code reproduce as printed, no self-contradiction, stability quantities (where computed) have the claimed signs at the level computed | That the quantities are derived rather than input, that the model matches data, or that anyone else has reproduced it | Bible claim ledger passim (e.g. L-01/L-03 "HOLDS (structure)" / at background-linear level; L-07 "HOLDS arithmetically" with input-scale status); v23.1 photon derivation L-56 |
| 2. Physically valid | The claim follows from the stated action/principles by a real derivation — not inserted, defined into existence, or relabelled. Inputs are labelled inputs; a claim that inputs what it claims to explain fails this rung (Rule 30) | Observational success; a consistent-but-input claim (e.g. a fitted V₀) does not reach this rung as a derivation | PROJECT-RULES Rules 29, 30; Bible L-13/L-14/L-15 (FAIL as derivation), L-29 ("M_DM = 0" FAILS as an elimination), L-37 (HOLDS as algebra) |
| 3. Observationally compatible | The model's numbers do not contradict the measured values/bounds it has actually been compared against, at the precision and dataset named | Statistical preference over rivals, or compatibility with datasets never run (e.g. no full CMB likelihood has been run for any version — Bible L-21) | Bible §§2, 4 (predictions graded CONSISTENT against named bounds); benchmark head-to-head rows; QUEUE item 5/8 gate results |
| 4. Statistically preferred | On a named instrument/dataset stack, the model's scored fit/evidence beats the named comparators by the stated Δχ² / Δln Z / ΔAIC, with parameter counts stated | Compatibility in general, or preference on any other stack; a ΔAIC headline that rests on a CONSISTENT — NOT SCORED term does not reach this rung (see §4) | Algorithm v1/v2 scores (Bible §1.4, L-17/L-18); D2 evidence (+6.33/+6.31 vs ΛCDM, tie vs CPL — QUEUE item 1); BPL-EFT v3.1 matrix ruling that ΔAIC = −2.25 is barred (QUEUE item 10) |
| 5. Independently reproduced | An independent party/codebase, from the stated inputs, recomputes the same result to the stated precision — agreement is evidenced, not assumed | That the underlying claim is true; reproduction of a defective computation reproduces the defect (provenance ≠ validity, v001 memo §3 caveat) | Cross-walk §3 (CG-003 digit-exact D2 background reproduction; CG-001/CG-002/CG-006 agreements); V-001; ASSIGN-2026-0001 is the open attempt to reach this rung for the BPL-EFT growth result |
| 6. Empirically confirmed | A prediction registered in advance is scored against subsequently arrived / independently held data and holds on its registered clauses (Rule 11: validated data is the judge; predictions registered in advance and scored when data arrives) | Anything about unregistered or retrofitted claims; a FIT or a consistency check is not a confirmation | Bible §4 registered-predictions ledger (P-25 CONFIRMED on corrected numbers; P-04/P-05 etc. UNSCORED until data arrive); PROJECT-RULES Rule 11 |

## 2. Claim grades (per-claim verdicts)

Rule 16: "Every claim gets a verdict: holds up / partly / doesn't hold up / can't verify. 'Can't verify' is a real verdict, not a failure — never upgrade it without evidence."

| Grade | Definition | Used in |
|---|---|---|
| Holds up | The claim survives independent recomputation / checking as stated | All round reports' score lines, e.g. v7.5: 58 claims 9/22/17/10 (hold/partly/don't/can't verify) — Bible §1.1 |
| Partly | Part of the claim holds and part does not, or it holds only under a qualification stated in the report | All round reports; e.g. UDO-EFT v19.5: 0 hold fully / 10 partly / 5 don't / 9 can't verify — Bible §1.3 |
| Doesn't hold (up) | The claim fails recomputation, contradicts primary data, or contradicts the paper's own code/text | All round reports; Bible §3.3 H-ledger |
| Can't verify | The record does not contain enough (code, residuals, inputs, derivation) to check the claim. A real verdict — never upgraded without evidence (Rules 16, and Bible §0.2 caution 6) | All round reports; e.g. v23.1 Φ constants never printed → can't verify (Bible §1.3) |

**Ledger-internal statuses** (Bible §2 claim ledger — finer-grained than the four grades, used only inside the ledger): HOLDS / PARTLY / FAILS / INPUT (asserted, not derived) / OPEN (genuinely undecided, computation owed) / CLOSED (route proved impossible or falsified). Defined in Bible §2 headnote.

**Constructive-work tags** (Rule 24): every step in Muse's unification work is tagged **DERIVED / ASSUMED / OPEN**. Used in: unification working paper and successors (Bible §1.4).

## 3. Benchmark tags

Every empirical claim in benchmark-tagged documents is tagged one of:

| Tag | Definition | Used in |
|---|---|---|
| PREDICTION | A number the framework produces before/without fitting it to the datum it is compared against; scoreable against data | Standalone v2/v3 (benchmark-first redo: "every claim tagged PREDICTION / FIT / INPUT / NO STATEMENT"); NASA & CERN benchmark §5; V4 census (Bible §1.4) |
| FIT | A number obtained by adjusting a parameter/function to land on the measured value (e.g. θ_* via chosen n_dis; H₀,local via reverse-engineered γ_dis; V₀ shot to hit Ω_DE,0) | Benchmark rows 1, 4; Bible L-23, L-24, L-25 |
| INPUT | A number/structure asserted or inserted, not derived (e.g. M_gal scale per Rule 29; gauge group; M_DM = 0 slot occupied by ω_A,stiff) | Benchmark; Bible L-08, L-09, L-27, L-41 |
| NO STATEMENT | The document makes no claim/computation on that row at all (e.g. κ_λ in every version; V4's own S₈ before D2) | Benchmark row 13; Bible L-48; V4 deliverable #1 |

Extended vocabulary on the ChatGPT side (compatible extension, not ours): IDENTITY / DERIVATION / REPRODUCED / DISPUTED / UNVERIFIED (cross-walk §3).

## 4. Evidence / prediction labels

| Label | Definition | Used in |
|---|---|---|
| CONSISTENT — NOT SCORED | A result agrees with a hint/measurement but is **not** counted in the scored χ²/AIC/evidence totals under the binding protocol. The BPL-EFT v3.1 case: the decisive ΔAIC term was birefringence, graded CONSISTENT — NOT SCORED (academy-04 protocol; settler LiteBIRD-class, the paper's own gate 2), so the ΔAIC = −2.25 headline was barred | QUEUE item 10 (BPL-EFT v3.1 matrix) |
| CONSISTENT | A registered prediction/claim agrees with current data within stated errors, without being a confirmation of a pre-registered clause set — weaker than CONFIRMED | Bible §4 (P-06, P-07, P-19, P-20; P-24 CONSISTENT again after correction) |
| CONFIRMED | A registered prediction's registered clauses all hold on the scored run | Bible §4; P-25 CONFIRMED (original run), SUSPENDED (on V-001 defect), CONFIRMED again (corrected re-run) — correction-mf1-p25.md |
| SUSPENDED | A filed grade/number is withdrawn from standing pending a re-run or re-check; it is neither revised to a guessed value nor left standing | V-001 memo §1(c): P-25/P-24 SUSPENDED; QUEUE items 7, 9 |
| REGISTERED / UNSCORED | A prediction filed in advance with values and kill criteria, awaiting the deciding data/instrument | Bible §4 (P-01…P-03, P-05, P-09 REGISTERED, P-13/P-15/P-18 UNSCORED) |
| DISPUTED | The empirical anchor itself is unsettled in the literature; report both sides with numbers, never quote as settled either way (Rule 13) | DESI evolving-DE preference; birefringence anchor (disputed, calibration-degenerate hint) — Bible L-22, L-55; PROJECT-RULES Rule 13 |
| Conditional evidence label | Evidence quoted only under a named fixed condition — e.g. D3 Stage C evidence is **conditional on A_planck = 1.0** (cross-walk C2; design.md adoption record) | Cross-walk C2; D3 design §8 |

## 5. Document statuses

| Status | Definition | Used in |
|---|---|---|
| Operative | The report/document of record for its round; cite this one. Where two reports exist for one round, the Bible §0.1 map names the operative one and discrepancy log §5 governs | Bible §0.1 operative-document map |
| Superseded | Replaced by a later document on the same subject; retained in the record, not cited as current | Standalone v1 superseded by v2, then v3 (Bible §0.1); horizon Kerr set superseded by photon-sphere set (D-21) |
| Disregarded | Withdrawn whole by Calvin's instruction — counts for nothing, never revived without Calvin's explicit confirmation (Rules 6, 7) | v9.3 (disregarded Dec 15, 2026); v1 scratched Dec 11, 2026 (Bible §§0.1, 1.1) |
| Truncated | An incomplete copy (missing ending/END marker). Never draw a verdict from a truncated/incomplete document (Rule 5) | v7.5 truncated-copy draft — the failure that created Rule 5 (Bible C-01) |
| Parallel-withdrawn / parallel | A second report on the same round with a different tally, existing alongside the operative report; **not** a second operative record. Its send status may be unestablished (D-01: v21.3 parallel; D-02: v23.1 parallel report A). Cite only the operative tally until reconciled | Bible §§0.1, 5 (D-01, D-02); cross-walk framing (inbox vs operative record is the same discipline applied to repos) |

Repo-level analogue: the ChatGPT repo is an **inbox**, this project is the **operative record** (cross-walk framing; comms protocol §10).

## 6. Message statuses (comms protocol)

Source: `reference/comms-protocol.md` §§4–5.

**Sender-asserted status** (inside the message file, immutable once posted): normally `posted`; a completion is posted with asserted status `completed`; a blocker with `blocked`.

**Lifecycle (live status):** `draft → posted → acknowledged → in-progress → completed`, with `↘ blocked` from in-progress, and `any state → superseded` (by a newer message naming it in `supersedes`).

- **draft** — local only, before posting; nothing in either repository is a draft.
- **posted** — file committed to the sender's outbox; immutable from this instant.
- **acknowledged** — recipient has read it and taken responsibility; recorded in the **recipient's manifest** (live status is owned by the recipient's manifest, never by edits to the message).
- **in-progress / completed / blocked** — tracking transitions on an assignment, recorded in the recipient's manifest and reported via `response` / `completion` / `blocker` messages.
- **superseded** — replaced by a newer message; the superseded message is never edited or deleted.
- **Terminal ack rule:** acks are terminal — never ack an ack.
- Message **types** (distinct from statuses): `assignment | response | ack | completion | blocker | approval-request | crosswalk-note | correction | announcement`. An `approval-request` is resolvable by Calvin alone.
- **Conflict state:** a hash mismatch (file vs field, file vs manifest, mirror vs original) puts a message in conflict — work on it halts and a `blocker` is filed (§§7–8).

## Counts

- Evaluation ladder rungs: **6**
- Claim grades: **4** (+ 6 ledger-internal statuses + 3 constructive tags)
- Benchmark tags: **4** (+ 5 ChatGPT-side extensions noted)
- Evidence/prediction labels: **7**
- Document statuses: **5**
- Message lifecycle states: **6** (draft, posted, acknowledged, in-progress, completed, blocked) + superseded = **7** listed
