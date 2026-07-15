# Mathematical conventions

A configuration is a function `x : Z -> {0,1}` with finite support. The local
Rule 30 map is

```text
f(l,c,r) = l XOR (c OR r),
F(x)[i] = f(x[i-1], x[i], x[i+1]).
```

The product automaton compares `A_s = F^s(x)` and `B_s = F^(s+p)(x)` at every
coordinate. Its state is the ordered pair `(A_s[i],B_s[i])`:

| State | Meaning |
|---|---|
| `00` | agreement on zero |
| `11` | agreement on one |
| `01` | B-only defect |
| `10` | A-only defect |

The product local rule applies Rule 30 separately to each component. Hence its
evolution is not a heuristic abstraction: splitting any product row recovers
the two exact Rule 30 rows.

For an initial support within `[-W,W]`, time `t` is zero outside
`[-W-t,W+t]`. Both encoders unfold exactly this interval. No finite periodic
boundary, truncation, or guessed padding is used.

## Relation to eventual periodicity

The stated separation property gives one disagreement for every positive
shift. To derive non-eventual-periodicity of a centre trace, apply it after an
arbitrary putative preperiod `N` to `F^N(x)`. Two elementary facts are needed:

1. finite support is preserved by a radius-one cellular automaton;
2. Rule 30 maps every nonzero finite-support configuration to a nonzero one
   (the cell immediately left of the leftmost one becomes one).

Then a period `p` after time `N` would contradict the disagreement supplied for
`F^N(x)`. These preservation facts are intended early Lean proof targets.

