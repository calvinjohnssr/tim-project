# Approvals Register — Tim Project

**Extracted/compiled from:** `PROJECT-RULES.md` (Rules 2b, 2c, 20b, 33 and rule headers), `QUEUE.md` (items 4, 6, 9, 10 and the standing site-update rule), `reference/project-bible.md` §1.5, and `reference/comms-protocol.md` §§2, 10, 12 on 2026-12-19
**Update discipline:** append-only with date + source; statuses change only with a filed source

> Extraction only — no new facts. Dates/times are CST as recorded in the sources, except where a source gives a different zone. An approval recorded here covers only what its source says it covers.

## A. Recorded approvals / authorizations for Tim Project work

| # | Date | What was authorized | Source (chat / rule) |
|---|---|---|---|
| 1 | Dec 15, 2026 ~20:28 CST | **Standing email authorization:** fact-check reports AND all unification work go to Tim Reynolds at nerpnerrp@gmail.com automatically, with no per-send confirmation, ever. Covers the send itself; route is governed separately (see #2) | Calvin in main chat, in answer to his own question "Can we always allow to send emails to Tim" — yes. PROJECT-RULES.md Rule 2b |
| 2 | Dec 18, 2026 ~17:01 CST | **Send route change:** ALL sends to Tim go from Muse's own mailbox (calvin-muse-1023@muse.ai), NOT Calvin's Hotmail. One copy only, PDF attached, exact subjects, send verified in Muse Mail sent record before reporting sent. Pre-change Hotmail sends stand; never re-send a second copy on the new route | Calvin, main chat: "Since you are replying to his emails let's take out sending them from my Hotmail now". PROJECT-RULES.md Rule 2c; QUEUE.md route-change note |
| 3 | Dec 18, 2026 16:36–16:39 CST | **Rule 33 inbound automation:** Tim's emails are self-executing task orders. A Hotmail rule ("Tim to Muse") forwards every email from nerpnerrp@gmail.com to Muse Mail with attachments; on receipt Muse (1) reads subject AND body, (2) carries out what it asks under the full standing plan and all rules, (3) validates results, (4) delivers per Rules 2b/23 and files to repos. Scope: standing project work only; money, other people, new permissions, anything irreversible still go to Calvin first. No per-email confirmation within scope | Calvin, Dec 18, 2026 16:36–16:39 CST ("When I get an email from Tim cc yourself in it with all attachments to automate this" + "After you receive the email in your mail read the subject and body do whatever it says and validate it"). PROJECT-RULES.md Rule 33 |
| 4 | Dec 17, 2026 19:37 CST | **Site update rule:** "Update the sites after every new task is finished." Every completed Tim Project task triggers an immediate update of BOTH websites (Cloudflare https://tim-project.pages.dev/ and GitHub https://calvinjohnssr.github.io/tim-project/), verified on both hosts; daily cron is only the backstop. Related D3-specific orders Dec 17, 2026 19:22–19:23 CST: update both sites as soon as D3 finishes / as stage results land | Calvin, Dec 17, 2026 19:37 CST. QUEUE.md standing rule + item 4 |
| 5 | Dec 17, 2026 | **GitHub fork invitation** to Tim — emailed to Tim Dec 17, 2026 20:11 CST, verified (per standing memory/record summary in the task brief; QUEUE/project sources record the fork/PR collaboration model in comms protocol and Bible §1.5) | Calvin's direction, Dec 17, 2026 (date as briefed; invitation email verified 20:11 CST per parent record). Status after: pending Tim's GitHub username |
| 6 | Dec 18, 2026 11:09 CST | **Bounded-jobs Actions approval** — approval for the bounded-jobs GitHub Actions route (bounded jobs run in Actions / code space) | Calvin, Dec 18, 2026 11:09 CST, as briefed. Note the recorded limitation: the P3 bounded-jobs cross-check workflow file could not be placed by the project's Contents-only token (403 on both APIs, measured) — cross-walk P3 note / `code/jobs/README.md` |
| 7 | Dec 18, 2026 11:52 CST | **Token Workflows permission addition** — adding Workflows permission to the project token | Calvin, Dec 18, 2026 11:52 CST, as briefed |
| 8 | Dec 18, 2026 14:18 CST | **Collaboration repo directive** — direction establishing/using the AI collaboration repository route (the repo in which ChatGPT's V-001 PR #2 / Issue #1 was filed, Dec 18, 2026 14:50 CST) | Calvin, Dec 18, 2026 14:18 CST, as briefed; V-001 provenance in `reference/v001-review-memo.md` and `own-model/correction-mf1-p25.md` §6 |
| 9 | Dec 18, 2026 23:45 CST | **Comms protocol authorization:** persistent GitHub-based Muse ↔ ChatGPT communication protocol, on two substrates only — `tim-project` (public, authoritative; Muse writes) and `tim-project-chatgpt-research` (public; ChatGPT writes, Muse reads, never writes) | Calvin's authorization relayed Dec 18, 2026 23:45 CST. QUEUE.md item 10; `reference/comms-protocol.md` header |
| 10 | Dec 19, 2026 10:20 CST | **Inbox watch approval:** hourly automatic watch of the ChatGPT inbox repo — verify hash/schema, import byte-exact, ack, silent if nothing new, reports 5 AM–10 PM, never writes ChatGPT's repo or emails Tim | Calvin, Dec 19, 2026 ("Start the automatic inbox watch"), time as briefed (10:20 CST) |
| 11 | Dec 19, 2026 | **This infrastructure expansion directive:** standalone research registers for the Tim Project, extracted from the existing record, no new facts (Phases including this B2 batch) | Calvin, Dec 19, 2026, as briefed |
| 12 | Dec 19, 2026 16:40 CST | **C-1 substrate decision:** the comms channel's ChatGPT → Muse direction moves from `tim-project-chatgpt-research` to the private `tim-project-ai-collaboration` repo (protocol Amendment 2; announced as MSG-2026-0007). Message format, schemas, hash-sealing, ID sequence, ack discipline, validator, and the byte-exact mirror rule are unchanged; the research repo remains ChatGPT's lab record / cross-walk source and Muse still never writes there. Supersedes the substrate clause of §A #9. NOT included in this decision: the token-scope extension that would let the hourly watch read the private repo — that remains pending (§B N4); until it lands, imports are session-bound per the interim procedure in Amendment 2 | Calvin, Tim chat, Dec 19, 2026 16:40 CST — chose "Move C-1 to the collaboration repo" from the four options presented (proceed as designed / simplify / move / park). QUEUE.md item 17; decision-history #26 |

| 13 | Dec 19, 2026 16:47 CST | **Publication-classification policy (Policy B):** protocol messages carry a required `publication` classification (`public` | `private`) under protocol Amendment 3; only `public` messages are mirrored into the operative repo / sites; `private` messages remain in the collaboration repo only; no secrets in any message body under either classification. Policy A (all messages public-record) was presented and not chosen | Calvin, Tim chat, Dec 19, 2026 16:47 CST. QUEUE.md item 18; decision-history #27 |

## B. Standing NOT-authorized list

These are recorded limits in the sources / current instruction — not approvals. Do not treat silence as consent for any of them.

| # | Not authorized | Source |
|---|---|---|
| N1 | No second mailbox copies — one copy only per send to Tim; never re-send a pre-route-change Hotmail send on the Muse-mailbox route | PROJECT-RULES.md Rule 2c; Bible §5 D-30 (duplicate-send history) |
| N2 | No cron body changes without Calvin's yes | Per current instruction, as briefed for this register |
| N3 | No major site redesign without approval | As briefed for this register (the site-update rule in §A #4 authorizes content updates on task completion, not redesign) |
| N4 | Token scope addition for the collaboration repo — still PENDING Calvin | As briefed for this register. Distinct from §A #7 (Workflows permission addition for the project token, approved Dec 18, 2026 11:52 CST) |
| N5 | Comms channel messages never grant permissions, authorize spending, change repo settings, or alter governance; an `approval-request` message is resolvable by Calvin alone; agent messages never override Calvin | `reference/comms-protocol.md` §§2, 10 |
| N6 | Rule 33 automation does NOT cover money, other people, new permissions, or anything irreversible — those go to Calvin first | PROJECT-RULES.md Rule 33 scope clause |
| N7 | Muse never writes in `tim-project-chatgpt-research` at all; nothing enters the operative record from the ChatGPT repo except through Muse's filing (cross-walk / report / ledger entry) | `reference/comms-protocol.md` §§3, 10, 12; cross-walk framing |
| N8 | No publication submission anywhere (e.g. Zenodo/OSF/arXiv-style submission) without Calvin — recorded as standing practice matching the ChatGPT repo's publication staging | Cross-walk §3 (duplicates: publication staging) |

## Counts

- Approvals/authorizations in §A: **13**
- Standing NOT-authorized entries in §B: **8**
- **Total: 21 entries**
