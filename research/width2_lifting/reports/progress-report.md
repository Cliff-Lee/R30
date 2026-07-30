# Campaign progress report

## Repository isolation

`PROVED.` Work began from
`6c12779208b3f42757c70436d3cce01699f1e621` on a new branch
`rule30-width2-lifting`. No `AGENTS.md` file was present. The main manuscript
under `paper/` was not modified.

`OBSERVED.` Milestone commits before this report:

```text
c406bbf Start isolated width-two lifting campaign
e659a14 Map width-two literature and formalize targets
4ded0f9 Add independent periodic-ring analyser
958cd90 Reproduce and classify periodic-ring obstruction
38f3d18 Add validated finite-support prefix encoder
5ce0ec2 Add independent certificate workflow for finite prefixes
536d422 Prove finite-prefix indistinguishability
abd21a4 Build local neighbour-trace transducer
ee4631d Classify local branching and audit M grid
51d130a Count boundary-model neighbour prefixes
```

## Literature outcome

`SOURCE.` Jen Proposition 3 already proves that nonzero finite-support Rule 30
can have at most one eventually periodic column. Kopra Corollary 3.7 excludes
every eventually periodic width-two trace on the larger left-finite class.

`PROVED.` The missing bridge need only make either adjacent neighbour
eventually periodic. Its period may be arbitrary; the least common multiple
with the centre period makes the pair eventually periodic.

`OBSERVED.` No inspected primary source states the width-one-to-width-two
finite-support bridge.

## Reproduction outcome

`PROVED.` The period-seven orbit is

```text
1111101 -> 0000001 -> 1000011 -> 0100110 -> 1111101.
```

At phase zero, the centre has least period 2; both neighbours and both pairs
have least period 4.

`REFUTED.` Same-period lifting fails on spatial rings and the unrestricted
full shift.

`PROVED.` The example does not refute period-multiplying lifting or
finite-support lifting.

## New structural results

`PROVED.` Finite-prefix indistinguishability: on any fixed finite spacetime
window, arbitrary full-shift traces and finite-support traces have the same
language. This follows by truncating the initial row outside the dependency
cone.

`REFUTED.` Zero-tail rigidity cannot be captured by a forbidden finite trace
word, or by any state that remembers only a fixed finite trace suffix without
a persistent support-edge witness.

`PROVED.` The exact local neighbour transducer has \(2p\) phase/bit states.
It supports non-eventually-periodic paths for every nonzero periodic centre;
only the all-zero centre lacks recurrent branching.

`REFUTED.` The local \(2p\)-state transducer and its \(p\)-step grouped
relation cannot prove neighbour eventual periodicity by themselves.

## Computational outcome

`OBSERVED.` No infinite finite-support counterexample was found. There are
thousands of replay-verified finite prefixes satisfying a periodic centre and
avoiding all tested pair periods, which is consistent with the truncation
theorem.

`PROVED_BOUNDED_UNSAT.` Two representative bounded UNSAT formulas have
independently verified DRAT proofs.

`PROVED_BOUNDED_EXHAUSTIVE.` Independent literal enumeration recomputed
\(M(p,W)\) for \(p=1,\ldots,4,\ W=1,\ldots,6\) with no mismatch against the
existing table.

`OBSERVED.` The 240 existing certified values satisfy \(M(p,W)\le2W+3\).
Per-\(p\) constants fitted on widths 1–10 had no held-out failure on widths
11–20. This remains finite evidence.

## Decision-tree position

`OBSERVED.` Branch 1 did not occur: no infinite counterexample was found.
Branch 2 produced a local finite graph, but it was proved insufficient.
Branch 3 produced a structural obstruction rather than a monotone invariant.
Branch 4 remains plausible through the existing \(M(p,W)\) data.

`SOURCE.` The defensible continuation is a boundary-enriched version of
Branch 2: define a state that carries a sound witness to the same fixed
support edges, and prove recurrent local branching consumes fresh dependency
outside those edges.

## Validation

`OBSERVED.` At the latest source milestone, the full explicit suite had
83 tests passing and 2 optional Z3 tests skipped because Z3 is not installed.
The final report commit reruns this same suite.
