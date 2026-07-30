# Final status of the deterministic selector theorem

## Definitions

Let \(x\ne0\) be supported within \([-W,W]\), let \(p\ge1\), and define

\[
A_i(t)=F^t(x)_i,\qquad B_i(t)=F^{t+p}(x)_i,\qquad
d_i(t)=A_i(t)\oplus B_i(t).
\]

Assume

\[
d_0(t)=0\qquad(0\leq t\leq H).
\]

At time \(H\), choose:

1. the greatest negative defect if one exists;
2. otherwise the least positive defect.

Backtrack through actual defect parents.  For a negative target choose the
minimum-coordinate parent; for a positive target choose the
maximum-coordinate parent.  This defines \(P^{\rm out}=(i_0,\ldots,i_H)\).

An arrival at time \(t\ge1\) is charged when

\[
|i_t|\geq |i_{t-1}|.
\]

Its clipped cone-phase label is

\[
\lambda_t=\left(
[i_t-t,i_t+t]\cap[-W,W],\ t\bmod p
\right),
\]

with an empty intersection retained as an actual label value.

## Desired theorem

> For every admissible \(x,p,W,H\), the charged labels on
> \(P^{\rm out}\) are pairwise distinct.

Final status: `UNKNOWN`.

It was neither proved nor refuted in this closure campaign.

## What is proved

1. `PROVED.` Every defect has an actual defect parent, so the selector is
   well-defined.
2. `PROVED.` Centre agreement keeps its path off the centre and on the
   selected side.
3. `PROVED.` The clipped cones are nested and take at most \(2W+2\) values.
4. `PROVED.` A charged collision is geometrically empty, full, or proper
   same-side clipped.
5. `PROVED.` A negative proper selector collision has a ballistic `001`
   parent strip and forced parent-layer `00` diagonal.
6. `PROVED.` A positive proper selector collision has the distinct `100`
   parent strip; no zero diagonal is forced.
7. `PROVED.` If no negative time-\(H\) defect exists, then
   \[
   H\leq W-p-1.
   \]
   Thus the positive fallback is already bounded without injectivity.
8. `PROVED_BOUNDED.` No selector collision occurred in the inherited
   1,567,864 cutoffs or the closure campaign's 2,894,188 cutoffs.

The bounded domains overlap in purpose but were not combined into a claimed
number of distinct cutoffs.

## What is refuted

`REFUTED.` The following local statements are false, even for genuine
finite-support time-shift product orbits under finite centre agreement:

* no real path can repeat an empty charged label;
* no real path can repeat a full charged label;
* a finite zero tail excludes a negative `001`/`00` ballistic cycle;
* a finite zero tail excludes a positive `100` ballistic cycle;
* the negative normal form covers the positive fallback by reflection.

Every explicit collision path is nonselected.  These refutations therefore
do not refute the theorem above.

## Conditional bound

If the unknown theorem holds for the negative-target branch, then the number
of charged arrivals is at most

\[
p(2W+2).
\]

The inherited cutoff inequality gives

\[
H\leq W+p+2p(2W+2)
=(4p+1)W+5p.
\]

Together with the direct positive-fallback bound, this would imply

\[
M(p,W)\leq(4p+1)W+5p.
\]

This deduction is `CONDITIONAL`, not a theorem.

There is no subtraction of one in this cutoff formulation: the proved
inequality bounds the inclusive agreement horizon \(H\) itself.  A
first-centre-defect path with defect time \(\tau\) uses the different
convention \(H=\tau-1\).

## Terminal conclusion

Primary outcome:

```text
UNKNOWN_WITH_EXHAUSTED_CURRENT_ROUTES
```

The surviving gap is global terminal target order.  All attempted arguments
which retain only a local product slab, clipped cone, phase, zero tail, or
finite automaton state are defeated by explicitly realized nonselected
cycles.
