# C3/C4 Independent Execution Package — Manifest

*Frozen Dec 20, 2026 (CG-C3C4-01). Production sources from the C3/C4 hardening ship, GitHub `6a68dd2134ac071661a9d6ce85ba3a2d7c7500bf`.*

**Hash convention:** SHA-256 over raw bytes, computed at freeze time. `MANIFEST.md` and `manifest.json` are excluded from the inventory below — the manifest carries **no self-referential hash of itself**; if an overall archive hash is produced, it is kept outside the package's internal inventory. File classes distinguish production sources, historical evidence, metadata substitutes, and execution support (this package contains no synthetic fixtures as inputs — the harnesses generate their synthetic trees at run time inside the execution directory).

| File | Class | Bytes | SHA-256 |
|---|---|---|---|
| `ADVERSARIAL-REVIEW.md` | execution-support | 25316 | `c8be875801d4171e473db0e19d89c4214c33394aadadcaaec1e971ece1fb60f1` |
| `README.md` | execution-support | 11828 | `48879272df8c11d638d2168868ff719a3449af379ba43a94941ae6c9c0eb5bd3` |
| `census-accounting-note.md` | execution-support | 1761 | `d0749455e66fdee706fd78cdf8fee51187694db5a238948cf3e6161ba31d6260` |
| `control-inputs/d3/checkpoints/stageC_lcdm_base.save.METADATA.json` | metadata-substitute | 1559 | `31a4f9421cfccfc007f814ebdbc95910afa27febbf5b361fe3067349d82f0dfe` |
| `control-inputs/d3/results/emu_lcdm.json` | historical-evidence | 670 | `a3ccd2c0d07d245d911f9e248c8b897561dfc3a13faaf001e18bcda999a5a967` |
| `control-inputs/d3/results/fwm_gates.json` | historical-evidence | 438 | `c26666835e5a6a0435e74cfb4b4b0eb5800a21f9e571308bad225d282ed0c9cd` |
| `control-inputs/dashboard.html` | historical-evidence | 34975 | `f4269ae05db9a93593c1cddc80883b5f91a11a19b677f7019099e7f77cf737fa` |
| `control-inputs/narrative-d3_status.json` | historical-evidence | 5379 | `3540cae7777a311cee58fa63d23c8ce07cae335548d9976996de3792fcd98eb8` |
| `control-inputs/site-data.json` | historical-evidence | 249683 | `b64ab3c7cf77d058a7509ee4044dc2d403c42dfa59851aeba134e5a436055af2` |
| `expected/results.json` | historical-evidence | 7770 | `7ccb2ce71a2272e2ff34ff84926a91997ecf1c362fe81a252ba0d365ca64dd04` |
| `expected/results_v2.json` | historical-evidence | 16905 | `9746c01adea0e3a5973fbf1e11b23d7919589ecafeaffcf25a1cabce742abe42` |
| `expected/status-record.json` | historical-evidence | 3983 | `f943308d08b3706a12b0fbbd4d694a09d8699ef23c89330f9e75bd22aca19016` |
| `harness/original/derivation.py` | historical-evidence | 3804 | `f4a424348ae51d89905acb612617b1060af59bce24fc7957dbc07cff2cc1f068` |
| `harness/original/extract_derivation.py` | historical-evidence | 3601 | `67a6a499e51fd77cb83aea983a82dba9e2b6983d61ad111b78e70d60d51d2246` |
| `harness/original/run_tests.py` | historical-evidence | 16886 | `566873fc2ddb061fffa78436df93615cc7d5b44abba7a3fae2d8ea9e511164a3` |
| `harness/repaired/derivation_v2.py` | historical-evidence | 2282 | `a08ff91a99751976971e096a5921dd8ba7f310a204188fd4f599b94c604eeaed` |
| `harness/repaired/run_tests_v2.py` | historical-evidence | 29829 | `e5bbe2b1a384a6e36496b65fc365b17bccf062bd146fd23234e5243a494b6a21` |
| `production/build.py` | production-source | 23949 | `a65304fa281c77bd53071106946a6cc7c3e5b7b9e65a9b01a960e3b48966c387` |
| `production/d3_status.py` | production-source | 26705 | `bbfbd780363a15d774244acc5ed7cc0a397f74ff0d5689f7912a91e965719cf2` |
| `production/sprint_gen.py` | production-source | 92406 | `62d1e76b3a067e67d5dc4a17f3b64f4aa0284450fd638c4fcb810deddb994c3e` |
| `run_package.py` | execution-support | 19377 | `260bf91e72540b1cef510162b73711fdff9adf55b483f3332925e18649d48c50` |

| `MANIFEST.md` | — | excluded (see convention) |
| `manifest.json` | — | excluded (see convention) |
