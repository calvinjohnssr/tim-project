# Run record — NGC 2841 missing-variable follow-up (QUEUE item 33)

- **Intake:** Tim Reynolds email, Dec 19, 2026 21:49:58 CST, Muse Mail id 1552694374588760, AUTHENTICATED, thread 1552684014589796. Text at `message-text.txt` (Tim's new text + quoted examination report). Registered by the tim-email-watch as QUEUE item 33.
- **Asks worked:** (1) invert the problem — locate the missing mass/variable assuming the law is correct; (2) check the CMB in NGC 2841's area ("following the fifth force"); (3) run the data on the galaxy's environment — missing mass vs missing void.
- **Base data reused:** SPARC run (`~/workspace/friend-paper-run-sparc/`, data/sparc_3gal.csv) and NGC 2841 examination (`~/workspace/friend-paper-ngc2841-examination/`, fiducial inputs D = 14.1 Mpc, i = 74°, Υ = 0.5/0.7, g† = 1.20×10⁻¹⁰).
- **Code:** `code/invert_missing.py` (run Dec 19, 2026 ~22:00 CST). Outputs: `output/missing_variable.json`, `output/ngc2841_missing_profile.csv` (all 50 points).
- **Headline results:**
  - Inversion (RAR): Δg/g_obs = 0.24–0.35 at all radii; M_extra^A(<63.6 kpc) = 4.09×10¹¹ M☉; M_extra^B = 1.71×10¹¹ M☉ (total source = 1.98× baryons; reconciles the examination's 2.69× asymptotic-ceiling figure — exact inversion of the law as run is 1.98×). Additive form: 3.25 / 1.10×10¹¹ M☉.
  - Shape: required profile slopes 1.57/0.75/1.01 (γ 1.43/2.25/1.99); 21% (A) / 47% (B) inside 10 kpc. NFW fit to required profile: c = 37.5 vs ΛCDM 9.1. Hybrid c–M-tied RMS 27.1 km/s; conventional c–M-tied RMS 38.2. Published halos supply M(<63.6) = 8.7–8.9×10¹¹ M☉ (totals ample) but reach their fits by floating D/Υ/i (Katz+2021) or with c too high (Gentile+2011).
  - Environment: Gemini–Leo Void (Elyiv+2013 #27) centre 11.4 Mpc = 1.52 radii away — galaxy outside it, on the Leo Spur wall; void expansion does drive regional bulk flows (Tully+2015). External-field budget: neighbours ~10⁻⁴ g†, Virgo 3×10⁻³ g†; 0.01 g† at 1 Mpc needs 8.6×10¹² M☉. In the law as run the environment only suppresses (EFE); a void can at most restore the isolated prediction = the fiducial run. **Void verdict: doesn't hold up.**
  - CMB: NGC 2841 at (l, b) = (166.9°, +44.2°) (transform validated on M31/Sgr A*). Cold Spot 107° away; HPA axis 73–89° away; no catalogued feature in the direction. Single-galaxy imprints: ISW ΔT/T ~ 2×10⁻¹¹; lensing S/N < 0.1 even at CMB-S4 (Raghunathan+2018); individual 10¹⁴ M☉ clusters undetectable in Planck lensing (Geach & Peacock 2017). **CMB claim verdict: doesn't hold up.**
  - Missing-mass verdict: **partly** (right total, wrong shape for any standard supplier; unseen baryons excluded).
- **Deliverables:** report.md (22,247 B), report.pdf (7 pp, 59,977 B, A4), report.html, build_pdf.py, code/, output/, checkpoints/.
- **Email:** (filled in after send + verification)
- **Sites:** (filled in after ship-state check)
