# Coloured-path reformulation

## Edge colouring

Fix an admissible cutoff DAG \(G(x,p,H)\).

`PROVED.` Charge is determined by an edge
\[
e=((t-1,j),(t,i)):
\qquad
w(e)=\mathbf 1_{\{|i|\geq|j|\}}.
\]

Only charged edges receive a colour:

\[
\chi(e)=
\left([i-t,i+t]\cap[-W,W],\,t\bmod p\right).
\]

Uncharged edges receive no colour. This edge formulation is exact because
charged status depends on the selected parent, whereas the cone-phase part
depends only on the child and arrival time.

For a path \(P\), define

\[
m_\gamma(P)=
\#\{e\in P:w(e)=1,\ \chi(e)=\gamma\},
\qquad
\mu(P)=\max_\gamma m_\gamma(P),
\]

with \(\mu(P)=0\) if \(P\) has no charged edge.

The instance optimum is

\[
\mu(x,p,H)=\min_P\mu(P),
\]

where \(P\) ranges over every real causal path from any time-zero defect to
any layer-\(H\) defect. No target or minimum-charge restriction appears in
this definition.

`PROVED.` TARGET S1 is exactly the assertion

\[
\mu(x,p,H)\leq1
\]

for every admissible instance. TARGET S3 is implied by any uniform bound
\[
\mu(x,p,H)\leq k(p,W)
\]
independent of \(x,H\).

## Finite feasibility problem

For a fixed integer \(k\), define the state of a path prefix by

\[
(t,i,\mathbf m),
\]

where \(\mathbf m\) records the used multiplicity of every colour, truncated
at \(k\). A charged extension of colour \(\gamma\) is allowed exactly when
\(m_\gamma<k\).

`PROVED.` Reachability of any layer-\(H\) state in this expanded layered DAG
is equivalent to the existence of a causal cutoff path with multiplicity at
most \(k\).

This gives an exact dependency-free dynamic program. At a fixed spacetime
vertex, a usage vector \(\mathbf m\) componentwise dominates
\(\mathbf m'\) when

\[
m'_\gamma\leq m_\gamma
\quad\text{for every }\gamma.
\]

`PROVED.` The dominated state can be discarded: every future continuation
valid after \(\mathbf m\) is also valid after \(\mathbf m'\).

For \(k=1\), usage vectors are colour sets and dominance is ordinary subset
inclusion.

## Laminar structure

`PROVED.` Along one nearest-neighbour path, the cone component of the colours
is nested:

\[
K_A(i_t,t)\subseteq K_A(i_{t+1},t+1).
\]

Therefore a repeated cone-phase colour can occur only during a plateau of
the nested cone sequence, at two times congruent modulo \(p\).

If the repeated colour occurs at times \(s<t\), then:

- \(t-s\) is a positive multiple of \(p\);
- the cone is constant throughout \([s,t]\);
- no support cell enters the backward cone on that segment.

`PROVED.` This is a pathwise laminar statement. Cone intervals belonging to
unrelated graph paths need not be nested, so global laminar-set theorems
cannot be invoked without an additional argument.

## Assessment of standard combinatorial frameworks

### Shortest paths with colour constraints

`PROVED.` The expanded-state dynamic program is exact. Restricting to
minimum-charge paths is implemented by first deleting every edge not lying on
a minimum route to the selected target, then running the same colour-state
reachability.

This is an algorithmic formulation, not a proof of a uniform bound.

### Min-cost flow

`UNKNOWN.` A one-unit flow represents one path, but ordinary edge costs do
not enforce a maximum reuse count for a colour appearing on many
nonincident edges. A colour-capacity gadget can represent the finite problem,
but time ordering and repeated visits to the same colour gadget require
state expansion equivalent to the dynamic program. No simpler integral-flow
theorem has been identified.

### Hall-type conditions

`UNKNOWN.` Injectivity asks the charged arrivals of one selected path to
match distinct colours. The charged-arrival set itself depends on the path,
so there is no fixed left vertex set to which Hall's theorem directly
applies. No exact neighbourhood condition is currently known.

### Matroid intersection

`REFUTED` as a direct formulation. Distinct-colour edge sets form a partition
matroid, but edge sets of directed source-to-layer-\(H\) paths are not the
independent sets of a matroid: hereditary deletion can destroy the path
property, and augmentation can fail. A named matroid-intersection theorem
therefore cannot be applied directly.

### Gammoid or transversal structure

`UNKNOWN.` Gammoids encode vertex-disjoint linkages, not repeated use of a
global colour by one temporal path. No sound reduction preserving charge and
colour multiplicity has been found.

### Dilworth or Mirsky decomposition

`UNKNOWN.` The cones on one path form a chain, not an arbitrary poset family.
The obstruction is repeated phase on a plateau rather than chain width.
Standard chain/antichain decompositions do not by themselves choose a path.

### Bounded-width layered graph theory

`UNKNOWN.` Each finite layer has width growing with \(H\) because of the
permanent outer defects. The useful interface near the centre may be narrow,
but no \(p,W\)-only bound on its defect-layer width has been proved.

## Path exchange objective

For a path \(P\), define the well-founded finite objective

\[
\Omega(P)=
\left(
\operatorname{charge}(P),
\sum_\gamma\max(0,m_\gamma(P)-1),
\#\{\gamma:m_\gamma(P)>1\},
\sum_{\text{consecutive equal-colour pairs}}(t-s),
\operatorname{code}(P)
\right).
\]

Different proof attempts may reorder the first two coordinates:

- minimum-charge selection puts charge first;
- unrestricted TARGET S1 puts repeated-label excess first and treats charge
  only as a secondary efficiency criterion.

`PROVED.` A finite path minimizing either lexicographic objective exists.

`UNKNOWN.` The exchange problem is to show that a repeated colour on such a
minimizer admits a valid splice that strictly decreases the chosen
objective. Equal colour alone does not guarantee such a splice.

## Exact sufficiency bounds

If every admissible horizon has a path with multiplicity at most \(k\), then

\[
\operatorname{charge}(P)\leq kp(2W+2)
\]

and the inherited cutoff theorem gives

\[
H\leq W+p+2kp(2W+2).
\]

`PROVED.` Minimum charge is unnecessary for this implication.

More generally, suppose a selected path obeys

\[
\operatorname{charge}(P)\leq f(p,W)+\alpha H
\]

with \(\alpha<1/2\). Combining it with

\[
\operatorname{charge}(P)\geq(H-W-p)/2
\]

gives

\[
\boxed{
H\leq
\frac{W+p+2f(p,W)}{1-2\alpha}.
}
\]

This is the precise fallback criterion for density or two-level resource
arguments.
