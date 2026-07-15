# Exact p=2 family analysis

## Exact horizons

| W | exact Hmax | first UNSAT |
|---:|---:|---:|
| 1 | 4 | 5 |
| 2 | 4 | 5 |
| 3 | 4 | 5 |
| 4 | 4 | 5 |
| 5 | 6 | 7 |
| 6 | 7 | 8 |
| 7 | 7 | 8 |
| 8 | 12 | 13 |
| 9 | 14 | 15 |
| 10 | 14 | 15 |
| 11 | 14 | 15 |
| 12 | 14 | 15 |
| 13 | 14 | 15 |
| 14 | 17 | 18 |
| 15 | 19 | 20 |
| 16 | 23 | 24 |
| 17 | 23 | 24 |
| 18 | 23 | 24 |
| 19 | 33 | 34 |
| 20 | 33 | 34 |

The plateaus and jumps, including `23 -> 33` from W=18 to W=19, rule out a literal one-cell-at-a-time recursion for the solver-selected maximal witnesses.

## Adjacent-width tests

Boundary choices are `left right`; they report whether the W model can be extended only by the two new boundary cells and still attain the W+1 maximum.

| W→W+1 | Hmax→Hmax | stored extension | contains ones | feasible boundary extensions | closest simple transform (distance) |
|---|---|---|---|---|---|
| 1→2 | 4→4 | True | True | 00 | identity (0) |
| 2→3 | 4→4 | True | True | 00 | identity (0) |
| 3→4 | 4→4 | True | True | 00,01 | identity (0) |
| 4→5 | 4→6 | False | True | none | identity (3) |
| 5→6 | 6→7 | False | False | none | F2 (1) |
| 6→7 | 7→7 | False | False | 00,01 | reflection (5) |
| 7→8 | 7→12 | False | False | none | F2 (6) |
| 8→9 | 12→14 | True | True | 01 | identity (1) |
| 9→10 | 14→14 | True | True | 00,01 | identity (0) |
| 10→11 | 14→14 | False | True | 00,01 | identity (1) |
| 11→12 | 14→14 | True | True | 00,01 | identity (0) |
| 12→13 | 14→14 | False | False | 00,01 | F2 (8) |
| 13→14 | 14→17 | False | False | none | F2 (10) |
| 14→15 | 17→19 | False | False | none | F2 (6) |
| 15→16 | 19→23 | False | False | none | shift-1 (8) |
| 16→17 | 23→23 | False | False | 00,01 | identity (4) |
| 17→18 | 23→23 | False | True | 00,01 | identity (2) |
| 18→19 | 23→33 | False | False | none | F (10) |
| 19→20 | 33→33 | False | False | 00,01 | identity (16) |

Only 1 of 8 strict horizon increases can be obtained by retaining the W model and choosing the two new boundary bits. Thus the stored family is not a single recursive extension chain. Plateaus often admit extensions, while most jumps require restructuring interior bits. This conclusion concerns these maximal witnesses; it does not rule out a different, canonically chosen recursive family.

## Motifs shared across W

| widths | observations | side | radius-three product motif |
|---:|---:|---|---|
| 20 | 160 | left | `00 00 00 01 01 10 11` |
| 20 | 149 | left | `00 00 00 01 01 10 10` |
| 20 | 20 | left | `00 00 00 01 01 10 00` |
| 15 | 57 | right | `01 10 00 01 00 00 00` |
| 15 | 55 | right | `11 11 01 01 00 00 00` |
| 15 | 51 | right | `00 10 00 01 00 00 00` |
| 15 | 49 | right | `10 11 01 01 00 00 00` |
| 4 | 47 | right | `01 11 00 01 00 00 00` |
| 4 | 45 | right | `10 10 01 01 00 00 00` |
| 1 | 13 | right | `00 11 00 01 00 00 00` |
| 1 | 12 | right | `11 10 01 01 00 00 00` |

The three left motifs present for every W are an entry state followed by a forced period-two outward-travelling frontier. They are structural p=2 behavior, not evidence that the whole product configuration is periodic.

## First forced centre disagreement

Every maximal model disagrees exactly at `Hmax+1`. The predecessor radius-one product triples are:

- `10 00 00`: 10 widths.
- `10 11 01`: 4 widths.
- `10 11 10`: 3 widths.
- `00 00 10`: 2 widths.
- `11 00 01`: 1 widths.

The two-cell predecessor motif `10 11` at coordinates `(-1,0)` is the smallest observed sufficient motif: Rule 30 sends the A component to 0 and the B component to 1 regardless of the right neighbor. It occurs in 7 of 20 widths. A single agreement state at the centre cannot force the next disagreement; the five recorded radius-one triples cover all 20 models.
