# Finite residual growth

## Scope and representation

`OBSERVED`: The generated data file
`data/residual_signatures_small.json` exhausts both phases, prefix lengths
\(m=0,1,2,3\) spatial pairs, and continuation depths \(d=1,2,3\) pairs.
Every signature is stored canonically by its complete truth table

\[
\rho_w^{(d)}:\{0,1\}^{2d}\to\{0,1\}^{2d}.
\]

The truth-table input order is \(z_1,z_2,\ldots,z_{2d}\), with \(z_1\) the
least-significant assignment bit. Each exact map is also reduced to an ordered
multi-terminal binary decision diagram (MTBDD) with the same variable order.

`OBSERVED`: The run used Python 3.12.3 on
`Linux-7.0.0-28-generic-x86_64`; per-record runtime ranged from about
0.0001 seconds to 1.86 seconds. The cumulative process peak recorded by
`resource.getrusage` reached 21,944 KiB. Exact floating runtimes, memory
readings, minimal representatives, and node totals are in the JSON artifact.

Artifact SHA-256:
`20d426cd77f8a884d8aee14c510b509253fa2b725fae62f1d0fe97740b1a50c7`.

## Signature counts

`OBSERVED`: The number of distinct signatures among prefixes of exactly
\(m\) pairs is:

| phase | prefix pairs \(m\) | depth 1 | depth 2 | depth 3 |
|---:|---:|---:|---:|---:|
| 0 | 0 | 1 | 1 | 1 |
| 0 | 1 | 2 | 4 | 4 |
| 0 | 2 | 5 | 8 | 11 |
| 0 | 3 | 4 | 10 | 19 |
| 1 | 0 | 1 | 1 | 1 |
| 1 | 1 | 3 | 4 | 4 |
| 1 | 2 | 5 | 10 | 14 |
| 1 | 3 | 4 | 12 | 28 |

`OBSERVED`: Every depth-\(d\) partition in this domain refines its
depth-\((d-1)\) partition, as required by restriction of truth tables.

`UNKNOWN`: The counts neither stabilize in prefix length nor justify a
finite-index theorem.

## Decision-diagram sizes

`OBSERVED`: The maximum internal/terminal node counts for a single signature
are:

| phase | \(m\) | \(d=1\) | \(d=2\) | \(d=3\) |
|---:|---:|---:|---:|---:|
| 0 | 0 | 1/2 | 3/3 | 10/5 |
| 0 | 1 | 1/2 | 3/2 | 5/3 |
| 0 | 2 | 1/2 | 3/2 | 5/2 |
| 0 | 3 | 1/2 | 3/2 | 6/2 |
| 1 | 0 | 2/2 | 5/3 | 15/5 |
| 1 | 1 | 2/2 | 4/2 | 8/3 |
| 1 | 2 | 2/2 | 5/2 | 7/3 |
| 1 | 3 | 2/2 | 5/2 | 11/2 |

The entry `a/b` means `a` internal nodes and `b` terminals. These are exact
sizes for the stated ordering and bounded maps, not minimal sizes over all
variable orders.

## Transition closure

`PROVED`: Equality at depth \(d\) determines the emitted pair and the child
class at depth \(d-1\). See `theory/residual_depth_lemma.md`.

`REFUTED`: Equality at depth \(d\) does not generally determine the child
class at the same depth. The smallest stored conflict for either phase occurs
at \(m=d=1\): prefixes `01` and `10` have equal depth-one residuals, but after
input `00` their child depth-one residuals differ. Their immediate emission is
the same (`10`), so the distinction appears only in a later continuation.

`PROVED`: This conflict is expected semantically: a parent depth-\(d\) map
contains child information only through depth \(d-1\). Same-depth closure
would require one extra parent continuation pair.

`UNKNOWN`: No exact finite transducer follows from the bounded partitions.
