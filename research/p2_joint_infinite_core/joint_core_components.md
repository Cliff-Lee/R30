# Joint-core components

## Classification boundary

`UNKNOWN`: there is no complete exact age-36 joint graph to decompose.  The
42 nonalternating words in the right projection cannot be promoted to paths,
components, or orbits without their nested staircase witnesses and complete
left states.

`PROVED`: the two alternating projections belong to one explicitly classified
periodic full-shift orbit, with the two interface phases obtained by a
macrotime shift.

## Component A: alternating period-seven

Literal Rule 30 has the spatially period-seven, temporally period-four orbit

```text
1111101 -> 0000001 -> 1000011 -> 0100110 -> 1111101.
```

Pair spatial sites as `(2j-1,2j)` at even Rule 30 times.  On the two blocked
rows the central block is `11`; the first right block is respectively `11`
and `00`.  Therefore the interface is `1010...`, with `0101...` after a
macrotime shift.

The first seven blocks to the left are

```text
phase 10: 10 11 11 01 11 11 11
phase 01: 01 00 10 11 00 00 11
```

and each list repeats spatially.  Both contain nonzero blocks, so neither
completion is eventually `00`.

`PROVED`: equation (4) in `joint_reverse_tree_definition.md` makes the left
completion unique for a fixed interface.  Since the displayed full-shift
orbit realizes the alternating interface, its periodic left half is that
unique completion.  Consequently neither alternating branch is a finite-left
counterexample.

`PROVED`: every finite alternating word has infinite reverse rank.  For any
age and window length, truncate the displayed periodic right row only beyond
the complete finite dependency cone.  The resulting eventually-zero right
initial row realizes the same window at that age.

## Other requested classes

No additional class has been established:

| Class | Status |
|---|---|
| another spatially periodic Rule 30 orbit | `UNKNOWN` in the exact joint core |
| eventually periodic, nonalternating | `UNKNOWN` |
| substitutional or morphic | `UNKNOWN` |
| parametric staircase family | `UNKNOWN` |
| genuinely nonperiodic branch | `UNKNOWN` |

The earlier ring search through block period nine is `FINITE-EXHAUSTIVE` and
found only the period-seven alternating component in its domain.  It is not
rerun here and is not used to classify unbounded spatial periods.

## Nestedness warning

The presence of a projected word at every finite reverse age does not provide
a consistent full-shift spacetime.  A component classification requires a
nested sequence of the exact states from (11), not independently chosen
realizations of its successive windows.  This condition is met by the
period-seven construction and has not been checked for any nonalternating
projection.

## Reproduction

```bash
python research/p2_joint_infinite_core/verify_periodic_core_orbits.py \
  --emit research/p2_joint_infinite_core/periodic_core_orbits.json
```
