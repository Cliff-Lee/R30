# Independent certificate status

Each decisive exact UNSAT transition is encoded independently as DIMACS, rerun with CaDiCaL, and checked in a separate process by `drat-trim`. A case is called certificate-verified only when CaDiCaL reports UNSAT and drat-trim returns success with `s VERIFIED`.

- Certificate-verified: 240.
- Proof produced but not accepted by checker: 0.
- Solver/proof generation failures: 0.
- Certificate artifacts missing: 0.
- Not yet run: 0.
- CaDiCaL version: `3.0.0`.
- drat-trim source revision: `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`.

The checker is independent of Z3 and consumes the saved standard DRAT proof plus the saved DIMACS instance. SHA-256 hashes, runtimes, return codes, and combined logs are stored in `results/certificates/records` and `results/certificates/logs`; the commit-sized index is `results/certificate_manifest.csv`.

## Unverified or failed cases

None.

Certificate verification establishes only each finite CNF UNSAT claim. It does not prove the unbounded Rule 30 conjecture or the candidate linear bound.
