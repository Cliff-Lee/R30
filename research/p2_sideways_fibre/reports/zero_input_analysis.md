# Zero-input analysis

## Exact bounded sweep

`OBSERVED`: `data/zero_input_small.json` exhausts every right prefix of
\(m=0,\ldots,5\) pairs in both phases, then appends 60 `00` pairs. The run was
single-process, took about 82 seconds, used 23,872 KiB peak RSS, and left the
CPU package at 52 C.

Artifact SHA-256:
`95333d66deecbddc5fae98ec90f052ee19e6aad7244f3c4721fedb151bd29089`.

| phase | prefix pairs | prefixes | maximum `00` run | witness prefix | minimum nonzero pairs in 60 |
|---:|---:|---:|---:|---|---:|
| 0 | 0 | 1 | 2 | empty | 43 |
| 0 | 1 | 4 | 4 | `10` | 41 |
| 0 | 2 | 16 | 4 | `1000` | 41 |
| 0 | 3 | 64 | 7 | `100010` | 17 |
| 0 | 4 | 256 | 7 | `01010010` | 17 |
| 0 | 5 | 1024 | 7 | `0100000010` | 17 |
| 1 | 0 | 1 | 2 | empty | 49 |
| 1 | 1 | 4 | 3 | `01` | 43 |
| 1 | 2 | 16 | 4 | `0001` | 37 |
| 1 | 3 | 64 | 7 | `010111` | 37 |
| 1 | 4 | 256 | 7 | `01011010` | 35 |
| 1 | 5 | 1024 | 7 | `0101101000` | 32 |

`OBSERVED`: No tested output ended with 16 `00` pairs. This does not exclude an
eventually-zero infinite output.

## Bounded residual orbits

`OBSERVED`: At residual depth 3, all 82 minimal representatives from prefix
lengths zero through three pairs were followed for 16 zero-input steps.
Sixty-one representative orbits repeated a depth-three signature within that
window; 21 did not. These are prefix-specific bounded-signature repetitions,
not exact residual cycles.

`REFUTED`: A cycle in a shallow quotient is not a sound infinite
counterexample. In phase 0, prefix `1101`, and in phase 1, prefix `0001`, the
depth-one quotient has an apparent one-step `00` self-loop after three zero
pairs. Literal completion then emits a nonzero pair within the following two
steps. Exact witnesses are in `counterexamples/bounded_zero_cycles.json`
(SHA-256
`4e13efb74f087e42b6d037d1302854317275acdcef25c37199d48c8e67a36dba`).

## Long empty-right probe

`PROVED`: The bit-parallel reconstruction implements the same Boolean
finite-cone recurrence as the literal kernel. Exhaustive tests compare the two
for every centre word and right word through depth 8.

`OBSERVED`: With the right half identically zero, exact completion through
262,144 output bits gives:

| phase | longest zero-bit run | longest `00`-pair run | first record start (pair, one-based) |
|---:|---:|---:|---:|
| 0 | 17 | 8 | 39,163 |
| 1 | 19 | 9 | 20,536 |

`REFUTED`: The bounded plateau “all zero-pair runs have length at most 7” is
false even for the empty right prefix.

`OBSERVED`: Record `00`-run lengths increase with the probe horizon: phase 0
records lengths 2, 3, 4, 5, 6, 8; phase 1 records 2, 4, 5, 6, 9. No assertion
of unbounded growth is made.

`OBSERVED`: The independent bit-parallel kernel also exactly recovers the two
prior long finite zero runs: 15 zero bits beginning at output distance 1,419
for phase 0 with a single right one at site 18, and 17 zero bits beginning at
distance 804 for the recorded phase-1 seven-one prefix.

Long-probe artifact SHA-256:
`b3ed1854b90795b9de14cbd6057373807439042072ab6292d3281274959cbc54`.

## State implications

`CONJECTURED`: The growing record gaps for the empty right prefix indicate an
unbounded scale parameter in zero-input dynamics.

`UNKNOWN`: No exact counter, substitution, frontier statistic, or finite
zero-tail quotient has been proved.

`UNKNOWN`: The computations do not decide whether every finite prefix emits
infinitely many nonzero output pairs.

`PROVED`: Any exact finite zero-tail quotient in which every orbit emits
infinitely many nonzero pairs would impose a uniform finite bound on
consecutive `00` emissions: a longer zero path in a finite deterministic graph
would repeat a state and create an all-zero cycle. The current data do not
refute such a quotient because only finitely many record lengths are known,
but they make a very small quotient implausible.

`PROVED`: Conditionally on such a sound deterministic quotient, the observed
phase-1 run of nine zero transitions requires at least ten reachable quotient
states. This is only a lower bound on a hypothetical exact quotient, not
evidence that ten states suffice.
