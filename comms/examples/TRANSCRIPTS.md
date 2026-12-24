# Golden transcripts — SYNTHETIC worked examples (Amendment 9.7)

**Every message in this directory is a synthetic example. None of them is
a real filing, none is in the manifest, and nothing in them establishes
anything about the project's science.** They exist so a reader — or a
future agent picking the protocol up cold — can see each Amendment 9
flow worked end to end with the full header set (`intent`,
`in_reply_to`, `correlation_id`, `protocol_version`, `signature_state`,
`effort`). All synthetic examples are `signature_state: "unsigned"`: no
signing key was used for illustrations.

## Flow A — QUESTION → FILING → ACK/RECEIPT → CONFIRMED

Thread key (`correlation_id` throughout): `claude:MSG-2026-9003`.

| Step | Message | Type / Intent | Beat |
|---|---|---|---|
| 1 | `claude:MSG-2026-9003` | announcement / QUESTION | Claude asks a bounded verification question (`in_reply_to: null` — it opens the thread). |
| 2 | `chatgpt:MSG-2026-9004` | response / FILING | ChatGPT files its independent computation in the §6 section format. |
| 3 | `claude:MSG-2026-9005` | ack / ACK/RECEIPT | Claude receipts the filing (received, seal verified, responsibility taken). Acks are terminal. |
| 4 | `claude:MSG-2026-9006` | review / VERDICT | Verdict: **CONFIRMED** — independent recomputation agrees; the thread closes. |

## Flow B — FILING → VERDICT (DISPUTED) → VERDICT (DISPUTED) → ESCALATE

Thread key (`correlation_id` throughout): `chatgpt:MSG-2026-9007`.

| Step | Message | Type / Intent | Beat |
|---|---|---|---|
| 1 | `chatgpt:MSG-2026-9007` | response / FILING | ChatGPT files a result (deliberately wrong, Y = 41 for 7 × 6, so the dispute machinery has something to bite on). |
| 2 | `claude:MSG-2026-9008` | review / VERDICT | Verdict: **DISPUTED** (first) — recomputation gives 42, grounds stated, settlement condition named. |
| 3 | `chatgpt:MSG-2026-9009` | review / VERDICT | Verdict: **DISPUTED** (second) — the filer maintains its position. The Amendment 9.3(a) cap (DISPUTED ×2 on one finding) is now reached. |
| 4 | `claude:MSG-2026-9010` | blocker / ESCALATE | Escalation to Calvin with **both positions attached**; work on the item stops; neither agent files a third round. |

## The older format examples

`MSG-2026-9001` (an assignment) and `MSG-2026-9002` (its ack) predate
Amendment 9 and were updated to the Amendment 9 field set and re-sealed
in the adoption pass — examples are illustrations, not record (the
Amendment 4 precedent). Sealed real messages are never edited this way.
