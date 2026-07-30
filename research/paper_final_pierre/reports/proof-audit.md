# Proof audit

## Period-one package

`PROVED`: The proof was checked in four independent layers.

1. The Rule 30 table and the inverse
   \(a=f(a,b,c)\mathbin{\mathsf{xor}}(b\mathbin{\mathsf{or}}c)\)
   were checked on all eight neighbourhoods.
2. `research/p1_exact/check_lemmas.py` passed with trace length 10,
   exhaustive width 10, and construction width 256.
3. `tests/test_p1_exact_research.py` and the inherited reconstruction tests
   passed (22 tests in the focused run).
4. The independent literal simulator
   `research/paper_final_pierre/verify_asymmetric_period_one.py` exhaustively
   checked all 7,902 nonzero rows in the 36 boxes
   \(0\le\ell,r\le5\).  It verified both the maximum horizon and the complete
   extremizer count.

The independent audit JSON has SHA-256
`99d6597a690856294411d6af513d7d652ed2dbac84eab6f8bf64821af13f7f20`.
The checker source has SHA-256
`06238af07d0aa58d4bb3892bddbaa668d220877eaffafa480ba24bfb37a459f0`.

## Proof-specific checks

- `PROVED`: Constant-one reconstruction alternates by negative distance and
  does not depend on the positive initial word.
- `PROVED`: The constant-zero formula uses prefix OR at odd distance and
  first-one detection at positive even distance.
- `PROVED`: The proof separates \(T=H+1\) from inclusive \(H\).
- `PROVED`: The zero configuration is excluded exactly where the
  constant-zero reconstruction would otherwise have no first positive one.
- `PROVED`: The equality constructions cover \(r=0\), left-dominated even
  and odd boxes, and right-dominated boxes.
- `PROVED`: The enumeration sums disjoint constant-one and constant-zero
  fibres and includes all endpoint cases.

## General-period reduction

`PROVED`: The final paper re-derives rather than substitutes the asymmetric
charge and label formulas:

- negative path \(H\le\ell+p+2n\);
- positive path \(H\le r+p+2n\);
- at most \(\ell+r+2\) nested clipped cones;
- at most \(p(\ell+r+2)\) cone-phase labels;
- generic conditional bound
  \(H\le\max\{\ell,r\}+p+2kp(\ell+r+2)\);
- negative-selector conditional bound with positive fallback
  \[
  H\le\max\{r-p-1,\ell+p+2kp(\ell+r+2)\}.
  \]

`PROVED`: The positive fallback uses \(a=\min\supp(x)\), not the enclosing
left parameter \(-\ell\).

`UNKNOWN`: No path-selection, bounded-multiplicity, or terminal-shielding
lemma is used as a proved premise.

## Width-two section

- `PROVED`: The four period-seven ring transitions and exact least periods
  were replayed by a literal table checker.
- `PROVED`: The light-cone truncation proof is independent of Rule 30 and
  explicitly allows the support box to grow with the horizon.
- `PROVED`: The paper distinguishes a compatible genuine width-two trace
  from an arbitrary pair of sequences.

## Inclusive-horizon audit

No occurrence of a derived \(M_p\) bound subtracts one.  The only
subtraction occurs in the definition \(H=\tau-1\) when \(\tau\) is the first
failure time.

## Remaining hostile checks

The final referee pass must still check PDF line breaks, bibliography
warnings, cross-references, and the final combined test count.  Those results
are recorded in `referee-review.md` and `final-readiness.md`.
