# Rank-one root language assessment

Define

\[
G_n=R_n\setminus\operatorname{suffix}_n(R_{n+1}).
\]

A word lies in `G_n` exactly when it is realizable at time zero but has no realizable one-bit past. Equivalently, it has reverse-tree rank one.

## Finite-exhaustive growth

| n | `|R_n|` | `|G_n|` |
|---:|---:|---:|
| 6 | 17 | 1 |
| 8 | 36 | 3 |
| 10 | 65 | 6 |
| 12 | 115 | 13 |
| 14 | 188 | 24 |
| 16 | 296 | 39 |
| 18 | 452 | 63 |
| 20 | 668 | 92 |
| 22 | 976 | 147 |
| 24 | 1382 | 206 |
| 26 | 1947 | 306 |

Every rank-one word checked through length 25 has at least one rank-one right extension. Branching is common and grows with length.

## Consequences

`REFUTED`: all delayed polarity waves descend from one finite list of root rays.

`REFUTED`: the record-wave common spine is itself a complete right-state description.

`OBSERVED`: the record removals follow a very small subset of the root tree.

`UNKNOWN`: whether the exact left-zero-tail language can enter only a restricted, parametrically describable subset of this branching root tree.
