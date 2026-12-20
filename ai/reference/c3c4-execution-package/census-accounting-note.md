# CG-DESIGN-NEW-03 — Census Accounting Clarification

Standalone note for the next site filing (design-ship census,
Dec 20, 2026). Raised by ChatGPT's independent review of the
known-defect register: the corrected register's accounting mixed
page-check combinations with distinct pages. The six quantities are
distinct and must never be conflated:

| Quantity | Value | Derivation |
|---|---|---|
| Pages examined | 115 | before-census rows |
| Distinct affected pages | 65 | 64 pages failing D1 + index.html (A;E) |
| Distinct unaffected pages | 50 | 115 − 65 |
| CSV-recorded page-check combinations | 66 | 64 D1 + 1 A + 1 E, per the before-census `checks_failed` column |
| Full-gate page-check combinations | 67 | the 66 CSV-recorded combinations + check C on index.html |
| Diagnostic instances | 74 | 64 D1 + 3 A + 4 C + 3 E individual diagnostics |

**Schema limitation (documented):** check C (required-component
cardinality) is a profile-level check in the hardened validator and
is NOT recorded in the per-page CSV schema — the before-census CSV
has no C column and its `checks_failed` field never carries a C
entry. The CSV therefore records 66 page-check combinations while
the full gate produced 67 (C failed on index.html: hero ×3,
scoreboard ×3, visual-1 ×3, featured-challenge ×0 — 4 diagnostic
instances). Any future census that cites combination counts must
state which of the two combination totals it means, or extend the
CSV schema with a C column.

The register's corrected figures stand: **65 distinct affected
pages** (the original "66 pages" was the CSV combination count
mislabelled as a page count) and **74 diagnostic instances**.
Post-ship state is unaffected: 0 errors on all 115 pages under the
full gate, C included.
