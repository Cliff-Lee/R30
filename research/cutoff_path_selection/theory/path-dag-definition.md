# Exact defect path DAG

## Instance

Fix \(p\geq1\), \(W\geq0\), \(H\geq0\), and a nonzero configuration \(x\)
supported in \([-W,W]\). Define

\[
A_i(t)=F^t(x)_i,\qquad
B_i(t)=F^{t+p}(x)_i,\qquad
d_i(t)=A_i(t)\oplus B_i(t),
\]

and assume

\[
d_0(t)=0\qquad(0\leq t\leq H).
\]

## Graph definition

`PROVED.` The complete cutoff defect DAG is

\[
G(x,p,H)=(V,E)
\]

with

\[
V=\{(t,i):0\leq t\leq H,\ d_i(t)=1\}
\]

and

\[
E=\{((t-1,j),(t,i)):d_j(t-1)=d_i(t)=1,\ |i-j|\leq1\}.
\]

Time strictly increases along every edge, so the graph is acyclic and
layered.

An edge is charged when

\[
|i|\geq|j|.
\]

Charge is an edge property. A vertex can have both charged and uncharged
incoming edges, so “charged vertex” is only shorthand after a parent has
been selected.

`PROVED.` Every non-initial vertex has at least one parent. If the three
possible product parents all agreed, the two Rule 30 neighbourhoods would be
identical and the child outputs would agree.

`PROVED.` Every vertex is off-centre under the agreement hypothesis.
Consequently every graph path remains entirely on one side of the centre.

## Exact metadata

The implementation records the following for every vertex \((t,i)\):

- time \(t\), coordinate \(i\), and phase \(t\bmod p\);
- fixed-support cone
  \[
  K_A(i,t)=[i-t,i+t]\cap[-W,W];
  \]
- product state \(A_i(t)B_i(t)\), necessarily `10` or `01`;
- the two Rule 30 neighbourhoods producing the vertex when \(t>0\);
- every valid defect-parent and defect-child coordinate;
- charged/non-charged status separately for every incoming edge;
- centre distance \(|i|\);
- signed distances from the declared support edges \(-W,W\);
- signed distances from the actual occupied hull edges;
- minimum charge from any time-zero defect to the vertex;
- minimum remaining charge from the vertex to a selected target;
- whether the vertex lies on a minimum-charge route to that target.

The selected default target is the nearest layer-\(H\) defect:

\[
\min\{(|i|,-i):d_i(H)=1\},
\]

so an equal-radius sign tie is resolved to the right.

The implementation records for every edge:

- parent and child keys;
- charged status;
- parent offset relative to the child;
- parent and child product states.

`SOURCE.` These records are implemented in
`scripts/path_dag.py`. The construction is dependency-free and uses the
campaign's independent literal Rule 30 simulator.

## Path bijection

Let \(T\) be a selected defect target at time \(H\).

**Lemma.** `PROVED.` Coordinate sequences
\[
(i_0,\ldots,i_H)
\]
that are valid causal defect paths ending at \(T\) are in bijection with
directed graph paths in \(G(x,p,H)\) from any layer-zero vertex to
\((H,T)\).

**Proof.**

Given a causal defect path, each \((t,i_t)\) belongs to \(V\), and each
consecutive pair satisfies the defining conditions for \(E\). Thus it
produces a directed graph path.

Conversely, a directed graph path contains exactly one vertex in each layer,
because every edge advances time by one. Membership in \(V\) gives
\(d_{i_t}(t)=1\), and membership in \(E\) gives
\(|i_t-i_{t-1}|\leq1\). Its coordinates therefore form a causal defect path.

The two maps retain the same coordinate in every layer and are inverse.
\(\square\)

`PROVED.` The sum of edge charges along the graph path equals the inherited
charged-arrival count. Consequently shortest paths in the 0/1 edge-weighted
DAG are exactly minimum-charge causal defect paths to the selected target.

## Forward and backward costs

Define

\[
\alpha(t,i)=
\min\{\text{charge}(P):P\text{ ends at }(t,i)\}
\]

over all layer-zero starts, and

\[
\beta(t,i)=
\min\{\text{charge}(Q):Q\text{ goes from }(t,i)\text{ to }(H,T)\}.
\]

Both satisfy literal dynamic-programming recurrences on adjacent defect
vertices.

If \(m=\alpha(H,T)\), then

\[
(t,i)\text{ lies on a minimum route}
\iff
\alpha(t,i)+\beta(t,i)=m.
\]

`PROVED.` This criterion includes a vertex on some minimum path; it does not
assert that every path through the vertex is minimum.

## Validation

`PROVED_BOUNDED.` The path-DAG implementation is tested against brute path
enumeration on:

- every sufficiently small synthetic layered graph in the inherited audit;
- every admissible cutoff for \(p\leq3,W\leq2,H\leq4\);
- a literal \(p=2,W=1,H=4\) Rule 30 instance, including complete target-path
  bijection and minimum-route projection;
- every stored edge's charge and both producing Rule 30 neighbourhoods.

No mismatch was found.

## Scope distinctions

The complete DAG supports four different quantifiers:

1. one deterministic canonical path;
2. some path to one selected target;
3. some path to any real cutoff target;
4. every causal path.

Minimum-route metadata adds a separate restriction and does not change the
complete graph. The selection theorem needs only item 3 with adequate charge
control; it does not require a canonical path or a minimum-charge path.
