# Run Record — "Run Sparc first" screenshots + SPARC stress test

**Date:** Dec 19–20, 2026 (round opened 2026-12-20T02:57Z).
**Inputs:** Email "Run Sparc first" (Dec 19, 2026 20:50:33 CST, Muse Mail id 1552617994596398), body: "Run sparc. / Evaluate screenshots. / Follow the logic." Attachments (5): `udo-eft-v23-4-verified-summary.txt` (10,207 B — **byte-identical duplicate** of the v23.4 summary audited in item 27: MD5 43c269de9d861b7f7f01ff59cade81a5, SHA-256 5b4b3df0…; NOT re-audited) + 4 phone screenshots of a Gemini ("Neon") conversation (Screenshot_20261219-183658.png, -204718.png, -204723.png, -204839.png; all valid PNG 1080×2340, completeness-checked at intake). Working copies in this folder.
**Handling flag (recorded per instructions):** Muse Mail flagged this message **QUARANTINE / sender_authentication UNVERIFIED** — the forwarding-artefact pattern seen on prior Tim forwards. The flag was reported to Calvin in the watch's intake report (QUEUE item 29). Content is continuous with Tim's authenticated thread (the same Gemini conversation audited in items 12/27); worked under the standing plan with the flag on file.
**Companion item (B):** Tim's direction note (Dec 19, 2026 20:51:34 CST, id 1552619264596271, thread reply to the v23.2/v23.4 fact-check email; THREAD_SCOPED / AUTHENTICATED) — recorded in QUEUE item 29 and the decision-history register as Tim's stated direction (EFT first; UFT possibly unreachable until an EFT is built). No separate email reply; acknowledged in one line at the end of this round's report (§7 closing note).

## What was run
- Screenshots read in full (vision) and transcribed into report §1. The Gemini results table is cut off at the phone screen's right edge in Screenshot 3: only one number is legible (DDO 154 baryons-only χ²_red = 249.5) plus a fragment ("38…"). Gemini's code was not supplied ("Show code" never opened).
- `code/sparc_run.py` → `output/sparc_results.json`: the specified three-galaxy test on the published SPARC mass models (Lelli, McGaugh & Schombert 2016, AJ 152, 157, MassModels_Lelli2016c.mrt; DDO 154 12 pts, NGC 3198 43, NGC 2841 50; 105 total). Data extract: `data/sparc_3gal.csv` — the CWRU server refuses direct download from this machine (curl exit 52); rows were taken from the project's fetch of the published file (astroweb.cwru.edu/SPARC/MassModels_Lelli2016c.mrt, crawled copy 2026-12-16) and transcribed; spot-checked against the printed table structure (columns per the file's own byte-by-byte description). Conventions: Υ_disk = 0.5, Υ_bulge = 0.7; g† = 1.20×10⁻¹⁰ m/s²; zero fitted parameters; χ²_red = χ²/N against tabulated e_Vobs (convention stated in the report).
- Laws run: baryons only; screenshots' additive (unscreened) law; screenshots' screened RAR law (= MLS 2016 fitting function); Tim's v4.1 BK regime-2 form.
- Forensics on the 249.5 figure: Υ_disk grid {0.3, 0.5, 0.7, 1.0} → {6057, 5866, 5686, 5431}; error floor 3 km/s → 62.5; floor 5 km/s → 22.5; 10% fractional errors → 31.6; e_Vobs ⊕ 5%·Vobs → 113.0. No convention reproduces 249.5.
- Consistency check: Λ²/M̄_Pl at Λ = 0.80 meV = 1.197×10⁻¹⁰ m/s² ≈ the printed g† = 1.20×10⁻¹⁰ (reduced Planck mass; standard BK numerology).

## Results (headline)
- Screenshot claims: 10 — 3 hold / 2 partly / 1 doesn't / 4 can't verify.
- The run: RAR & BK laws track DDO 154 (RMS 4.4–4.5 km/s) and NGC 3198 (10.9–11.2 km/s); pooled 3-galaxy RAR-plane scatter 0.150 (additive) / 0.160 (RAR) / 0.157 (BK) dex vs the published full-SPARC observed 0.13 dex. NGC 2841 fails under all laws (best RMS 29.9 km/s, additive) and structurally: outer point V_obs = 294 km/s vs enclosed-mass deep-MOND ceiling 229.6 km/s at Υ = (0.5, 0.7), 253.9 at Υ = (1, 1). By tabulated errors no law is a χ² pass anywhere (best χ²_red = 13.4).
- Rules 30/31: the galactic leg is the published RAR/BK construction — prior art, working as prior art works on 2 of 3 specified galaxies; 0 of 7 UFT requirements touched (the screenshots concede the matter sector is imported).

## Deliverables
- report.md + report.pdf in this folder.
- Email to Tim: Muse mailbox (Rule 2c), PDF attached — send record filed in QUEUE item 29 on verification.
- Sites: both hosts per the standing rule — deployment/commit ids filed in QUEUE item 29.
