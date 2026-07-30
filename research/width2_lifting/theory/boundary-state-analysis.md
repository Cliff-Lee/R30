# Boundary state, grouped dynamics, and invariants

## Candidate state definitions

`PROVED.` The state \((t\bmod p,b_t)\) is sufficient and exact for the single
local equation at column 1. It is insufficient for a complete spacetime:
for every nonzero periodic centre its recurrent component branches and
supports non-eventually-periodic paths.

`REFUTED.` Adding any fixed finite temporal suffix, without a persistent
support-edge witness, cannot recognize finite support. The finite-prefix
indistinguishability theorem gives every full-shift prefix a finite-support
realization whose support is allowed to depend on the prefix length.

`REFUTED.` A fixed-height check of both zero tails is likewise insufficient
when their locations are not bounded. The period-seven configuration can be
truncated beyond the dependency cone at every requested height.

`UNKNOWN.` Candidate states retaining a certified left edge, right edge,
phase, and a bounded word near each edge have not been proved closed under a
\(p\)-step evolution. The edge coordinates are unbounded, and quotienting
them by translation loses their distances to the observed columns.

## Temporally grouped dynamics

`PROVED.` Grouping time into blocks of length \(p\) turns the local
transducer into a relation on the two possible values of \(b_{np}\), not a
function. Boundary data are needed to select a unique block successor.

`OBSERVED.` For \(a=10\), locally admissible neighbour-prefix counts for
lengths 1–8 are

```text
2, 3, 5, 7, 12, 17, 29, 41.
```

`PROVED.` Their growth and the internally branching four-state SCC refute
determinism of the phase-and-bit block state.

`PROVED.` The period-seven neighbour word `1001` is a four-step cycle in this
relation. It reconstructs the left word `1110`.

## What zero tails contribute

`PROVED.` For a fixed finite horizon and an unfixed support bound, two zero
tails contribute no restriction to the finite trace language: the full-shift
and finite-support prefix languages coincide.

`OBSERVED.` A zero boundary fixed at the origin is very different. In the
exhaustive \(p=2,3,4,\ n\le8\) count, a left-zero tail \(x_i=0\) for \(i<0\)
admits only four table rows: the words `011` through length 6 and `1101`
through length 8, one neighbour prefix per side. It admits no length-8 prefix
with centre `10`.

`OBSERVED.` For centre `10` through length 8, the unrestricted finite cone
has 10 left-neighbour and 12 right-neighbour prefixes. A right-zero tail at
the origin leaves 2 and 1 respectively. A size-seven ring has 2 on each side.

`SOURCE.` These counts concern a boundary at a specified coordinate. A
finite-support configuration may have its boundary arbitrarily far away, so
the observation does not establish eventual rigidity.

## Difference dynamics

`PROVED.` A full-shift configuration and its light-cone truncation agree on
the observed columns until the earliest causal path from a truncated site can
arrive. Thus disagreement fronts cannot travel faster than one cell per time
step.

`OBSERVED.` In the period-seven truncation experiment, increasing the horizon
simply moves the initial disagreement fronts outward. This preserves the
periodic trace for any chosen finite time and prevents a uniform
support-independent contradiction horizon.

`UNKNOWN.` No pair of distinct genuine finite-support completions with the
same periodic centre for all time is known, so the proposed persistent
ambiguity lemma could not be tested on a positive infinite example.

`UNKNOWN.` It remains unproved that persistent adjacent-trace disagreement
forces spatial periodicity or an infinite nonzero tail. The period-seven ring
is compatible with that conjecture but does not prove it.

## Invariant search

| candidate | result |
|---|---|
| number of local neighbour choices | `REFUTED` as decreasing: it grows for `a=10` |
| phase plus current neighbour bit | `REFUTED` as sufficient: recurrent branching for every nonzero \(a\) |
| any fixed finite temporal suffix | `REFUTED` as a finite-support recognizer by prefix indistinguishability |
| distance from a fixed support edge to the observed column | `PROVED` causal quantity, but unbounded across configurations and not monotone under all local transitions |
| disagreement-front speed | `PROVED` bounded by radius one, but supplies no contradiction without a fixed edge |
| boundary displacement per period | `UNKNOWN`; no symbolic monotonicity proof |
| parity or weighted parity | `UNKNOWN`; no candidate survived enough tests to state |
| lexicographic boundary word | `UNKNOWN`; no closed bounded state was found |
| pre-existing defect-ancestry cost | `CONJECTURED`; 1722 stored witnesses have no failure, but no local predecessor proof |

`PROVED.` No new monotone zero-tail invariant was established in this
campaign.

## Required compression lemma

`CONJECTURED.` The most useful next lemma is:

> For a fixed nonzero periodic centre word, every recurrent branch choice in
> the locally admissible neighbour transducer consumes new dependency on at
> least one initial site farther from the centre. Infinitely many recurrent
> branch choices therefore require an unbounded nonzero tail.

`PROVED.` If true in a sound full-spacetime formulation, this lemma would
leave only finitely many branch choices for a finite-support initial row.
Thereafter the finite phase/state evolution would be deterministic and hence
eventually periodic, producing the Jen/Kopra contradiction.

`UNKNOWN.` “Consumes new dependency” still needs an exact definition stable
under Rule 30's nonlinear sideways reconstruction. This is the current
mathematical bottleneck.
