# Proof development: `M(1,W)=W`

## Theorem with the project endpoint convention

For every integer `W>=0`, among nonzero configurations supported on the
inclusive interval `[-W,W]`, the largest inclusive horizon `H` for which

\[
F^s(x)_0=F^{s+1}(x)_0\quad(0\le s\le H)
\]

is `H=W`.  Thus a witness at `H=W` has a constant centre column at times
`0,...,W+1`; ruling out `H=W+1` means ruling out a constant centre column at
times `0,...,W+2`.

## Lower bound

Let `q=W mod 2` and define a left-infinite configuration `y` by

\[
y_j=1\quad\Longleftrightarrow\quad j\le q\text{ and }j\equiv q\pmod 2.
\]

The alternating ray through `q` is invariant.  Away from its right endpoint,
each one sees `010` and each zero sees `101`, so both are fixed.  At the
endpoint `q`, the left and centre inputs are `0,1`; hence
`f(0,1,r)=1` for either value of the evolving right neighbour.  Induction on
time proves that every coordinate `j<=q` retains its initial value forever.
In particular, the centre is constantly `1-q`.

Now truncate only the left end:

\[
\operatorname{supp}(x^{(W)})=
\{-W,-W+2,\ldots,q\}.
\]

This row is nonzero and supported on `[-W,W]`.  It agrees with `y` at every
coordinate `j>=-W-1`; the first discrepancy is at `-W-2`.  Radius-one finite
dependence says that a centre value at time `t` sees only initial coordinates
`[-t,t]`.  Therefore

\[
F^t(x^{(W)})_0=F^t(y)_0=1-q\qquad(0\le t\le W+1).
\]

These are exactly the centre values needed for all equalities with
`0<=s<=W`.  Hence `M(1,W)>=W`.  This includes `W=0`, where the witness is the
single occupied centre cell and the equality is between times zero and one.

## Trace reconstruction

Write `u_{t,j}=F^t(x)_j`.  Left permutivity gives

\[
u_{t,j-1}=u_{t+1,j}\oplus(u_{t,j}\lor u_{t,j+1}). \tag{1}
\]

Given a centre trace through time `T` and the initial cells `x_1,...,x_T`, the
right half of the finite cone is computed forward.  Equation (1) then fills
columns `-1,-2,...,-T`, with successively shorter time ranges.  This is unique.
Conversely every filled cell satisfies the Rule 30 equation from which (1)
was solved, so the reconstructed triangle realizes the prescribed trace.  No
initial cell outside `[-T,T]` can influence it.

### Centre value one

Suppose `u_{t,0}=1` for `0<=t<=T`.  The local rule at the centre forces
`u_{t,-1}=0` for `t<T`.  A zero column forces its left and right neighbours to
agree, so column `-2` is one over the next shorter time range.  Repeating gives

\[
u_{t,-k}=1\iff k\text{ is even}\qquad(t+k\le T). \tag{2}
\]

### Centre value zero

For `k>=0`, define

\[
P_0=0,
\quad P_k(r_1,\ldots,r_k)=
\begin{cases}
\bigvee_{i=1}^{k}r_i,&k\text{ odd},\\
r_k\wedge\bigwedge_{i=1}^{k-1}\neg r_i,&k>0\text{ even}.
\end{cases} \tag{3}
\]

We claim that a zero centre trace through time `T` forces

\[
u_{t,-k}=P_k(u_{t,1},\ldots,u_{t,k})\qquad(t+k\le T). \tag{4}
\]

For `k=0` this is the hypothesis, and for `k=1` it is the local implication
`left=right` at a zero centre.  For the induction, set
`r_i=u_{t,i}`, `r_0=0`, and
`r'_i=f(r_{i-1},r_i,r_{i+1})=u_{t+1,i}`.  Equation (1) and the induction
hypothesis reduce the next case to

\[
P_{k+1}(r)=P_k(r')\oplus(P_k(r)\lor P_{k-1}(r)). \tag{5}
\]

The needed finite identity follows from

\[
\bigvee_{i=1}^{n}r'_i=\bigvee_{i=1}^{n+1}r_i. \tag{6}
\]

To prove (6), observe that an all-zero input block gives an all-zero output
prefix.  Conversely, `r'_1=f(0,r_1,r_2)=r_1\lor r_2`; if it and all following
outputs through `r'_n` are zero, the same argument successively forces
`r_1,...,r_{n+1}` to be zero.

If `k` is odd, `P_k(r)\lor P_{k-1}(r)` is the OR of the first `k` inputs, while
`P_k(r')` is, by (6), the OR through input `k+1`.  Their XOR is one exactly when
the first one is at `k+1`, which is the even formula for `P_{k+1}`.  If `k` is
even, `P_k(r')` is one exactly when the first `k` inputs are zero and input
`k+1` is one; XOR with the OR of the first `k` inputs gives the OR through
`k+1`, the odd formula.  This proves (5) and (4).

## Upper bound

Assume for contradiction that a nonzero `x` supported on `[-W,W]` has constant
centre value `a` at all times `0,...,W+2`.  This is precisely a putative witness
at inclusive horizon `H=W+1`.

If `a=1`, one of `W+1,W+2` is even.  Call it `k`.  It satisfies `k<=W+2` and
`k>W`, so (2) forces `x_{-k}=1` outside the permitted support, a contradiction.

If `a=0`, choose the odd integer

\[
k=\begin{cases}W+1,&W\text{ even},\\W+2,&W\text{ odd}.
\end{cases}
\]

Again `W<k<=W+2`, so support gives `x_{-k}=0`.  Formula (3) at this odd `k`
then says

\[
0=x_{-k}=\bigvee_{i=1}^{k}x_i.
\]

All positive cells in the support are zero.  Formula (3) for every
`1<=j<=W` now also gives `x_{-j}=0`, while `x_0=a=0`.  Hence `x` is the zero
configuration, contradicting admissibility.

No witness exists at `H=W+1`, so `M(1,W)<=W`.  Together with the construction,
this proves `M(1,W)=W` for every `W>=0`.

## Complete extremal classification

The same lemmas classify every witness at `H=W`.

- If `W` is even, the centre must be one, the row from `-W` through `0` is
  `1010...1`, and the `W` positive cells are arbitrary.  There are `2^W`
  extremal witnesses.
- If `W` is odd, the centre must be zero.  The `W` positive cells form an
  arbitrary nonzero word, and (3) uniquely reconstructs the negative cells.
  There are `2^W-1` extremal witnesses.

For necessity, apply (2) or (3) at the first exterior site `-(W+1)`.  For
sufficiency, use the converse part of triangular trace reconstruction; in the
odd case the even formula at `k=W+1` vanishes because `x_{W+1}=0`.  The all-zero
right word is excluded exactly because it reconstructs the all-zero row.

Thus the witness is unique for `W=0,1`, first becomes nonunique at `W=2`, and
every extremal witness has `x_{-W}=1`.  Every even-width extremal centre trace
is `1` through time `W+1`, and every odd-width extremal trace is `0` through
that time.  The upper bound forces the next centre value to flip.

## Computation versus proof

The proof above uses no certified transition result.  Exhaustive enumeration
through `W=10` independently gives counts

`1, 1, 4, 7, 16, 31, 64, 127, 256, 511, 1024`,

exactly the classification formula.  All local Boolean identities were tested
on every assignment through depth 10, and the closed-form witness was directly
simulated through `W=256`.  These checks search for indexing and case-split
errors; they are not premises of the theorem.
