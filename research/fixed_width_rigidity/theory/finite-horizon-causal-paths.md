# Finite-horizon causal paths

## Objective and conventions

Fix \(p\geq1\), \(W\geq0\), a nonzero configuration \(x\) supported in
\([-W,W]\), and \(H\geq0\). Set

\[
A_i(t)=F^t(x)_i,\qquad B_i(t)=F^{t+p}(x)_i,\qquad
d_i(t)=A_i(t)\oplus B_i(t).
\]

Throughout this document the only centre hypothesis is

\[
d_0(t)=0\qquad(0\leq t\leq H).
\]

No later centre defect is assumed. In particular, the Phase-1 first-defect
theorem is used only for comparison.

A defect path through the cutoff is a sequence
\((i_0,\ldots,i_H)\) with

\[
d_{i_t}(t)=1,\qquad |i_{t+1}-i_t|\leq1.
\]

An arrival is charged when \(|i_t|\geq|i_{t-1}|\). Its label is

\[
\lambda_t=
\left([i_t-t,i_t+t]\cap[-W,W],\,t\bmod p\right).
\]

## The finite-horizon cutoff-path theorem

**Theorem.** `PROVED.` Under the hypotheses above:

1. a defect path through time \(H\) exists;
2. every such path stays strictly on one side of the centre;
3. if \(n\) is its number of charged arrivals, then

   \[
   H\leq W+p+2n,
   \qquad
   n\geq
   \left\lceil\frac{\max(0,H-W-p)}2\right\rceil;
   \]

4. along the path there are at most \(p(2W+2)\) possible
   \(A\)-cone/phase labels.

**Proof.**

Let \([L,R]\) be the actual initial hull. Rule 30 sends its extreme ones to
extreme ones, so \(F^{t+p}(x)\) has occupied extremes
\(L-p-t\) and \(R+p+t\), outside the hull of \(F^t(x)\). Thus \(d(t)\) is
nonempty for every \(t\), including \(H\).

Choose any defect at time \(H\). Every child defect has a defect parent, since
equal product neighbourhoods have equal outputs. Repeated backward choice
therefore yields a path through all layers \(0,\ldots,H\). The centre
hypothesis prevents this nearest-neighbour path from meeting or crossing
zero, so its sign is fixed.

Let \(r_0=|i_0|\), \(r_H=|i_H|\), and let \(I,O,S\) count inward, outward,
and stationary steps. Then

\[
r_H=r_0-I+O,\qquad
H=I+O+S=r_0-r_H+2O+S.
\]

With \(n=O+S\),

\[
H\leq r_0+2n.
\]

At time zero,
\[
d(0)=x\oplus F^p(x)
\]
is supported in \([-W-p,W+p]\), so \(r_0\leq W+p\). This proves the charge
bound. Finally, fixed-support backward cones are nested along every
nearest-neighbour path and can change at most \(2W+1\) times. Including an
initial empty cone and the \(p\) phases gives at most \(p(2W+2)\) labels.
\(\square\)

`PROVED_BOUNDED.` The charge inequality was independently checked on 5,032
agreement cutoffs from 10,492 configurations in the discriminating domains

\[
(p,W)=(1,3),(2,3),(4,5),(2,6),
\]

with no violation. This computation validates the implementation but is not
needed for the proof.

## Conditional conversion to a horizon bound

`PROVED.` Suppose a rule selects, for every admissible cutoff, a path on
which every label occurs at most \(k\) times, where \(k\) is independent of
\(H\). Then

\[
n\leq kp(2W+2)
\]

and hence

\[
\boxed{
H\leq W+p+2kp(2W+2)
=(4kp+1)W+(4k+1)p.
}
\]

Thus bounded label multiplicity is now the only missing property of the real
cutoff-path construction. Unlike the Phase-1 argument, path existence and
charge growth no longer assume a later first centre defect.

## Candidate 1: a virtual defect at \((0,H+1)\)

To use defect-parent backtracking, a virtual centre defect must have a real
defect parent in \(\{-1,0,1\}\) at time \(H\).

`REFUTED.` This parent need not exist. For arbitrary \(p,H\), take

\[
R=H+p+2,\qquad W=R,\qquad x=\{R\}.
\]

For \(0\leq t\leq H\), the left edge of \(F^{t+p}(x)\) is

\[
R-(t+p)=H+2-t\geq2.
\]

Both product components therefore vanish at the centre throughout the
agreement strip. At time \(H\), both also vanish at coordinates
\(-1,0,1\), so the virtual target has no real defect parent.

The same failure occurs late in the tight \(p=4,W=5\) obstruction: its word
527, with ones \(\{-5,-4,-3,-2,4\}\), has no adjacent defect at cutoff
\(H=7\).

Criteria:

- A: `REFUTED`.
- B and C: not defined after A fails.
- D: `PROVED` for any genuine path, but irrelevant to the artificial edge.
- E: `REFUTED` as a consequence of this construction.

Declaring an artificial parent edge would not be a Rule 30 causal path.

## Candidate 2: occupied-boundary influence to the centre strip

The strongest useful version asks for a locally active Rule 30 dependency
path from an occupied endpoint of the actual initial hull to \((0,H)\).
For neighbourhood \((l,c,r)\), the three Boolean derivatives of

\[
l\oplus(c\lor r)
\]

are

\[
1,\qquad 1-r,\qquad 1-c.
\]

The implementation uses exactly these active edges and checks them against
literal bit flips on all eight neighbourhoods.

`REFUTED.` The same singleton family above has its only occupied boundary at
coordinate \(R=H+p+2\), too far to reach coordinate zero in \(H\)
nearest-neighbour steps. Hence no such path exists despite centre agreement
through \(H\).

`PROVED_BOUNDED.` Failure is not confined to tiny startup horizons. In the
tight \(p=4,W=5\) domain, occupied-boundary influence can fail through
\(H=4\); the witness with word 219 has ones
\(\{-5,-4,-2,-1,1,2\}\).

If an exact-cutoff path did exist, the same radial identity would force its
charge to grow with \(H\). If one weakens the endpoint to “somewhere in the
strip,” that growth statement fails because the endpoint time can remain
fixed while \(H\) increases.

Criteria:

- A: `REFUTED`.
- B: `PROVED` conditional on an exact-time path; `REFUTED` for the weak
  anywhere-in-the-strip formulation.
- C: `UNKNOWN`, but moot without A.
- D: `PROVED` for every nearest-neighbour path.
- E: does not follow.

## Candidate 3: a real off-centre defect at the cutoff

Define the canonical target at layer \(H\) to be the defect of least absolute
coordinate, breaking a sign tie to the right. Among paths to that target,
choose minimum charge and use the Phase-1 parent tie rule.

Criteria:

- A: `PROVED` by the finite-horizon cutoff-path theorem.
- B: `PROVED` with
  \(n\geq\lceil\max(0,H-W-p)/2\rceil\).
- C for arbitrary target/path selection: `REFUTED`.
- C for the nearest-target canonical minimum path: `CONJECTURED`.
- D: `PROVED`, at most \(p(2W+2)\).
- E: `PROVED` conditional on bounded multiplicity in C.

The arbitrary-path failure is exact and occurs inside the admissible class.
For the singleton family with \(p=2,H=10,W=14,x=\{14\}\), the centre agrees
through \(H\), while the permanent right outer path

```text
16 17 18 19 20 21 22 23 24 25 26
```

has ten charged arrivals. Every cone is empty and the two phases alternate,
so each label occurs five times. Increasing \(H\) makes this multiplicity
unbounded.

`PROVED_BOUNDED.` The nearest-target canonical path was tested on every
agreement cutoff in the four discriminating domains above. All 5,032 paths
had label multiplicity one. Each minimum-path DAG also contained an
injectively labelled minimum path. The same held for all five inherited
extremizers at \((p,W)=(2,8),(4,5)\).

This evidence separates nearest-interface selection from the rigorously bad
outer-ray selection. It does not prove bounded multiplicity for arbitrary
\(p,W,H\).

## Candidate 4: compactness of bounded-multiplicity paths

For fixed \(x,p,W\) and \(k\), let \(\mathcal T_k\) be the tree of all defect
path prefixes avoiding the centre whose charged-label multiplicities are at
most \(k\).

`PROVED.` This tree is finitely branching. If it had nodes at arbitrarily
large depths, König's lemma would give an infinite path with multiplicity at
most \(k\). The cutoff theorem forces its charged count to diverge, while it
has only \(p(2W+2)\) available labels. This is impossible.

The explicit charge bound gives more than compactness:

\[
\operatorname{height}(\mathcal T_k)
\leq W+p+2kp(2W+2).
\]

Criteria:

- A: `UNKNOWN`. Real cutoff paths exist, but membership in
  \(\mathcal T_k\) is exactly the missing bounded-multiplicity selection
  lemma.
- B: `PROVED`.
- C: built into the tree definition, not derived.
- D: `PROVED`.
- E: `PROVED` if A is established.

Compactness therefore converts a finite-horizon selection lemma into a
contradiction, but does not supply the selection lemma.

## Candidate 5: nested cutoff paths and a stabilized limit

Canonical cutoff paths need not be prefix-compatible. Nevertheless, if
bounded-multiplicity paths existed at unbounded cutoffs, their prefixes would
form the finitely branching tree \(\mathcal T_k\). Diagonal extraction would
produce a nested subsequence and hence the same forbidden infinite path.

`PROVED_BOUNDED.` Direct prefix nesting already fails at \(p=1,W=3\). For
the word with ones \(\{-2,0\}\), the canonical cutoff-\(1\) path is
\((1,1)\), while the canonical cutoff-\(2\) path is
\((-3,-2,-1)\).

`PROVED.` Explicit nesting of the originally selected paths is unnecessary;
hereditary bounded multiplicity plus finite branching suffices.

`UNKNOWN.` No rule is known that selects a member of \(\mathcal T_k\) at
every admissible horizon. Arbitrary actual paths cannot work because the
outer ray has unbounded multiplicity.

Criteria:

- A: `UNKNOWN`.
- B: `PROVED`.
- C: `UNKNOWN` for selectable paths and `REFUTED` for arbitrary paths.
- D: `PROVED`.
- E: `PROVED` conditional on A and C.

## Phase-2 conclusion

`PROVED.` A genuine finite-horizon analogue of the first-defect path exists
without assuming later failure, and its charge grows linearly once
\(H>W+p\).

`REFUTED.` Virtual targets, arbitrary occupied-boundary influence, and
arbitrary off-centre defect paths do not provide the required label control.

`UNKNOWN.` The precise remaining lemma is:

> For every finite-support Rule 30 configuration satisfying
> \(d_0(t)=0\) through \(H\), the minimum-path DAG to the nearest layer-\(H\)
> defect contains a path whose charged \(A\)-cone/phase labels have
> multiplicity bounded independently of \(H\).

Multiplicity one is compatible with every discriminating test, but only
bounded multiplicity is needed. Proving this lemma with bound \(k(p)\), or
even \(k(p,W)\) independent of \(H\), would bound the agreement horizon and
remove the first-defect assumption.

## Reproduction

```bash
python3 research/fixed_width_rigidity/scripts/finite_horizon_paths.py
.venv/bin/python -m pytest -q \
  research/fixed_width_rigidity/tests/test_finite_horizon_paths.py
```

Machine-readable results are in
`data/finite-horizon-path-audit.json`.
