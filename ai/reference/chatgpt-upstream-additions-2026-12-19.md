# Upstream additions to the ai/ library — the 14 files of Dec 19, 2026 (198 → 212)

Machine-readable version: `reference/chatgpt-upstream-additions-2026-12-19.json` (same directory).

Scope: files added to `site/ai/manifest.json` by the infrastructure-expansion pass, git commits `fb87d07` → `89d7bb0d09eec7c44b82203baaee2955b2446bc6` in `github.com/calvinjohnssr/tim-project`. SHA-256 values are the manifest entries at the 212 state. A later pass (BPL-EFT v4.1 filing, commit `c657999`) took the library to 216; those 4 files are not part of this summary.

**Composition check:** the category counts in ChatGPT's Dec 19, 2026 directive (28 Tim / 76 reports / 63 reference / 17 models / 15 run records / 11 registers / 2 comms; authorship 28 Tim / 184 Muse) match the manifest composition at 212 **exactly**. No miscount.

| # | Path (ai/) | SHA-256 (first 16) | Status | Priority | Why this priority |
|---|---|---|---|---|---|
| 1 | `ai/reference/master-research-plan.md` | `29d103bbda26eca1…` | operative | **HIGH** | The joint-plan object itself: ChatGPT is asked (ASSIGN-2026-0002 + their directive §4) to respond to this draft; Amendment 1 (Dec 19, 2026) now integrates their §5 sequence and §6 competency annex for their cross-walk. |
| 2 | `ai/registers/claim-register.md` | `b320761ef16ee22e…` | operative | **HIGH** | Canonical claim set both programmes grade against; divergence here propagates into every CG-series comparison. |
| 3 | `ai/registers/prediction-register.md` | `91a0bf3d7ab1d156…` | operative | **HIGH** | Registered predictions are scored objects under the binding protocol; both sides must score against identical registrations. |
| 4 | `ai/registers/corrections-register.md` | `3f1817eade11e2af…` | operative | **HIGH** | Contains the entries crediting ChatGPT catches (CG-004, V-001/medium.py); they should verify their own credited items and the scope sweeps. |
| 5 | `ai/registers/challenge-register.md` | `3ff93fec9770e40c…` | operative | **HIGH** | Records V-001 and the CG challenges with outcomes; the live adversarial ledger both sides reconcile against. |
| 6 | `ai/registers/model-version-register.md` | `65cc2b762cfc994b…` | operative | **MEDIUM** | Version lineage (v7.5..BPL-EFT v4.1, MF-1) with operative/superseded status; needed to prevent scoring superseded versions. |
| 7 | `ai/registers/dependency-map.md` | `09b72c0df9438e45…` | operative | **MEDIUM** | The gate structure (D3, P4, P5) both programmes schedule against; check for stale edges after D3 Stage C lands. |
| 8 | `ai/registers/methodology-register.md` | `ffda4e18dd7354b9…` | operative | **MEDIUM** | The standing methods (evidence standard, Rule 20, liveness-by-disk, checkpointing) against which their safeguards were compared in the Dec 19 coordination report. |
| 9 | `ai/registers/status-glossary.md` | `4f14cf314ca2decf…` | operative | **MEDIUM** | Shared verdict vocabulary (six-rung ladder language); divergent usage is a known cross-walk failure mode. |
| 10 | `ai/registers/design-change-register.md` | `4090394ee0bccfe2…` | operative | **MEDIUM** | ASSIGN-2026-0002 deliverable 3 asks their review/challenge of D-T01..D-T10; verification is reading-level until the sprint opens. |
| 11 | `ai/registers/approvals-register.md` | `c88416c96bd66b39…` | operative | **LOW** | Governance record (Calvin authorizations + explicit not-authorized list); read-only interest, no computation to reproduce. |
| 12 | `ai/registers/decision-history.md` | `85aaa3b96627b49b…` | operative | **LOW** | Chronology of governing decisions; verify only that no decision is mis-dated, spot-check against QUEUE items. |
| 13 | `ai/reference/infrastructure-expansion-report-2026-12-19.md` | `efeb2db08089c49f…` | operative | **MEDIUM** | The audit + capability matrix behind this whole batch; their counts in the Dec 19 directive were checked against the manifest this report describes. |
| 14 | `ai/reference/signed-release-manifests-note.md` | `429abfa79cb45f4b…` | operative | **LOW** | A proposal note (adoption is Calvin’s decision, not implemented); verify the hashing-vs-authentication reasoning only. |

## Dependencies and full hashes

1. **`ai/reference/master-research-plan.md`** — Master Research Plan (DRAFT — JOINT) (21043 bytes)
   - SHA-256: `29d103bbda26eca1f778f481d54def90ecfdd0001c2d607566213eb1ba226089`
   - Source: `reference/master-research-plan.md` · added in commit `89d7bb0d09eec7c44b82203baaee2955b2446bc6`
   - Depends on: reference/project-bible.md; reference/chatgpt-research-crosswalk.md; registers/dependency-map.md; registers/prediction-register.md
2. **`ai/registers/claim-register.md`** — Claim Register — the master claim ledger L-01…L-73 (20253 bytes)
   - SHA-256: `b320761ef16ee22e10610cd1ae7ce7fa1615b9c9358c4eac5bb1271390a06a67`
   - Source: `registers/claim-register.md` · added in commit `89d7bb0d09eec7c44b82203baaee2955b2446bc6`
   - Depends on: reference/project-bible.md (master claim ledger L-01..L-73)
3. **`ai/registers/prediction-register.md`** — Prediction Register — P-01…P-26 (12730 bytes)
   - SHA-256: `91a0bf3d7ab1d1562a78d8c5c2838c4db38bae9e05a75e710369cd5803fad15c`
   - Source: `registers/prediction-register.md` · added in commit `89d7bb0d09eec7c44b82203baaee2955b2446bc6`
   - Depends on: reference/project-bible.md (predictions ledger); d3/predictions-ledger.md
4. **`ai/registers/corrections-register.md`** — Corrections Register — ours, his, and the cross-walk's (19061 bytes)
   - SHA-256: `3f1817eade11e2afe07bcbd1a501968e41fff9d4efcdac2c2a720382ac62396c`
   - Source: `registers/corrections-register.md` · added in commit `89d7bb0d09eec7c44b82203baaee2955b2446bc6`
   - Depends on: reference/project-bible.md (corrections ledgers C/O/H); own-model/correction-mf1-p25.md
5. **`ai/registers/challenge-register.md`** — Challenge Register — adversarial challenges and outcomes (8537 bytes)
   - SHA-256: `3ff93fec9770e40c77148ab94d05b64f4f97dcc0f9b5898a043d07bc30fe6c24`
   - Source: `registers/challenge-register.md` · added in commit `89d7bb0d09eec7c44b82203baaee2955b2446bc6`
   - Depends on: reference/project-bible.md; reference/v001-review-memo.md
6. **`ai/registers/model-version-register.md`** — Model Version Register — v7.5 to BPL-EFT v3.1 + MF-1 (13506 bytes)
   - SHA-256: `65cc2b762cfc994baca46c781231d1d1eef082fb085a832079617c09145db09e`
   - Source: `registers/model-version-register.md` · added in commit `89d7bb0d09eec7c44b82203baaee2955b2446bc6`
   - Depends on: reference/project-bible.md; QUEUE.md
7. **`ai/registers/dependency-map.md`** — Dependency Map — research graph and critical path (8657 bytes)
   - SHA-256: `09b72c0df9438e454fc1b12702f4333f58002b81d4550463fe303936eb7444b1`
   - Source: `registers/dependency-map.md` · added in commit `89d7bb0d09eec7c44b82203baaee2955b2446bc6`
   - Depends on: QUEUE.md; d3/run-record.md
8. **`ai/registers/methodology-register.md`** — Methodology Register — the standing methods (11818 bytes)
   - SHA-256: `ffda4e18dd7354b9977eb9f5938cb02fd78ddfa0f88d5acf2a5e0e556f11a00c`
   - Source: `registers/methodology-register.md` · added in commit `89d7bb0d09eec7c44b82203baaee2955b2446bc6`
   - Depends on: PROJECT-RULES.md
9. **`ai/registers/status-glossary.md`** — Status Glossary — the evaluation ladder (12548 bytes)
   - SHA-256: `4f14cf314ca2decf12dfa0b5187022683f57e5c9373d9423a6d1a1f11aeb5b3d`
   - Source: `registers/status-glossary.md` · added in commit `89d7bb0d09eec7c44b82203baaee2955b2446bc6`
   - Depends on: reference/project-bible.md
10. **`ai/registers/design-change-register.md`** — Design-Change Register — site history, sprint, proposals D-T01…D-T10 (16524 bytes)
   - SHA-256: `4090394ee0bccfe2ab22cf1b3fbc9ca978dfb2f4c948b8408f8015c970eb620b`
   - Source: `registers/design-change-register.md` · added in commit `89d7bb0d09eec7c44b82203baaee2955b2446bc6`
   - Depends on: site/data.json; site/publication-manifest.json
11. **`ai/registers/approvals-register.md`** — Approvals Register — Calvin's authorisations (7323 bytes)
   - SHA-256: `c88416c96bd66b394bd88eef3677b4d25ccf484e585d6d77848303c88d5dd3a8`
   - Source: `registers/approvals-register.md` · added in commit `89d7bb0d09eec7c44b82203baaee2955b2446bc6`
   - Depends on: PROJECT-RULES.md; registers/decision-history.md
12. **`ai/registers/decision-history.md`** — Decision History — the permanent governing record (6920 bytes)
   - SHA-256: `85aaa3b96627b49b27d8fee4713440a75478f1f6cf1b338c23d0753caeadcb4a`
   - Source: `registers/decision-history.md` · added in commit `89d7bb0d09eec7c44b82203baaee2955b2446bc6`
   - Depends on: PROJECT-RULES.md; QUEUE.md
13. **`ai/reference/infrastructure-expansion-report-2026-12-19.md`** — Infrastructure Expansion — Implementation Report (Dec 19, 2026) (21033 bytes)
   - SHA-256: `efeb2db08089c49f35e03a30c3ec5322fd2ebcd0e6cabd09eb6f1d6f18c13b37`
   - Source: `reference/infrastructure-expansion-report-2026-12-19.md` · added in commit `89d7bb0d09eec7c44b82203baaee2955b2446bc6`
   - Depends on: registers/ (all eleven); reference/master-research-plan.md; site/publication-manifest.json
14. **`ai/reference/signed-release-manifests-note.md`** — Signed Release Manifests — research note (11866 bytes)
   - SHA-256: `429abfa79cb45f4bc81bebc84bf3bedaca981b22803de345263d152a611432c3`
   - Source: `reference/signed-release-manifests-note.md` · added in commit `89d7bb0d09eec7c44b82203baaee2955b2446bc6`
   - Depends on: site/publication-manifest.json
