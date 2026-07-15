# Remaining work and closed branches

## Status of the target

No mathematical case of `M(1,W)=W` remains open in this directory.  Both
bounds, all parities, `W=0`, zero padding, the inclusive endpoint, and the
nonzero condition are covered in `proof_attempt.md` and
`theorem_p1_exact.tex`.  The stronger exact classification of all extremizers
is also proved.

The result is nevertheless kept out of the manuscript until an independent
human audit checks the proof-dependency list.  That audit, and any later
manuscript integration, is a separate task rather than a mathematical gap.

## Approaches that did not become proof dependencies

- The archived SAT/DRAT grid established only `1<=W<=20`; it motivated but is
  unnecessary for the all-width proof.
- Solver-selected witness resemblance was misleading because the positive
  half contains `W` free bits (or all but the zero word) in the full
  classification.
- A direct defect-dynamics proof was not needed.  Although
  `d_{t,j}=u_{t,j-1} XOR u_{t,j+1} XOR u_{t,j}u_{t,j+1}` is exact, it is not an
  autonomous recurrence in the displayed defect variables.
- Minimal-counterexample deletion at a boundary was awkward because Rule 30
  is not reflection symmetric.  Left-permutive trace reconstruction gives the
  boundary contradiction without deleting a row.
- UNSAT-core and DRAT-clause mining were deliberately not pursued after the
  elementary reconstruction lemma closed the upper bound.

## Recommended next task

Perform a narrow independent proof audit, preferably by re-deriving the
constant-zero `P_k` recurrence and the converse trace-reconstruction argument
without consulting the exploratory code.  If that audit succeeds, add the
theorem to the manuscript in a separate change that updates the claim ledger
and clearly distinguishes the all-width mathematical theorem from the finite
certificate grid.  No new experiment is needed for that audit.
