# Exchange and rerouting lemmas

## Scope

Fix a real cutoff path DAG \(G(x,p,H)\).  All paths below use actual defect
vertices and nearest-neighbour edges.  Colours are attached only to charged
arrivals and equal

\[
\chi((t-1,j),(t,i))
=\bigl([i-t,i+t]\cap[-W,W],\,t\bmod p\bigr).
\]

The objective relevant to S1 first minimizes repeated-colour excess, not
charge:

\[
\Omega(P)=\left(
\sum_\gamma\max(0,m_\gamma(P)-1),
\#\{\gamma:m_\gamma(P)>1\},
\sum_{\text{successive equal-colour pairs}}(t-s),
\operatorname{charge}(P),
\operatorname{code}(P)
\right).
\]

`PROVED.` A minimizer exists because the cutoff DAG has finitely many paths.

## Valid exchanges

### Common-vertex splice

`PROVED.` Suppose two paths \(P,Q\) occupy the same spacetime vertex at time
\(u\).  Then

\[
P_{\leq u}Q_{\geq u}
\quad\text{and}\quad
Q_{\leq u}P_{\geq u}
\]

are real causal paths.

The proof is immediate but important: all retained vertices are real defects;
the prefix and suffix use their original valid edges; and the two pieces meet
at the same coordinate and time.

`PROVED.` If the charged-colour set of \(P_{\leq u}\) is contained in that
of \(Q_{\leq u}\), every injective continuation valid after \(Q_{\leq u}\)
is also valid after \(P_{\leq u}\).  This is the exact prefix-dominance
exchange used by the optimal-multiplicity dynamic program.

### Crossing exchange

`PROVED.` The only strict crossing of two integer nearest-neighbour edges has
the form

\[
a\longrightarrow a+1,\qquad a+1\longrightarrow a.
\]

They may be uncrossed as

\[
a\longrightarrow a,\qquad a+1\longrightarrow a+1
\]

and the two suffixes exchanged.  All four endpoint vertices are already real
defects, so the new edges are valid DAG edges.

`UNKNOWN.` Crossing exchange need not improve \(\Omega\).  On one side of the
centre it can replace one inward, uncharged arrival by a stationary, charged
arrival and thereby introduce a new collision.  It is therefore a valid
path operation, not a monotonicity theorem.

## Geometry of a repeated colour

Let equal charged colours occur at times \(s<t\) on one path.

`PROVED.`

1. \(t-s\) is a positive multiple of \(p\).
2. The nested support-intersected cones are constant throughout
   \([s,t]\).
3. A strict-interior cone cannot repeat, because its two endpoints determine
   both coordinate and absolute time.

On the right side, a nonempty proper plateau is one of:

* \([-W,b]\): the path moves inward one unit at every step, so its later
  arrival is not charged;
* \([a,W]\): the path moves outward one unit at every step.

The left-side statement is reflected.  Hence two charged equal-colour
arrivals with a proper nonempty cone must lie on a same-side-clipped,
unit-speed outward segment.

`PROVED.` That collision interval is the unique nearest-neighbour segment
between its spacetime endpoints:

\[
|i_t-i_s|=t-s.
\]

It cannot be replaced while keeping the two collision vertices fixed.
A repair must leave before time \(s\), rejoin after time \(t\), or select
another target.

The remaining plateau types are the empty cone and the full support cone.
Neither supplies a local geodesic replacement theorem.

## Exact Rule 30 example

`PROVED_BOUNDED.`  Take

\[
p=2,\quad W=9,\quad
x=\{-9,-7,-1,5\},\quad H=13,
\]

and target the real cutoff defect \(-1\).  This target is not the positive
tie-breaking nearest target.  The minimum charge is 3 and there are exactly
16 minimum-charge paths.  Exactly one collides:

```text
-9 -8 -7 -6 -5 -4 -3 -2 -2 -3 -4 -3 -2 -1
```

Its charged arrivals at \((-2,8)\) and \((-4,10)\) both have colour

\[
([-9,6],0).
\]

The collision interval

```text
-2 -3 -4
```

is the unique geodesic between those vertices.  A valid repair instead
leaves the original path at \((-3,6)\) and rejoins at \((-3,11)\):

```text
colliding: -3 -2 -2 -3 -4 -3
repairing: -3 -4 -3 -3 -4 -3
```

Both segments have charge 3; the replacement has no repeated colour.

At the equal-colour vertices the product state is `01` in both cases, but
the predecessor neighbourhood pairs are respectively

```text
time 8:  A=101, B=011
time 10: A=000, B=001
```

`REFUTED.` Equal cone, phase, and product state do not imply equal local
spacetime slabs.  Consequently those data do not justify direct temporal
cycle deletion.

## Rule 30 left-frontier lemmas

Let

\[
\ell_t=\max\{i<0:d_i(t)=1\}
\]

when a negative defect exists.

### Forced flight

`PROVED.` If \(d_0(t)=0\) and \(\ell_t\leq-2\), then

\[
\ell_{t+1}=\ell_t+1.
\]

For the child at \(\ell_t+1\), the two centre and right inputs agree while
the left inputs differ.  Rule 30 is left-permutive, so the child outputs
differ.  Every more-right negative child has three agreeing parents and
therefore agrees.  This proves equality, not merely a speed bound.

Thus the closest negative frontier makes a deterministic unit-speed inward
flight until it reaches \(-1\).  Every edge of that flight is uncharged.

### The \(-1\) gate

`PROVED.` If

\[
d_0(t)=d_0(t+1)=0,\qquad \ell_t=-1,
\]

then

\[
A_0(t)=B_0(t)=0,\qquad d_1(t)=1.
\]

Write the two centre neighbourhoods as
\((l,a,r)\) and \((l\oplus1,a,r\oplus d_1)\).
Equality of their Rule 30 outputs requires the OR terms to differ and cancel
the left-input flip.  This occurs exactly when \(a=0\) and \(d_1=1\).
All four satisfying neighbourhood-pair cases were checked independently.

`REFUTED.` The reflected forced-flight statement is false.  Rule 30 is not
right-permutive:

```text
A neighbourhood 010 -> 1
B neighbourhood 011 -> 1
```

The rows differ only in the right input, but the child outputs agree.

These lemmas explain why left and right target selectors behave differently.
They do not select an injective ancestry across successive \(-1\) gates.

## Status of the desired exchange theorem

The tempting statement

> Every repeated-colour path has a common-vertex detour that lowers
> \(\Omega\)

is `UNKNOWN` and is too strong without further hypotheses.  The repeated
proper-cone interval itself is a unique geodesic, while equal labels do not
identify equal local slabs.

The strongest surviving Rule 30-specific form is:

> `CONJECTURED.`  Among minimum-charge paths to the closest available
> negative cutoff defect, one can choose a path with no repeated
> cone-phase colour.

When no negative defect exists at the cutoff, the sole available positive
side is used.  This selector survived the exact \(p=2,W=9\) audit, but no
gate-to-gate rerouting lemma has been proved.

The exact remaining exchange obligation is to join consecutive forced
left-frontier flights across a \(-1\) gate while either preserving unused
colours or strictly improving the prefix-colour antichain.
