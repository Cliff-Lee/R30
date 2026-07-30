# Independent collision classification

## Conclusion

`PROVED.` The geometric classification into empty, full, and proper clipped
cones is exhaustive.

`REFUTED.` The stronger inherited claim that every proper selector collision
has the negative-side `001`/forced-`00` normal form is exhaustive.  A
positive fallback selector collision has the distinct `100` normal form and
does not force a zero diagonal.

Accordingly the closure audit uses four algebraic cases:

1. E: repeated empty cone;
2. F: repeated full cone;
3. C-: negative-side proper ballistic `001`/`00`;
4. C+: positive-side proper ballistic `100`.

The fourth case is a missing proof obligation, not a finite-support
counterexample to the selector.

## Geometry

For a path coordinate \(i_t\), define the raw endpoints

\[
L_t=i_t-t,\qquad R_t=i_t+t.
\]

Nearest-neighbour motion gives

\[
L_{t+1}\leq L_t,\qquad R_{t+1}\geq R_t.
\]

Thus the clipped cones

\[
K_t=[L_t,R_t]\cap[-W,W]
\]

are nested.

Suppose two charged arrivals at \(s<t\) have equal cone-phase labels.  Then:

* \(t-s\) is a positive multiple of \(p\), so it cannot be smaller than
  \(p\);
* \(K_s=K_t\);
* nestedness forces \(K_u=K_s\) for every \(s\leq u\leq t\).

Cone transitions such as empty-to-proper, proper-to-full, or empty-to-full
therefore cannot occur inside a collision plateau.  Equal clipped intervals
with different raw cones are allowed and are precisely what clipping
records; the endpoint argument below uses the raw endpoints.

If the common cone is neither empty nor full:

* a strict-interior interval determines its radius and hence absolute time,
  so it cannot recur at \(s<t\);
* a left-clipped interval \([-W,b]\) has constant \(R_u=b\), forcing
  \(i_{u+1}=i_u-1\);
* a right-clipped interval \([a,W]\) has constant \(L_u=a\), forcing
  \(i_{u+1}=i_u+1\).

Because the later endpoint is a charged arrival and the path cannot cross
the defect-free centre, a left-clipped collision lies on the negative side
and a right-clipped collision lies on the positive side.

This proves the geometric trichotomy, including support endpoints,
\(p=1\), short horizons, and \(W=0\).  When \(W=0\), every nonempty cone is
full, so no proper case exists.

## Selector parent patterns

### Negative preferred side

During a negative proper collision, the forward step is

\[
c+1\longrightarrow c.
\]

Backtracking chose \(c+1\), even though the selector chooses the
minimum-coordinate available parent.  Therefore the defect indicators at
the three parent candidates

\[
(c-1,c,c+1)
\]

are exactly

\[
001.
\]

Substitution in the exact disagreement rule gives

\[
d'_c=1\oplus A_c.
\]

Since the child is a defect, \(A_c=0\); since \(d_c=0\), also \(B_c=0\).
This is the forced `00` diagonal.

### Positive fallback side

During a positive proper collision, the forward step is

\[
c-1\longrightarrow c.
\]

The selector chooses the maximum-coordinate parent, so the parent defect
pattern is

\[
100.
\]

Rule 30 is left-permutive, and substitution gives

\[
d'_c=1
\]

independently of the \(A\)-state.  No zero diagonal follows.

A four-by-four local product truth-table audit finds four output-defect
neighbourhood pairs for `001`, all with centre product state `00`, and eight
for `100`, with both possible centre values.

## Positive fallback is a real logical branch

The positive selector is used when the time-\(H\) defect layer has no
negative defect.  This can occur at early cutoffs when the actual initial
support lies sufficiently far to the right inside the declared symmetric
bound.  The centre-agreement and finite-support hypotheses do not by
themselves identify it with the negative case, because reflection is not a
Rule 30 symmetry.

`PROVED_BOUNDED.` A real finite-support positive proper collision exists on a
nonselected path: for \(x=\{10\}\), \(p=2\), declared \(W=14\), and
\(0\leq t\leq4\), the outer ray \(i_t=12+t\) has constant clipped cone
\([12,14]\), repeated phases, and the `100` pattern.  The deterministic
selector instead follows \(8,7,6,5,4\), so this is not a counterexample to
the selector theorem.  It proves that the `100` branch cannot be removed by
local consistency or finite support alone.

## Independent bounded verification

`PROVED_BOUNDED.` A dependency-free enumeration checked all fixed-sign
nearest-neighbour paths for

\[
0\leq W\leq3,\quad1\leq p\leq4,\quad1\leq H\leq7.
\]

Every equal charged cone-phase pair fell into exactly one of E, F, C-, C+.
The check is geometric and deliberately does not claim that its synthetic
paths are Rule 30 product orbits.
