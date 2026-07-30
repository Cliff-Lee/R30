# Theorem status table

| Statement | Status | Scope / qualification |
|---|---|---|
| Every cutoff layer has a real off-centre defect | `PROVED` | Nonzero finite support and centre agreement |
| Every child defect has a real defect parent | `PROVED` | Exact Rule 30 product dynamics |
| Cutoff path charge lower bound | `PROVED` | \(n\ge\lceil\max(0,H-W-p)/2\rceil\) |
| At most \(p(2W+2)\) cone-phase labels per path | `PROVED` | Charged labels; empty and full included |
| Outward selector is deterministic and real | `PROVED` | Exact target and parent tie rules |
| Geometric empty/full/proper collision classification | `PROVED` | All nearest-neighbour paths |
| Negative proper collision gives `001`/forced `00` | `PROVED` | Negative outward selector |
| Positive proper collision gives `100` | `PROVED` | Positive fallback selector |
| Proper collisions are always negative `001`/`00` | `REFUTED` | Positive fallback is algebraically distinct |
| Positive fallback horizon \(H\le W-p-1\) | `PROVED` | Uses actual left extreme and \(d_0(H)=0\) |
| Local finite-support paths cannot repeat empty labels | `REFUTED` | Explicit nonselected singleton ray |
| Local finite-support paths cannot repeat full labels | `REFUTED` | Explicit \(p=2,W=1\) nonselected path |
| Zero tails exclude ballistic `001` or `100` cycles | `REFUTED` | Explicit singleton extreme rays |
| Closure adversarial selector audit collision-free | `PROVED_BOUNDED` | 2,894,188 tested cutoffs |
| Deterministic selector charged-label injectivity | `UNKNOWN` | Neither proved nor refuted |
| Bounded selector multiplicity \(k(p)\) | `UNKNOWN` | No unbounded \(k\) |
| Bounded selector multiplicity \(k(p,W)\) | `UNKNOWN` | No unbounded \(k\) |
| Terminal shielding lemma | `UNKNOWN` | Exact remaining global target-order lemma |
| \(M(p,W)<\infty\) for all \(p,W\) by this route | `CONDITIONAL` | Follows from any \(H\)-independent charge bound |
| Rule 30 single-seed centre is not eventually periodic | `UNKNOWN` | No new resolution |

## Primary classification

```text
UNKNOWN_WITH_EXHAUSTED_CURRENT_ROUTES
```

The qualifier “current routes” refers to local truth-table propagation,
zero-tail reconstruction, finite local automata, pumping, clipped-cone
potentials, simple target switching, and broad bounded enumeration.  It does
not assert that the deterministic selector theorem is false.
