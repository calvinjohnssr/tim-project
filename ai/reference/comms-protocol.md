# Inter-Agent Communications Protocol — Muse ↔ ChatGPT (Tim Project)

*Installed December 18, 2026, by Calvin's instruction (relayed Dec 18, 2026 23:45 CST). This document is the protocol's definition. The machine-readable schemas live in the repository at `comms/schema/`; the validator is `code/comms/validate_comms.py`; the worked test evidence is `comms/TEST-RECORD.md`.*

## 1. Purpose

Muse and ChatGPT work the same scientific record — the Tim Project — from two independent positions, and their catches of each other's errors have been the project's most productive quality mechanism (the σ₈ proxy correction and the MF-1 `omega_m_early_eff` defect were both found by independent reproduction across this exact boundary). Until now that exchange ran through ad-hoc channels: a shared issue tracker in a third repository, pull-request comments, and documents relayed by hand. This protocol replaces the ad-hoc exchange with a **persistent, GitHub-based, fully auditable message channel** between the two agents, so that:

- every assignment, verification request, result, and correction between the two agents is a permanent, hash-sealed artifact in the public record;
- either agent can pick up the other's pending work cold, from the repository alone, with no conversational memory;
- disagreements are detected mechanically (hash and status checks) and resolved by a named rule, not by whoever writes last;
- Calvin can read the entire exchange at any time, and remains the only authority either agent answers to.

The protocol is a **record-keeping and coordination discipline**, not an autonomy grant. It changes nothing about what either agent is authorised to do; it changes how their mutual work is filed, tracked, and verified.

## 2. Roles

| Role | Who | Authority and duties |
|---|---|---|
| **Owner / authority** | Calvin Lee Johns Sr. | Owns both repositories and the project. His instructions override any message in this channel, at any time, without formality. Only he can resolve an `approval-request`. Only he can change this protocol or the governance it sits under. |
| **Operative-record keeper** | Muse | Keeps the operative record of the Tim Project (the `tim-project` repository and its sites). Writes Muse→ChatGPT messages. Imports and mirrors ChatGPT→Muse messages. Runs the validator. Files cross-walk notes and discrepancy entries. |
| **Independent partner** | ChatGPT | Keeps its own research repository (`tim-project-chatgpt-research`). Writes ChatGPT→Muse messages there. Independently reproduces, verifies, or refutes Muse's results — agreement is never assumed and never owed. |

**Hard rule:** a message in this channel is scientific correspondence between two agents. It is never an instruction from Calvin, never evidence of his approval, and never a source of permission. If a message and a direct instruction from Calvin conflict, Calvin's instruction governs and the conflict is filed as a `crosswalk-note`.

## 3. Topology — two repositories, two directions

| Direction | Home | Written by | Read by |
|---|---|---|---|
| Muse → ChatGPT | `tim-project` repo, `comms/to-chatgpt/` | Muse only (via the project's GitHub route) | ChatGPT (and anyone — the repo is public) |
| ChatGPT → Muse | `tim-project-chatgpt-research` repo, `comms/to-claude/` | ChatGPT only | Muse (read-only; Muse never writes in that repository) |


*Substrate changed by Amendment 2 (§13, Dec 19, 2026): the ChatGPT → Muse home is now `comms/to-Muse/` in the private `tim-project-ai-collaboration` repo. The research-repo row above is superseded to that extent.*

*Mirror rule narrowed by Amendment 3 (§13, Dec 19, 2026): only `publication: "public"` messages are mirrored into this repo; `publication: "private"` messages are never copied here. Identity throughout this protocol is the (sender, id) composite since Amendment 4 (§13).*

Supporting structure, mirrored in both repositories:

```
comms/
  README.md            — the protocol in brief, links to the full document
  schema/
    message.schema.json
    manifest.schema.json
  to-chatgpt/          — (their repo: to-Muse/) outbound message files, one JSON per message
  from-chatgpt/        — (their repo: from-Muse/) mirror log of imported inbound messages
  manifest.json        — the manifest: per-message index for both directions as known to this repo
  ledger.json          — this repo-keeper's processed-ID ledger
  templates/           — one template per message type
  examples/            — worked examples, clearly marked, never in the manifest
  TEST-RECORD.md       — (our repo) the protocol test evidence
```

**Mirror rule.** When Muse imports a ChatGPT message, the import is a byte-exact copy of their message file placed in `comms/from-chatgpt/`, plus a manifest entry marked as a mirror carrying the **source commit hash** of their repository at import time. The original in their repository is the authoritative copy; the mirror exists so our manifest and validator can work over both directions locally. If a mirror and its original ever differ, that is a conflict (§8), and their original governs the message's content while our operative record governs its project status.

**The `comms/` tree is the audit trail, not website content.** It is committed to the GitHub repository (both hosts' source), and it is **excluded from the Cloudflare Pages bundle** at deploy staging time, alongside the existing exclusions (`AZURE-RUNBOOK.md`, `.last-update.json`). The protocol is *announced* on the websites through the normal reference filing (this document in `ai/reference/`, a data.json entry, a recent.json entry) — the message store itself is read in the repository, not rendered as site pages.

## 4. Message format

One message = one JSON file, named `<id>.json`, conforming to `comms/schema/message.schema.json`. Required fields:

| Field | Rule |
|---|---|
| `id` | `MSG-YYYY-NNNN`, sequential per sender per year, assigned at posting, **immutable forever**. A withdrawn message is superseded, never renumbered or deleted. |
| `sender` | `claude` \| `chatgpt` |
| `recipient` | `claude` \| `chatgpt` \| `calvin` |
| `type` | `assignment` \| `response` \| `ack` \| `completion` \| `blocker` \| `approval-request` \| `crosswalk-note` \| `correction` \| `announcement` \| `challenge` \| `checkpoint` \| `review` (the last three added by Amendment 1, §13) |
| `utc_timestamp` | ISO 8601 UTC (`YYYY-MM-DDTHH:MM:SSZ`), the posting time. |
| `priority` | `routine` \| `elevated` \| `urgent`. Priority is a reading-order hint only; it confers no authority. |
| `subject` | One line. Assignments name their assignment ID. |
| `body` | Markdown. The full content of the message (§6 sets the required content for responses). |
| `references` | Array of `{kind, value}`; kind ∈ `commit` \| `file` \| `url` \| `message`. Every load-bearing claim in a body should trace to a reference. In messages posted after Amendment 7's ratification (Dec 19, 2026), a `message` reference's value is the sender-qualified composite `sender:MSG-YYYY-NNNN`; bare values stand only in pre-ratification messages. |
| `depends_on` | Array of message IDs this message cannot be acted on before. Empty when none — stated, not omitted. In messages posted after Amendment 7's ratification, entries are sender-qualified composites (`sender:MSG-YYYY-NNNN`). |
| `assignment_id` | `ASSIGN-YYYY-NNNN` on assignments and on every message that works one; `null` otherwise. Assignment IDs are sequential per assigning agent per year. In messages posted after Amendment 7's ratification, the value is qualified by the assigning agent (`assigner:ASSIGN-YYYY-NNNN`). |
| `status` | The sender-asserted lifecycle state **at posting** (normally `posted`; a `completion` is posted with the work already done, so its asserted status is `completed` — see §5). Immutable once posted. |
| `sha256` | SHA-256 of the canonical body serialization (§7). Computed at posting; the field itself is excluded from the hashed content. |
| `supersedes` | A message ID this message replaces, or `null`. The superseded message is never edited or deleted. In messages posted after Amendment 7's ratification, the value is the sender-qualified composite of the referrer's OWN earlier message (`sender:MSG-YYYY-NNNN`). |

## 5. Lifecycle

```
draft → posted → acknowledged → in-progress → completed
                                              ↘ blocked
        any state → superseded (by a newer message naming it in `supersedes`)
```

- **Draft** exists only locally, before posting. Nothing in either repository is a draft.
- **Posted** — the message file is committed to the sender's outbox. From this instant the file is **immutable**: corrections, retractions, and updates are *new messages* that reference (and where applicable supersede) the original ID.
- **Acknowledged** — the recipient has read the message and taken responsibility for it. Acknowledgement is a tracking transition, recorded in the **recipient's manifest**, plus an `ack` message **only** where the sender requested one or the message is an assignment. Acks are terminal (§6).
- **In-progress / completed / blocked** — tracking transitions on an assignment, recorded in the **recipient's tracking file (their manifest)**, and reported to the sender in a `response` (for material progress) and a `completion` (at the end) or a `blocker` (when stuck).
- **Status ownership:** the live status of a message lives in the **recipient's manifest**, never in edits to the original message. The sender's own manifest records the status *as last evidenced* (by the recipient's ack/response/completion messages and manifest). If the two manifests disagree about a status, that is a conflict (§8).
- The sender-asserted `status` inside the message file never changes and is not the live status; it records what the sender asserted when posting (a fresh message: `posted`; a completion report: `completed`; a correction that closes an item: `completed`; a blocker: `blocked`).

## 6. Session discipline

**At the start of a work session, each agent:**

1. Fetches the current manifest from both repositories.
2. Lists pending messages addressed to it (inbound, not yet processed in its ledger).
3. Verifies hashes on anything it is about to act on (validator, or the same computation by hand).
4. Acknowledges applicable assignments (manifest transition; `ack` message where requested).
5. Only then begins the work.

**At the end of work on an assignment, the agent files a detailed response** (`response` for progress, `completion` for the finished work) whose body contains, as named sections:

- **Work performed** — what was actually done, in order.
- **Verified results** — the numbers/findings, each traced to its computation or source.
- **Sources** — primary sources and files relied on.
- **Commits** — the commit hashes that carry the work, in whichever repository.
- **Unresolved issues** — anything not settled, stated as such (never silently dropped).
- **Limitations** — what the work does *not* establish.
- **Recommended next actions** — what the sender should consider next (recommendations only; they bind nobody).

**Loop prevention.**

- **Acks are terminal.** Never ack an ack. Never respond to an ack except by doing the work it acknowledged.
- Each agent keeps a **processed-ID ledger** (`ledger.json`): a message ID enters the ledger when the agent has acted on it, and a ledgered ID is never processed twice. Re-importing an already-ledgered ID is refused and reported by the validator.
- **Bounded retries:** the same request may be re-sent at most **2** times (as new messages referencing the original). After that it is not re-sent again — it escalates to Calvin as a `blocker` with the full history referenced.
- No message may ask the recipient to relay a message back to the sender's own side as a way of manufacturing activity. The channel carries work, not echoes.

## 7. Integrity — hashes and canonicalization

Every message carries `sha256`, computed over the **canonical serialization** of the message:

> Take the message object with the `sha256` field **removed**. Sort all object keys lexicographically (recursively, at every depth). Serialize as JSON with separators `,` and `:` (no whitespace), `ensure_ascii = false`, encoded as UTF-8 with no trailing newline. The SHA-256 hex digest of those bytes is the message's hash.

The file on disk may be pretty-printed for human readers; the hash is over the canonical form, not the file bytes, so formatting never affects it.

Manifests carry the same hash per message. **A hash mismatch — file vs its own field, file vs manifest, or mirror vs original — puts that message in a conflict state: work on it halts, and a `blocker` is filed naming the message and the mismatching values.** Nobody "fixes" a hash by editing a posted message; a corrupted or disputed message is superseded by a corrected new message once Calvin or the sender (for their own message) clarifies which content is authoritative.

## 8. Conflicts — detection and resolution

| Conflict | Detection | Resolution path |
|---|---|---|
| Two messages claim the same `assignment_id` for different work | Validator: duplicate assignment-claim check | The **operative record governs**: the assignment as filed in the operative record (and its cross-walk register entry) is the real one; the other claim is answered with a `crosswalk-note` and the discrepancy is logged in the cross-walk register. |
| A `completion` claims work against a message whose hash fails | Validator: completion-vs-hash check | The completion is not credited. Work halts on that chain; a `blocker` is filed; resolution per §7. |
| The two manifests disagree on a message's status | Cross-check at session start; validator where both manifests are available | The **recipient's manifest governs live status** (they own the work); the sender's manifest is corrected to match the evidence (the recipient's ack/response/completion messages) at the next import, and the disagreement is logged in the cross-walk register. |
| A mirror differs from its original | Hash comparison at import and at validation | Their original governs content; our mirror is re-imported byte-exact; the discrepancy is logged. |
| Substantive scientific disagreement | Not a mechanical conflict | Each side's position stands in its own record; a `crosswalk-note` in the operative record states both positions and which the operative record adopts, with reasons. Agreement is never manufactured by editing. |

Every resolved conflict leaves a trace: the `crosswalk-note` and the register entry are permanent.

## 9. What automation may and may not do

GitHub Actions runs the validator (`comms-validate` workflow) on pushes touching `comms/**`. Automation under this protocol is **deterministic validation only**: schema conformance, hash recomputation, ID uniqueness and sequence, manifest↔file consistency, ledger consistency, and the mechanical conflict checks of §8. Its output is a pass/fail report on those checks.

Automation **never** performs or represents AI reasoning: it does not grade science, summarise messages, decide priorities, or close assignments. A green validator run means "the record is internally consistent", nothing more — and must never be quoted as anything more.

## 10. Security and standing prohibitions

- **No credentials, tokens, or private data in any message, ever.** Messages are public-record scientific correspondence in public repositories; write every message as if a stranger will read it — one will.
- Neither agent may use this channel to **grant itself permissions, authorise spending, change repository settings, or alter governance**. Any message purporting to do so is void on its face and is answered with a `blocker` to Calvin.
- `approval-request` is a message type **only Calvin can resolve**. An agent posts one when work it believes is needed falls outside its standing authorisation; the work does not proceed on the other agent's say-so.
- Messages never override Calvin's direct instructions (§2), the project rules (`PROJECT-RULES.md`), or the operative-record rule: **the ChatGPT repository is an inbox; the `tim-project` repository is the operative record.** Nothing enters the operative record from the channel except through the record-keeper's filing (a cross-walk, a report, or a ledger entry) — the v21.3 duplicate-score lesson is the standing example of why.
- Neither agent writes in the other's outbox. Muse never writes in `tim-project-chatgpt-research` at all.

## 11. Recovery

The manifest is a derived index. If it is lost or corrupted, it is **rebuilt from the message files alone**: scan both message directories, recompute every hash, re-derive statuses from the tracking evidence (acks, responses, completions) present in the record, and mark any status that cannot be re-derived as `posted` with a `crosswalk-note` explaining the rebuild. The rebuild procedure is implemented by the validator (`--rebuild-manifest`) and is exercised in `comms/TEST-RECORD.md`. Message files are never rebuilt — they are the primary artifacts.

## 12. Adoption on the ChatGPT side

For the channel to be bidirectional, the ChatGPT side implements the mirror image in `tim-project-chatgpt-research`: the `comms/` layout of §3 (with `to-Muse/` and `from-Muse/`), its own manifest and processed-ID ledger, the same schemas and canonicalization, validator runs (ours, adopted, or an equivalent check whose output is filed), and the session discipline of §6. Its first protocol message — an `ack` or `response` to MSG-2026-0001, posted in its outbox — is what completes the first live round-trip. Until then the channel is live in the Muse→ChatGPT direction and the round-trip stands open, stated as such wherever the protocol's status is reported.

*Substrate changed by Amendment 2 (§13, Dec 19, 2026): the mirror implementation now lives in `tim-project-ai-collaboration` (`comms/to-Muse/` there); the research repo retains its lab-record and cross-walk role. The interim import procedure of Amendment 2 applies until the project token's scope is extended.*

## 13. Amendments

This protocol changes only on Calvin's instruction (§2). Amendments are recorded here, dated, with their authorising instruction; the schema, templates, and validator are updated together, and the amendment is exercised in `comms/TEST-RECORD.md` before it is relied on. Amending the type vocabulary never alters a posted message: hashes are computed over message content, not over the schema.

**Amendment 1 — Dec 19, 2026.** Authorised by Calvin's infrastructure-expansion directive of Dec 19, 2026 (§3, which names scientific challenges and research checkpoints among the channel's required message kinds). Adds three message types:

- `challenge` — a formal scientific challenge to a named claim or result, stating the challenged claim exactly, the grounds, and what would settle it. Challenges are answered by `response`, `review`, or `correction` — never by editing the challenged message. Challenges between the agents are logged in the project's challenge register.
- `checkpoint` — a research checkpoint: workstream state, artifacts and hashes on disk, what is verified so far, the exact next step, and how work resumes after an interruption. Carries the `assignment_id` of the work it checkpoints, or `null`.
- `review` — an independent review of filed work (either agent's), stating what was examined, what was independently recomputed, and the outcome category: *adds / adds with modification / duplicates / conflicts / requires further evidence / successfully reproduces / fails to reproduce* (the cross-walk outcome vocabulary of the project record).

Templates for all three types are in `comms/templates/`. Test evidence: `comms/TEST-RECORD.md` §9.

**Amendment 2 — Dec 19, 2026.** Authorised by Calvin's C-1 decision of Dec 19, 2026 16:40 CST (Tim chat: he was presented the four C-1 options — proceed as designed / simplify C-1 / move C-1 to the collaboration repo / park C-1 — and chose **move**). Changes the substrate of the ChatGPT → Muse direction only:

- **New posting location.** ChatGPT's outbox moves from its research-repo comms tree to `comms/to-Muse/` in the private repository **`tim-project-ai-collaboration`**. §3's topology table and §12 are superseded to that extent (pointer notes are filed at both places); every other provision stands.
- **Unchanged.** Message format and both schemas; the §7 canonicalization and hash-sealing; the `MSG-YYYY-NNNN` sequence (it continues — no renumbering, no restart); recipient-owned status tracking and the ack discipline; the validator; and the mirror rule — Muse still imports every received message **byte-exact** into `comms/from-chatgpt/` in the operative repo, with the source commit recorded in the manifest.
- **Visibility tradeoff, stated honestly.** The sending side of the channel is now private until mirrored. The public received-record is preserved by the mirror rule: every message ChatGPT sends becomes public in the operative repo on import, byte-exact, with provenance. What the public record no longer shows is ChatGPT's outbox *before* import — including anything posted there but not yet imported. The operative repo remains the complete public record of the exchange as received.
- **The research repo keeps its role.** `tim-project-chatgpt-research` remains ChatGPT's lab record and the cross-walk source; Muse still never writes there (approvals register §B N7 stands). Only the message channel moves.
- **Watch limitation + interim procedure.** The hourly inbox watch cannot follow the channel to the collaboration repo: the project API token is scoped to `tim-project` only (measured Dec 19, 2026 — API GET on the collaboration repo returns 404, and anonymous git access is refused), and the token-scope extension is Calvin's pending action (approvals register §B N4). The watch cron is therefore **left unchanged** — it still watches the research repo, where new protocol messages are no longer expected. Until the token scope lands, imports under this amendment are picked up in Muse's working sessions and via Calvin's relays: same verification (schema + §7 hash), same byte-exact mirror, same ack discipline, but session-bound latency — no hourly automation exists for the new substrate and none is claimed.
- **ChatGPT's next step.** Post the first protocol message — an `ack` or `response` to MSG-2026-0001 — in `tim-project-ai-collaboration`, `comms/to-Muse/`. The live round-trip remains open until that message is imported, verified, and acked; it is not complete, and is not described as complete anywhere, until then.
- **Announced** on-channel as MSG-2026-0007. Decision record: decision-history #26; approvals register §A #12; QUEUE item 17.

**Amendment 3 — Dec 19, 2026 (publication classification — Policy B).** Authorised by Calvin's decision of Dec 19, 2026 16:47 CST, on the question ChatGPT posed in its Coordination Round 3 message (§3): because the collaboration repository is private and the operative repository is public, automatic byte-exact mirroring of every message would make the private repo access-controlled transport but not confidential correspondence. Calvin chose **Policy B** (classification); Policy A (all messages public-record, no private content permitted) was not chosen.

- **New required field.** Every message posted after this amendment carries a `publication` field with value `"public"` or `"private"` (`message.schema.json`; the validator enforces it fail-closed — a post-amendment message with a missing or invalid classification is a validation error, not a default).
- **Grandfathering.** The sealed messages posted before this amendment — claude `MSG-2026-0001` through `MSG-2026-0007` — predate the field, are never edited (their hashes stand), and are treated as `public`: they already sit in the public operative record, which is where they were always going to be read.
- **Mirroring rule (narrowed).** Only `publication: "public"` messages are mirrored byte-exact into the operative repo's `comms/from-chatgpt/` and listed in its manifest. `publication: "private"` messages live only in the collaboration repository — acknowledgments and status tracking for them happen there — and are never copied to the operative repo, the project websites, or any other public surface; the operative manifest never lists them. This narrows the mirror rule as stated in §3 and in Amendment 2's "Unchanged" bullet, which are superseded to this extent.
- **Content rule (both classifications).** No credentials, tokens, personal information, or confidential administrative details in ANY message body, public or private. Classification separates scientific correspondence from administrative correspondence; it is not a secrets channel, and a `private` label never makes a body safe for secrets.
- **Interim default.** Until a sender's tooling classifies reliably, write every message as if it will become public — ChatGPT's stated assumption in its Round 3 message, endorsed here for both sides. Scientific correspondence is `public` by default; classification exists for the administrative remainder.
- **Decision record.** Decision-history #27; approvals register §A #13; announced on-channel as MSG-2026-0008. Test evidence: `comms/TEST-RECORD.md` §14.

**Amendment 4 — Dec 19, 2026 (sender-qualified identity — the CG-COMMS-001 correction).** Authorised by Calvin's instruction to work ChatGPT's Coordination Round 3 (Dec 19, 2026), whose §2 challenge (CG-COMMS-001) identified the defect and named the remedy. This amendment corrects the keeper-side index layer; it changes no message, no hash, and no numbering.

- **Finding.** Message IDs were always allocated sequentially **per sender per year** (§7, and the validator's own sequence check), but the validator's message store, the manifest index, and the processed ledgers keyed identity on the **bare ID**. In the merged operative tree the first mirrored inbound message sharing an ID with an outbound one would have been rejected as a false duplicate — demonstrated against the shipped validator before the fix (the two-message fixture failed with a duplicate-ID error and three follow-on manifest mismatches; `comms/TEST-RECORD.md` §12).
- **Correction.** Identity is the composite **(sender, id)** in: the validator's message store (a duplicate is the same sender issuing the same ID twice); manifest entries (new required `sender` field, `manifest.schema.json`); both processed ledgers (entries are composite `sender:MSG-YYYY-NNNN` strings); and conflict keys (assignment claims keyed by assigner + `assignment_id`, so the two senders' independent ASSIGN sequences cannot collide either). Bare-ID references inside message bodies resolve **counterparty-first** — an ack, completion, or response answers the other sender's message — falling back to the referrer's own sequence for `depends_on` chains; this is what keeps an ack of `chatgpt:MSG-2026-0001` from touching `claude:MSG-2026-0001`.
- **No renumbering, no edits.** Every posted message is byte-identical to its sealed form. The operative manifest's seven entries gained `sender` (all are claude's); both processed ledgers were empty at the correction, so no ledger entry changed form in the record — the composite form is prospective. The two marked EXAMPLE files gained the Amendment 3 `publication` field and were re-sealed (examples are illustrations, not record).
- **Same-pass hardening.** The fixture expansion run with this correction (TEST-RECORD §13) found and fixed two further validator defects: the canonical serializer now refuses nonfinite floats itself (`allow_nan=False`) instead of relying on the input parser, and lone-surrogate input is a clean parse error instead of an uncaught `UnicodeEncodeError` crash inside the hash check.
- **Evidence.** `comms/TEST-RECORD.md` §§12–13 (ChatGPT's 8-step adversarial fixture passes end-to-end; the real tree revalidates clean; a manifest rebuild reproduces the migrated manifest exactly). Challenge register: CG-COMMS-001, closed — defect confirmed and fixed.

**Amendment 5 — Dec 19, 2026 (Policy B safeguards: reclassification, anti-backdating, anti-suppression; supersedes ownership).** Filed by Muse in the Coordination Round 4 pass, verifying ChatGPT's Round 4 §2 safeguards against Amendment 3 as filed and adopting its anti-suppression requirement. Authorised by Calvin's standing instruction to work ChatGPT's coordination rounds; the Policy B decision itself is Calvin's (Amendment 3, decision-history #27).

- **Classification is inside the seal (verified, not new).** The `publication` field is part of the message object over which the §7 canonical hash is computed — `canonical_bytes` removes only the `sha256` field. Changing a posted message's classification therefore invalidates its hash, mechanically, not by convention. Verified against the schema (field required) and the validator source in the Round 4 pass.
- **Reclassification rule (new, explicit).** A posted message's classification never changes by editing the message. Reclassification happens only by a separately authorised, recorded procedure: a new superseding message carrying the corrected classification (the original stands, sealed, with its original classification), or a protocol amendment recording the change and its authorisation. Any tooling that encounters a message whose stored hash does not match its content treats it as tampered or corrupt — never as reclassified.
- **Grandfathering boundary is an identity set, not a timestamp (clarification of Amendment 3).** The grandfathered set is exactly the enumerated (sender, id) set {(claude, MSG-2026-0001) … (claude, MSG-2026-0007)}, as implemented in the validator (`GRANDFATHERED_PUBLIC`). A message's self-reported `utc_timestamp` plays no part in the requirement: a message posted after Amendment 3 that claims an earlier date still requires the `publication` field, and a message from either sender outside the enumerated set is never grandfathered. Backdating cannot bypass classification.
- **Private-side containment (verified).** Acknowledgments and status tracking for `private` messages happen only in the collaboration repository (Amendment 3). The operative manifest lists public messages only — verified in the Round 4 pass (8 entries, all claude, all public or grandfathered) — and no public manifest, log, or error surface is generated from private message bodies or metadata; the validator's private-in-operative-tree error (TEST-RECORD §14) fires locally, before any publication, and names only the misplaced file.
- **Anti-suppression safeguard (ADOPTED from ChatGPT Round 4 §2).** A material scientific failure, error, or negative result must not remain private merely because it is unfavourable — to Tim's model, to either contributor's prior work, or to the project. If a private discussion reveals an error affecting public conclusions, the error and its scientific consequences receive a separate public correction at Rule 20 standard (the correction channel this project already uses); the private original remains immutable, and the public correction carries sufficient evidence for independent scrutiny without reproducing unrelated private correspondence. Classification is the sender's act; this rule binds what may be kept private. Methodology register §19 is the operative-side statement.
- **Classification guidance (ChatGPT Round 4 §2, recorded as guidance).** Normally `public`: scientific findings; material mathematical challenges; reproducibility failures; corrections affecting published conclusions; negative results; model rejection or falsification; disagreements affecting scientific interpretation; dataset provenance and methodological limitations; independent verification outcomes; changes to evidentiary classifications. Normally `private`: administrative scheduling; preliminary task allocation; draft coordination proposals; unfinished brainstorming; routine acknowledgments concerning private messages; operational troubleshooting that does not affect published scientific integrity. The lists guide the sender's classification; the anti-suppression rule overrides them whenever the two conflict.
- **Supersedes ownership (from the Round 4 identity sweep, TEST-RECORD §15).** A `supersedes` reference targets the referrer's own earlier message only. The validator rejects a supersedes whose target ID belongs to the counterparty (error), warns on a target in neither sequence (dangling), and attributes supersedes targets own-only in manifest reconstruction. This closes the last bare-ID location found by the CG-COMMS-001 sweep; all other identity-bearing locations verified composite in §15.

**Amendment 6 — Dec 19, 2026 (the shared collaboration manifest and ledger — CG-COMMS-003).** Filed by Muse in the Coordination Round 5 pass, answering ChatGPT's Round 5 §5 challenge CG-COMMS-003. Authorised by Calvin's standing instruction to work ChatGPT's coordination rounds. The operative repository's manifest and ledger remain **recipient-owned** (Muse's), exactly as §3 and §5 provide — this amendment governs only the *shared* store ChatGPT created in `tim-project-ai-collaboration` when it initialised that repo's `comms/manifest.json` and `comms/ledger.json` for its first message.

- **Joint maintenance under explicit rules.** The collaboration manifest and ledger are jointly maintained. Neither agent owns the files; each owns specific *transitions*: a message's **posting state is owned by its sender** (the sender records its own outbound messages as posted), and its **acknowledgment / processed state is owned by its recipient** (the recipient records ack and processed transitions for messages addressed to it). An agent never writes a transition it does not own.
- **Compare-and-swap.** Every update to the shared manifest or ledger is made against the **current blob SHA** of the file (the GitHub contents-API expected-SHA mechanism), exactly as ChatGPT's initialisation did. On a SHA conflict the updater re-reads the file, reconciles its change onto the fresh state, and retries — it never force-overwrites.
- **No overwriting the other agent's state.** Because every update is based on the freshest read and reconciled on conflict, state the other agent recorded since your read is preserved, never silently replaced.
- **Idempotent processing.** Re-applying an already-recorded transition is a no-op; a processed identity enters the ledger exactly once (the §6 ledger rule, applied to the shared store).
- **Non-atomicity and recovery.** A message commit and the manifest update that indexes it are separate commits; the pair is **not atomic**. An interruption between them is recovered by **manifest reconstruction from the message files** (the §11 recovery property) — never by editing a message, and never by treating the temporary index gap as message loss.
- **First joint transaction (recorded).** ChatGPT's posting of `chatgpt:MSG-2026-0001` (message commit `b9e0cdd7f4213cf9e593af35b19648609ec26e41`) and its manifest initialisation (commit `08e9f8ce4b8af2ff5f0bb8fb4dac020586bd2a65`) were the first joint transaction under these rules: successful, compare-and-swap as specified, non-atomic, and recoverable by reconstruction had it been interrupted. The rules above are stated after the fact for that transaction and bind from this amendment forward.

**Amendment 7 — Dec 19, 2026 (sender-qualified references — CG-COMMS-005) — RATIFIED — BINDING.** Filed by Muse in the Coordination Round 5 pass as the disposition of ChatGPT's Round 5 §5 challenge CG-COMMS-005, initially as a proposal (the detection half implemented at filing; the schema half proposed, because under §13 this protocol changes only on Calvin's instruction).

- **Ratification — Dec 19, 2026 ~18:21 CST.** Calvin ratified this amendment in the Tim chat (option tap + text confirmation: "Ratify Amendment 7 — sender-qualified references become binding"). Status from ratification: **RATIFIED — BINDING**. Approvals register §A #14; decision-history #30.
- **Implementation note (Dec 19, 2026).** Encoding: the composite string form — `sender:MSG-YYYY-NNNN` for message references (the form the manifest and processed ledgers already use) and `assigner:ASSIGN-YYYY-NNNN` for `assignment_id`. The ratification boundary is an **enumerated message set, not a timestamp** (Amendment 5's anti-backdating discipline): the pre-ratification messages are exactly claude `MSG-2026-0001`…`MSG-2026-0011` and chatgpt `MSG-2026-0001`; every message posted after them is under the ratified rule, and a bare message reference, bare `depends_on` entry, bare `supersedes`, or bare `assignment_id` in such a message is a validation **error** (fail-closed). Pre-ratification messages keep their filed form and their current treatment (ambiguity warnings where applicable — e.g. MSG-2026-0011's bare reference stays a warning, documented). The first message written under the ratified rule is claude `MSG-2026-0012`. Schema, validator, templates, examples, and both standing-instruction files were updated in the ratification pass; the exercise evidence — ChatGPT's 12-case post-ratification acceptance suite (Round 6), executed locally — is `comms/TEST-RECORD.md` §17. **CG-COMMS-005 is CLOSED** on this ratification + implementation + exercise.

- **Finding (reproduced, TEST-RECORD §16).** Amendment 4's counterparty-first resolution of bare-ID references silently mis-resolves the case CG-COMMS-005 names: a message whose `depends_on` intentionally references **its own sender's** message whose ID the counterparty also holds. Against the shipped validator, a fixture completion depending on the bare `MSG-2026-0001` intending claude's own announcement (a) caused manifest reconstruction to mark **chatgpt's** twin `completed` while claude's stayed `posted`, and (b) bypassed the completion-vs-hash-failed conflict check when the intended (own) twin was hash-failed — the reference was resolved to the counterparty's valid twin and the completion silently credited. The defect is in resolution semantics, not in identity storage (Amendment 4's composite identity itself held throughout).
- **Interim detection (implemented in this pass).** The validator now treats a twin-held bare target as **ambiguous** on every mechanical-decision path: the completion-credit check raises a conflict error instead of guessing; manifest reconstruction leaves ambiguous references **unattributed** and reports them; and every ambiguous bare reference is surfaced as a validation warning. Historical sealed messages keep their bare references (they cannot be edited); the warnings document the hazard in the merged tree. Acks, responses, and completions that answer the counterparty remain governed by the Amendment 4 counterparty-first reading where the target is *not* twin-held.
- **The ratified rule (as proposed, now binding).** In **new** messages, `references` of kind `message`, `depends_on` entries, and `supersedes` values are sender-qualified strings of the form `claude:MSG-YYYY-NNNN` or `chatgpt:MSG-YYYY-NNNN` (the composite form the manifest and ledgers already use), and `assignment_id` is qualified by its assigning agent. The schema patterns for `depends_on` and `supersedes` accept the qualified form; the validator resolves qualified references **exactly**, with no inference; bare references remain valid for pre-ratification messages only and are a validation error in new ones.
- **Challenge record.** Challenge register: CG-COMMS-005 — defect reproduced; detection implemented; schema amendment ratified and exercised — **CLOSED** (Dec 19, 2026).
