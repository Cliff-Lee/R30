# Phase-1 extremizer atlas

## Exhaustive domain

`PROVED_BOUNDED.` Every nonzero row in \([-W,W]\) was enumerated for
\(1\leq p\leq6,\ 1\leq W\leq9\). The maxima and numbers of extremizers are:

| \(p\) | \(M\), \(W=1,\ldots,9\) | extremizer counts |
|---:|---|---|
| 1 | 1 2 3 4 5 6 7 8 9 | 1 4 7 16 31 64 127 256 511 |
| 2 | 4 4 4 4 6 7 7 12 14 | 1 1 1 2 7 11 67 3 1 |
| 3 | 1 2 6 6 6 10 10 13 13 | 3 1 1 2 8 6 10 5 9 |
| 4 | 2 2 3 6 8 9 9 12 12 | 3 4 1 2 2 1 58 27 55 |
| 5 | 5 5 5 5 7 7 8 10 13 | 1 1 1 5 1 3 27 6 22 |
| 6 | 1 3 7 7 7 9 9 11 12 | 2 1 1 2 3 1 13 41 5 |

All 1,445 witnesses are stored machine-readably in `data/phase1-results.json`.

## Reusable motifs

### Period two

At \(W=8\), the three extremizers are

```text
10000001000000100
10000001000000110
10000001000000101
```

Their common core is \(\{-8,-1,6\}\), their centre word is `01`, and their
canonical minimum path is

```text
1 2 1 2 1 2 1 2 1 2 1 2 1 0.
```

`OBSERVED.` The delay is a repeated two-site bounce, not repeated consumption
of distinct positions.

At \(W=9\), the unique extremizer is

```text
0100000010000001001
```

with ones \(\{-8,-1,6,9\}\). The spatial gap-seven core persists, but the
minimum path changes sides. This is evidence of a motif, not an induction.

### Period four

The \(W=5\) extremizers are

```text
11110000010
11110000011
```

with common left block \(-5,-4,-3,-2\), a one at 4, centre word `0010`, and
minimum charge \(W\). The full path analysis is in
`reports/p4-W5-causal-path.md`.

At \(W=8\), 27 extremizers mostly share the left block
\(-8,\ldots,-2\), centre word `1110`, and a flexible right motif.

`OBSERVED.` Plateaux in \(M(4,W)\) support combinatorial families, while
jumps restructure the common motif.

### Other periods

- \(p=3,W=8\): five extremizers share left motif
  `10011111`, centre word `011`, and a right cluster near 4--8.
- \(p=5,W=8\): six extremizers share centre word `00101` and a sparse left
  scaffold at \(-8,-6,-2,-1\).
- \(p=6,W=8\): 41 extremizers predominantly share a long left one-run and
  centre word `010111`.

## Failure location and sensitivity

For the 842 extremizers through \(W=8\), flipping one initial variable at the
first failed equality gives these sensitivity classes relative to the bound
edges:

| class | count |
|---|---:|
| interior only | 515 |
| left edge included | 295 |
| right edge included | 17 |
| both edges included | 13 |
| no single-bit sensitivity | 2 |

`REFUTED.` The first failed equality is not always singly sensitive to a
support-edge bit. Nonlinear higher-order dependence can make every single
edge flip locally invisible.

`OBSERVED.` Left sensitivity dominates right sensitivity, consistent with
Rule 30's left-permutive asymmetry.

## Width induction

`REFUTED.` A maximal witness at width \(W+1\) is not generally obtained from
a maximal width-\(W\) witness by adding two boundary bits. This already fails
at most strict \(p=2\) jumps.

`UNKNOWN.` A coarser induction on a cone-labelled disagreement path remains
possible. The spatial word itself is not the stable inductive object.

## Diagrams

`PROVED_BOUNDED.` `data/selected-defect-diagrams.txt` contains literal product
diagrams for representative maximal cases
\((p,W)=(2,8),(3,8),(4,5),(5,1),(6,8)\), including the selected minimum path.

Reproduce:

```bash
python3 research/fixed_width_rigidity/scripts/render_examples.py
```
