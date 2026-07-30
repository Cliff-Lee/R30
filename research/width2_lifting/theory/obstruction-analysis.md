# Periodic-ring obstruction analysis

## Reproduction and scope

`PROVED.` In the repository orientation, periodically repeating each row of

```text
1111101 -> 0000001 -> 1000011 -> 0100110 -> 1111101
```

on \(\mathbb Z\) gives a literal Rule 30 spacetime orbit. Every one of the
\(4\cdot7\) local transitions can also be checked directly from
\(f(l,c,r)=l\oplus(c\lor r)\).

`OBSERVED.` The new standalone checker
`scripts/periodic_ring_analysis.py` imports neither the earlier generator nor
the project simulator. It represents the rule independently as both the set
of four output-one neighbourhoods and the Boolean equation. The two
implementations agree on all eight truth-table rows and on every enumerated
ring transition.

`SOURCE.` The exhaustive run used:

```bash
python3 research/width2_lifting/scripts/periodic_ring_analysis.py \
  --max-ring 12 \
  --json research/width2_lifting/data/periodic-ring-summary.json \
  --csv research/width2_lifting/data/periodic-ring-mappings.csv \
  --source-commit 4ded0f919d39a7af24af45878da2407e02e5cad5
```

`OBSERVED.` Model: periodic spatial rings only. Range: every initial state on
every ring of size \(1,\ldots,12\), for \(8190\) initial states total. Random
seed: none. Python: 3.12.3. Boundary condition: periodic, not zero.

`OBSERVED.` Independent validation consists of the eight-case inverse test,
exhaustive agreement of two local-rule implementations, transition-by-
transition replay of the four-row witness, full-line periodic-lift checks over
six spatial copies, and exact least-period computation over divisors of each
temporal orbit period.

`OBSERVED.` Curated artifact hashes:

| artifact | SHA-256 |
|---|---|
| `data/periodic-ring-summary.json` | `9bafc0e00ab11b429f93d42fcbc28b9429feeaa67bab599bf8e37b800c6ac608` |
| `data/periodic-ring-mappings.csv` | `762591417f1f5c1f4944e0393e4876b01fb48f0f92c2602dc1560c2c0fe6379e` |

## Exact periods in the known cycle

`PROVED.` At spatial phase zero, the exact traces over the four-row cycle are:

| object | cyclic word | least period |
|---|---|---:|
| centre \(i=0\) | `1010` | 2 |
| left neighbour \(i=-1\) | `1110` | 4 |
| right neighbour \(i=1\) | `1001` | 4 |
| left pair \((-1,0)\) | `(11)(10)(11)(00)` | 4 |
| right pair \((0,1)\) | `(11)(00)(10)(01)` | 4 |

`REFUTED.` On the unrestricted full shift, an exact period-two centre does not
force either neighbour, or either adjacent pair, to have period two.

`PROVED.` The same example does have an eventually periodic width-two trace:
indeed, both adjacent pairs are purely period four. It is therefore not a
counterexample to lifting that allows period multiplication.

## Spatial phases and left/right asymmetry

`OBSERVED.` Among the seven phases of the displayed spatial word, only phase
zero has centre least period two. Phase six has a right neighbour of period
two while its centre has period four; phase one has a left neighbour of period
two while its centre has period four. The other centre and neighbour periods
are four.

`OBSERVED.` Spatial rotation gives equivalent witnesses with the alternating
column placed at any chosen coordinate. Temporal rotation changes `1010` to
`0101` without changing least periods.

`OBSERVED.` Left and right neighbour words differ at phase zero (`1110`
versus `1001`) even though both least periods are four. Across all phases the
period data are directionally asymmetric: the mappings
\[
4\mapsto(2,4)\quad\text{and}\quad4\mapsto(4,2)
\]
both occur.

## Minimality and small-ring map

`OBSERVED (exhaustive finite enumeration).` No spatial ring of size
\(1,\ldots,6\) has a temporally cyclic phase whose centre has least period two
and whose right trace fails to be 2-periodic. Such a phase occurs at ring size
seven. The same minimal size holds with “right” replaced by “left.”

`SOURCE.` This minimality is a finite computational claim, not an unbounded
theorem. Its trusted base is the standalone Python interpreter and the two
audited local-rule implementations; no SAT or proof certificate is involved.

`OBSERVED.` The complete period mappings appearing through spatial period 12
are stored in `data/periodic-ring-mappings.csv`. Ignoring multiplicities and
ring sizes, the nonconstant tuples
\[
(p_{\rm centre},p_{\rm left},p_{\rm right},
  p_{\rm left\ pair},p_{\rm right\ pair})
\]
are:

```text
(2,4,4,4,4)
(3,3,3,3,3)
(4,2,4,4,4)
(4,4,2,4,4)
(4,4,4,4,4)
(5,5,5,5,5)
(8,8,8,8,8)
(15,15,15,15,15)
(17,17,17,17,17)
(40,40,40,40,40)
(63,63,63,63,63)
(72,72,72,72,72)
(102,102,102,102,102)
(154,154,154,154,154)
(171,171,171,171,171)
```

`OBSERVED.` In this bounded ring range, the only neighbour-period inflation
is \(2\mapsto4\), and both neighbours inflate together. Period deflation
\(4\mapsto2\) can occur on one side.

`UNKNOWN.` The bounded table does not establish powers-of-two-only
inflation, exclude arbitrary inflation at larger spatial periods, or provide a
uniform function of the centre period.

`OBSERVED.` No example through ring size 12 contradicts the existence of a
bound depending only on \(p_{\rm centre}\). This is weak evidence because only
finitely many spatial periods and temporally cyclic ring states were tested.

## What the example proves and does not prove

| proposed statement | classification from this example |
|---|---|
| same-period lifting on arbitrary bi-infinite configurations | `REFUTED` |
| same-period lifting on spatial rings | `REFUTED` |
| bounded period multiplication on arbitrary bi-infinite configurations | `UNKNOWN`; \(f(2)\) must allow at least 4 |
| some eventual width-two periodicity on arbitrary bi-infinite configurations | `NOT REFUTED`; the pair is period 4 |
| finite-support lifting | `UNKNOWN`; example is outside the domain |
| one-sided eventual-zero-tail lifting | `UNKNOWN`; example has neither zero tail |
| two-sided zero-tail rigidity | `UNKNOWN`; example has neither zero tail |
| single-seed centre aperiodicity | `UNKNOWN`; different initial configuration |

`PROVED.` The spatially periodic lift contains infinitely many 1s in both
directions. It is not finite support, not a finite perturbation of zero, and
not eventually zero on either side.

`PROVED.` Every orbit on a finite ring is eventually periodic by finiteness of
the ring state space. Ring enumeration therefore cannot directly exhibit a
neighbour trace that is non-eventually-periodic.

## Structural interpretation

`CONJECTURED.` The four-cycle is a closed ambiguity cycle for the
centre-to-neighbour relation. A viable zero-tail proof would have to show that
such a recurrent cycle cannot be connected to both quiescent spatial tails in
a genuine finite-support spacetime.

`UNKNOWN.` It is not yet proved that every persistent ambiguity forces spatial
periodicity or an infinite nonzero tail. Establishing that implication remains
the most useful interpretation of the obstruction.

