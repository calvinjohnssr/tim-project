# R4-P1 — Upstream SPARC Comparison (separate verification record)

*December 20, 2026. This record is NOT part of the frozen package (`reference/r4-p1-frozen-package/`) and nothing in it was substituted into that package. It documents an independent reacquisition of the upstream data and a cell-by-cell comparison against the frozen extracted dataset, per the R4-P1 provenance discipline (ChatGPT §3, adopted Dec 20, 2026): upstream reconstruction receives its own versioned record, and the two evidentiary levels — reproduction from the frozen extract vs end-to-end verification against the upstream catalogue — remain distinct.*

## Acquisition

- **Source:** Lelli, McGaugh & Schombert 2016, AJ 152, 157 — SPARC mass models, file `MassModels_Lelli2016c.mrt`, official SPARC site: `https://astroweb.case.edu/SPARC/MassModels_Lelli2016c.mrt`.
- **Route and its limits, stated plainly:** the file was retrieved through the browser fetch tool, which served a copy of the file crawled on 2026-11-17 — a faithful retrieval of the published file's current text, but not a fresh direct download from this machine (the filed SPARC pass's direct-download attempt from this machine failed, curl exit 52; the old cwru.edu address is superseded by case.edu). The three galaxies' rows were transcribed from the fetched text and compared programmatically; a transcription slip anywhere in the 735 compared cells would have surfaced as a mismatch (see below), so the comparison is self-checking.
- **Upstream format (from the file's own byte-by-byte description):** fixed-width columns — ID, D (Mpc), R (kpc), Vobs (km/s), e_Vobs (km/s), Vgas (km/s), Vdisk (km/s), Vbul (km/s), SBdisk (L☉/pc²), SBbul (L☉/pc²). Notes: e_Vobs excludes inclination systematics; Vgas includes the 1.33 helium factor; Vdisk/Vbul are for Υ = 1 M☉/L☉ at [3.6 µm].

## Comparison result — exact agreement on every carried value

| Galaxy | Upstream rows | Extract rows | Cells compared (7 numeric columns) | Mismatches |
|---|---|---|---|---|
| DDO 154 | 12 | 12 | 84 | **0** |
| NGC 3198 | 43 | 43 | 301 | **0** |
| NGC 2841 | 50 | 50 | 350 | **0** |
| **Total** | **105** | **105** | **735** | **0** |

Every carried value — D, R, V_obs, e_Vobs, V_gas, V_disk, V_bul — is identical between the reacquired upstream table and the frozen extracted dataset `data/sparc_3gal.csv`, row for row, in file order. This includes the signed (negative) V_gas values in NGC 2841's inner disk and NGC 3198, and NGC 3198's first point with its large tabulated error (e_Vobs = 35.90 km/s) — all preserved exactly. The filed transcription was faithful.

## Transformations between upstream and extract (complete list)

1. **Column subset:** the extract drops the upstream SBdisk and SBbul surface-brightness columns, which the filed analysis never uses. All seven numeric columns the analysis does use are carried unchanged.
2. **Format:** fixed-width whitespace-delimited MRT → comma-separated CSV, with a four-line provenance header added (source, columns, and the table's notes 2–3 restated).
3. **Galaxy selection:** the extract contains only the three test galaxies (DDO 154, NGC 3198, NGC 2841) of the catalogue's 175, by the test's design. Row counts within each selected galaxy are complete — no rows omitted.
4. **No unit conversions and no rescaling:** units are identical in both (Mpc, kpc, km/s throughout), per the upstream byte-by-byte description; galaxy identifiers are unchanged (`DDO154`, `NGC3198`, `NGC2841`).

## Discrepancies

**None** in the carried data. The only differences between the upstream file and the frozen extract are the four documented transformations above.

## What this establishes — and what it does not

This comparison closes the provenance gap one level up: the frozen extract is now verified against the upstream published table, cell by cell, so the filed analysis's inputs are confirmed as a faithful transcription of Lelli, McGaugh & Schombert 2016. Combined with the frozen package's reproduction check (filed code + frozen extract → filed RMS values, exact), the chain upstream → extract → results is verified end to end for the three test galaxies. It remains true that the original passes did not retain the upstream file at filing time (the package's MANIFEST.md §(a) stands as written), and this reacquisition — via a crawled copy, transcribed — is recorded as the separate, later verification it is, not rewritten into the filing history.
