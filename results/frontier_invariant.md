# p=2 frontier-state abstraction

The minimal phase-resolving abstraction used here is the radius-three word centered at the leftmost or rightmost defect, together with the side. Radii zero through two collapse distinct phases into self-loops; radius three is the first radius that exposes the outward frontier cycles without ambiguity in the observed transitions.

- Reachable states: 11.
- Directed transitions: 11.
- Strongly connected components: 5.
- Nontrivial cyclic SCCs/self-loops: 4.
- Repeated complete normalized product rows: 0.

## Reachable states

- `left|00 00 00 01 01 10 00`
- `left|00 00 00 01 01 10 10`
- `left|00 00 00 01 01 10 11`
- `right|00 10 00 01 00 00 00`
- `right|00 11 00 01 00 00 00`
- `right|01 10 00 01 00 00 00`
- `right|01 11 00 01 00 00 00`
- `right|10 10 01 01 00 00 00`
- `right|10 11 01 01 00 00 00`
- `right|11 10 01 01 00 00 00`
- `right|11 11 01 01 00 00 00`

## Cyclic SCCs

- 2 states, 289 observed internal transitions: `left|00 00 00 01 01 10 10`; `left|00 00 00 01 01 10 11`
- 4 states, 197 observed internal transitions: `right|00 10 00 01 00 00 00`; `right|01 10 00 01 00 00 00`; `right|10 11 01 01 00 00 00`; `right|11 11 01 01 00 00 00`
- 2 states, 24 observed internal transitions: `right|00 11 00 01 00 00 00`; `right|11 10 01 01 00 00 00`
- 2 states, 88 observed internal transitions: `right|01 11 00 01 00 00 00`; `right|10 10 01 01 00 00 00`

## Genuine versus projected cycles

The left period-two SCC `00 00 00 01 01 10 10 ↔ 00 00 00 01 01 10 11` is a genuine local travelling cycle: direct four-state transition enumeration shows that it moves one cell left and alternates independently of the next interior state. The right cyclic SCCs are likewise locally forced at radius three. However, no complete normalized product row repeats in any p=2 maximal trajectory. Thus these are genuine boundary travelling waves but not cycles of the full product configuration.

Cycles seen at radii zero through two are potentially spurious phase collapses. Radius three separates their phases; global realizability still requires the evolving interior supplied by an actual product row.

## Smallest forcing motif

At time `Hmax`, the adjacent pair `P[-1]=10, P[0]=11` forces `P_next[0]=01` for either value of `P[1]`. This length-two motif is smaller than the full radius-one neighborhood and gives an immediate centre disagreement. It is sufficient but not universal across the family; the five radius-one triples listed in `p2_family_report.md` are the complete observed terminal set.
