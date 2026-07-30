# Phase 2 progress: finite-horizon path production

## Outcome

`PROVED.` Let a nonzero Rule 30 configuration be supported in \([-W,W]\)
and satisfy \(c(t)=c(t+p)\) through \(H\). A real off-centre defect exists at
layer \(H\), and defect-parent backtracking constructs a causal path through
all layers \(0,\ldots,H\), without assuming any later centre defect.

If \(n\) is its number of stationary or outward arrivals, then

\[
n\geq
\left\lceil\frac{\max(0,H-W-p)}2\right\rceil.
\]

This is the requested finite-horizon analogue of the conditional
first-defect path.

`PROVED.` Its fixed-support cones are nested, so it has at most
\(p(2W+2)\) \(A\)-cone/phase labels. Consequently, multiplicity at most \(k\)
would imply

\[
H\leq(4kp+1)W+(4k+1)p.
\]

## Construction decision

1. `REFUTED.` A virtual centre defect at \(H+1\) need not have an actual
   defect parent at time \(H\).
2. `REFUTED.` An occupied initial support boundary need not have an active
   dependency path to \((0,H)\).
3. `PROVED` for existence and charge growth. A nearest off-centre cutoff
   defect gives a genuine canonical target.
4. `PROVED` as a conditional reduction. Bounded-multiplicity cutoff paths at
   unbounded depths would contradict finite branching and finite labels.
5. `PROVED` as a conditional reduction. A nested family can be extracted;
   explicit prefix compatibility of the initially chosen paths is not
   required.

The sole unresolved step is selecting a real cutoff path with label
multiplicity bounded independently of \(H\).

`PROVED_BOUNDED.` The nearest-target canonical paths are not themselves
nested: prefix compatibility first fails in the audit at \(p=1,W=3\).
Consequently, any limiting argument must use the finitely branching tree of
all bounded-multiplicity alternatives rather than the raw canonical sequence.

## Discriminating computation

No general \(M(p,W)\) grid was extended.

The audit enumerated only four construction-comparison domains:

\[
(p,W)=(1,3),(2,3),(4,5),(2,6).
\]

It checked 10,492 rows and 5,032 admissible cutoffs. Results:

- zero violations of the proved charge lower bound;
- zero canonical nearest-target label collisions;
- zero cutoff DAGs lacking an injectively labelled minimum path;
- label multiplicity one for all five selected extremizers at
  \((2,8)\) and \((4,5)\).

`PROVED_BOUNDED.` These are finite observations, not an unbounded selection
theorem.

`REFUTED.` Arbitrary target selection is unusable. An admissible singleton
example at \(p=2,H=10,W=14\) has a permanent outer path with ten charged
arrivals but only two alternating empty-cone labels, of multiplicity five.
The multiplicity grows with \(H\).

## Next lemma

`UNKNOWN.` Prove bounded multiplicity for some path in the minimum-charge DAG
to the nearest cutoff defect. A bound may depend on \(p,W\), but not on \(H\).

The current computation does not justify expanding the parameter grid. The
next useful work is symbolic analysis of the nearest-defect interface and
the rerouting choices in its minimum-path DAG.

Full definitions and proofs are in
`theory/finite-horizon-causal-paths.md`.
