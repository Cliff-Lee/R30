# Proof-motif catalogue

## Motif 1: the centre gate

`PROVED.` Under centre agreement,

\[
d_0(t+1)=d_{-1}(t)\oplus(1\oplus u_0(t))d_1(t).
\]

When the centre bit is one, the left neighbour must agree; when it is zero,
left and right disagreements match. This is the cleanest human-readable
translation of recurring product clauses.

`UNKNOWN.` A blockwise count of how often this gate pushes a defect away from
the centre has not been bounded.

## Motif 2: forced charged local transitions

`PROVED.` Of 64 product neighbourhoods, 32 output a defect. Sixteen of those
have no outward defect parent on the positive side; twelve have none on the
negative side. A path through such an output must charge locally.

`REFUTED.` Counting these local types is not a countdown. The phase-tagged
transition graph is strongly connected and the same directed transition can
recur with increasing, equal, or decreasing fixed-edge distance.

## Motif 3: bouncing delay

`PROVED_BOUNDED.` Long-lived \(p=2\) and tight \(p=4\) witnesses delay entry
by alternating or stalling on two nearby coordinates. In the \(p=4,W=5\)
case five charged arrivals use only coordinates 1 and 2.

`REFUTED.` Position, position+phase, transition, associated support edge, and
initial Hamming weight are not injective resources.

## Motif 4: nested fixed-support cone

`PROVED.` Along every nearest-neighbour path,

\[
[i_t-t,i_t+t]\cap[-W,W]
\]

is nested. A single path can visit at most \(2W+2\) cone values, including
empty.

`OBSERVED.` Cone+phase is injective on every canonical minimum path in the
primary and hostile tested domains.

`REFUTED.` It is not injective on every minimum path: the smallest collision
is \(p=2,W=9\), word `1010000010000010000`.

`CONJECTURED.` Some minimum path to every existing first centre defect has
injective cone+phase labels.

This is the strongest Phase-1 proof motif because a multiplicity-\(k\)
version yields

\[
n_{\rm charge}\leq kp(2W+2).
\]

## Motif 5: constraint-family reduction

`PROVED_BOUNDED.` Most complete \(p\)-blocks strictly shrink the set of
compatible initial rows.

`REFUTED.` Strict shrinkage fails in two of 48 exhaustive cases, and
backbones need not grow. Model count is at most exponential in \(W\), so
strict shrinkage alone would not yield the desired linear countdown.

## Motif 6: failed cycle deletion

`PROVED_BOUNDED.` Repeated coordinate/phase segments in the tight
\(p=4,W=5\) path have no lower-charge replacement with the same endpoints and
duration.

`REFUTED.` Removing the segment and shifting the suffix earlier destroys
defect validity. Equality of a path label does not imply equality of the full
spacetime slab.

`OBSERVED.` The \(p=2,W=9\) cone/phase collision can instead be avoided by
choosing another path in the same minimum-charge DAG. This supports rerouting,
not deletion, as the next proof mechanism.

## Motif 7: the path-production gap

`PROVED.` A path can be backtracked from an existing centre defect.

`UNKNOWN.` If the centre agrees forever, there is no target. Bounding the
first defect conditional on its existence does not rule out this branch.

The needed non-circular lemma must produce a suitably labelled inward or
interface path from every long agreement interval, while excluding the
permanent outward defect rays.
