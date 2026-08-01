# ChatGPT web Campaign 2 preservation status

## Repository state at preservation

- Branch: `research/p2-joint-infinite-core`
- Parent checkpoint: `e1044e5` (`research/p2-window-rank-grammar`)
- Campaign start commit: `26f9eb42d5036c3d7555d5787b133edf4f2292b0`
- No campaign solver or census process was running at preservation time.

## Completed exact checkpoints

- Exact right languages `R_1,...,R_36` are present.
- Counts include `|R_18|=452` and `|R_36|=7747`.
- `R18.txt` SHA-256:
  `e958e361a9cc35de61068c3ac4952208c8d8ce81ebc22ec4b65b936ae6707aa9`.
- Exact joint cascades for `K=17,...,24` reproduce the certified earlier results.
- Additional bounded joint cascades and record summaries are present through `K=36`.
- Source for the reusable Z3 C-API trace solver and exact left reconstruction is preserved.

## Important mathematical status

The Campaign 2 calculations are bounded diagnostics. They do not prove p=2.
The intended next task is exact joint infinite-core classification, retaining complete left anti-diagonal information and exact right realizability.

## Excluded transient files

Compiled binaries, Python caches, PID files, and empty stdout checkpoint files were excluded from Git. Original compact run logs are included in the separate full snapshot archive, not the Git history.
