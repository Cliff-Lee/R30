# Hostile proof review

## Review target

No unbounded selector theorem is claimed.  The only new unbounded statement
is the positive-fallback horizon bound

\[
H\leq W-p-1.
\]

The collision geometry and local product identities are also proved, but
their realizability/exclusion claims are kept separate.

## Quantifier audit

* `PASSED.` \(x\) is nonzero and merely supported within \([-W,W]\); it need
  not occupy either declared endpoint.
* `PASSED.` \(p\ge1\), \(W\ge0\), and \(H\ge0\).
* `PASSED.` Agreement is period-dividing-\(p\); exact least period is not
  assumed.
* `PASSED.` The selector statement concerns one deterministic path, not every
  path or the existence of an optimal path.
* `PASSED.` Collision labels are assigned only to charged arrivals.
* `PASSED.` Empty and full cones are retained in the label count.
* `PASSED.` The horizon is inclusive: comparisons and defect layers are
  indexed \(0,\ldots,H\), with \(H\) path edges only between successive
  layers.
* `CORRECTED.` A selector bound \(H\le B\) gives \(M(p,W)\le B\), not
  \(B-1\).  The latter subtraction belongs to a distinct first-defect-time
  convention.

## Coordinate and dynamics audit

* `PASSED.` Coordinate \(i\) has neighbourhood \((i-1,i,i+1)\).
* `PASSED.` Packed low-to-high bits decode as coordinates \(-W,\ldots,W\).
* `PASSED.` The centre is packed bit offset \(W\).
* `PASSED.` Rule 30 is
  \(f(l,c,r)=l\oplus(c\lor r)\).
* `PASSED.` Reflection is not treated as a Rule 30 conjugacy.
* `PASSED.` Negative backtracking chooses the minimum-coordinate real parent;
  positive fallback chooses the maximum-coordinate real parent.
* `PASSED.` Phase is arrival time modulo \(p\), not edge-source time.

An independent convention test covers the truth table, word packing, centre
coordinate, parent/child orientation, charge predicate, phase, target ties,
parent ties, and nonreflection.

## Positive-fallback proof attack

Let \(L\) be the actual leftmost initial one.

1. The leftmost one of \(F^t(x)\) is \(L-t\).
   `PASSED.` At one step, `001` creates a one exactly one cell left and `000`
   keeps everything farther left zero.
2. The leftmost one of \(F^{t+p}(x)\) is \(L-t-p\).
   `PASSED.` Same induction.
3. At \(j=L-H-p\), the later row is one and the earlier row is zero.
   `PASSED.` The earlier left edge is \(j+p>j\).
4. Thus \(d_j(H)=1\).
   `PASSED.`
5. No negative defect and centre agreement imply \(j\ge1\).
   `PASSED.` \(j<0\) contradicts the branch; \(j=0\) contradicts
   \(d_0(H)=0\).
6. Rearrangement gives \(H\le L-p-1\le W-p-1\).
   `PASSED.`

This proof uses agreement only at time \(H\), so no hidden future equality is
assumed.

### Edge cases

* `PASSED.` If \(W-p-1<0\), the branch is impossible rather than giving a
  negative allowed horizon.
* `PASSED.` \(W=0\) and \(p=1\) are included.
* `PASSED.` A support strictly inside the declared interval strengthens the
  first inequality through its actual \(L\).
* `PASSED.` A nonzero finite-support Rule 30 row never becomes zero because
  both extreme cells propagate.

The lemma was independently checked on every nonzero row for
\(W\le4,p\le5,H\le8\).

## Collision trichotomy attack

* `PASSED.` Raw endpoints obey
  \(L_{t+1}\le L_t\), \(R_{t+1}\ge R_t\).
* `PASSED.` Equal endpoint cones force a plateau by nestedness.
* `PASSED.` Empty-to-proper, proper-to-full, and empty-to-full transitions
  cannot occur inside an equal-cone collision interval.
* `PASSED.` A strict-interior interval determines absolute time and cannot
  recur.
* `PASSED.` Left clipping forces left-ballistic motion; right clipping forces
  right-ballistic motion.
* `PASSED.` Negative `001` and positive `100` truth tables were enumerated
  separately.
* `CORRECTED.` The inherited negative normal form was not exhaustive on the
  positive fallback.  The final theorem status includes C+ explicitly.

The geometric classification was checked on 398,044 synthetic paths and
283,418 collisions.  This is supplementary bounded validation, not the
proof.

## Witness independence attack

Four local collision witnesses are replayed by a literal simulator that is
separate from the inherited packed generator.  Each verifies:

* finite declared support;
* centre agreement through the stored horizon;
* actual defect membership at every path vertex;
* nearest-neighbour ancestry;
* charged collision;
* exact local product data;
* a distinct collision-free deterministic selector path.

Each witness has a canonical SHA-256 hash.  The artifact verifier recomputes
all hashes and aggregate counts.

## Selector claim attack

The following tempting inferences are explicitly rejected:

* many collision-free tests imply injectivity;
* a local strip cycle pumps only to an infinite-support orbit;
* equal full label implies equal product state;
* cone nestedness bounds time spent empty or full;
* reflection handles the positive case;
* the closest-negative flight automatically identifies the backwards
  outward-parent ancestry;
* a companion negative defect necessarily survives a \(-1\) gate to time
  \(H\).

The last item is the exact unresolved implication.

## Eventual-periodicity reduction

`PASSED_CONDITIONAL.` If \(M(p,W)<\infty\) were proved for every fixed pair,
an eventually \(p\)-periodic single-seed centre after transient \(T\) would
make \(F^T(\delta_0)\) a nonzero configuration supported in \([-T,T]\) with
agreement from time zero for every horizon, a contradiction.

The premise was not proved.  The reduction is not presented as a solution.

## Review verdict

```text
UNKNOWN_WITH_EXHAUSTED_CURRENT_ROUTES
```

The status is internally consistent.  No unresolved selector implication is
hidden inside a `PROVED` statement.
