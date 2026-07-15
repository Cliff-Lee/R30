# Candidate invariants and finite-data fits

These are empirical fits to the first UNSAT value on the coarse sampled grid. They are not proofs, exact transition times, or established upper bounds.

## Candidate transition laws

Fits use 240 uncensored pairs; 0 pairs are excluded as right-censored.

| Form | coefficients in displayed order | RMSE | max |residual| | R² |
|---|---:|---:|---:|---:|
| `a*p + b*W + c` | 0.259441, 1.76617, 0.852233 | 5.213 | 29.072 | 0.7937 |
| `a*p*W + b` | 0.130834, 12.1539 | 8.853 | 46.874 | 0.4049 |
| `a*(p+W)^2 + b` | 0.0374128, 8.58123 | 7.417 | 38.920 | 0.5823 |

The additive linear form is the least poor of these three fits, but its maximum residual is large relative to the sampled horizons. None of the forms is an exact description of the table.

## Candidate mathematical lemmas

1. **Bounded monotonicity (elementary).** For fixed p, SAT at `(W,H)` implies SAT at every larger W, while UNSAT at `(W,H)` implies UNSAT at every larger H. These follow respectively from inclusion of support classes and inclusion of equality constraints; the sampled table is consistent with both.
2. **Finite-support persistence.** The left neighbour of the leftmost one becomes one, so a nonzero finite-support Rule 30 state remains nonzero and finite-support under iteration.
3. **Frontier closure candidate.** A useful proof state may consist of a boundary motif plus enough one-sided context to make its successor unique. The radius-limited graph here is not yet closed because identical motifs can have several observed successors.
4. **Forced-centre-defect candidate.** Recurrent pre-disagreement motifs suggest testing whether their full realizable contexts force a centre defect within a bounded number of steps. This must be proved from the local rule, not inferred from counts.

## Most frequent motifs immediately before the first later centre disagreement

| side | product motif | observations | distinct models |
|---|---|---:|---:|
| left | `00 00 00 01 01 00 00` | 108 | 108 |
| left | `00 00 00 01 01 00 01` | 72 | 72 |
| right | `01 00 00 01 00 00 00` | 42 | 42 |
| right | `00 00 01 01 00 00 00` | 28 | 28 |
| right | `00 01 01 01 00 00 00` | 28 | 28 |
| right | `00 00 00 01 00 00 00` | 27 | 27 |
| right | `01 01 01 01 00 00 00` | 21 | 21 |
| right | `01 01 00 01 00 00 00` | 20 | 20 |
| left | `00 00 00 01 01 10 10` | 16 | 16 |
| left | `00 00 00 01 11 10 01` | 11 | 11 |
| left | `00 00 00 01 01 00 10` | 10 | 10 |
| left | `00 00 00 01 01 00 11` | 10 | 10 |
| right | `01 10 00 01 00 00 00` | 9 | 9 |
| left | `00 00 00 01 11 10 00` | 8 | 8 |
| right | `00 01 00 01 00 00 00` | 8 | 8 |
| right | `01 00 01 01 00 00 00` | 6 | 6 |
| right | `11 01 01 01 00 00 00` | 6 | 6 |
| right | `00 01 11 01 00 00 00` | 5 | 5 |
| right | `00 11 10 01 00 00 00` | 5 | 5 |
| right | `11 00 00 01 00 00 00` | 5 | 5 |

## Specific cycle obstruction selected for follow-up

The dominant observed left-frontier SCC is the period-two alternation

```text
L0 = 00 00 00 01 01 00 00
L1 = 00 00 00 01 01 00 01
L0 -> L1 -> L0
```

The combined graph records 6,714 transitions in each direction. L0 and L1 also occur immediately before the first later centre disagreement in 108 and 72 distinct longest-lived models, respectively. This obstructs a proof based merely on acyclicity of radius-three frontier labels. The next mathematical question is whether adding enough interior context makes the cycle unrealizable indefinitely or forces a centre defect despite continued outer-frontier alternation.
