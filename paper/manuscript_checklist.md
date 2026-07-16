# Manuscript checklist

## Scope and claims

- [x] Working title leads with the exact period-one theorem and separately identifies certified higher-shift computations.
- [x] `M(1,W)=W` is stated as a proved theorem for every `W>=0`, not as a finite-grid pattern.
- [x] The extremizer classification and parity count are stated and proved, including `W=0,1,2`.
- [x] Certified finite results, empirical observations, and conjectures are separated.
- [x] The exact grid is always qualified by `1 <= p <= 12` and `1 <= W <= 20`.
- [x] The inequality `M(p,W) <= 2W+3` is stated only on that grid.
- [x] No claim says that centre-column nonperiodicity or the prize problem is solved.
- [x] SAT witnesses and UNSAT certificates use different verification language.
- [x] Inclusive horizon and `M+1` conventions are explicit.
- [x] Sideways reconstruction, all-one rigidity, and one-sided-permutive finite-trace reconstruction are identified as prior art.
- [x] The novelty wording is limited to the two-zero-boundary formulas, sharp cutoff, and extremizer enumeration, and is qualified by "to the best of our knowledge."
- [ ] Human author confirms every theorem-like sentence against `claim_ledger.md`.

## Period-one proof integration

- [x] Configurations are bi-infinite binary sequences with synchronous Rule 30 evolution and finite support.
- [x] The finite-cone trace reconstruction lemma includes compatibility, uniqueness, existence, extension, and endpoint ranges.
- [x] The lower bound uses the invariant alternating ray, truncation, and first discrepancy at `-W-2`.
- [x] The upper bound includes the constant-one formula and the constant-zero `A_k`, `E_k`, `P_k` formulas.
- [x] The prefix-OR identity and both parity branches are proved explicitly.
- [x] The contradiction is at horizon `W+1`, respecting the inclusive convention.
- [x] The proof treats `W=0` and `W=1` explicitly and does not cite computation.
- [x] The extremizer proof identifies nonuniqueness first at `W=2`.
- [x] A clause-by-clause source-to-manuscript comparison is recorded in `p1_integration_audit.md`.
- [ ] Human mathematical reviewer compares the integrated notation against the authoritative standalone proof.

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

- [x] Primary references cover Rule 30 reconstruction, finite traces, periodic columns, rapid left expansivity, trace subshifts, Z3, CaDiCaL, DRAT, and Lean.
- [x] An extensive independent novelty audit is preserved under `research/novelty/`; it is not represented as logically exhaustive.
- [x] DOI, author, page-range, capitalization, and venue metadata for newly cited sources were checked against the audit bibliography and publisher records.
- [ ] Add an archival citation for the exact CaDiCaL 3.0.0 release used here.
- [ ] Replace the placeholder author block and add affiliations, acknowledgments, and funding statements.
- [ ] Choose a target venue and adapt class file, length, and data-availability policy.
- [ ] Have a domain expert review the comparison with Jen and Kopra.
- [ ] Have a SAT-proof expert review the trust-chain description.
