# Candidate linear bounds and induction lemma

## Exact finite bounds

For each form `Hmax <= kW + c`, the table gives the smallest integer c fitting all twenty exact widths for that p.

| p | c for 2W+c | c for 3W+c | c for 4W+c |
|---:|---:|---:|---:|
| 1 | -1 | -2 | -3 |
| 2 | 2 | 1 | 0 |
| 3 | 0 | -2 | -3 |
| 4 | 0 | -1 | -2 |
| 5 | 3 | 2 | 1 |
| 6 | 1 | -2 | -3 |
| 7 | 1 | 0 | -1 |
| 8 | 1 | -1 | -2 |
| 9 | 1 | -1 | -3 |
| 10 | 0 | -3 | -4 |
| 11 | -2 | -3 | -4 |
| 12 | 1 | 0 | -1 |

Uniformly over tested p=1..12, the tight sampled constants are `c=3` for slope 2, `c=2` for slope 3, and `c=1` for slope 4. The strongest tested statement is therefore `Hmax <= 2W+3`. It is a finite conjectural pattern, not a theorem for arbitrary p or W.

## Precise candidate induction lemma

Let `P_t(i)=(F^t(x)[i],F^(t+p)(x)[i])`, and suppose the first centre defect is at time τ. A *defect ancestry path* is a sequence `i_0,...,i_τ` with `i_τ=0`, `P_t(i_t)` a defect, and `|i_(t+1)-i_t|<=1`. Call a step non-inward when `|i_(t+1)| >= |i_t|`.

> **Candidate causal-path lemma.** If x is nonzero and supported in `[-W,W]`, then there exists a defect ancestry path to the first centre disagreement with at most W non-inward steps.

The assumptions are: bi-infinite zero background, exact Rule 30 dynamics, finite nonzero support in `[-W,W]`, p>=1, and existence of a first centre disagreement. No periodic boundary or sampled-motif assumption is used.

Because `P_0` is supported within `[-W-p,W+p]`, a proof of the lemma would imply `τ <= 3W+p`, hence `Hmax <= 3W+p-1`: a fixed-p linear bounded-detection theorem. It does not by itself prove the stronger observed slope-two bound.

## Exhaustive test over stored SAT witnesses

A dynamic program minimized the number of non-inward steps over the complete defect DAG of every stored SAT witness: 1722 models tested, 0 failures, and 0 models without a later disagreement in the checked window. The largest value of `(minimal non-inward steps)-W` was 0.

This test is exhaustive over the stored models, not over all configurations. Proving the lemma requires a local predecessor-selection argument showing that a minimal-cost defect ancestor can be chosen without accumulating more than W stalls/outward moves.

## Status

The exact data strongly support a linear bounded-detection theorem on the tested domain. Neither `Hmax <= 2W+3` nor the causal-path lemma has been proved for arbitrary p and W.
