# Dependency graph from centre agreement to the horizon bound

## Normalized hypotheses

Fix:

* \(p\geq1\);
* \(W\geq0\);
* a nonzero configuration \(x\) supported in the declared interval
  \([-W,W]\), not necessarily using both endpoints;
* an inclusive horizon \(H\geq0\);
* Rule 30 evolution \(F\);
* centre agreement
  \[
  F^t(x)_0=F^{t+p}(x)_0\qquad(0\leq t\leq H).
  \]

Set

\[
A_i(t)=F^t(x)_i,\quad B_i(t)=F^{t+p}(x)_i,\quad
d_i(t)=A_i(t)\oplus B_i(t).
\]

Only charged arrivals receive labels in the argument below.

## Proved dependency graph

```text
nonzero finite support + Rule 30 extreme propagation
        |
        v
every defect layer d(t), 0<=t<=H, is nonempty
        |
        + centre agreement d_0(t)=0
        v
some real off-centre defect exists at time H
        |
        + child-defect parent lemma
        v
a real nearest-neighbour defect path P=(i_0,...,i_H) exists
        |
        + centre avoidance
        v
P remains strictly on one side of zero
        |
        + radial step identity
        v
H <= W+p+2 n(P)
```

Here \(n(P)\) is the number of charged arrivals:

\[
n(P)=\#\{1\leq t\leq H:|i_t|\geq|i_{t-1}|\}.
\]

Every displayed arrow is `PROVED`.

The nonzero hypothesis is used in the first arrow.  A nonzero finite-support
Rule 30 configuration cannot become zero: its two occupied extremes advance
at unit speed and remain occupied.  Consequently the later component has
extremes outside the earlier component at every product time.

The inclusive horizon matters: the path has vertices at all times
\(0,\ldots,H\) and exactly \(H\) arrivals.

## Label route

For a charged arrival at \((i_t,t)\), define

\[
K_t=[i_t-t,i_t+t]\cap[-W,W],\qquad
\lambda_t=(K_t,t\bmod p).
\]

The intersection may be empty, full, or proper.

```text
nearest-neighbour path
        |
        v
K_0 subset K_1 subset ... subset K_H
        |
        v
at most 2W+2 cone values occur on one path
        |
        + p phases
        v
at most p(2W+2) charged cone-phase labels occur
        |
        + multiplicity <= k(p,W)
        v
n(P) <= k(p,W) p(2W+2)
        |
        v
H <= W+p+2 k(p,W) p(2W+2)
```

Every arrow except the assumed multiplicity bound is `PROVED`.  Empty and
full cones must be counted.  Omitting either loses a possible charged label.

The label bound applies only to labels on charged arrivals.  No condition on
uncharged vertices is used or needed.

## Deterministic-selector branch

The inherited selector:

1. chooses the closest negative time-\(H\) defect when one exists;
2. otherwise chooses the closest positive defect;
3. backtracks using the minimum-coordinate parent on the negative side and
   maximum-coordinate parent on the positive side.

```text
real cutoff defect
        |
        + child-parent property
        v
deterministic outward-parent path is well-defined       PROVED
        |
        v
collision trichotomy                                    to audit independently
        |
        + exclude or bound empty/full/proper repeats
        v
charged-label multiplicity <= k(p,W)                   UNKNOWN
        |
        v
finite horizon bound                                    CONDITIONAL
```

The target rule uses no sign tie when a negative target exists: any negative
defect is preferred to every positive defect.  Parent ties are resolved
spatially outward, not by charge.

## Deduction of \(M(p,W)<\infty\)

Suppose a theorem supplies a finite function \(G(p,W)\) such that every
admissible cutoff has some real path with

\[
n(P)\leq G(p,W).
\]

Then

\[
H\leq W+p+2G(p,W).
\]

Therefore the inclusive maximum agreement horizon satisfies

\[
M(p,W)\leq W+p+2G(p,W)<\infty.
\]

This deduction is `PROVED` conditional only on the stated charged-arrival
bound.  Selector determinism, labels, injectivity, and minimum charge are not
logically necessary.

## Reduction from eventual periodicity

Assume the single-seed centre were eventually \(p\)-periodic after time
\(T\).  Let \(y=F^T(\delta_0)\).  Then:

* \(y\neq0\), by extreme propagation;
* \(y\) is supported in \([-T,T]\);
* the centre trace of \(y\) satisfies
  \(c_y(t)=c_y(t+p)\) for every \(t\geq0\).

Thus \(y\) supplies admissible cutoffs of every horizon at fixed
\((p,W)=(p,T)\), contradicting \(M(p,T)<\infty\).

This reduction is `PROVED` once finiteness of every \(M(p,W)\) is available.
No width-two theorem is required at this last step.

## Edge cases

* \(H=0\): the path has no arrivals and the charge bound is immediate.
* \(W=0\): empty/full cone conventions remain meaningful; the declared
  support interval contains one coordinate.
* \(p=1\): no phase ambiguity occurs, but empty/full cones can still repeat.
  The independent theorem \(M(1,W)=W\) is stronger than anything needed here.
* Support strictly inside \([-W,W]\): every proof uses the declared support
  bound in \(K_t\) and the actual nonempty hull only for extreme propagation.
* Exact period is unnecessary; period dividing \(p\) is allowed.
