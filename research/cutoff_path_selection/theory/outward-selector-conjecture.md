# The left-preferred outward-parent selector

## Definition

At cutoff time \(H\):

1. if a negative defect exists, choose the closest negative defect;
2. otherwise choose the closest positive defect;
3. backtrack from a negative target by choosing the minimum-coordinate valid
   defect parent at every layer;
4. backtrack from a positive target by choosing the maximum-coordinate valid
   defect parent.

Call the resulting deterministic path \(P^{\mathrm{out}}\).

`PROVED.` The child-defect parent property makes the selector well-defined.
Centre agreement makes the selected path stay on the target's side of zero.
No minimum-charge hypothesis is used.

## Candidate theorem

> `CONJECTURED.` For every admissible Rule 30 cutoff instance,
> \(P^{\mathrm{out}}\) has pairwise distinct charged cone-phase colours.

If true, the inherited cutoff theorem immediately gives

\[
H\leq W+p+2p(2W+2)
=(4p+1)W+5p
\]

and hence \(M(p,W)<\infty\) for every \(p,W\).

## Exact evidence

`PROVED_BOUNDED.` The selector was evaluated on:

* every admissible cutoff for \(1\leq p\leq6,\ 0\leq W\leq8\);
* every admissible cutoff for \(p=2,W=9\).

Totals:

```text
configuration-period pairs: 1,572,805
admissible cutoffs:          1,567,864
selector collisions:        0
```

The domains overlap only in neither row: the hostile \(W=9\) domain is
outside the approved \(W\leq8\) grid.

The opposite parent choice is not equivalent.  At \(p=2,W=9\), backtracking
from the closest negative target by the rightmost parent collides in 503
cutoffs.  A first example is word 4433 at \(H=7\):

```text
rightmost-parent: -5 -4 -3 -4 -5 -6 -7 -6   (collision)
outward-parent:  -11 -12 -11 -10 -9 -8 -7 -6 (injective)
```

Thus the selector is structurally specific, not merely another tie rule.

## Collision normal form

Assume \(P^{\mathrm{out}}\) has two equal charged colours at times \(s<t\).
The cone plateau classification leaves three cases.

### E. Empty cone

\[
K_A(i_u,u)=\varnothing\qquad(s\leq u\leq t).
\]

Here the earlier component \(A\) is zero on the path, while the defect is
carried by \(B\).  `UNKNOWN.` No argument yet bounds repeated charged
arrivals before the selected ancestry turns back toward the closest cutoff
defect.

### F. Full cone

\[
K_A(i_u,u)=[-W,W]\qquad(s\leq u\leq t).
\]

The fixed-support label has lost all spatial resolution.  `UNKNOWN.` The
outward-parent rule has not yet been shown to prevent a repeated phase after
the cone saturates.

### C. Proper same-side clipped cone

For a negative selected path the interval is \([-W,b]\), and

\[
i_{u+1}=i_u-1\qquad(s\leq u<t).
\]

`PROVED.` At every step internal to this ballistic collision interval, the
three possible defect parents at the previous layer have pattern

```text
coordinate: child-1 child child+1
defect:         0      0      1
```

because the selector chose the minimum-coordinate parent, yet the actual
parent is `child+1`.  Thus no more-outward or stationary defect parent
exists.

Using the independently verified disagreement formula

\[
d'_i=d_{i-1}\oplus d_i\oplus d_{i+1}
\oplus A_i d_{i+1}\oplus A_{i+1}d_i\oplus d_i d_{i+1},
\]

the pattern \(001\) gives

\[
d'_i=1\oplus A_i.
\]

Since the child is a defect, necessarily

\[
A_i=B_i=0
\]

at every corresponding parent-layer centre cell.  Hence a proper collision
would force a zero diagonal together with the `001` defect-parent strip.

`UNKNOWN.` The time-shift identity \(B(t)=A(t+p)\), finite initial support,
and centre agreement have not yet been combined to rule out this strip.

The positive fallback is reflected geometrically but not dynamically:
Rule 30's left permutivity makes its local parent pattern `100` behave
differently.  A proof should therefore keep the left-preferred convention.

## Relation to the left frontier

`PROVED.` Exposed closest-negative defects at coordinates at most \(-2\)
make forced uncharged inward flights.  A flight reaching \(-1\) while centre
agreement continues must pass through the zero-centre/\(+1\)-defect gate.

The selector can travel behind an exposed frontier before later becoming
the selected cutoff ancestry.  The frontier theorem therefore explains
long uncharged stretches but does not by itself forbid cases E, F, or C.

## Precise proof obligation

It is sufficient to prove:

> No real time-shift product
> \((F^t(x),F^{t+p}(x))\), with fixed finite initial support and centre
> agreement through \(H\), can realize E, F, or C on the
> left-preferred outward-parent ancestry.

A weaker proof may show that each realization consumes a secondary bounded
rank.  If each colour repeats at most \(k(p,W)\), the inherited bound still
proves finiteness.

No optional mathematical package would materially help this obligation at
present.  It is a local-to-global Rule 30 lemma, not a graph-enumeration or
symbolic-algebra bottleneck.
