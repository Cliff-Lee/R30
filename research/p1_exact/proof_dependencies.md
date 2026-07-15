# Proof dependency outline

1. **Rule 30 orientation and truth table.**
   `f(l,c,r)=l XOR (c OR r)` with coordinates increasing right.
2. **Radius-one finite dependence.**
   `F^t(x)_0` depends only on `x[-t,...,t]`.
3. **Alternating-wall lemma.**
   A left-infinite alternating ray ending in a one is invariant on that ray,
   even if the row to its right evolves arbitrarily.
4. **Closed-form construction.**
   Truncate the ray immediately after its first implicit zero on the left.
   Finite dependence delays that truncation's influence until time `W+2`.
   This proves `M(1,W)>=W`.
5. **Left-permutive trace reconstruction.**
   Solve each local equation for its left input; prescribed centre trace and
   initial right half determine a unique triangular left patch.
6. **Constant-one lemma.**
   A constant-one centre forces alternating constant columns leftward.
7. **Nonerasing-prefix lemma.**
   With a zero immediately to the left, a Rule 30 output prefix is all zero iff
   the input prefix plus its next right cell is all zero.
8. **Constant-zero Boolean recurrence.**
   The prefix lemma proves the alternating `P_k` formulas for the forced left
   initial row.
9. **Upper-bound parity split.**
   A constant-one trace forces a one outside the support.  A constant-zero
   trace, evaluated at an odd distance just outside the support, forces both
   halves and the centre to be zero.  This proves `M(1,W)<=W`.
10. **Base case and endpoint audit.**
    The same arguments include `W=0`; `H=W` means centre times `0,...,W+1`,
    while the excluded `H=W+1` means times `0,...,W+2`.

## Mechanical case checks

`check_lemmas.py` and `tests/test_p1_exact_research.py` check:

- all eight Rule 30 truth-table rows and the four permitted agreement rows;
- every assignment in the nonerasing-prefix identity through length 11;
- every right word in the zero-trace reconstruction through depth 10;
- every nonzero configuration supported on `[-W,W]` for `0<=W<=10`;
- equality of that exhaustive set with the proved classification;
- absence of any `H=W+1` counterexample in those widths;
- the explicit witness through `W=256`, including its first failed equality.

These checks are regression and case-split audits, not substitutes for the
inductive proofs.

## Human audit checklist before manuscript insertion

- Verify the converse direction of triangular trace reconstruction.
- Verify both parity branches of the `P_k` recurrence.
- Verify the finite-dependence endpoint `t<=W+1` in the lower bound.
- Verify that the upper bound uses centre times through `W+2`, exactly
  corresponding to forbidden horizon `H=W+1`.
- Verify the choice of the odd exterior distance: `W+1` for even `W`, `W+2`
  for odd `W`.
- Verify the `W=0` support and nonzero conditions separately.
- Verify that no reflection, complement, periodic boundary, or unrecorded
  numerical assumption appears.
