# Alternating prefix formulas

The input convention is \(q=(q_1,q_2,\ldots)\), the output convention is
\(y_k=x_{-k}\), and the centre phase is
\(b_t=\varepsilon\oplus(t\bmod2)\).

## First exact formulas

`PROVED`: Repeated substitution in the left inverse, followed by the Boolean
identities \(a\lor b=a\oplus b\oplus ab\) and \(a\lor1=1\), gives the following
fixed-coordinate identities. The accompanying tests exhaust every assignment
to the displayed variables.

For phase \(\varepsilon=0\), centre `0101...`,

\[
\begin{aligned}
y_1&=\neg q_1,\\
y_2&=q_1,\\
y_3&=q_1\lor q_2\lor q_3,\\
y_4&=0.
\end{aligned}
\]

For phase \(\varepsilon=1\), centre `1010...`,

\[
\begin{aligned}
y_1&=1,\\
y_2&=\neg(q_1\lor q_2),\\
y_3&=q_1\lor q_2,\\
y_4&=q_1q_2(q_3\lor q_4).
\end{aligned}
\]

`PROVED`: Every \(y_k\) is an exactly computable Boolean function of
\(q_1,\ldots,q_k\), by the finite-cone recurrence. The script
`boolean_formula_analysis.py` computes its canonical truth table, essential
variables, and unique algebraic normal form.

## Exact bounded dependency audit

`OBSERVED`: Exhaustive truth tables give the following exact values on the
displayed finite domain. “Variables” lists all essential input coordinates.

| phase | \(k\) | essential variables | minimal radius |
|---:|---:|---|---:|
| 0 | 1 | 1 | 1 |
| 0 | 2 | 1 | 1 |
| 0 | 3 | 1,2,3 | 3 |
| 0 | 4 | none | 0 |
| 0 | 5 | 1,2,3,4,5 | 5 |
| 0 | 6 | 1,2,3,4,5 | 5 |
| 0 | 7 | 1,2,3,4,5,6,7 | 7 |
| 0 | 8 | 1,2,3,4,5,6,7 | 7 |
| 0 | 9 | 1,2,3,4,5,6,7,8,9 | 9 |
| 0 | 10 | 1,2,3,4,5,6,7 | 7 |
| 0 | 11 | 1,2,3,4,5,6,7,8,9,10,11 | 11 |
| 0 | 12 | 1,2,3,4,5,6,7,8,9,10,11 | 11 |
| 1 | 1 | none | 0 |
| 1 | 2 | 1,2 | 2 |
| 1 | 3 | 1,2 | 2 |
| 1 | 4 | 1,2,3,4 | 4 |
| 1 | 5 | 1,2 | 2 |
| 1 | 6 | 1,2,3,4,5,6 | 6 |
| 1 | 7 | 1,2,3,4,5,6 | 6 |
| 1 | 8 | 1,2,3,4,5,6,7,8 | 8 |
| 1 | 9 | 1,2,3,4,5,6,7,8 | 8 |
| 1 | 10 | 1,2,3,4,5,6,7,8,9,10 | 10 |
| 1 | 11 | 1,2,3,4,5,6,7,8 | 8 |
| 1 | 12 | 1,2,3,4,5,6,7,8,9,10,11,12 | 12 |

`PROVED`: The last variable \(q_k\) is absent whenever
\(\varepsilon\oplus(k\bmod2)=0\), by the final-update masking argument in
`theory/alternating_completion_map.md`.

`CONJECTURED`: The last variable is essential whenever
\(\varepsilon\oplus(k\bmod2)=1\). This holds in the table through \(k=12\), but no
unbounded proof is claimed.

`UNKNOWN`: The exceptional drops at phase-zero \(k=4,10\) and phase-one
\(k=5,11\) indicate that the opposite-parity radius is not given merely by
\(k-1\). An exact general formula remains open.
