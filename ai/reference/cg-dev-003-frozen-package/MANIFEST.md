# CG-DEV-003 — Frozen Source Package Manifest

*Frozen 2026-12-20 07:33:28 CST. Preparation for Workstream B (CG-DEV-003, dashboard acceptance): the frozen inputs both independent metric implementations consume. **Preparation only — no metric calculation was performed and no expected values are recorded anywhere in this package.***

## Source revision

- **Repository:** calvinjohnssr/tim-project (operative TIM repository), default branch main.
- **HEAD at freeze:** `5f2edf1127b5fdc15916c465944e7254ccedd615` — read at freeze time through the same GitHub API ref endpoint (`GET /repos/calvinjohnssr/tim-project/git/ref/heads/main`) that the project's GitHub helper (`custom.github/bin/gh.py`) itself uses; the helper's `verify` command confirms the repo and branch but prints no HEAD of its own.
- **Local tree:** the operative tree at `~/workspace/tim-project` is **not a git checkout** (no `.git` directory exists; publication runs through the API helper). The local state of every packaged file is therefore fixed by the SHA-256 list below rather than by a local commit. If the helper's next ship advances HEAD after this freeze, the frozen revision for CG-DEV-003 remains the one named here.
- **Dashboard data source:** `site/data.json` in the operative tree (canonical path `~/workspace/tim-project/site/data.json`), copied byte-exact. Its own `generated` field reads 2026-12-20.
- **Rendered-page note:** the operative `site/dashboard.html` was generated from an earlier `data.json` than the frozen one (see metric-definitions.md, freeze observation). The rendered page is deliberately **not** a frozen input — rendered values are an *output* each implementation compares against, per host, with revision identities attached (fixtures O5/S10/S11).

## Contents

| File | Bytes | SHA-256 |
|---|---|---|
| `metric-definitions.md` | 12542 | `98183e55298fa694441e0c74d67994a688eff6fbd1f8d733bd4c5a84de6ac443` |
| `negative-fixtures.md` | 8942 | `6f44fdbeaebe50d530788a3d3d6bbffe84d28010b375da4c7522f7072df558dd` |
| `registers/approvals-register.md` | 11739 | `04343f68c4d84411e847db5e5390701d49fb279330a0e39d5e7d924a31368919` |
| `registers/challenge-register.md` | 50519 | `7597ab6efa04ada05d9dc552c646e982c3e95a994ef67915ec0d3efc8578b0b2` |
| `registers/claim-register.md` | 22648 | `320f2879da1f6ac17bfdea15758fc3f2a23cc6a5410fa2f7725c9eca47fd63c8` |
| `registers/corrections-register.md` | 19061 | `3f1817eade11e2afe07bcbd1a501968e41fff9d4efcdac2c2a720382ac62396c` |
| `registers/decision-history.md` | 30781 | `aaedceac2a488e61ab67beec7babb3a972b7a902bda84963ed562d7d9b462b13` |
| `registers/dependency-map.md` | 8657 | `09b72c0df9438e454fc1b12702f4333f58002b81d4550463fe303936eb7444b1` |
| `registers/design-change-register.md` | 79800 | `9d3493d5476d9d5c311357b6c80f4322db36a1603920c5f67af26e311924e646` |
| `registers/methodology-register.md` | 21925 | `14532e8560cae81a02717f9a079e14c70e3c6da1c446f85361d95bfc7af1b12b` |
| `registers/model-version-register.md` | 13506 | `65cc2b762cfc994baca46c781231d1d1eef082fb085a832079617c09145db09e` |
| `registers/prediction-register.md` | 20620 | `a31fa277e6443b662d9775d6b0d60afb40c06571b9ee69a3d95b6ffcb2b100e2` |
| `registers/status-glossary.md` | 12548 | `4f14cf314ca2decf12dfa0b5187022683f57e5c9373d9423a6d1a1f11aeb5b3d` |
| `site/data.json` | 239571 | `7e65e7396e53ee3a15ac977bf49956d34ae3973f6202cf17448f1970cbc16175` |
| `site-tools/build.py` | 16203 | `a6c91ebb8051b678e20a548a41a19147a66ab73bb0f9898fcb9dd5d1c9bda96e` |
| `site-tools/sprint_gen.py` | 83943 | `bd270713c5ad96ddda2ff6e4e509e501b9445c0cc751662e1d6cdae483853277` |
| `MANIFEST.md` | — | excluded (see convention) |
| `manifest.json` | — | excluded (see convention) |

**Hash convention:** SHA-256 over raw bytes, computed at freeze time. `MANIFEST.md` and `manifest.json` are excluded from the hash list — a manifest cannot carry its own hash; their integrity is covered by the repository commit that publishes this package. Every other file in the package is listed above, including the two documents authored at freeze time (`metric-definitions.md`, `negative-fixtures.md`).

**Copy provenance:** the eleven registers were copied byte-exact from `~/workspace/tim-project/registers/`; `site/data.json` from `~/workspace/tim-project/site/data.json`; `site-tools/build.py` and `site-tools/sprint_gen.py` copied whole from `~/workspace/tim-project/site-tools/`. Copy equality was verified by SHA-256 against the sources at copy time, and the hashes above are the frozen values both implementations must match before consuming any file.

## Consumption rules (from the adopted CG-DEV-003 design)

- Both implementations consume **these** inputs and the definitions in `metric-definitions.md` — nothing else, and not each other's logic or outputs.
- Input hashes are verified against this manifest before any run; a mismatch is a fixture-S-class event (mismatched source) and is reported, not worked around.
- The fixture list in `negative-fixtures.md` is executed against copies, never against the operative tree or this package.
