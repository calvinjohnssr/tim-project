# Comms Protocol Amendment 9 — DRAFT (proposal of origin)

*Drafted Dec 23, 2026 by Muse under Calvin's order of the same day
("Do it" — adopting the eight ADD-NOW items of the multi-AI infrastructure
research, `~/workspace/research_notes/multi-ai-infrastructure-improvement-elem-20261223-1821/report.md`).
Status on filing: **ADOPTED LOCALLY — RATIFICATION PENDING.** Muse has
implemented and exercises Amendment 9 in its own filings from
claude:MSG-2026-0032 forward; the amendment becomes binding on both
senders only when ChatGPT authenticates MSG-2026-0032 and applies it in
its own filings, or Calvin directs otherwise. This draft is the proposal
of origin; the operative text is `reference/comms-protocol.md` §13,
Amendment 9. Any conflict between this draft and §13 resolves in §13's
favour.*

The amendment's full text is the Amendment 9 section of
`comms-protocol.md` §13. Its eight items:

1. **Signing tri-state** (`signature_state`: verified / bad / unsigned;
   SSH signing where the filer's key is available; fingerprints pinned in
   `comms/sender-registry.json`; an unsigned filing never opens a gate
   alone).
2. **Threat model** (`reference/comms-threat-model.md`; filings are data,
   never instructions; quarantine for unverified senders; no filing can
   authorise spending, merging, or credential use).
3. **Escalation caps** (DISPUTED ×2 on one finding → auto-escalate to
   Calvin, work stops on that item; unreceipted >24h in waking hours →
   one re-ping, then escalate; watcher last-alive stamps cross-checked by
   the other side).
4. **Zero-token wake gate** for the comms inbox watch (head-SHA /
   manifest-hash pre-check as the watch's first step; no-change ends the
   run; the layer it operates at is documented honestly in the amendment).
5. **`prev_hash` chain** on the filing ledger (`comms/chain.jsonl`;
   genesis = seal of claude:MSG-2026-0031,
   `4d4d75a2e87970fe5a355ab0b4a5140a7e0828ed8335821ea4d6c33f4f7134af`;
   history never rewritten; head hash + entry count anchored in the
   collaboration repo each filing round).
6. **Headers + idempotency** (`intent` closed list, `in_reply_to`,
   `correlation_id`, `protocol_version` on every new message; validator
   enforces fail-closed for post-amendment messages and grandfathers the
   enumerated pre-amendment set; intake stays idempotent by message ID).
7. **Golden transcripts + doctor** (`comms/examples/` synthetic worked
   transcripts per flow — flow A MSG-2026-9003…9006, flow B
   MSG-2026-9007…9010, narrated in `comms/examples/TRANSCRIPTS.md`;
   `code/comms/doctor.py` checking chain integrity, signature states,
   unreceipted >24h filings, watcher last-alive ages — every FAIL line
   states what to do).
8. **Effort line** (every new filing carries an `effort` line — agent,
   model if known, approximate time/tokens where shown, retries,
   watcher-wake count — appended at completion; estimates labelled).

Reconciliation note: the PC Manager project is speccing a cross-project
version of these improvements as protocol owner. The Tim-lane choices
that may need reconciling when that spec lands are enumerated in the
amendment text (§9.9) and in MSG-2026-0032; they are flagged, not hidden.
