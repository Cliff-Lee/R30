# Notation and indexing audit

| Object | Convention |
|---|---|
| Configuration | A function `x : Z -> {0,1}` with implicit zero background. |
| Spatial orientation | Coordinates increase to the right. At coordinate `i`, the left, centre, and right inputs are `x[i-1]`, `x[i]`, and `x[i+1]`. |
| Local rule | `f(l,c,r) = l XOR (c OR r)`. This is Wolfram Rule 30 with `000` as bit zero of the rule number. |
| Global rule | `F(x)[i] = f(x[i-1],x[i],x[i+1])`. |
| Iteration | `F^0` is the identity and `F^(t+1) = F o F^t`. |
| Support | `supp(x) = {i in Z : x[i]=1}`. `x` is admissible at width `W` when it is nonzero and `supp(x)` is contained in the inclusive interval `[-W,W]`. |
| Centre trace | `c_x(t) = F^t(x)[0]`; the centre coordinate is exactly integer zero. |
| Shift | `p >= 1`. The product rows compare `A_s = F^s(x)` and `B_s = F^(s+p)(x)`, in that order. |
| Product states | `00` and `11` agree; `01` is a B-only defect and `10` is an A-only defect. |
| Horizon | `H >= 0` is inclusive. Agreement through horizon `H` means `H+1` equalities, one for every integer `0 <= s <= H`. |
| Extremal value | `M(p,W)` is the supremum of satisfiable inclusive horizons. In the certified grid it is finite, horizon `M(p,W)` is SAT, and horizon `M(p,W)+1` is the first UNSAT case. |
| Time cone | A state initially supported in `[-W,W]` is zero outside `[-W-t,W+t]` at time `t`. CNF variables exist exactly on this inclusive cone for `0 <= t <= H+p`. |
| CNF variables | `r_{t,i}` denotes `F^t(x)[i]`; no toroidal or periodic boundary is used. A missing predecessor outside the prior cone is the Boolean constant zero. |
| Bit-parallel storage | A Python integer bit at offset `j` represents spatial coordinate `lo+j`. The implementation aligns left/centre/right inputs by shifts `2/1/0`; this storage convention does not reverse the mathematical coordinate system. |
| First disagreement | If a witness agrees through `M`, first-UNSAT at `M+1` implies that this witness disagrees at exactly time `M+1`. |

Human check before submission: compare every displayed occurrence of `H`, `M`,
and `M+1` against this ledger, especially captions and prose that use the words
"length," "horizon," or "transition."
