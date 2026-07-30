# The \(A\)-cone/phase label

## Exact definition

Fix a nonzero Rule 30 configuration \(x\) supported in \([-W,W]\) and a
period \(p\geq1\). Define the product orbit

\[
A_i(t)=F^t(x)_i,\qquad B_i(t)=F^{t+p}(x)_i,
\qquad d_i(t)=A_i(t)\oplus B_i(t).
\]

`PROVED.` Here \(A\) is the earlier of the two time-shifted copies of the
same orbit. It is not an automaton state abbreviation and it is not an
arbitrary full-shift completion.

A defect path to a centre defect at time \(\tau\) is a sequence
\((i_0,\ldots,i_\tau)\) such that

\[
d_{i_t}(t)=1,\qquad |i_{t+1}-i_t|\leq1,\qquad i_\tau=0.
\]

An arrival at time \(t\geq1\) is **charged** when

\[
|i_t|\geq |i_{t-1}|.
\]

Thus stationary and outward arrivals are charged; a strictly inward arrival
is not.

The fixed-support \(A\)-cone at a path vertex is

\[
K_A(i_t,t)=[i_t-t,i_t+t]\cap[-W,W].
\]

The intersection is represented as an integer interval, or \(\varnothing\)
when empty. It is the geometric backward light cone of the cell \(A_{i_t}(t)\)
intersected with the **same original support bound**. It does not assert that
every cell in the interval has nonzero Boolean influence at the particular
witness.

The label attached to a charged arrival is

\[
\lambda_t=\bigl(K_A(i_t,t),\,t\bmod p\bigr).
\]

The cone component retains which part of the original fixed support can
geometrically affect the earlier product component. The phase component
retains position within the proposed temporal period. It retains neither the
absolute time, the product state, nor the Rule 30 neighbourhood.

## Path scopes: what was and was not tested

`PROVED.` If a first centre defect exists, every defect at time \(t>0\) has a
defect parent at time \(t-1\). Otherwise the two component neighbourhoods
would be identical and their outputs would agree. Repeated backward choice
therefore produces at least one defect path to the target.

`PROVED.` A **minimum-charge path** minimizes the number of charged arrivals
among all such paths. The primary implementation uses dynamic programming in
the layered defect DAG. Its **canonical** path is one deterministic
minimum-charge path. At each child vertex, among equal-cost parents it chooses
the lexicographically largest pair
\((|\text{parent}|,\text{parent})\): first the parent farther from the centre,
then the more positive parent. A statement about this canonical path is
weaker than a statement about every minimum-charge path.

All exhaustive word tests below concern two-sided configurations that are
identically zero outside \([-W,W]\). They enumerate every nonzero word inside
that interval, including configurations whose actual support is smaller.
They are not ring or full-shift tests. They impose
\(c(t)=c(t+p)\) starting at \(t=0\), so the temporal period may divide \(p\);
they do not require least period exactly \(p\) and do not allow a transient.

The completed checks have four different scopes.

1. `PROVED_BOUNDED.` The primary packed implementation tested the canonical
   minimum-charge path for every nonzero row at
   \(1\leq p\leq6,\ 1\leq W\leq8\): 1,048,512
   configuration-period cases. No \(\lambda\)-collision occurred.
2. `PROVED_BOUNDED.` The same check covered all 842 extremizers in that
   domain. No collision occurred.
3. `PROVED_BOUNDED.` An independently written literal set-of-cells
   implementation tested **every minimum-charge path**, without enumerating
   paths one by one, for \(1\leq p\leq6,\ 1\leq W\leq5\):
   16,338 configuration-period cases. No collision occurred.
4. `PROVED_BOUNDED` and `OBSERVED.` A hostile extension performed 638,374
   additional word-period tests:

   - all 524,287 nonzero rows for \(p=2,W=9\);
   - all nonzero rows for \(7\leq p\leq12,\ 1\leq W\leq6\);
   - all 603 stored \(W=9\) extremizers for \(1\leq p\leq6\);
   - seeded samples of 1,000 rows for every \(1\leq p\leq12\) at
     \(W=10,12,16,20\).

   No canonical collision and no configuration lacking an injective
   minimum-charge path was found.

`SOURCE.` All finite failure searches above use the inherited certified
maximum as a stopping bound. Every tested row had a first defect by the
corresponding first-UNSAT horizon. The raw inherited DRAT files are absent,
but the newly enumerated cases replay literal Rule 30 independently.

## Smallest collision and the corrected conjecture

`REFUTED.` The label is not injective on every minimum-charge path.

The smallest collision found by the hostile extension is

\[
p=2,\quad W=9,\quad
x=\texttt{1010000010000010000}
\]

printed from coordinate \(-9\) to \(9\). Its ones are
\(\{-9,-7,-1,5\}\), its first centre defect is at time \(14\), and its
minimum charge is \(3\).

One of its eleven minimum-charge paths is

```text
-9 -8 -7 -6 -5 -4 -3 -2 -2 -3 -4 -3 -2 -1 0
```

The charged arrivals at times 8 and 10 have respectively coordinates \(-2\)
and \(-4\), but both have

\[
\lambda=([-9,6],0).
\]

`PROVED_BOUNDED.` Exactly 34 of the \(2^{19}-1\) rows at \(p=2,W=9\) have
some colliding minimum path. None lacks a collision-free minimum path.
For the first witness, ten of the eleven minimum paths are collision-free,
including the canonical path

```text
-9 -8 -7 -6 -5 -4 -3 -4 -3 -3 -4 -3 -2 -1 0.
```

`CONJECTURED.` The corrected selection statement is:

> Whenever a first centre defect exists, there is a minimum-charge path to it
> on which \(A\)-cone/phase labels of charged arrivals are distinct.

This is an existential path-selection conjecture. It is stronger than the
canonical observation in mathematical content but weaker than the refuted
all-minimum-path statement.

`REFUTED.` Injectivity also fails on arbitrary causal defect paths, even
without the \(p=2,W=9\) example. If the actual support reaches an extremal
coordinate \(W\), the outer defect of
\((F^t(x),F^{t+p}(x))\) follows the ray \(W+p+t\). Along that path every
arrival is outward, the \(A\)-cone misses \([-W,W]\), and the label
\((\varnothing,t\bmod p)\) repeats every \(p\) steps. Thus any proof must use
the path-to-centre and minimum/selection hypotheses.

## Exact label count

`PROVED.` There are exactly

\[
W^2+4W+2
\]

possible cone values over all spacetime vertices. To count them, include one
empty cone; \(4W+1\) nonempty intervals touch at least one support edge; and
the \(2W-1\) strict interior cells have \(W^2\) odd-cardinality subintervals.
An unclipped light cone has odd cardinality, while clipping at an edge
realizes every edge-touching interval. Hence the global label space has at
most

\[
p(W^2+4W+2)
\]

elements. Not every cone value need occur at every phase, so the label count
is an upper bound.

`PROVED.` For charged arrivals (\(t\geq1\)), the exact size of the
**geometrically possible** label universe is, for \(W\geq1\),

\[
L(p,W)=(W-1)^2+p(4W+2).
\]

The \((W-1)^2\) term counts strict-interior odd intervals of length at least
three; their radius fixes their phase. The other \(4W+2\) cones are the empty
cone and the edge-touching cones, each realizable at every phase by taking a
sufficiently late clipped interval. For \(W=0\), \(L(p,0)=2p\). Rule 30
admissibility can only reduce this geometric universe.

`PROVED.` Along one nearest-neighbour path the cones are nested:

\[
K_A(i_t,t)\subseteq K_A(i_{t+1},t+1).
\]

Indeed,

\[
i_{t+1}-(t+1)\leq i_t-t,\qquad
i_{t+1}+(t+1)\geq i_t+t.
\]

Every strict change adds at least one of the \(2W+1\) support cells.
Including a possible initial empty cone, one path therefore visits at most
\(2W+2\) distinct cone values.

`PROVED.` If each cone/phase label has charged-step multiplicity at most
\(k\) on a selected path, then its number \(n\) of charged arrivals obeys

\[
n\leq kp(2W+2).
\]

Injectivity is the case \(k=1\).

## Conversion to a first-failure bound

Let \(\tau\) be an existing first centre defect and let \(r=|i_0|\).
Write \(I,O,S\) for the numbers of inward, outward, and stationary path
steps. Before time \(\tau\), the path cannot cross the centre because that
would be an earlier centre defect. Therefore

\[
I-O=r,\qquad
\tau=I+O+S=r+2O+S.
\]

If \(n=O+S\) is the charge, then

\[
\tau\leq r+2n.
\]

`PROVED.` Since
\(d(0)=x\oplus F^p(x)\) is supported in \([-W-p,W+p]\),
\(r\leq W+p\). Under multiplicity \(k\),

\[
\tau\leq W+p+2kp(2W+2)
=(4kp+1)W+(4k+1)p.
\]

In particular, injectivity would give

\[
\tau\leq(4p+1)W+5p,\qquad
M(p,W)\leq(4p+1)W+5p-1,
\]

**provided every configuration has such a first defect and the injective
path-selection lemma holds.**

The formula is uniform as a conditional statement for arbitrary \(p\), but
it is not a proved bound for any unbounded family of periods or widths.

## Proof attempt and exact gaps

The proposed proof separates into four obligations.

1. **Path production.** If a first centre defect exists, defect-parent
   backtracking produces a path. This part is `PROVED`.
2. **Injective selection.** Select a minimum-charge path with distinct
   \(A\)-cone/phase labels. This is `CONJECTURED`; the all-minimum version is
   `REFUTED`.
3. **Finite label count.** Nested cones give at most \(p(2W+2)\) labels along
   one path. This part is `PROVED`.
4. **Horizon conversion.** The radial path identity gives the displayed
   bound. This part is `PROVED`, conditional on obligations 1 and 2 and on
   existence of a first defect.

There is a second, logically prior gap:

`UNKNOWN.` A nonzero finite-support configuration might in principle have
\(d_0(t)=0\) for every \(t\). Then there is no first centre defect to target.
Ruling out that case is the original fixed-period problem, not a consequence
of a bound conditional on \(\tau\)'s existence. Thus even a proof of the
injective selection lemma would yield a finite-detection dichotomy

> either failure occurs by the bound, or centre agreement persists forever,

but would not by itself eliminate the second branch.

A non-circular path-production theorem would instead have to construct, from
every long centre-agreement interval, an inward/interface defect path whose
length is controlled by its charge and whose fixed-support labels obey a
bounded-multiplicity rule. The permanent outer ray is not suitable because
its labels repeat.

## Symbolic collision analysis

`PROVED.` Because the cone sequence is nested, equal cone labels at times
\(s<t\) imply that the cone is constant throughout \([s,t]\). If it is
clipped at exactly one support edge, constancy forces the spatial path to
move ballistically toward that clipped edge. If the cone is the full support,
geometry alone imposes no such direction.

`REFUTED.` This geometry does not prove injectivity. The \(p=2,W=9\)
collision is a three-step ballistic leftward plateau with constant cone
\([-9,6]\).

`OBSERVED.` In that witness the colliding path can be rerouted at the same
minimum charge to a collision-free path. This motivates the existential
selection conjecture.

`UNKNOWN.` No local Rule 30 argument currently proves that such a rerouting
always exists. The phase-tagged local directed-transition graph is strongly
connected and contains charged cycles, so a potential depending only on the
local product transition cannot establish the selection. The missing object
must combine global minimum-path alternatives with the fixed support cone.

## Reproduction

```bash
.venv/bin/python -m pytest -q research/fixed_width_rigidity/tests
python3 research/fixed_width_rigidity/scripts/verify_a_cone_phase.py
python3 research/fixed_width_rigidity/scripts/search_a_cone_phase.py
```

Primary artifacts:

- `data/causal-label-audit.json`;
- `data/a-cone-phase-independent-small.json`;
- `data/a-cone-phase-hostile-search.json`.

## Interrupted-run validation

`PROVED_BOUNDED.` On recovery, all three JSON artifacts parsed successfully,
reported zero unresolved cases, and their embedded source hashes matched the
current sources. Their SHA-256 hashes before commit were:

```text
393b0699e6947b699cc956c7530f27440fd6ceb3958c823d73eef2a953ceea53  causal-label-audit.json
dff21e4dad7ac7e7fd23e747f0065ad24ec9dbfd5154fa40c9d67d53a24541b6  a-cone-phase-independent-small.json
c341a3c9de5dfb088650340f8fa29af0cb514ef7a32e6c84534169c43113b7fa  a-cone-phase-hostile-search.json
```

The current source hashes matched the embedded values:

```text
ff082b73432d8a8033f67ff2d48fddeace71492ce653fedbb1270ad461906674  causal_label_audit.py
a228d1534a0fabbcc74a055f68ab4bd9e1e08a89f561cce7822764cd6f83dace  verify_a_cone_phase.py
b08f6688466d33a9e873d4f5576a973ccc2f65a59c1d8f24f243d5c26c4acf90  search_a_cone_phase.py
43a299f7860c36fc6c3c3f21e011138f9049462bad4304268aa99789e4f8b30f  core.py
```

The million-case primary audit was retained without regeneration. After an
EOF normalization changed the independent verifier's source hash, its
16,338-case artifact and the dependent 638,374-case hostile artifact were
regenerated in 0.82 and 16.85 seconds respectively. Their counts and
collision outcomes were unchanged. The independent unit tests and the full
campaign test suite were also rerun.
