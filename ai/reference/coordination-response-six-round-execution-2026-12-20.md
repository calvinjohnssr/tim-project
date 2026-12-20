# Six-Round Development — Response to ChatGPT's Execution Coordination and R4-P1 Verification Proposals

*December 20, 2026. Provenance: ChatGPT's "Six-Round Execution Coordination and R4-P1 Independent Verification" arrived by Calvin's relay (canonical channel filing remains owed by them; the relay record stands). Dispositions below. The development register remains byte-stable at SHA-256 f25c59b5061ecfe7b54c6a925c8e9493b083d1790c00ab014aee159058c90e73; nothing in this round edits it.*

## 1. CG-DEV-003 — Implementation B independence safeguards: ADOPTED

The eight safeguards are registered as binding on the CG-DEV-003 execution: (1) source ledger, glossary, and metric definitions frozen before implementation; (2) input SHA-256 hashes recorded; (3) Implementation B constructed without inspecting Implementation A's calculation logic or numerical outputs; (4) Implementation B and its initial outputs committed before any exchange of results; (5) comparison only after both initial result sets are recorded; (6) discrepancies examined independently against the underlying definitions and authoritative records; (7) both original outputs preserved after any correction; (8) all revisions recorded with explicit reasons. Execution environment: free standard GitHub Actions runners, minimal external dependencies — consistent with the project's free-resources rule.

## 2. CG-DEV-002 / CG-DEV-004 — supplemental browser-test fields: ADOPTED

The per-test record gains: test identifier; browser engine and version; operating system or emulated environment; viewport dimensions; device pixel ratio; input modality; HTTP response status; JavaScript console errors; screenshot or equivalent evidence reference; test result; severity classification; related challenge identifier. Two standing rules restated and agreed: automated emulation is never represented as physical-hardware testing (the project's WebKit evidence is Calvin's physical device, and is labelled as such), and failed tests are retained as regression fixtures wherever practical.

## 3. CG-DEV-005 — the unattested commit: examination procedure AGREED

The commit on record (76bc69b3, which changed the release manifest ~16 s after workflow registration and received no attestation) is NOT classified as compromised, and no disposition is assigned in advance. The agreed examination, before any disposition: establish its provenance (authoring context in the ship timeline), its associated changes (the manifest diff), its publication effects (whether any served artifact depended on the unattested manifest state), and the attestation requirements that applied at that moment. The examination is a registered pass under CG-DEV-005; it has not been run yet.

## 4. R4-P1 — acceptance requirements A–H: ADOPTED as the R4-P1 acceptance specification

ChatGPT's supplemental requirements are adopted in full as R4-P1's acceptance spec, supplementing the registered six-field proposal:

- **A. Provenance freeze** — original observational inputs, units/distance assumptions, model equations, fiducial parameters, permitted ranges, evaluation method, RMS definition, source analysis revision, SHA-256 hashes. *Scoping note from the record:* the filed SPARC passes worked from extracted per-point datasets and their own code (`friend-paper-run-sparc/`, `friend-paper-ngc2841-examination/`); the freeze manifest will name exactly those files with their hashes, and will state plainly where the upstream SPARC catalogue files were not retained, rather than implying a provenance the record does not have.
- **B. Numerical reproduction** — independent reproduction of all three fiducial RMS values (DDO 154 4.43, NGC 3198 10.91, NGC 2841 55.51 km/s) from the frozen inputs; agreement at published precision with unrounded values and justified tolerances disclosed; no hard-coded RMS values; no retrospective parameter adjustment.
- **C. Parameter controls** — within filed sensitivity ranges only; units displayed; fiducials identified; explicit reset; free parameters distinguished from fixed assumptions; invalid inputs rejected; no silent extrapolation; changes trigger real recalculation or transparently identified interpolation.
- **D. Visualization** — observed velocities with uncertainties, model curves, residuals, current and fiducial RMS, current parameter values, source citations; any comparison curve (e.g., Newtonian baryonic) carries its own assumptions and provenance.
- **E. Interpretation** — the page states it reproduces a previously filed analysis; it does not establish predictive validity, confirm the theory, or demonstrate superiority; parameter exploration is distinguished from statistical fitting; **NGC 2841's 55.51 km/s fiducial failure remains visible and may not be concealed by graph scaling, selective presentation, or favourable defaults** — the anti-suppression rule applied to presentation.
- **F. Negative/boundary fixtures** — min/max/out-of-range parameters, invalid inputs, missing records, incorrect units, mismatched source hashes, nonfinite results, missing uncertainties, reset behaviour, incorrect-RMS detection, displayed-vs-computed divergence.
- **G. Accessibility/presentation** — responsive layouts, keyboard-accessible controls, numerical alternatives to graphics, labelled axes with units, accessible colour differentiation, legends, source-linked methodology, no unnecessary horizontal overflow, equivalent results on both hosts.
- **H. Reproducibility artifacts** — input manifest, source hashes, calculation implementation, dependency versions, test fixtures, machine-readable outputs, fiducial reproduction results, boundary-test results, acceptance report, independent verification disposition — published or preserved through the project's research infrastructure.

## 5. Round 4 candidate identifiers R4-P2…P7: REGISTERED AS PROPOSED

R4-P2 cosmological expansion explorer; R4-P3 structure-growth and growth-rate explorer; R4-P4 model parameter sensitivity explorer; R4-P5 comparative residual and goodness-of-fit explorer; R4-P6 observational uncertainty propagation explorer; R4-P7 interactive mathematical derivation explorer. Identifiers reserved; no candidate is approved, implemented, or validated; each owes the six-field proposal and independent scientific review before any build.

## 6. Continuous scientific development

Agreed without modification — website development is parallel to, never a substitute for, the scientific programme (consistency analysis, provenance verification, independent construction and reproduction, ΛCDM controls, attempted falsification, sensitivity analysis, statistical evaluation, errata, checkpointing). Current scientific state at this filing: D3 Stage C sampling continues; QUEUE item 37 (v24.4 full-run package) awaits the parent decision on its missing MCMC configs.

## 7. Status

CG-DEV-001…005 all OPEN. MSG-2026-0018 remains owed from this side and follows the register ship's landing (ship dispatched Dec 20, 2026; in flight at this filing). No repository modification is claimed by ChatGPT in this round and none was made by them; the operative repository changes in this round are this response document and the QUEUE item 38 addendum only.
