# Exact alternating branch in the infinite-rank core

## Status

`PROVED`.

The reverse-tree rank theorem permits words of infinite rank. The two alternating families are explicit examples.

## Period-seven Rule 30 orbit

Literal Rule 30 has the spatial period-seven temporal cycle

```text
1111101 -> 0000001 -> 1000011 -> 0100110 -> 1111101.
```

Repeat each row periodically on the full shift. At even Rule 30 times, group cells into the two-cell blocks used by the exact automaton `H`.

For the macrotime rows `1111101` and `1000011`:

- the central block is `11` in both rows;
- the first right block is respectively `11` and `00`;
- the interface sequence is therefore `101010...`, or `010101...` after one macrotime shift.

## Infinite reverse-tree rank

Fix any delay `d` and window length `L`. Truncate the periodic right row to `00` beyond a block farther right than the complete radius-one dependency cone for times `d,...,d+L-1`. The resulting initial right row is eventually zero and produces the same alternating window.

Hence every finite alternating word occurs at every delay:

\[
\rho((10)^m)=\rho((01)^m)=\infty,
\]

with the analogous statement for odd lengths.

## Why this is not a p=2 counterexample

The constant-`11` fibre has a unique left completion for a fixed interface sequence. The period-seven orbit supplies that completion. Its left block row is spatially periodic with period seven and contains nonzero blocks in every period. Therefore it is not eventually `00` in either alternating phase.

Thus the most obvious infinite-rank branches are excluded by the finite-left condition.

## Finite hostile search

`FINITE-EXHAUSTIVE`: among spatial block rings of sizes 1 through 9, the only temporal cycles whose distinguished block remains `11` at every macrotime occur at block period seven and have alternating interface trace. This supports, but does not prove, a classification of the full infinite-rank core.

## New proof target

A sufficient theorem is:

> Every infinite-rank right-interface branch whose exact left completion is eventually zero is alternating.

The established result would then exclude it. A more general sufficient theorem is that every infinite-rank branch has a non-eventually-zero unique left completion.
