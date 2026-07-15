# Local constraints and trace reconstruction

## Orientation and full truth table

Coordinates increase to the right.  At position `j`, the ordered inputs are
`(left, centre, right)=(u_{t,j-1},u_{t,j},u_{t,j+1})`, and

\[
f(\ell,c,r)=\ell\oplus(c\lor r).
\]

| `lcr` | `f(l,c,r)` | agrees with `c`? | consequence when it agrees |
|---|---:|---:|---|
| 000 | 0 | yes | `r=0 => l=0` |
| 001 | 1 | no | forbidden |
| 010 | 1 | yes | `c=1 => l=0` |
| 011 | 1 | yes | `c=1 => l=0` |
| 100 | 1 | no | forbidden |
| 101 | 0 | yes | `c=0,r=1 => l=1` |
| 110 | 0 | no | forbidden |
| 111 | 0 | no | forbidden |

Thus the four permitted agreement triples are exactly

\[
000,\quad010,\quad011,\quad101.
\]

The one-step defect at a cell is

\[
d_{t,j}=u_{t,j}\oplus u_{t+1,j}
=u_{t,j-1}\oplus u_{t,j+1}\oplus
u_{t,j}u_{t,j+1}.
\]

Consequently `d_{t,j}=0` is equivalent to

\[
u_{t,j-1}=u_{t,j+1}(1\oplus u_{t,j})
=u_{t,j+1}\wedge\neg u_{t,j}.
\]

This separates all deterministic implications from branching:

- right `0` forces left `0`;
- centre `1` forces left `0`, while the right bit is free;
- centre `0` makes left equal right;
- the permitted triples branch only in the right bit of `010/011`.

The proof does not assume that the defect field is itself an elementary
cellular automaton.  The displayed identity still depends on the underlying
row `u_t`.

## Left-permutive inversion

Rule 30 is left-permutive.  Every valid spacetime patch satisfies

\[
u_{t,j-1}=u_{t+1,j}\oplus
          (u_{t,j}\lor u_{t,j+1}).
\]

Therefore a prescribed temporal trace at `j`, together with the spacetime to
its right, uniquely reconstructs the next column to its left.  Iterating fills
a triangular patch.  Conversely, the cells reconstructed with this equation
satisfy every local Rule 30 equation in that patch, so the reconstruction is
an equivalence, not only a necessary condition.

## Constant-one trace

If `u_{t,0}=1` for `0<=t<=T`, the truth table first forces column `-1` to be
zero through time `T-1`.  A zero column forces its two neighbours to agree;
the next column is therefore one.  Repeating gives

\[
u_{t,-k}=\begin{cases}1,&k\text{ even},\\0,&k\text{ odd},\end{cases}
\qquad 0\le t\le T-k.
\]

In particular, the forced initial left row is independent of every bit to the
right of the centre.

## Constant-zero trace

For a right word `r=(r_1,r_2,...)`, define

\[
P_0=0,\qquad
P_{2m+1}=\bigvee_{i=1}^{2m+1}r_i,\qquad
P_{2m}=r_{2m}\wedge\bigwedge_{i=1}^{2m-1}\neg r_i.
\]

If `u_{t,0}=0` through time `T`, trace reconstruction gives

\[
u_{t,-k}=P_k(u_{t,1},\ldots,u_{t,k})
\quad(0\le k\le T-t).
\]

The finite Boolean identity used in the induction is as follows.  Put `r_0=0`
and `r'_i=f(r_{i-1},r_i,r_{i+1})`.  Then

\[
P_{k+1}(r)=P_k(r')\oplus(P_k(r)\lor P_{k-1}(r)).
\]

Its proof uses the prefix lemma

\[
\bigvee_{i=1}^{n}r'_i=\bigvee_{i=1}^{n+1}r_i.
\]

Indeed, `r'_1,...,r'_n` are all zero iff `r_1,...,r_{n+1}` are all zero.  In
the forward direction, `r'_1=f(0,r_1,r_2)=r_1\lor r_2=0`, after which the same
argument propagates across the prefix.  The reverse direction is immediate.

For odd `k`, the recurrence is “OR after one step XOR OR before one step”,
which detects a first one at `k+1` and yields the even formula.  For even `k`,
`P_k(r')` detects a first one entering at `k+1`; XOR with the OR of the old
prefix yields the odd formula.  These are all cases.

The interpretation is especially simple.  If the first positive one is at
coordinate `m`, then the forced negative row is zero up to distance `m-1`, is
one at distance `m`, and thereafter is one at every odd distance and zero at
every even distance.  If there is no positive one, the forced negative row is
zero.

## Symmetry audit

No witness normalization by reflection or complementation is valid:

- reflection fails because `f(0,1,1)=1` but `f(1,1,0)=0`;
- complement conjugacy fails already at `000`: `f(111)=0`, whereas
  `1-f(000)=1`.

Rule 30 commutes with spatial translations, but translating a row also moves
the observed site and support interval.  It is not a symmetry of this fixed
centre, fixed `[-W,W]` optimization problem.  The witness table therefore
uses no quotient or normalization.
