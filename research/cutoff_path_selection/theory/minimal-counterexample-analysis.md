# Minimal-counterexample analysis

## Assumption and order

Assume S1 is false and choose a counterexample in the requested order:

1. \(p\);
2. \(W\);
3. \(H\);
4. number of defect vertices;
5. number of minimum-charge paths;
6. lexicographic initial row.

Only consequences justified by operations that stay inside the Rule 30
finite-support class are used below.

## Exact injective-prefix recurrence

For a spacetime vertex \(v=(i,t)\), let \(\mathcal A_t(v)\) be the
inclusion-minimal charged-colour sets of all injective real path prefixes
ending at \(v\).  Initially,

\[
\mathcal A_0(v)=\{\varnothing\}
\]

at every layer-zero defect.  For an edge \(u\to v\):

* an uncharged edge copies a set \(S\in\mathcal A_{t-1}(u)\);
* a charged edge of colour \(\gamma\) copies \(S\cup\{\gamma\}\) only when
  \(\gamma\notin S\);
* supersets at the same vertex are deleted.

`PROVED.` This recurrence is exact.  S1 fails precisely when every
\(\mathcal A_H(v)\) is empty.

`PROVED.` Minimality in \(H\) implies that some \(\mathcal A_{H-1}(u)\) is
nonempty.  Every attempted final extension from an injectively reachable
prefix either:

1. has no outgoing defect edge; or
2. is charged and its colour is already used by that prefix.

An uncharged outgoing edge could not block an injective prefix.

This is the exact blocking-cut certificate for a minimal S1 counterexample.
It is stronger than saying that one canonical path collides and weaker than
a Hall condition: the set of colours already used depends on the prefix.

## What equal labels imply

`PROVED.` Equal labels at times \(s<t\) imply:

* \(t-s\in p\mathbb Z_{>0}\);
* the support-intersected cone is constant throughout the interval;
* the interval is empty, full, or clipped at the side toward which the path
  can move outward.

For a proper nonempty same-side-clipped cone, the path segment between the
equal-label vertices is the unique ballistic geodesic.  Minimality therefore
does not permit deletion of that segment.

`REFUTED.` Equal label does not imply equal local Rule 30 neighbourhoods,
even after adding the product state.  The \(p=2,W=9\), word 16645 example
has product state `01` at both collision vertices but different predecessor
neighbourhood pairs.

## Sound reductions

`PROVED.` The following path operations stay in the same cutoff DAG:

* exchange suffixes at a common spacetime vertex;
* replace a segment by another real segment with the same two spacetime
  endpoints;
* uncross the unique one-dimensional crossing pattern, after recalculating
  charge and colours;
* replace a dominated injective prefix at a vertex by a prefix with a subset
  of its used colours.

If any such replacement strictly improves \(\Omega\), it contradicts the
choice of an \(\Omega\)-minimal path.

## Unsound or unavailable reductions

The requested global minimality order does **not** automatically justify:

* deleting a defect vertex—the resulting diagram need not be a Rule 30
  product orbit;
* deleting the time slab between equal labels—the endpoints occur at
  different layers and their local states need not agree;
* truncating an occupied support edge—Rule 30 is nonlinear and the entire
  future cone can change;
* peeling one unit from \(W\)—the centre-agreement hypothesis need not
  survive;
* spatially shifting the orbit—the distinguished centre moves;
* reflecting the orbit—Rule 30 is left-right asymmetric;
* replacing the initial row by the row at a later time—it generally has
  wider support.

`UNKNOWN.` No sound reduction from the repeated-label slab to a smaller
\((p,W,H)\) Rule 30 instance has been found.

## Target selection is part of the obstruction

`REFUTED` in bounded finite-support instances: choosing the positive
nearest target is always harmless.

At \(p=2,W=9,H=12\), word 40149 has initial support

\[
\{-9,-7,-5,-3,-2,1,2,3,6\}.
\]

The closest targets are \(-2\) and \(+2\).  All 25 real paths to \(+2\)
have multiplicity at least 2, while a minimum-charge path to \(-2\) is
injective.

`REFUTED` in bounded finite-support instances: some globally
nearest-radius target is always sufficient.

For word 295170 with support

\[
\{-8,-1,6,9\},
\]

the unique nearest target at \(H=12\) is \(+2\), and all 32 paths to it have
multiplicity at least 2.  The first injective target is \(-3\), one unit
farther from the centre.  The same row at \(H=13\) needs \(-2\) instead of
the unique nearest \(+1\).

Both statements are `PROVED_BOUNDED` counterexamples to selectors, not
counterexamples to S1.

## Rule 30-specific consequence of minimality

The left-frontier flight and gate lemmas give the only non-tautological
Rule 30 structure currently available:

* between gates, the closest negative defect follows a forced uncharged
  inward path;
* at a gate, continued centre agreement forces centre value zero and a
  positive defect at \(+1\);
* the symmetric right-frontier flight is false.

`CONJECTURED.` In a minimal S1 counterexample, the injective-prefix blocking
cut must therefore occur while joining two forced left-frontier flights
across a gate, not in the interior of a flight.

The gap is precise: prove that the antichain of injective prefixes can cross
every such gate, perhaps after selecting a farther left target, or construct
a real Rule 30 gate sequence where it cannot.

## Outcome

S1 remains `UNKNOWN`.  Minimal-counterexample analysis proves an exact
blocking certificate and eliminates naive cycle deletion, fixed-target
selection, reflection, and support peeling.  It does not yet turn the local
left-frontier theorem into a global injective ancestry.
