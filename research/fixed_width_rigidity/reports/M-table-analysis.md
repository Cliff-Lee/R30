# Analysis of the inherited \(M(p,W)\) table

## Validation status

`SOURCE.` The inherited CSV contains all 240 cases
\(1\leq p\leq12,\ 1\leq W\leq20\). Every row records a complete exact search
and `certificate-verified`; the manifest transition horizon always equals
\(M+1\). The ignored raw CNF, DRAT, and checker logs are absent locally, so
their historical certificate checks were not rerun.

`PROVED_BOUNDED.` An independent packed simulator exhaustively reproduced all
inherited maxima for \(1\leq p\leq6,\ 1\leq W\leq9\). It enumerated 699,039
nonzero rows and tested each against all six periods. A separately written
literal simulator agrees exhaustively on small rows.

The inherited convention is:

\[
F^t(x)_0=F^{t+p}(x)_0,\quad 0\leq t\leq H,
\]

with inclusive \(H\), support in \([-W,W]\), and period dividing \(p\), not
necessarily least period \(p\).

## Exact inherited sequences

Each row lists \(M(p,W)\) for \(W=1,\ldots,20\).

| \(p\) | sequence |
|---:|---|
| 1 | 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 |
| 2 | 4 4 4 4 6 7 7 12 14 14 14 14 14 17 19 23 23 23 33 33 |
| 3 | 1 2 6 6 6 10 10 13 13 13 15 15 19 20 20 20 24 24 24 28 |
| 4 | 2 2 3 6 8 9 9 12 12 14 15 15 19 19 19 21 22 25 31 31 |
| 5 | 5 5 5 5 7 7 8 10 13 13 13 15 22 22 22 22 24 24 24 25 |
| 6 | 1 3 7 7 7 9 9 11 12 12 19 19 19 22 23 23 25 25 29 29 |
| 7 | 3 3 3 8 8 8 10 13 13 17 17 17 18 18 18 18 19 23 23 23 |
| 8 | 2 2 4 9 9 9 9 9 14 14 18 18 18 23 23 23 23 23 27 28 |
| 9 | 1 5 5 6 7 8 15 16 17 17 17 18 22 22 23 23 23 23 27 27 |
| 10 | 0 3 6 6 7 7 7 11 12 16 17 17 20 20 20 20 20 26 28 28 |
| 11 | 0 2 2 5 6 7 12 12 12 12 13 19 19 21 23 23 23 23 27 27 |
| 12 | 3 3 5 5 9 9 12 12 12 15 15 16 17 17 18 20 22 22 29 29 |

## The \(2W+3\) envelope

`OBSERVED.` Every one of the 240 inherited values satisfies

\[
M(p,W)\leq2W+3.
\]

The tight constants in \(M\leq2W+c_p\) are:

| \(p\) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| \(c_p\) | -1 | 2 | 0 | 0 | 3 | 1 | 1 | 1 | 1 | 0 | -2 | 1 |

Only \((p,W)=(5,1)\) attains \(2W+3\). Fitting \(c_p\) on \(W\leq10\)
produces no violation on \(11\leq W\leq20\), but this is an in-sample
finite-grid observation, not a general bound.

`CONJECTURED.` \(M(p,W)\leq2W+3\) for all \(p,W\).

`UNKNOWN.` No proof decomposition into independent left- and right-edge
delays survived Phase 1.

## Discrete structure, not regression

`PROVED.` \(M(p,W)\) is nondecreasing in \(W\), because every width-\(W\)
witness is also allowed at width \(W+1\).

`OBSERVED.` The sequences contain long plateaux and abrupt restructurings.
The largest first differences on the table are:

| \(p\) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| max \(\Delta_W M\) | 1 | 10 | 4 | 6 | 7 | 7 | 5 | 5 | 7 | 6 | 6 | 7 |

For \(p=2\), the jump \(23\to33\) between \(W=18\) and \(19\) rules out a
literal recurrence with a small observed one-cell increment. It does not
rule out an inequality \(M(p,W)\leq M(p,W-1)+C_p\) with a larger \(C_p\).

`REFUTED.` The solver-selected maximal witnesses do not form a chain obtained
by choosing only the two new boundary bits. The inherited analysis found
that only one of eight strict \(p=2\) increases through \(W=20\) is realized
that way.

## Constraint consumption

`PROVED_BOUNDED.` Exhaustive truth-set analysis for \(p\leq6,W\leq8\) found
that each complete block of \(p\) new equality constraints strictly reduces
the surviving model set in 46 of 48 cases.

`REFUTED.` “Every \(p\)-block strictly consumes at least one model” fails at:

- \(p=2,W=1\), from block endpoint 1 to 3;
- \(p=2,W=8\), from endpoint 9 to 11.

`REFUTED.` “Every block forces a new initial variable” fails widely: 82
tested block transitions add no backbone coordinate. At \(p=1,W=8\), eight
consecutive constraints can reduce the model family without fixing an
individual bit.

`OBSERVED.` Small algebraic-normal-form constraints rapidly become dense and
reach degree near the full number of variables. No unique boundary monomial
or stable triangular order survived across \(p=2,\ldots,6\).

## Conclusions

`OBSERVED.` The table remains compatible with a slope-two bound, but its
plateaux and large jumps do not support a naive width recurrence.

`OBSERVED.` Direct model count, SAT backbone size, and individual equality
rank are not the consumed resource.

`CONJECTURED.` The strongest Phase-1 replacement is a bound on charged
arrivals along a globally selected disagreement path, with state tied to the
nested fixed-support backward cone.

Reproduce:

```bash
python3 research/fixed_width_rigidity/scripts/phase1.py \
  --maximum-width 9 --causal-width 8
python3 research/fixed_width_rigidity/scripts/structure.py
```
