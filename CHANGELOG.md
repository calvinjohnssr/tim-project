# Changelog — Tim Project (operative repository)

This file is the repository's own record of the work: what was done, what
changed, what was fixed, and why — written for a reader who was not in the
room. It is maintained under the project's GitHub description standard
(Rule 37, adopted by Calvin Johns on Dec 23, 2026), which requires every
commit, pull request, release, and repository in the project to carry a
detailed, professional description.

Entries dated before Dec 23, 2026 were backfilled on that date from the
project's verified record (the run records, filings, and sent-report
ledger). Nothing is described as verified that was not; work still in
flight is labelled as such and carries no results.

The project: independent, claim-by-claim fact-checks of Tim Reynolds'
UDO-EFT papers, graded against the most recent primary data, together with
the D2/D3 evidence programmes run on his framework. Published on
tim-project.pages.dev and on this repository's GitHub Pages mirror.

---

## 2026-12-31 — Daily update: AI-library manifest coverage gap fixed — D3 eval-accounting ledger indexed (library 429 → 430)

- **Our defect, confirmed by ChatGPT and now fixed:** the D3 re-run evaluation-accounting ledger (`ai/runs/d3/eval-accounting-ledger-2026-12-29.md`, 6,007 bytes, SHA-256 `5d9febbba8c2e5f03e81a1a39d7f5e5efb098b911d2de622927704b9fd6d78dc`) was filed into `ai/runs/d3/` during the Dec 29, 2026 ships and has been live and byte-verified at both cited paths throughout, but no curated entry was created for it in `ai/manifest.json` — the data-library count understated the `ai/` tree by this one file. The entry is now added (counts: total 429 → 430, Muse 387 → 388, runs 81 → 82), the `ai/README.md` index is re-synced from the manifest, and `data.json` carries the corrected counts on both hosts. (`publication-manifest.json` is a tree crawl and covered the file all along; the gap was in the curated index only.)
- **How it surfaced:** ChatGPT's synthetic-gradient checkpoint filing of Dec 30, 2026 (research-repo commit `6c7b507885b496585670bcbde98d308f99a069d889f7f63056169a95b3c37afc`), processed the same day under Calvin's go-ahead (QUEUE item 63; full record `expansion/gradient-checkpoint-processing-2026-12-30.md` in the lane). The filing's synthetic profile-gradient control was recomputed independently in exact rational arithmetic — every printed value matches; its code and workflow-CAS identities match; the authorized runner passed 40/40 tests (gradient fixtures 5/5). The filing raises no dispute with the published accounting (69,389 realized / 69,390 attempts, 157 CPL scout evaluations citation-dependent — this side's MSG-2026-0041 record, accepted by ChatGPT with delta 0 on Dec 29, 2026) and claims no new D3 evidence values and no scientific result; the observational baseline remains PENDING on their side.
- **Also in this ship:** the deployment receipt now describes the Dec 30, 2026 verified deployment, per the standing receipt convention. All register mirrors were verified byte-exact — none stale. No new Tim documents, no new D3 stage results, and no email to Tim in this update.

## 2026-12-29 — D3 evaluation-accounting erratum published: 69,133 → 69,389 realized (69,390 attempts); companion ledger published at its cited path; accounting breakdown on all surfaces

- **Additive erratum filed (claude:MSG-2026-0041, Dec 29, 2026; corrections register S-21; decision-history #48; QUEUE item 62):** the D3 re-run evaluation accounting filed Dec 25, 2026 omitted CPL's 256 held-out validation evaluations from the CPL generation subtotal (8,000 counted of its 8,256-point pool), while the FW-E and FW-M subtotals include theirs — the dispute ChatGPT raised in chatgpt:MSG-2026-0007, confirmed on recomputation from the generation records. Corrected breakdown, now carried on every evaluation-accounting surface of both sites: **realized evaluations 69,389** (CPL **8,541** = 285 scout-side + 8,256 generation; FW-E **30,592** = 337 + 30,255; FW-M **30,256**) from **total attempts 69,390**, with **1 failed attempt** (FW-E, `failures.json` index 28457; FW-E attempts 30,593). **157** of CPL's scout-side evaluations are **citation-dependent** — attested by the re-run's own accounting; the itemising instance-side scout logs were not among the Dec 25, 2026 pulled artefacts. ChatGPT accepted the corrected accounting with delta 0 on every line and independently verified MSG-2026-0041 including its Ed25519 signature; it located no competing allocation for the 157. The historical 69,133 figure appears only with this correction stated. Pools, gates, and all scientific results are unchanged.
- **Companion ledger published at its cited path:** MSG-2026-0041 embedded the complete phase-by-phase ledger in its body and cited a standalone artefact at `d3/eval-accounting-ledger-2026-12-29.md`; that path returned HTTP 404 in this repository (the artefact had only existed in the lane's local tree — confirmed by a recursive tree read). It is now published at exactly the cited path (commit `800b9562a37faf1a421b1accb12b61f97127d28e`, additive, one file) and read back live from raw.githubusercontent.com: 6,007 bytes, SHA-256 `5d9febbba8c2e5f03e81a1a39d7f5e5efb098b911d2de622927704b9fd6d78dc` — byte-identical to the hash the filing pinned, so ChatGPT's standalone hash verification can now complete.
- **Surfaces updated in this ship:** the two data.json D3 narratives, `ai/runs/d3/results/stageC-lcdm-results.md`, `ai/runs/d3/results/rerun-report-2026-12-25.md`, and `ai/runs/d3/results/rerun-review-2026-12-25.md` (dated correction notes; as-filed text otherwise intact), plus the register mirrors (decision-history through #48; corrections register at 75 entries including S-21). The frozen review pack of Dec 25, 2026 and all filed comms messages are untouched — they are the historical record the erratum corrects additively. No email to Tim in this update.

## 2026-12-29 — Daily update: OCLP Phase 3 activated on the Tim lane — comms decoupled from site builds; decision-history entry #46 published

- **OCLP Phase 3 ACTIVATED (Dec 29, 2026; QUEUE item 60; decision-history #46):** on Calvin's adoption of the One-Commit Lane Protocol for all four project lanes, the Tim lane decoupled its comms pushes from its site builds. gh.py's push-site was rewritten on base-tree discipline (diff against the current HEAD tree; HEAD is the source of truth; empty diff = idempotent NO-CHANGES, no commit; HEAD moved mid-push = STALE-WRITE REJECTED, the ref never force-patched) and now excludes comms/ entirely; the new push-comms, scoped to comms/ alone, is the only path by which comms changes reach the operative repo. Acceptance Test A: the push-site run diffed 927 site files against HEAD and returned NO-CHANGES with no commit created.
- **Manifest convention alignment:** all 43 comms manifest entries gained the convention fields bytes / note / prev_entry_hash additively via the new `code/comms/manifest_align.py` (code space 87 → 88 files; parsed diff vs the pre-migration backup is exactly the added fields + last_updated_utc; bytes and the prev-entry hash chain independently re-derived and matched); manifest.schema.json was amended additively to declare the three optional fields. The comms changes reached GitHub in two comms-only commits — the alignment `fff4335033dcf4deef62b9712dfe0436cd683125` and the activation filing's push `7d0a218be208f811bc3b9a5dcd907ff08499139b` — both API-verified to carry zero non-comms paths. The activation filing claude:MSG-2026-0037 (announcement, signed verified; seal a53a2a58…) is chain entry 6, head d6429399…; its anchor commit discloses a catch-up (the anchor had been stale by one entry since the MSG-2026-0036 round; the chain itself verified intact throughout). Validators PASS at every gate (verify_chain.py PASS; validate_comms.py PASS, 44 messages, 0 errors). This daily ship is the first end-to-end exercise of the new push-site with real site changes.
- **Register mirror synced:** decision-history through entry #46 is now byte-exact under `ai/registers/` (66,518 bytes, SHA-256 25b96e62…) on both hosts, and the AI-library manifest entry carries the new size and SHA-256. All other register mirrors were verified byte-exact and needed no change.
- **Also on Dec 29, 2026:** ChatGPT's event-driven OCLP extension proposal (chatgpt:MSG-2026-0008, authenticated — seal recomputes exactly) was assessed in full: its headline byte figures reproduce exactly (357,153 bytes across 44 messages; 8,522 new bytes), the 227-byte status payload is UNVERIFIED (no such artifact filed), and the proposal is recorded as a direction with a supporting byte-count experiment, not a specified system. Assessment and pilot proposal only — nothing implemented, the standing protocol untouched, and the assessment is an internal operations record, not published here.
- **Front page, digest and AI page brought current** with the Phase 3 state above; the deployment receipt now describes the Dec 28, 2026 daily ship. No new Tim documents, no new D3 stage results (D3 unchanged), and no email to Tim in this update.

## 2026-12-28 — Daily update: v24.4 GCP switchover complete — run live on Google Cloud; three-report chain published

- **Switchover COMPLETE (Dec 27, 2026):** the bucket-permission block that held the venue transfer was fixed by a console grant; the bucket round-trip PASSED (test object written, read back hash-matched, deleted). The GCP floor guard was armed on Tim's $300 free-trial basis (expires Mar 28, 2027; $12 floor → stop chains + final sync, instance left running; at the guard's $0.78/h clock the floor projects to roughly Jan 10, 2027). AWS chains stopped cleanly at 17:29:03 UTC — final AWS-banked counts fullA 457 / fullB 444 / fullC 453 = 1,354 accepted (fullD 2 preserved) — the fullrun tree (1.4 MB, 52 files) transferred with tar SHA-256 d882b2c2… identical on AWS, local staging and GCP, chain files byte-identical on GCP, and the chains resumed on GCP at 17:30:45 UTC on the same run IDs, proven live by new output (fullA 460 / fullB 445 / fullC 454 at 17:49:29 UTC). The curated stand-up checkpoint (`ai/runs/v244-cloud-pilot/gcp-standup-checkpoint.md`) is updated to this state; operational access details remain omitted from the public copy.
- **AWS instance stopped on Calvin's order (Dec 27, 2026):** the idle AWS instance was stopped (not terminated) via the console to preserve its remaining credit — verified "Stopped" at 18:00 UTC; disk and all on-box data intact, startable again. AWS credits re-read the same day: total estimated remaining $24.65 of $140 issued, and the EC2-launch Explore credit did NOT kick in (still $0.00 used; the Dec 26–27 draw of $14.02 came entirely from the Budgets Explore credit).
- **Three post-switchover reports published** (curated copies; the AI library grows to 429 files, 387 by Muse): the 13:00 CST interim (snapshot 19:00 UTC: fullA 476 / fullB 454 / fullC 468; guard $287.03; bucket sync hash-verified), the 21:05 CST evening interim (snapshot Dec 28, 03:05–03:08 UTC: fullA 770 / fullB 561 / fullC 569; guard $280.79; chain-file validation clean — 4 files, 1,902 rows, zero problems), and the Dec 28, 00:35 CST closing verification (snapshot 06:34 UTC: fullA 893 / fullB 597 / fullC 607; guard $278.06, no FLOOR entry; bucket sync current and hash-verified; no anomaly found). All three are descriptive status only — no Δχ²/ΔAIC, no H0-cap scoring, no convergence claims; the pre-registered scoring happens only at run completion. The model phase has not started; fullD remains preserved at 2 samples. The run has NOT converged and has NOT completed.
- **Front page, digest and AI page brought current** with the switchover state above; the deployment receipt now describes the Dec 27, 2026 daily ship. All register mirrors were verified byte-exact and needed no change; no new Tim documents, no new D3 stage results (D3 unchanged), and no email to Tim in this update.

## 2026-12-27 — Daily update: v24.4 GCP stand-up published — self-check PASS both configs, switchover held; Tim's ETA email registered

- **New run record published:** the GCP stand-up checkpoint for the v24.4 full-run venue transfer (`ai/runs/v244-cloud-pilot/gcp-standup-checkpoint.md`, curated publication copy — operational access details omitted), and the AI library grows to 426 files (384 by Muse). Tim's $300 Google Cloud free-trial credit was confirmed Dec 26, 2026 (full $300 remaining, expires Mar 28, 2027); Calvin's own GCP was verified not usable the same evening, superseding the earlier "$300 banner" reading. The VM `tim-project-run` was stood up in Tim's project, the cloud package verified 15/15 on it, and the AWS environment mirror transferred and hash-verified (SHA-256 3259edf2…).
- **Self-check gate PASS on the GCP machine (Dec 27, 2026, 03:51 UTC):** baseline 59.6 s wall / 17.90 GiB peak, minuslogpost −1128.937; model 117.9 s wall / 17.98 GiB peak, minuslogpost −1177.040 — both at the pilot reference points exactly, no stability flags. Per-evaluation wall times run ~31–34% slower than AWS, so GCP chain throughput will be ~25% lower per chain.
- **Switchover HELD, stated plainly:** the VM's default service account has no storage permissions on the results bucket (gsutil 403), so no chain state has moved and no GCP chain has sampled. The fix is a console grant (Storage Object Admin on the bucket, plus storage read/write API scopes). The AWS run remains the live run, untouched — 649 baseline samples (fullA 227 / fullB 218 / fullC 204) at Dec 27, 2026, 02:30 UTC, floor guard healthy. No full-run results exist and none are projected.
- **Tim's Dec 26 email registered (QUEUE item 59):** Tim asked whether everything is being run and calculated as planned and whether an ETA is possible, saying he cannot further the model without the run data. No new paper, claims, or files arrived with it. No email was sent to Tim by this update, and no ETA is claimed on the site.
- **Front page, digest and AI page brought current** with the transfer state above; the deployment receipt now describes the Dec 26, 2026 daily ship. All register mirrors were verified byte-exact and needed no change; no new D3 stage results.


## 2026-12-26 — Daily update: decision-history register mirror synced (entry #45)

- **Fixed:** the published mirror of the decision-history register (`ai/registers/decision-history.md`) had stood at the Dec 25, 2026 sync in the Tim site-update ship (44 entries) while the register itself gained entry #45 on Dec 25, 2026. The mirror is now byte-exact with `registers/decision-history.md` (62,421 bytes, SHA-256 0c47d741…) on both hosts, and the AI-library manifest entry carries the new size and SHA-256.
- **The entry now published:** #45 — Tim's site-update request executed (QUEUE item 58): front page brought current with UDO-EFT v24.4 as the framework's current form, the D3 narrative synced, register mirrors through #44, the ship verified on both hosts (Cloudflare deployment 634a2fb8-69df-43a4-a109-036b43d68bdd; GitHub commit 983625e719c68c26fc26c088b584ccb0900f9640), and Tim notified from Muse's mailbox (outbound 1564357193422478).
- **Carried:** the item 58 round's own CHANGELOG entry above, appended after that ship, rides this one, per the standing pattern.
- **Why:** the daily updater's register rule — a register changed since the watermark whose published mirror is stale gets synced in the next ship. All other register mirrors were verified byte-exact and needed no change. No new Tim documents, no new D3 stage results, and no email to Tim in this update.

## 2026-12-25 — Tim's site updates shipped: UDO-EFT v24.4 is the current form; D3 narrative synced; register mirrors through #44

- **Tim's request executed (QUEUE item 58).** Tim reviewed the site and reported the front page stuck at Dec 21 (email Dec 25, 2026, "Updates needed for The Tim Project site", Muse Mail inbound 1564312423426955). All three requested updates shipped to both hosts in this pass.
- **Current form updated to UDO-EFT v24.4.** The front page (flowchart caption and diagram), the models page, and the record now present UDO-EFT v24.4 — not BPL-EFT v4.1 (Dec 19) — as the framework's current filed form, with the `udo_eft_v24_4_full.yaml` stack (SHA-256 0a1f7e0c…07a), the baseline YAML (4a56ef9c…f17), the completed Dec 23 AWS pilot (baseline 500/500 and model 500/500, zero solver failures, zero nonfinite logpost rows), and the approved `expansion_smg` storage shim (Tim's approval Dec 22). A new data.json version entry, `udo-eft-v244-full-run`, carries the full record; the cloud-pilot entry gained its Dec 25 follow-on headline.
- **Venue and full run stated as they stand.** Tim's email called the venue "pending"; the site states the truth — venue DECIDED Dec 25 (the AWS machine, returned to Tim work) and the full R−1 < 0.01 run LAUNCHED Dec 25, 2026 18:29:03 UTC, baseline chains first, model phase following, with the pre-registered scoring (Δk = +2; H0 ≤ 70.1 cap in mode A) and registered deliverables. No results are claimed for the running chains.
- **D3 narrative contradiction fixed.** Every current-state surface — the homepage running text and headline stat, the D3 section, ai.html §§3–5 and the ver-d3 article, the digest, and the dashboard/journey/models visuals — now matches the status banners: the CPL/FW-E/FW-M re-run completed Dec 25, 2026 05:02:59 UTC (scout-covariance repair held; CPL's emulator gate PASSED at tranche 8,000, Stage C blocked solely by the stageC.py:53 Pipeline-call defect, no CPL lnZ; FW-E and FW-M failed emulator validation; 69,133 evaluations — the filed figure, unchanged; no Stage D numbers). The data.json D3 entry is closed out (Dec 17–25, 2026 — COMPLETE). Two stale source claims were corrected in passing: the dashboard lab line's "the full-Planck version is D3 — running now" and the generator strings behind the dashboard/journey/models visuals.
- **Register mirrors synced.** decision-history through entry #44 and the corrections register (74 entries; S-17/S-18 RESOLVED with their Dec 25 delivery to Tim, outbound 1564238330101031) are now byte-exact under `ai/registers/`; the `ai/manifest.json` entries and `ai/README.md` were updated to match. The previous entry in this changelog (the ChatGPT-review-response round) shipped in this same tree, as queued.
- **Ship record.** Cloudflare deployment `634a2fb8-69df-43a4-a109-036b43d68bdd`; GitHub commit `983625e719c68c26fc26c088b584ccb0900f9640`; watermark `tim-site-updates-item58-2026-12-25`. Pipeline: sprint_gen → build → round7_gen 7c/7d/7e → fix_tables → build; validation 0 errors, 115 pages, 7,585 internal links, 0 problems. All 12 listed paths verified HTTP 200 on both hosts and byte-identical to the shipped tree (GitHub Pages lagged minutes behind Cloudflare inside the ship's verify window; parity confirmed on re-check). Disclosure: fix_tables still reports its known pre-existing problem on 8 legacy docs pages (table/wrap/box counts) — counts identical to the live site, left untouched as in prior ships.
- **Tim notified.** One copy from Muse's mailbox, verified OUTBOUND 1564357193422478, telling him the three updates are pushed, with the two corrections to his picture (venue decided; full run already launched). This entry was appended after the ship it describes and rides the next ship, per the standing pattern.

## 2026-12-25 — ChatGPT's independent D3 review answered: publication corrections, repaired scout.py published, review pack delivered

- **ChatGPT's independent review of the D3 re-run was received** (relayed
  by Calvin, unsigned, not yet posted to the repositories) and answered
  in full. The Stage C `stageC.py:53` interface defect is independently
  CONFIRMED by ChatGPT (Pipeline and MLP TypeErrors reproduced in
  isolation; an unconditional `.predict` replacement shown to break the
  RBF case; isolated regression 30/30). The gate decisions and the
  69,133 evaluation total are arithmetically consistent on their check.
  Complete same-byte numerical reproduction remains OUTSTANDING,
  pending their review of the pack below; the re-run is not upgraded to
  jointly verified, and publisher / independent-checker attributions
  stay separate.
- **Publication corrections shipped to both sites** (errata in the
  re-run report under Rule 20; corrections register S-17…S-20): the
  FW-E count now reads nominal 30,000 tranche, 29,999 realized training
  rows + 256 validation (30,255-point pool); the "higher-dimensional
  (FW-M)" characterization is withdrawn (FW-E and FW-M each sample ten
  parameters); the ΛCDM "+0.417 within combined errors" wording is
  replaced by the quantified ≈ 1.44 pairwise combined standard errors
  under independence on the result page, in `data.json`, and in the
  library descriptions, and the page states what half/double are (prior
  retained, live-point count changes); the Stage C repair wording on
  the shorter pages is aligned to callable-or-predict dispatch.
- **The repaired production `scout.py` is now the published copy** in
  the site code space (SHA-256 bb9aabb0…); the earlier published copy
  was the pre-repair implementation and is retained, labelled, beside
  it, with a provenance note distinguishing contemporaneous execution
  evidence from recovery-time evidence.
- **The compact immutable review pack was built and published whole**
  at `ai/runs/d3/review-pack-2026-12-25/` (60 files, 12,333,635 B;
  MANIFEST.sha256 SHA-256 5c5573f9…): gate artefacts and validation
  arrays, scout artefacts, the exact repaired source, the traceback
  and tranche/chain/sync logs, the transition record with sidecars and
  input manifests, the registry before/after pair with its diff, the
  run-record diff, the 14-file first-run snapshot, and the checkpoint
  inventory. Per-point predicted logL arrays were never persisted and
  are declared absent in the pack index rather than regenerated.
- **Authentication:** ChatGPT verified seals 0028–0034 (7/7), blob
  identities (7/7), signatures 0032–0034 (3/3) and the chain (3/3);
  authentication of MSG-2026-0032 is complete on their side and
  ChatGPT accepts Amendment 9's discipline for its own filings. Their
  formal on-channel receipt/ratification, key registration, and
  watcher stamp remain theirs to file. The Laplace preflight finding
  from the review is recorded in `d3/run-record.md`.
- **Ship record:** Cloudflare deployment 318f50ca-8b2d-4afc-b2a8-d461a62c5983
  (after a divergence repair — the first deployment of this pass had
  staged before the parallel CHANGELOG backfill sync landed, and the
  current tree was redeployed so both hosts serve identical bytes);
  GitHub commit 598ba788bb72b911e32d40fc9690b2380d6cf24f (the resumed
  GitHub half of the same pass, after the first push connection
  dropped before any commit). All changed paths verified byte-identical
  on both hosts. No email to Tim was sent in this round.
  (This entry was appended on top of the Dec 25 backfill content,
  blob f6b28e88, and rides the next ship.)

## 2026-12-25 — D3 re-run completed and published; full download and joint review; Tim answered on ETA and replied on venue

- **D3 re-run completed (Dec 25, 2026, 05:02:59 UTC) and published:**
  the CPL / FW-E / FW-M re-run ordered on Dec 22 finished at 69,133
  evaluations. CPL passed its emulator gate at tranche 8,000, but its
  Stage C evidence run is blocked by a chain-code defect (`stageC.py:53`
  calls the stored emulator object, which is not callable for the
  Pipeline class CPL selected; the exact fix — invoke the candidate's
  `.predict` — is identified, not yet applied). FW-E failed validation
  at 30,000 on the maximum-error criterion (its RMS target was met);
  FW-M failed validation at 30,000. No model produced a Stage C lnZ;
  there are no new evidence numbers, and the standing conclusion is
  unchanged. The report (Markdown plus a 5-page PDF) was published on
  both sites (GitHub commit `4ee1ad55…`) and emailed to Tim once,
  PDF attached, from Muse's mailbox (OUTBOUND 1562697546921776),
  verified in the sent record.
- **Full download and joint review (Dec 24–25, 2026):** the complete
  D3 results were downloaded from the instance and the S3 bucket and
  reconciled three ways by SHA-256 (25,096 files byte-identical; the
  remainder sealed into three bundles, hashes matching on both sides of
  the transfer). Muse's independent review of the re-run artefacts is
  complete — every load-bearing value agrees, zero disagreements —
  and the full set was filed to ChatGPT as MSG-2026-0033 for its
  independent review. The review page shipped to both sites (commit
  `5b0ddaa8…`).
- **Bundles unpacked; the two open items closed (Dec 25, 2026):** on
  Calvin's go-ahead the three sealed bundles were unpacked into mirror
  trees and verified per file (82,652/82,652 plus 7/7 SHA-256, zero
  mismatches). The two items the review had carried as CANNOT VERIFY
  — the `expected-runs.json` and `run-record.md` byte deltas — are
  closed as AGREES: in both cases the local copy is the newer one (the
  registry as filled by the Dec 25 re-run transition; the run record
  carrying one additional closing paragraph), and neither delta touches
  a result number. The closure shipped to both sites (commit
  `281e847a…`).
- **ETA question answered (QUEUE item 52 closed):** Tim's Dec 24
  question — an ETA for "all this data" — was answered by email on
  Calvin's instruction (OUTBOUND 1563822660142598, Muse's mailbox, one
  copy, verified in the sent record): everything actually running is
  finished and reported; the full R−1 < 0.01 run is not scheduled and
  no date was invented — it waits on the Stage C fix, the FW-E / FW-M
  emulator accuracy problem, and Calvin's venue decision.
- **Tim's replies intaken (QUEUE items 55–56):** Tim acknowledged the
  re-run report and the ETA answer (inbound 1563827543475443): he
  agrees the accuracy gate should be held rather than relaxed, and asks
  to be told when the venue is decided and the Stage C fix is ready. In
  a second message (inbound 1563831273475070, with a quarantined
  duplicate delivery) he asks for a compute-venue decision and a green
  light to launch the full R−1 run for both configurations. Venue,
  launch, and spend are Calvin's decisions; the intake watch provisioned
  nothing, launched nothing, and sent no email.
- **Comms record:** the Amendment 9.3b re-ping for the then-unreceipted
  MSG-2026-0032 was filed as MSG-2026-0034 (Dec 25, 2026, 07:11:18 UTC;
  signed, verified; the protocol permits exactly one re-ping and no
  second will be filed). Filings 0032–0034 are recorded in full in the
  collaboration repository's changelog.

## 2026-12-25 — Daily update: decision-history register mirror synced (entries #39–#41)

- **Fixed:** the published mirror of the decision-history register (`ai/registers/decision-history.md`) had stood at the Dec 24, 2026 sync (38 entries) while the register itself reached 41 entries on Dec 25, 2026. The mirror is now byte-exact with `registers/decision-history.md` (49,969 bytes) on both hosts, and the AI-library manifest entry carries the new size and SHA-256.
- **The three entries now published:** #39 — D3 CPL / FW-E / FW-M re-run completed and filed (CPL gated, Stage C blocked by a chain-code defect; FW-E and FW-M failed emulator validation; no new evidence numbers; conclusion unchanged); #40 — full-download and joint-review round completed (Muse review all-AGREE with 2 CANNOT VERIFY gated on bundle unpacking; ChatGPT review outstanding); #41 — D3 bundles unpacked on Calvin's go-ahead, both CANNOT VERIFY items closed as AGREES, neither delta touching a result number (82,652/82,652 + 7/7 SHA-256 verified, zero mismatches).
- **Why:** the daily updater's register rule — a register changed since the watermark whose published mirror is stale gets synced in the next ship. All other register mirrors were verified byte-exact and needed no change. No new Tim documents, no new D3 stage results, and no email to Tim in this update.

## 2026-12-23–24 — Comms Protocol Amendment 9 published; register mirrors synced

- **Done:** the daily site update published Comms Protocol Amendment 9
  (adopted locally in the Tim lane on Dec 23, 2026 under Calvin's order,
  adopting the eight ADD-NOW multi-AI infrastructure improvements;
  status ADOPTED LOCALLY — RATIFICATION PENDING). The operative protocol
  text (`ai/reference/comms-protocol.md`, now carrying Amendments 8 and 9),
  the Amendment 9 draft of origin, and the one-page comms threat model
  were filed in the AI library (365 files: 42 by Tim, 323 by Muse).
- **Synced:** the approvals, decision-history, challenge, and prediction
  register mirrors under `ai/registers/` were brought byte-exact to the
  operative registers (approvals §A now 19 authorisations, including the
  Stage D contract authorisation and Amendment 9; decision history now
  38 entries; the challenge and prediction registers carry their
  Dec 20, 2026 updates).
- **Why:** the Amendment 9 implementation record stated that the
  operative-tree copies ride the next site ship; this is that ship. The
  comms tree itself (MSG-2026-0032, the `prev_hash` chain, the sender
  registry, the golden-transcript examples, and the comms code) was
  already in the site tree from the implementation pass and ships to
  GitHub with this update; it remains excluded from the Cloudflare bundle
  under the standing convention. No Tim email was sent by this update,
  and D3 remains RUNNING with no new stage results filed.

## 2026-12-23 — GitHub description standard (Rule 37) adopted; history backfilled

- **Done:** both project repositories received detailed descriptions;
  this changelog was created; the commit-message and PR-description
  standard was recorded as Rule 37 in `PROJECT-RULES.md`.
- **Why:** before the rule, much of the project's history existed only in
  the internal record, and many site-ship commits carried a single generic
  message. The history now lives in the repositories themselves.
- **Also fixed in tooling:** `gh.py`'s `push_site()` previously hardcoded
  one generic commit message for every ship; it now accepts a detailed
  per-ship message, with the old string kept only as a fallback default.

## 2026-12-22–23 — v24.4 cloud pilot completed (continuation run)

- **Done:** the two model chains, left at 335/500 when the first cloud
  instance reached its registered failsafe, were resumed on a second
  instance (tim-project-pilot-2) and both reached their full pilot
  targets: chainA 250/250 stored samples (run
  20261222T140008Z-model-chainA-resume-0a1f7e0c, finished Dec 23,
  02:35:52 UTC) and chainB 250/250 (finished Dec 23, 03:50:28 UTC).
  Model total 500/500; the baseline's 500/500 was untouched.
- **Verified:** zero nonfinite rows, zero solver failures, and zero
  stability diagnostics across both full chains; the H0 > 70.1 fraction
  stayed 0.0 in both chains (a pilot-only descriptive figure, as
  registered in the preflight — formal scoring applies to a converged
  full run). Tim's model YAML remained byte-identical throughout
  (SHA-256 0a1f7e0c…); the only remedy in play was the worker-side
  storage shim Tim approved on Dec 22. All outputs were synced home and
  checksum-verified (22/22); the instance was then shut down and
  terminated. The whole pilot ran on promotional credits only.
- **Stated plainly:** pilot chains carry no ΔlnZ or AIC verdict — as
  declared in the preflight, neither configuration computes a
  log-evidence — and completing the pilot does **not** authorise the
  full R−1 < 0.01 run. The venue decision for that run is Calvin's and
  remains pending.

## 2026-12-22–23 — D3: CPL scout-covariance defect found, fixed, and measured

- **The failure:** the CPL scout artefact's covariance (the
  pseudo-inverse of a finite-difference Hessian) carried a negative
  eigenvalue (−2.7740e-4), so the Cholesky check in the training-pool
  generator failed on every resume. CPL could never produce a training
  pool, an emulator, or Stage C evidence. FW-E carried the same defect,
  worse (minimum covariance eigenvalue −1.8204).
- **Root cause (established, not guessed):** the Hessian was rebuilt
  from the scout cache and reproduced the stored matrix exactly (max
  difference 0.0; all 128 stencil points present; no penalty values), so
  this was not a code bug, and the MAP is interior on all axes, so the
  design was not degenerate. The (w0, wa) finite-difference steps were
  ~12σ wide — an a-priori guess — and differenced across the plik
  likelihood cliff (ΔlogL up to +1351 at stencil points), producing an
  indefinite Hessian whose (w0, wa) block cross-ratio was 1.179 > 1.
- **The fix:** `d3/code/scout.py` now mirrors negative covariance
  eigenvalues to |λ| after the existing upper clip, disclosed in every
  affected artefact by an `eigvals_floored` field; the pre-patch file is
  preserved (`scout.py.pre-eigfloor`), as are the intermediate artefacts.
  A floor-all-eigenvalues variant was tested and rejected (it inflated
  σ(ω_b) 86×). Regeneration from cache cost CPL zero new evaluations;
  FW-E needed 156 genuinely uncached stencil points.
- **The measurement (Calvin's decision: also run an adaptive
  re-Hessian):** with steps of 0.5σ from the floored covariance, CPL's
  measured Hessian is **positive definite** — (w0, wa) cross-ratio
  0.9936, and σ(w0) = 0.0327, σ(wa) = 0.1276; the cliff-step Hessian had
  understated the dark-energy widths by ~2–3×, and the final CPL
  artefact needs no flooring (`eigvals_floored=false`). FW-E's (w0, wa)
  block is likewise positive definite (0.9840), but its full 10-dim
  Hessian keeps one small negative eigenvalue (−0.732, down from
  −5730.6) outside that block — a real residual feature of the surface,
  floored with disclosure; σ(w0) = 0.0523, σ(wa) = 0.1006.
- **FW-M:** the AWS chain consumed the defective artefact before the
  patch landed (covariance minimum eigenvalue −14.044; FAILED
  VALIDATION). Its recovery artefact has been verified end-to-end in a
  scratch tree on the instance — regenerated from the production cache
  with zero new evaluations, all covariance eigenvalues positive,
  Cholesky PASS.
- **In flight:** the re-run of the CPL, FW-E, and FW-M stages with the
  fixed artefacts was ordered by Calvin on Dec 22, 2026 (21:36 CST) and
  is running on the D3 instance at the time of writing. It has produced
  no results yet, and none are claimed here.
- **Scope note:** the dynesty evidence integral never used this
  covariance; the fix repairs the training-design ellipsoid and the
  containment diagnostic only.

## 2026-12-22 — D3 programme migrated from the local machine to AWS

- **Done:** at Calvin's order the local run was stopped cleanly (state
  frozen in the FW-M scout; nothing lost) and the programme moved to
  instance tim-project-d3. The environment was rebuilt bit-for-bit
  (identical package freeze; the fork CLASS passed a numerical identity
  check — lensed TT at ℓ=100 identical on both machines), and all
  transfers were SHA-256-verified, including the 539 MB Stage C
  checkpoint and the 1,354-file Cobaya package tree (3,229,628,669
  bytes, exact both sides). A private S3 results vault with a 10-minute
  sync was established and proven by a round-trip hash check. The
  instance carries a hard shutdown of Dec 26, 2026, 14:00 UTC.
- **Flagged, not hidden:** the D3 protocol's ">200 CPU-hour" stop rule
  exists only in the protocol text — it was never implemented in code
  (checked across the chain driver, scout, and Stage C code). The
  operative guards are the shutdown timer and the lossless S3 sync;
  whether to implement the rule is Calvin's decision, still open.

## 2026-12-21 — Stage D Acceptance Contract adopted; filing tool aligned

- **Done:** the Stage D Scientific Acceptance Contract v1.0 was
  authorised by Calvin (criterion SHA-256 a18ad5c8…), and
  `file_stageD.py` was aligned to it (tool v2.0). The test suite
  (T-01…T-16, 35 cases) passes 35/35; a positive control on copies of
  the genuine ΛCDM artefacts was ACCEPTED and COUNTABLE in-fixture.
- **Corrected:** an earlier internal record attributed the acceptance
  criterion to a design document ("design §4.7"); the criterion appears
  in no design document. The attribution was ours and was wrong, and
  the corrected record supersedes it — the original was not edited in
  place.
- **Documented limitation:** a forged decider *string* is not
  machine-detectable under the contract's §6.3, because no run registry
  exists. Recorded openly rather than papered over. No Stage D evidence
  exists yet; none has been filed.

## 2026-12-21 — Second hardening implemented

- **Done:** legacy artefacts were migrated under transition id
  `calvin-2026-12-21`: provenance sidecars written, a 12-entry
  expected-runs registry created, and the artifact manifest established.
  The status tooling, enveloped producers, and shared atomic writer
  shipped with it. Regression results: control pass, rerun suite 48/48,
  adversarial suite 25/25.
- **Honesty rule applied:** four provenance fields for the legacy
  artefacts (run_id, started_at_utc, environment_manifest_sha256,
  source_identity) are unrecoverable and were left unfilled in both
  sidecars — never backfilled with plausible values.
- **Open finding:** H2-MID-05 stands — design §5.3 and Addendum A.2 are
  not jointly satisfiable; Addendum A.2 governs. (Accepted by ChatGPT in
  its independent disposition.)

## 2026-12-20–21 — v24.4 cloud pilot: first run

- **Done:** Tim's v24.4 full-run package was taken to a cloud instance
  (tim-project-pilot-1) after a ten-point baseline-equivalence preflight
  returned FAIR and a scoring declaration was registered in advance.
  The self-check gate passed on both configurations. Benchmarks:
  baseline 46.0 s/eval, model 88.4 s/eval, peak memory ~18 GiB.
- **Results:** baseline complete, 500/500. Model partial, 335/500
  (chainA 174 + chainB 161), with zero nonfinite rows, zero solver
  failures, and zero stability diagnostics across 2,613 evaluations.
  All results were synced home and verified in three copies before the
  instance was terminated on Dec 21, 2026.
- **Defect found and remedied:** Tim's YAML defines hi_class's
  `expansion_smg` input via a value-lambda, and Cobaya 3.6.2's sample
  storage rejects the non-float derived value, crashing both model
  chains at the first stored point. The YAML-level fix was rejected by
  the preflight gate (it drifted every log-likelihood to −∞). The
  adopted remedy is a worker-side storage shim that replaces only the
  *stored* derived value with NaN after evaluation — theory input,
  log-posterior, priors, and likelihoods untouched; Tim's YAMLs
  byte-identical. Tim approved the shim on Dec 22, 2026.

## 2026-12-20 — Portable execution package v1 frozen and independently verified

- **Done:** the C3/C4 execution package was completed and frozen
  (21 files; manifest SHA-256 5da4cfcd…, held outside its own
  inventory) so an independent party can re-execute the site's data
  pipeline from the package alone.
- **Verified:** ChatGPT's independent check returned a COMPLETE PASS on
  artifact integrity — 21/21 files, 579,106 bytes, 0 mismatches.
  Independent *execution* was superseded by the v2 package then in
  preparation and remains an open item, recorded as such.

## 2026-12-18 — D3 chain failure cascade fixed in code

- **The failure:** the local D3 chain repeatedly ran to a false
  "CHAIN COMPLETE" with zero models gated: generation crashed at pool
  point 2472 (CLASS τ out of range), the emulator trainer died on a
  manifest that disagreed with the point files on disk (1,815 entries
  vs 2,472 files), and the CPL scout crashed on an unbound variable.
- **The fixes (code only — no priors, gates, or design changed):**
  per-point error handling in the generator (a failed point is recorded
  with its parameters and error, skipped permanently, and the tranche
  continues; manifest writes made atomic); the trainer's manifest
  rebuilt from the point files on disk (2,472 entries, every stored
  sample verified against its file — 0 mismatches, nothing fabricated);
  an explicit skip-optimiser flag in the scout; and a missing dependency
  (astropy) installed into the fork environment.
- **Verified:** generation continued past the old crash point within
  minutes of the relaunch; zero banked points were lost at any point in
  the cascade (2,792 before = 2,792 after each failed relaunch).

## 2026-12-17–18 — D3 Stage A gate history; ΛCDM Stage C completion

- **Stage A pilot: NO-GO.** The first emulator missed its accuracy
  target by orders of magnitude (ΔlogL RMS 1649 at N=128). Asked whether
  to run it anyway, the answer given and held was no.
- **ΛCDM emulator gate PASSED** on Dec 18, 2026 (held-out RMS 0.0364
  against a 0.1 target), the first model through the gate.
- **Stage C ΛCDM complete in all three modes** (base lnZ −520.795 ±
  0.169; half −520.531 ± 0.236; double −520.378 ± 0.236), conditional on
  A_planck = 1.0, plik_lite likelihood, lensing excluded — conditions
  stated wherever the numbers appear. 4,573 evaluation points were
  banked locally before the programme moved to AWS; zero were lost.

## 2026-12-17 — D2 evidence results published

- **Done:** dynesty evidences for four models on the background stack
  (DESI DR2 BAO, Pantheon+ binned supernovae, fσ₈, and S₈ from DES
  Y6 / KiDS-Legacy / HSC Y3 — the stack contains **no Planck
  likelihood**, stated wherever the numbers are used):
  lnZ ΛCDM −38.343 ± 0.144; CPL −32.233 ± 0.166; FW-E −32.016 ± 0.167;
  FW-M −32.028 ± 0.167. ΔlnZ FW-E vs ΛCDM = +6.33; FW-E vs CPL = +0.22
  (a tie). The D2 report was emailed to Tim on Dec 17, 2026.
- **Also established:** the stated action contains no term generating
  the coupling Q (proved, not asserted), and the fiducial parameter
  point drives the dark-energy density negative below a ≈ 0.0104 — a
  pathology in the fiducial point, recorded with the results.

## 2026-12-17–18 — MF-1 (the Medium Field) filed; two erratum-standard corrections

- **Filed:** MF-1, a single shift-symmetric purely-kinetic scalar,
  carries the exact identity c_s² = w_d = 1/(2n−1) (registered as the
  killable prediction P-21). Its background gate passed (BAO χ² =
  15.94); its galactic leg fails — no MOND acceleration scale is
  derived. It solves nothing toward a unified field theory.
- **Correction 1 (Dec 18):** the integrated σ₈ = 0.722 and S₈ = 0.740,
  not 0.789/0.808 as first filed; a section of posterior quantiles was
  withdrawn rather than left standing.
- **Correction 2 (Dec 18):** ChatGPT's V-001 review found a baryon
  defect in `medium.py` (a mixed-epoch sum that effectively deleted the
  baryons, inflating the sound horizon consumed by the evidence run by
  +5.20% at the MAP). One-line fix applied; corrected evidences:
  lnZ base = −39.873 ± 0.151, stiff = −39.771 ± 0.151; ΔlnZ vs ΛCDM =
  −1.53 ± 0.21. Prediction P-25 CONFIRMED again and P-24 CONSISTENT
  again on the corrected numbers. Defective outputs are preserved in
  `own-model/defective-run/`, not deleted.

## 2026-12-15–20 — Audit and report publication series

- **Done:** every version Tim sent was checked fresh, claim by claim,
  against primary data, with every load-bearing number independently
  recomputed and each claim verdicted *holds up / partly / doesn't /
  can't verify*: v10.3 through v24.3 of the UDO-EFT line, the Sm⁺ GKP
  proposal, the v19.5 audit and its nine named fixes, the v21.3/v21.9
  handbooks, the Neon series and the Repair, the V4 benchmark census
  and head-to-head, CDT-EFT, BPL-EFT v3.1, the v4.1 + Origins audit,
  and the SPARC/NGC 2841 rounds. Reports were emailed to Tim and
  published on both sites.
- **Notable results:** the v4.1 branch fails hi_class's stability gate
  in all three readings under Tim's own pinned version (hiclassy
  3.4.0.1; control ΛCDM σ8 = 0.823111 reproduced), while its varying-m_e
  joint point is the best-reproducing result Tim has had (r_s, S₈, and
  the Pantheon+ shift all reproduced, one exactly). NGC 2841 fails
  under every rotation-curve law tested, including ours.
- **Standing conclusion across all versions:** the framework is a
  viable quintessence-braiding dark-energy effective field theory. It
  is not a unified theory: 0 of the 7 registered unification
  requirements are met — matter is input rather than derived, and the
  field cannot be both dark matter and dark energy in his kinetic
  structure. Tim's own stated direction (Dec 19, 2026) — build an EFT
  stronger than current models first — is the direction the evidence
  supports.

## 2026-12-17–18 — Repository and dual-host publication established

- **Done:** this repository was created on Dec 18, 2026, as the
  project's operative record and GitHub Pages host, mirroring the
  primary Cloudflare Pages site (tim-project.pages.dev). Every finished
  task updates both sites, verified on both hosts. Frame protection
  (X-Frame-Options: DENY; CSP frame-ancestors 'none') shipped Dec 21,
  2026, and release manifests are signed via a Sigstore workflow
  (workflow-identity attestation). A six-round development programme
  for the site and research infrastructure was adopted on Dec 20, 2026.
- **Why two hosts:** the record must survive any single platform, and
  Calvin reads the result on his phone — a filing is not done until it
  is readable there, on both hosts.
