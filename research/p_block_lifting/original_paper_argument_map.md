# Argument map of the original manuscript

## Main question and theorem

For a nonzero Rule 30 configuration supported in `[-W,W]`, the manuscript
defines \(M(p,W)\) as the greatest inclusive horizon \(H\) for which the
centre satisfies
\[
F^s(x)[0]=F^{s+p}(x)[0]\qquad(0\leq s\leq H).
\]

The headline mathematical theorem is:

**PROVED.** For every \(W\geq0\),
\[
M(1,W)=W.
\]

The associated extremizer theorem states:

**PROVED.** The number of rows attaining \(M(1,W)\) is \(2^W\) for even
\(W\) and \(2^W-1\) for odd \(W\).

The higher-shift grid is a certified finite computation, not part of either
proof.

## Definitions in dependency order

1. Rule 30:
   \(f(\ell,c,r)=\ell\oplus(c\lor r)\).
2. Global synchronous map \(F\) on \(\{0,1\}^{\mathbb Z}\).
3. Centre trace \(c_x(t)=F^t(x)[0]\).
4. Nonzero support class
   \(\mathcal X_W=\{x\ne0:\operatorname{supp}(x)\subseteq[-W,W]\}\).
5. Inclusive agreement predicate \(\mathcal E(p,W,H)\).
6. Extremal horizon \(M(p,W)\).
7. Finite reconstruction cone \(\Delta_T\).
8. Constant-zero prefix functions \(A_k,E_k,P_k\).
9. Extremizer set \(\mathcal A_W\) and count \(N_W\).

## Minimal proof chain

1. **Radius-one causality.** The centre at time \(t\) depends only on
   initial sites in `[-t,t]`.
2. **Left inverse.**
   \[
   u_{t,j-1}=u_{t+1,j}\oplus(u_{t,j}\lor u_{t,j+1}).
   \]
3. **Finite-cone reconstruction.** A centre trace and right initial word
   uniquely determine the left triangle; any extension of the reconstructed
   initial interval realizes the finite trace.
4. **Invariant alternating ray.** A left-infinite alternating ray ending
   in 1 is invariant, even with arbitrary evolution to its right.
5. **Lower bound.** Truncating this ray at the left delays the first
   discrepancy until time \(W+2\), giving horizon \(W\).
6. **Constant-one formula.** A constant-one trace forces alternating
   negative columns, with \(x_{-k}=1\) exactly for even \(k\).
7. **Prefix nonerasure.** With zero left boundary, a Rule 30 output prefix
   is all zero iff the input prefix plus one right cell is all zero.
8. **Constant-zero formula.** For a right word \(r\),
   \[
   x_{-k}=
   \begin{cases}
   \bigvee_{i\leq k}r_i,&k\text{ odd},\\
   r_k\land\bigwedge_{i<k}\neg r_i,&k>0\text{ even}.
   \end{cases}
   \]
9. **Upper bound.** At horizon \(W+1\), a one trace forces a 1 beyond the
   left boundary; a zero trace either violates that boundary or forces the
   entire row to zero.
10. **Enumeration.** At horizon \(W\), exactly one of the two constant
    traces is boundary-compatible, leaving \(W\) free right bits, with the
    zero row excluded in the odd case.

## Roles of the hypotheses

- **Finite support:** supplies zero cells outside both ends of the initial
  interval.  The left boundary creates the obstruction; the right boundary
  controls which constant-zero fibres survive.
- **Boundary width/support radius:** fixes the first exterior distance at
  which \(P_k\) or the alternating one-trace pattern must vanish.
- **Temporal period:** only \(p=1\) is proved; it means one constant trace
  word.  Blocking does not make the proof valid for \(p>1\).
- **Left permutivity:** gives unique sideways reconstruction, but not the
  support obstruction by itself.
- **Rapid left expansivity:** used only in related work, not in the proof.
- **Trace width:** the theorem uses one temporal column.  Jen/Kopra results
  generally require width two for Rule 30.
- **Computation:** none in the theorem or enumeration.  Computation audits
  Boolean identities and supplies separate higher-shift finite results.

## Hidden or unnecessary assumptions

The symmetric interval `[-W,W]` is unnecessary.  The proof actually treats
the left and right support radii differently.  Replacing them by \(L,R\)
produces an exact asymmetric theorem and extremizer count.

No reflection or complement symmetry is available for Rule 30.  The
original proof correctly avoids both.

The extensive higher-shift computation is not logically necessary for the
period-one theorem paper and weakens its narrative focus.

## Expository issues

- The original proof is correct but long because the theorem is embedded in
  a larger SAT paper.
- The support-boundary mechanism is not stated as the central idea soon
  enough.
- The constant-zero formula is technically complete but can be explained
  more clearly through the first positive 1.
- The symmetric statement hides the exact dependence on the two boundaries.

## Later-research corrections

- Completion from a prescribed trace and a right half is standard
  left-permutive structure, not a p=2 breakthrough.
- Alternating-centre completion does not presently yield a terminating or
  nonterminating theorem.
- One-column golden-mean compatibility is existential.
- The complete finite-support p=2 problem remains **OPEN**.
