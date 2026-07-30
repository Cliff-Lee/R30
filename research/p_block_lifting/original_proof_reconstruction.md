# Reconstruction and strengthening of the original proof

## Proof strategy

Prescribe a constant centre word and treat the initial cells to its right as
parameters.  Rule 30 is left-permutive, so the centre word and right initial
word uniquely reconstruct the missing left triangle.  For trace value one,
the reconstructed negative row is the fixed alternating pattern.  For trace
value zero, it is determined solely by the position of the first positive
one.  A finite-support row exists exactly until one of these reconstructed
patterns first conflicts with the zero boundary to the left.  Optimizing
that first conflict gives the exact asymmetric horizon and all extremizers.

## Setup

For \(L,R\geq0\), let
\[
\mathcal X_{L,R}=\{x\ne0:\operatorname{supp}(x)\subseteq[-L,R]\}
\]
and let \(M_1(L,R)\) be the greatest \(H\geq0\) for which some
\(x\in\mathcal X_{L,R}\) has constant centre trace at times
\(0,\ldots,H+1\).

Define
\[
e(L)=\min\{k>L:k\text{ even}\},\qquad
o(L)=\min\{k>L:k\text{ odd}\}.
\]
Thus \(\{e(L),o(L)\}=\{L+1,L+2\}\).

## Reconstruction lemmas

The exact left inverse is
\[
u_{t,j-1}=u_{t+1,j}\oplus(u_{t,j}\lor u_{t,j+1}).
\]
It proves finite-cone existence and uniqueness by filling columns from right
to left; ordinary causality proves that any extension of the initial cone
realizes the prescribed finite trace.

If the trace is one through time \(T\), then
\[
u_{t,-k}=1\iff k\text{ is even}\qquad(t+k\leq T).
\]
Therefore the first left-boundary conflict occurs at distance \(e(L)\).

If the trace is zero, let \(m\) be the first positive index with \(x_m=1\).
If no such \(m\) exists, reconstruction gives the zero configuration.  If
it exists, the initial negative row satisfies
\[
x_{-k}=
\begin{cases}
0,&k<m,\\
1,&k=m,\\
1,&k>m\text{ odd},\\
0,&k>m\text{ even}.
\end{cases}
\]
Equivalently this is the original \(A_k/E_k\) formula.  Hence the first
left-boundary conflict is
\[
K_L(m)=
\begin{cases}
m,&m>L,\\
o(L),&m\leq L.
\end{cases}
\]

## Strengthened exact theorem

**PROVED.** For all \(L,R\geq0\),
\[
M_1(L,R)=
\begin{cases}
L,&R=0,\ L\text{ even},\\
L-1,&R=0,\ L\text{ odd},\\
\max\{L,R-2\},&R\geq1.
\end{cases}
\tag{1}
\]

### Upper bound

A constant-one trace through time \(T\) requires \(T<e(L)\), hence
\(H=T-1\leq e(L)-2\).

For a constant-zero trace with \(T\leq L\), one already has
\(H=T-1\leq L-1\), below every claimed bound.  Assume \(T>L\), so
reconstruction reaches every allowed negative cell.  Nonzeroness then
requires a first positive 1 at some \(m\leq R\).  It requires
\(T<K_L(m)\).  If \(m\leq L\), then \(K_L(m)=o(L)\); if \(m>L\), then
\(K_L(m)=m\leq R\).  Thus for \(R\geq1\),
\[
H\leq\max\{e(L),o(L),R\}-2
=\max\{L+2,R\}-2.
\]
For \(R=0\), the zero branch has \(H\leq L-1\); combining it with the
one-branch bound \(e(L)-2\) gives the first two cases of (1).

### Lower bound

- For \(R=0\), truncate the constant-one alternating negative ray.  It
  realizes horizon \(e(L)-2\).
- For \(R\geq1\) and \(L\geq R-2\): if \(L\) is even, use the same one-trace
  construction; if \(L\) is odd, prescribe a zero trace and put the first
  positive 1 at site 1.  Both realize horizon \(L\).
- For \(R-2>L\), prescribe a zero trace and use the singleton at site \(R\).
  Its influence first reaches the centre after the required constant prefix,
  realizing horizon \(R-2\).

These constructions meet the upper bounds.

## Exact asymmetric extremizer count

Let \(C(L,R)\) count rows attaining (1).  **PROVED:**
\[
C(L,R)=
\begin{cases}
1,&R=0,\\
2^R,&0<R<L+2,\ L\text{ even},\\
2^R-1,&0<R\leq L,\ L\text{ odd},\\
2^R-2,&R=L+1,\ L\text{ odd},\\
2^R+1,&R=L+2,\ L\text{ even},\\
2^R-3,&R=L+2,\ L\text{ odd},\\
1,&R>L+2.
\end{cases}
\tag{2}
\]

For the one-trace branch all \(R\) positive cells are free whenever that
branch attains the maximum.  For the zero-trace branch, a right word with
first 1 at \(m\) is extremal exactly when \(K_L(m)>M_1(L,R)+1\); there are
\(2^{R-m}\) words with first 1 at \(m\).  Summing this geometric series in
the regimes \(R<L+2\), \(R=L+2\), and \(R>L+2\) gives (2).  The two trace
branches are disjoint.

At \(L=R=W\), (1) becomes \(M_1(W,W)=W\), and (2) becomes the original
\(2^W\)/\(2^W-1\) parity formula.

## Independent checks

`experiments/check_asymmetric_p1.py` uses a local literal Rule 30 table and
exhaustively enumerates all nonzero rows for \(0\leq L,R\leq5\).  It matches
both formulas (1) and (2).  This detects indexing and counting errors but is
not part of either proof.

## Failed strengthenings

- Reflection cannot identify \(L\) and \(R\): Rule 30 is not
  reflection-symmetric.
- Left permutivity alone does not imply (1); the constant-zero first-one
  formula is Rule-30-specific.
- Blocking time by \(p>1\) preserves extreme-left permutivity but produces a
  wider dependency rule and does not reproduce the constant-trace formulas.
- The same argument does not settle the finite-support alternating-centre
  problem.

## Comparison of proof presentations

### A. Direct spacetime induction

The one-step agreement triples are exactly `000`, `010`, `011`, and `101`.
Propagating them leftward proves the constant-one alternating columns and
the all-zero prefix nonerasure.  This is a complete route, but the
constant-zero parity split becomes harder to organize because the right
prefix is repeatedly evolved.

### B. Left-permutive reconstruction

Solving each local equation for the missing left cell isolates the exact
Boolean recurrence and exposes the first forbidden boundary 1.  It has the
fewest auxiliary states and cleanly separates standard reconstruction from
Rule-30-specific fibre evaluation.  This is the chosen main proof.

### C. Block/transducer formulation

For period one, one can regard the four agreement triples as a local
transducer and track the first positive 1.  The resulting state description
is equivalent to the \(A_k/E_k\) formulas and is not shorter.  Under
time-blocking for \(p>1\), the state width grows and the same quotient is not
closed.  This presentation adds no theorem and is omitted.

### D. Minimal-counterexample formulation

Choosing a shortest or lightest putative boundary-compatible row does not
simplify the nonlinear right-prefix dependence.  The exact first-one
classification subsumes such a descent and gives the contradiction directly.

The reconstruction proof is therefore the shortest complete and most
generalizable presentation.
