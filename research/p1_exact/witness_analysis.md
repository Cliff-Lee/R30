# Witness analysis and exhaustive classification

## Compact table

`1`/`0` patterns below list coordinates `-W,...,W`.  The centre trace includes
times `0,...,W+2`, so its final transition is the failed equality at `s=W+1`.
The count is the number of all extremal configurations, not the number of
solver-selected representatives.

| W | closed-form initial row | centre trace | count | unique? |
|---:|---|---|---:|---|
| 0 | `1` | `110` | 1 | yes |
| 1 | `101` | `0001` | 1 | yes |
| 2 | `10100` | `11110` | 4 | no |
| 3 | `1010100` | `000001` | 7 | no |
| 4 | `101010000` | `1111110` | 16 | no |
| 5 | `10101010000` | `00000001` | 31 | no |
| 6 | `1010101000000` | `111111110` | 64 | no |
| 7 | `101010101000000` | `0000000001` | 127 | no |
| 8 | `10101010100000000` | `11111111110` | 256 | no |
| 9 | `1010101010100000000` | `000000000001` | 511 | no |
| 10 | `101010101010000000000` | `1111111111110` | 1024 | no |

The exact formula is

\[
N_W=\begin{cases}2^W,&W\text{ even},\\2^W-1,&W\text{ odd}.
\end{cases}
\]

It was first observed by exhaustive enumeration through `W=10` and is now a
corollary of trace reconstruction.  Nonuniqueness begins at `W=2`.

## Spacetime triangles

`#` is one and `.` is zero.  Rows are times `0,...,W+2`; a fixed coordinate
window is used so the centre column is vertically aligned.

```text
W=0
0  ..#..
1  .###.
2  ##..#

W=1
0  ...#.#...
1  ..##.##..
2  .##..#.#.
3  ##.###.##

W=2
0  ....#.#......
1  ...##.##.....
2  ..##..#.#....
3  .##.###.##...
4  ##..#...#.#..

W=3
0  .....#.#.#.......
1  ....##.#.##......
2  ...##..#.#.#.....
3  ..##.###.#.##....
4  .##..#...#.#.#...
5  ##.####.##.#.##..

W=4
0  ......#.#.#..........
1  .....##.#.##.........
2  ....##..#.#.#........
3  ...##.###.#.##.......
4  ..##..#...#.#.#......
5  .##.####.##.#.##.....
6  ##..#....#..#.#.#....
```

The first effect of truncating the alternating left wall can reach the centre
only at time `W+2`, exactly where every displayed trace flips.

## All extremizers, not only one family member

For even `W`, every extremizer has the forced left/centre prefix
`1010...1` on coordinates `-W,...,0`; all `W` positive bits are free.

For odd `W`, choose any nonzero positive word `(x_1,...,x_W)`.  Its negative
half is uniquely reconstructed by

\[
x_{-k}=\begin{cases}
\bigvee_{i=1}^{k}x_i,&k\text{ odd},\\
x_k\wedge\bigwedge_{i=1}^{k-1}\neg x_i,&k\text{ even}.
\end{cases}
\]

This proves that all extremizers belong to one finite-state description, but
not to the single closed-form subfamily in the table.  Every extremizer has
left boundary bit `x_{-W}=1`.  The right boundary bit is not fixed.

The closed-form subfamily is the simplest member: its positive half is all
zero for even `W` and has only `x_1=1` for odd `W`.  It obeys the two-step
recurrence

\[
\operatorname{supp}(x^{(W+2)})=
\operatorname{supp}(x^{(W)})\cup\{-W-2\}.
\]

## Archived endpoint witnesses

The 20 archived solver-selected witnesses are reproduced in `witnesses.csv`.
They all replay with a constant centre through time `W+1` and a flip at time
`W+2`.  The exact-search endpoint record is used except at `W=4,8,16`, where
the endpoint was already the pilot lower bracket and the stored pilot model is
the source used by the project's diagram generator.

The archived witnesses look irregular because the solver was free to choose
the positive half (even `W`) or any nonzero positive word (odd `W`).  Their
variation is predicted exactly by the classification; it is not evidence for
a more complicated recurrence.

## Pattern proposals tested and rejected

- **A unique alternating witness.** False from `W=2` onward; there are four
  width-two extremizers.
- **A recurrence in the solver-selected rows.** Not meaningful: solver choices
  vary within exponentially large classified families.
- **Reflection normalization.** Invalid for Rule 30; `011` and its reflection
  `110` have different outputs.
- **Complement normalization.** Invalid; complementation does not conjugate
  Rule 30 to itself.
- **A defect cellular automaton.** Not assumed.  The exact defect identity
  retains underlying row variables, so the proof works directly with the
  spacetime trace.

Every accepted pattern above was checked against every extremizer through
`W=10`, not just against the closed-form or archived representatives.
