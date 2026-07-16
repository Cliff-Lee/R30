# Notation and indexing audit

| Object | Convention |
|---|---|
| Parameters | `p`, `W`, and `H` are integers with `p >= 1`, `W >= 0`, and `H >= 0`. Put `T = H+p`. |
| Configuration | A function `x : Z -> {0,1}` with implicit zero background. |
| Spatial orientation | Coordinates increase to the right. At coordinate `i`, the left, centre, and right inputs are `x[i-1]`, `x[i]`, and `x[i+1]`. |
| Local rule | `f(l,c,r) = l XOR (c OR r)`. In neighbourhood order `111,110,101,100,011,010,001,000`, the outputs are `0,0,0,1,1,1,1,0`. This is Wolfram Rule 30 with `000` as bit zero of the rule number. |
| Global rule | `F(x)[i] = f(x[i-1],x[i],x[i+1])`. |
| Iteration | `F^0` is the identity and `F^(t+1) = F o F^t`. |
| Support | `supp(x) = {i in Z : x[i]=1}`. `x` is admissible at width `W` when it is nonzero and `supp(x)` is contained in the inclusive interval `[-W,W]`. |
| Centre trace | `c_x(t) = F^t(x)[0]`; the centre coordinate is exactly integer zero. |
| Shift | `p >= 1`. The product rows compare `A_s = F^s(x)` and `B_s = F^(s+p)(x)`, in that order. |
| Product states | `00` and `11` agree; `01` is a B-only defect and `10` is an A-only defect. |
| Horizon | `H >= 0` is inclusive. Agreement through horizon `H` means `H+1` equalities, one for every integer `0 <= s <= H`. The last compares times `H` and `H+p`. |
| Extremal value | `M(p,W)` is the supremum of satisfiable inclusive horizons. In the certified grid it is finite, horizon `M(p,W)` is SAT, and horizon `M(p,W)+1` is the first UNSAT case. |
| Period one | For `p=1`, horizon `H` means the centre trace is constant at times `0,...,H+1`. The exact theorem is `M(1,W)=W` for every `W>=0`; the contradiction assumes horizon `W+1` and therefore uses the trace through time `W+2`. |
| Period-one extremizers | `A_W` is the set of nonzero states supported in `[-W,W]` agreeing at consecutive times for every `s=0,...,W`; `N_W=|A_W|`. The exact count is `2^W` for even `W` and `2^W-1` for odd `W`. |
| Time cone | A state initially supported in `[-W,W]` is zero outside `I_t = [-W-t,W+t]` at time `t`. CNF variables exist exactly on this inclusive cone for `0 <= t <= T=H+p`. |
| CNF variables | `r_{t,i}` denotes `F^t(x)[i]`. There is exactly one variable for each `0 <= t <= T` and `i in I_t`, hence `(T+1)(2W+T+1)` variables and no auxiliaries. |
| Boundary convention | No toroidal, reflecting, or finite-array boundary is used. There are no explicit zero-padding variables or clauses. A missing predecessor outside the prior cone is the Boolean constant zero. |
| Nonzero clause | The single clause `OR_{i=-W}^W r_{0,i}` has `2W+1` literals, including one literal when `W=0`. |
| Transition endpoints | Target rows are `t=1,...,T`, so the encoder makes exactly `T` transitions after the time-zero row. Row `t` has `2W+2t+1` coordinates. |
| Agreement endpoints | Equality clauses are emitted for `s=0,...,H`, exactly `H+1` pairs. Right-hand times run from `p` through `H+p=T`; no row `T+1` is used. |
| Bit-parallel storage | A Python integer bit at offset `j` represents spatial coordinate `lo+j`. The implementation aligns left/centre/right inputs by shifts `2/1/0`; this storage convention does not reverse the mathematical coordinate system. |
| First disagreement | If a witness agrees through `M`, first-UNSAT at `M+1` implies that this witness disagrees at exactly time `M+1`. |

## Developer encoder audit (source lines at this revision)

The audited encoder is `src/rule30proof/dimacs.py`. These references are exact
line numbers in the current revision and are developer notes, not prerequisites
for understanding the manuscript proof.

| Source lines | Audited fact |
|---|---|
| `9-29` | `CNF` stores only a clause list, the `(time, coordinate)` name map, and the next integer identifier; `add` appends one clause without transformation. |
| `17-22` | `CNF.variable` returns the existing identifier for a repeated pair and increments `_next_variable` only for a new pair. Therefore distinct pairs receive distinct positive identifiers. |
| `31-41` | `CNF.to_dimacs` writes the parameter comments, initial-coordinate map, exact header counts, and every stored clause in order with a terminating zero. |
| `44-56` | `_forbid_assignment` negates the forbidden tuple into one clause. For a `None`/zero constant it omits tuples assigning one and deletes the false literal from tuples assigning zero. |
| `59-68` | `_add_rule30_relation` enumerates all eight input triples, computes `l ^ (c | r)`, and forbids exactly the opposite output. |
| `71-77` | `build_bounded_cnf` enforces the mathematical parameter domain `p >= 1`, `W >= 0`, `H >= 0`. |
| `78-82` | The time-zero variables are exactly the inclusive coordinates `-W,...,W`; line 82 is the sole nonzero clause. |
| `84-97` | The time loop is `1,...,H+p`; row `time` is the inclusive interval `-W-time,...,W+time`; predecessor lookup uses coordinates `i-1,i,i+1`, with absent dictionary entries passed as `None`/zero. |
| `99-103` | The agreement loop is `s=0,...,H` and adds the two clauses equivalent to `r_{s,0} = r_{s+p,0}`. |
| `107-114` | `write_dimacs` builds this formula and serializes that same `CNF` object as ASCII. |
| `117-123` | `assignment_satisfies` implements the usual conjunction-of-disjunctions semantics used in the proof and regression tests. |

The only calls that append generated clauses are line 56 (a specialized local
forbidden tuple), line 82 (nonzero), and lines 102-103 (centre equality).
Therefore the manuscript's clause-family list is exhaustive.

Human check before submission: compare every displayed occurrence of `H`, `M`,
and `M+1` against this ledger, especially captions and prose that use the words
"length," "horizon," or "transition." Also recheck these source-line citations
if `dimacs.py` is edited.
