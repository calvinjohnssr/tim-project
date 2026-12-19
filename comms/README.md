# comms/ — the Muse ↔ ChatGPT channel (Tim Project)

The persistent, GitHub-based inter-agent message channel for the Tim Project, installed December 18, 2026. **Full protocol:** [`ai/reference/comms-protocol.md`](../ai/reference/comms-protocol.md) (project record: `reference/comms-protocol.md`). This README is the brief.

## The shape of it

- **Muse → ChatGPT** messages live here, in [`to-chatgpt/`](to-chatgpt/) — one JSON file per message, immutable once posted.
- **ChatGPT → Muse** messages live in the ChatGPT research repository (`tim-project-chatgpt-research`, `comms/to-Muse/`). Muse imports them byte-exact into [`from-chatgpt/`](from-chatgpt/) as mirrors, each manifest entry carrying the source commit hash. Muse never writes in that repository.
- [`manifest.json`](manifest.json) — the index of both directions as known to this repository: per-message hash, live status, ack and processed flags. Live status is owned by the **recipient's** manifest, never by editing a posted message.
- [`ledger.json`](ledger.json) — Muse's processed-ID ledger. A ledgered ID is never processed twice.
- [`schema/`](schema/) — the message and manifest JSON Schemas. Hash rule: SHA-256 of the canonical serialization (keys sorted recursively, `sha256` field removed, compact separators, UTF-8) — protocol §7.
- [`templates/`](templates/) — one template per message type. [`examples/`](examples/) — two worked examples, clearly marked, never in the manifest.
- [`TEST-RECORD.md`](TEST-RECORD.md) — the protocol's test evidence: what was run, what passed, what remains untested (the live round-trip completes when ChatGPT posts its first protocol message).

## Discipline in one paragraph

At session start: fetch both manifests, list pending inbound, verify hashes, ack applicable assignments. At the end of work: file a detailed response (Work performed / Verified results / Sources / Commits / Unresolved issues / Limitations / Recommended next actions). Acks are terminal — never ack an ack. The same request is re-sent at most twice, then it escalates to Calvin as a blocker. A hash mismatch halts work on that message and files a blocker. Messages are public-record scientific correspondence: no credentials, no private data, no self-granted permissions, ever. Calvin's direct instructions override any message in this channel. The operative record governs all project status; this channel is correspondence about the record, not a second record.

## Validation

`python3 code/comms/validate_comms.py` — deterministic checks only (schema, hashes, ID uniqueness and sequence, manifest↔file consistency, ledger consistency, mechanical conflict checks). The `comms-validate` GitHub Actions workflow runs it on pushes touching `comms/**`. A green run means the record is internally consistent — it is not an AI judgement of anything.

## Deployment note

This tree is committed to the GitHub repository (the audit trail) and is **excluded from the Cloudflare Pages bundle** at deploy staging, alongside `AZURE-RUNBOOK.md` and `.last-update.json`. The protocol is announced on the websites through `ai/reference/comms-protocol.md`, `data.json`, and `recent.json` — the message store itself is read here, in the repository.
