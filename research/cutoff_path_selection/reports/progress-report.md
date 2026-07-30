# Cutoff-path selection campaign progress

## Decision gate

`OBSERVED.` Gate 1 survives for unrestricted target/path selection:
\(\mu(x,p,H)\leq1\) in every completed exact instance.

`REFUTED.` The claims that canonical nearest-target selection, or even
selection from the globally nearest-radius target set, are always sufficient
general reductions.

`OBSERVED.` Gate 5 applies: target and path freedom matter.  The strongest
surviving selector is deterministic but left-asymmetric:
left-preferred target plus outwardmost parent.

## Completed proof-level results

1. `PROVED.` The inherited finite-horizon cutoff theorem and its
   implementation were independently reverified.
2. `PROVED.` The path problem is an exact coloured layered-DAG reachability
   problem.  Inclusion-minimal used-colour sets give a complete injectivity
   DP.
3. `PROVED.` Common-vertex splicing, crossing exchange, and prefix dominance
   are valid operations, with their precise limitations.
4. `PROVED.` A repeated proper clipped colour is a unique ballistic geodesic;
   it cannot be deleted between its equal-colour endpoints.
5. `PROVED.` The closest negative defect has a forced unit-speed inward
   flight while at coordinate at most \(-2\).
6. `PROVED.` At coordinate \(-1\), one more step of centre agreement forces
   centre state 0 and a defect at \(+1\).
7. `REFUTED.` The reflected right-frontier flight statement.
8. `PROVED.` A collision of the outward-parent selector with a proper clipped
   cone has defect-parent normal form `001` and forces an \(A=B=0\) diagonal.

## Exact computational results

`PROVED_BOUNDED.`

* Exact optimal multiplicity, \(p\le6,W\le8\):
  1,043,919 admissible cutoffs, no \(\mu>1\).
* Nearest positive tie selector, \(p=2,W=9\):
  38 failures; in all 38 another target has an injective path.
* Globally nearest-radius target set, \(p=2,W=9\):
  2 failures; radius overhead one repairs both.
* Closest-right target, \(p=2,W=9\):
  391 failures.
* Left-preferred target, \(p=2,W=9\):
  no injective-minimum-path failure; 171 instances nevertheless contain
  some colliding minimum path.
* Deterministic left-preferred/outward-parent selector:
  no collision in 1,567,864 exact cutoffs.

No SAT encoding was needed.  The exact dynamic programs and literal replay
settled every discriminating finite question more directly.

## Strongest theorem candidate

`CONJECTURED.` The left-preferred/outward-parent selector is injectively
coloured for all \(p,W,H\).

This statement is strictly stronger than existential S1 as a selector and
would imply

\[
M(p,W)\leq(4p+1)W+5p-1.
\]

The proof gap is no longer generic path exchange.  It is to exclude three
selector collision normal forms:

1. empty-cone repetition;
2. full-cone repetition;
3. a proper clipped ballistic `001`/zero-diagonal strip.

## Package assessment

No missing optional package would materially improve the strongest proof
direction.  Graph reachability, antichains, path enumeration, and truth
tables are already exact and dependency-free.  The remaining obligation is
a symbolic Rule 30 boundary argument.  Lean would be appropriate only after
that paper proof exists.
