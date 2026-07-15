# Manuscript checklist

## Scope and claims

- [x] Working title is "Certified Exact Time-Shift Separation Bounds for Rule 30."
- [x] Certified finite results, empirical observations, and conjectures are separated.
- [x] The exact grid is always qualified by `1 <= p <= 12` and `1 <= W <= 20`.
- [x] The inequality `M(p,W) <= 2W+3` is stated only on that grid.
- [x] No claim says that centre-column nonperiodicity or the prize problem is solved.
- [x] SAT witnesses and UNSAT certificates use different verification language.
- [x] Inclusive horizon and `M+1` conventions are explicit.
- [ ] Human author confirms every theorem-like sentence against `claim_ledger.md`.

## Encoding correctness

- [x] Forward and reverse directions are separated.
- [x] Nonzero, support, cone, local relation, and centre-equality clauses are covered.
- [x] General CNF equivalence proposition is fully proved on paper.
- [x] Paper-to-Python implementation correspondence is reviewed line by line.
- [ ] Paper-to-Python implementation correspondence is machine formalized.
- [ ] CNF equivalence proposition is formalized in Lean or another proof assistant.
- [x] Mathematical encoding correctness, certificate checking, provenance, and toolchain trust are stated separately.

## Artifacts and reproducibility

- [x] Tables are generated from tracked CSV files.
- [x] Heatmap is generated from `results/exact_transitions.csv`.
- [x] Defect-frontier figure reads an existing analysis artifact without solving.
- [x] Certificate counts are generated from `results/certificate_manifest.csv`.
- [x] Build and asset commands are documented.
- [ ] Publish a provenance audit binding every archived CNF to the audited encoder and recorded parameter tuple.
- [ ] Assign an immutable Git tag and archival DOI.
- [ ] Archive endpoint SAT witness JSON and the 845 MB certificate corpus.
- [ ] Add archive URLs and checksums after deposition.

## Bibliography and presentation

- [x] Initial primary references cover Rule 30, aperiodicity, Z3, CaDiCaL, DRAT, and Lean.
- [ ] Conduct a systematic Rule 30 and cellular-automata SAT literature review.
- [ ] Human-check author names, page ranges, capitalization, and venue metadata.
- [ ] Add an archival citation for the exact CaDiCaL 3.0.0 release used here.
- [ ] Replace the placeholder author block and add affiliations, acknowledgments, and funding statements.
- [ ] Choose a target venue and adapt class file, length, and data-availability policy.
- [ ] Have a domain expert review the comparison with Jen and Kopra.
- [ ] Have a SAT-proof expert review the trust-chain description.
