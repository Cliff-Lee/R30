# Inherited finite-horizon theorem audit

## Audit result

`PROVED.` The inherited paper proof of the finite-horizon cutoff-path theorem
is internally consistent. No proof or implementation discrepancy was found.

`PROVED_BOUNDED.` The inherited Phase 2 suite replayed with 44 passing tests.
All inherited Python files compiled. The stored audit's embedded generator
hash matches the inherited script.

`PROVED_BOUNDED.` A new independent implementation then checked:

- 2,708 configuration-period pairs with \(0\leq W\leq4\),
  \(1\leq p\leq4\), and inclusive cutoffs \(0\leq H\leq12\);
- 2,482 admissible centre-agreement cutoffs;
- 14,070 child-defect vertices for the parent property;
- 32,192 complete small synthetic layered graphs;
- 62,412 reachable synthetic graph targets;
- 153,856 brute-enumerated synthetic paths;
- 124,824 comparisons of injective-minimum-path existence;
- 34,976 geometric nearest-neighbour paths for nested-cone checks;
- 544,840 charged label occurrences.

No failure occurred.

This is a bounded implementation audit, not a new proof of the selection
theorem.

## Exact conventions

Fix a nonzero configuration \(x\) identically zero outside \([-W,W]\), a
period \(p\geq1\), and

\[
d_i(t)=F^t(x)_i\oplus F^{t+p}(x)_i.
\]

`PROVED.` The following inherited meanings are exact.

### Inclusive horizon

The centre-agreement hypothesis through \(H\) is

\[
d_0(t)=0\qquad\text{for every integer }0\leq t\leq H.
\]

If the first centre defect is at time \(\tau\), the admissible inclusive
cutoffs are \(H=0,\ldots,\tau-1\).

### Defect parent

A defect parent of \((i,t)\), for \(t\geq1\), is a vertex
\((j,t-1)\) satisfying

\[
d_j(t-1)=1,\qquad |i-j|\leq1.
\]

No Boolean-active-derivative condition is imposed. This is a path in the
product disagreement support. It is sound because a child defect cannot have
three agreeing product parents.

### Off-centre causal path

A path through cutoff \(H\) is a sequence
\((i_0,\ldots,i_H)\) satisfying

\[
d_{i_t}(t)=1,\qquad |i_t-i_{t-1}|\leq1.
\]

Under centre agreement, \(i_t\neq0\) at every time. Nearest-neighbour motion
then prevents a sign change.

### Charged arrival

The arrival at time \(t\geq1\) is charged exactly when

\[
|i_t|\geq|i_{t-1}|.
\]

Stationary and outward steps cost one; strictly inward steps cost zero.

### Minimum-charge path

For a specified layer-\(H\) target, a minimum-charge path minimizes the sum
of those edge costs over every valid path from any time-zero defect to the
target.

This is distinct from minimizing charge over all possible layer-\(H\)
targets.

### Nearest target

The inherited deterministic target minimizes \(|i|\) among defects at time
\(H\). A sign tie is resolved in favour of the positive coordinate.

Target selection is distinct from path selection after the target is fixed.

### Cone-phase label

For a charged arrival,

\[
K_A(i_t,t)=[i_t-t,i_t+t]\cap[-W,W],
\qquad
\lambda_t=(K_A(i_t,t),t\bmod p).
\]

The interval uses the declared fixed support bound, not the actual occupied
hull and not a horizon-dependent support.

## Independent proof checks

### Existence

`PROVED.` If the actual initial hull is \([L,R]\), the cells
\(L-p-t\) and \(R+p+t\) are defects at time \(t\). Hence every cutoff layer
is nonempty. Every child defect has a defect parent, so backward selection
constructs a path to time zero.

The independent literal simulator verified the outer-front and parent
properties on the bounded domain above.

### Charge lower bound

`PROVED.` Centre avoidance fixes the path side. With initial and final radii
\(r_0,r_H\), inward/outward/stationary counts \(I,O,S\), and charge
\(n=O+S\),

\[
r_H=r_0-I+O,\qquad
H=r_0-r_H+2O+S\leq r_0+2n.
\]

Since \(d(0)\) is supported in \([-W-p,W+p]\),

\[
n\geq
\left\lceil\frac{\max(0,H-W-p)}2\right\rceil.
\]

The independent audit computes the minimum charge to every reachable cutoff
vertex. Checking the minimum suffices to check the inequality for every
path.

### Nested cones and label count

`PROVED.` For \(|i_{t+1}-i_t|\leq1\),

\[
i_{t+1}-(t+1)\leq i_t-t,\qquad
i_{t+1}+(t+1)\geq i_t+t.
\]

Intersecting with \([-W,W]\) preserves inclusion. Each strict cone change
adds at least one of the \(2W+1\) support cells, so a path sees at most
\(2W+2\) cone values and at most \(p(2W+2)\) cone-phase labels.

This was independently enumerated on every geometric path in the bounded
range stated above.

### Layered-DAG implementation

`PROVED_BOUNDED.` For every reachable target in every audited synthetic DAG,
brute path enumeration and the inherited implementation agreed on:

- minimum charge;
- the complete set of minimum paths represented by the minimum-path DAG;
- existence or nonexistence of an injectively labelled minimum path.

## Provenance

The independent executable is
`scripts/audit_inherited.py`. Its generated JSON is
`data/inherited-theorem-audit.json`.

The first audit run occurred before the new source was committed and therefore
records the inherited commit. The artifact is regenerated after the source
commit so that its `source_commit` identifies the committed implementation.
