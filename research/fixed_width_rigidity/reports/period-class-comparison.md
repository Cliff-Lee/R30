# Period-class comparison

## Data domain

`SOURCE.` Horizon comparisons use the inherited exact table for
\(p\leq12,W\leq20\).

`PROVED_BOUNDED.` Structural extremizer and minimum-path data are exhaustive
for \(p\leq6,W\leq9\); the full causal-label audit is exhaustive through
\(W=8\). Hostile \(A\)-cone/phase tests add exact cases for
\(7\leq p\leq12,W\leq6\) and seeded samples through \(W=20\).

## 2-adic valuation

The tight inherited constants in \(M\leq2W+c_p\), grouped by \(v_2(p)\), are:

- \(v_2=0\): \(-1,0,3,1,1,-2\) for \(p=1,3,5,7,9,11\);
- \(v_2=1\): \(2,1,0\) for \(p=2,6,10\);
- \(v_2=2\): \(0,1\) for \(p=4,12\);
- \(v_2=3\): \(1\) for \(p=8\).

`OBSERVED.` Variation within a valuation class is comparable to variation
between classes. The available grid does not support a formula depending
only on \(v_2(p)\).

`REFUTED.` “Odd periods are uniformly easier” is false as a description of
the sampled envelope: \(p=5\) is the unique period attaining \(2W+3\), while
\(p=11\) lies below \(2W-2\) throughout.

`UNKNOWN.` This does not rule out a proof mechanism that splits by 2-adic
valuation.

## Exact versus dividing periods

Among the 1,445 extremizers at \(p\leq6,W\leq9\), least divisor periods are:

| requested \(p\) | least-period counts |
|---:|---|
| 1 | 1: 1017 |
| 2 | 2: 94 |
| 3 | 3: 45 |
| 4 | 4: 150; 2: 3 |
| 5 | 5: 67 |
| 6 | 6: 68; 1: 1 |

`OBSERVED.` Proper-divisor extremizers are rare but real. Exact-period and
period-dividing formulations cannot be interchanged silently.

## Boundary-path behaviour

`OBSERVED.` Canonical minimum-charge paths differ by period:

- \(p=2\) supports long two-site bounces; at \(W=8\) the three extremizers
  alternate between coordinates 1 and 2 until time 12;
- \(p=3\) extremizers more often enter ballistically from a distant left
  defect and incur only a few stalls;
- \(p=4,W=5\) is the first tight five-charge local obstruction and mixes
  stationary and outward arrivals at coordinates 1 and 2;
- \(p=5,W=1\) is the unique table case tight for \(2W+3\), but its minimum
  path has only one charged arrival;
- \(p=6\) contains a tight repeated-position obstruction already at \(W=3\).

`OBSERVED.` Thus large horizon and large minimum charge are correlated only
loosely. A proof potential cannot be read from \(M\) alone.

## Centre-word classes

Representative maximal centre words include:

- \(p=2,W=8\): `01`;
- \(p=3,W=8\): `011`;
- \(p=4,W=5\): `0010`;
- \(p=4,W=8\): predominantly `1110`;
- \(p=5,W=8\): `00101`;
- \(p=6,W=8\): `010111`.

`OBSERVED.` Alternating, sparse-one, and long-one-run words all occur among
maximal cases. No constant-run feature separates an easy infinite family in
Phase 1.

## Current conclusion

`UNKNOWN.` No fixed \(p>1\) or infinite period family was proved.

`OBSERVED.` The fixed-cone/phase selection conjecture has the same formal
shape for every \(p\). Its conditional bound is

\[
M(p,W)\leq(4p+1)W+5p-1.
\]

This dependence is on the full \(p\), not just \(v_2(p)\), and remains
conditional on two unproved global path lemmas.
