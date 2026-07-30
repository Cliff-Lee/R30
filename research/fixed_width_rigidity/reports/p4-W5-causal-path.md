# Tight causal obstruction at \(p=4,W=5\)

## Witness and conventions

`PROVED_BOUNDED.` The exhaustively maximal witness

```text
11110000010
```

is printed from coordinate \(-5\) to \(5\), so its ones are
\(\{-5,-4,-3,-2,4\}\). It satisfies all period-four centre comparisons
through inclusive horizon \(M=8\) and first fails at \(\tau=9\).

The product state at time \(t\) and coordinate \(i\) is
\((F^t(x)_i,F^{t+4}(x)_i)\). A row below describes each path **arrival**.
The two Rule 30 triples are the time-\(t-1\) neighbourhoods producing the
arrival state; they are absent at time zero. Edge distances are measured from
the fixed original edges \(-5\) and \(5\). The \(A\)- and \(B\)-cone columns
are the backward cones of \(F^t(x)_i\) and \(F^{t+4}(x)_i\), intersected with
the same original support interval.

## Complete canonical minimum path

`PROVED_BOUNDED.` The canonical path is

```text
2 1 1 2 2 1 1 2 1 0
```

and has minimum charge five, exactly \(W\).

| \(t\) | \(i_t\) | phase | direction | charged | product | \(A\) triple | \(B\) triple | left dist. | right dist. | \(A\)-cone | \(B\)-cone |
|---:|---:|---:|---|---|---|---|---|---:|---:|---|---|
| 0 | 2 | 0 | start | no | 01 | — | — | 7 | 3 | [2,2] | [-2,5] |
| 1 | 1 | 1 | inward | no | 01 | 000 | 011 | 6 | 4 | [0,2] | [-4,5] |
| 2 | 1 | 2 | stationary | yes | 01 | 000 | 010 | 6 | 4 | [-1,3] | [-5,5] |
| 3 | 2 | 3 | outward | yes | 10 | 011 | 111 | 7 | 3 | [-1,5] | [-5,5] |
| 4 | 2 | 0 | stationary | yes | 10 | 010 | 000 | 7 | 3 | [-2,5] | [-5,5] |
| 5 | 1 | 1 | inward | no | 10 | 011 | 000 | 6 | 4 | [-4,5] | [-5,5] |
| 6 | 1 | 2 | stationary | yes | 10 | 010 | 000 | 6 | 4 | [-5,5] | [-5,5] |
| 7 | 2 | 3 | outward | yes | 01 | 111 | 011 | 7 | 3 | [-5,5] | [-5,5] |
| 8 | 1 | 0 | inward | no | 01 | 000 | 001 | 6 | 4 | [-5,5] | [-5,5] |
| 9 | 0 | 1 | inward | no | 01 | 000 | 001 | 5 | 5 | [-5,5] | [-5,5] |

`PROVED_BOUNDED.` Literal Rule 30 replays every row of the table. For example,
at time 3 the component outputs are
\(\operatorname{R30}(0,1,1)=1\) and
\(\operatorname{R30}(1,1,1)=0\), giving product state 10 at the listed
transition as recorded by the generator.

## Exact revisits

The charged arrivals occur at times \(2,3,4,6,7\), at coordinates

```text
1 2 2 1 2
```

`REFUTED.` Charging to an absolute path coordinate is not injective:

- coordinate 1 is revisited at charged times 2 and 6;
- coordinate 2 is used at charged times 3, 4, and 7.

The requested progressively enriched labels behave as follows on this path.

| label | largest multiplicity | exact repetition |
|---|---:|---|
| coordinate | 3 | 1 at 2,6; 2 at 3,4,7 |
| coordinate + phase | 2 | (1,2) at 2,6; (2,3) at 3,7 |
| coordinate + product | 2 | (2,10) at 3,4 |
| coordinate + phase + product | 1 | none |
| edge distance + phase | 2 | (4,2) at 2,6; (3,3) at 3,7 |
| outward \(B\)-cone support endpoint | 5 | cell 5 at every charged arrival |
| directed local transition | 2 | positive stationary `00 10 00 -> 10` at 4,6 |

`PROVED_BOUNDED.` The full minimum-path DAG has exactly two minimum-charge
paths. The other is

```text
2 1 1 2 1 1 1 2 1 0.
```

Both paths repeat coordinates and coordinate/phase labels. Thus this
position-injectivity failure is not caused by the canonical tie rule.

`REFUTED.` This is the smallest position-repeat obstruction found for
\(p=4\), and it is tight in the sense charge \(=W\). It is not the smallest
over all periods: \(p=2,W=3\), word `1000001`, has the unique minimum path
`-1 -1 -1 0`; and \(p=6,W=3\) already gives a tight repeated-position path.

## Cycle deletion

The phase-aligned coordinate repetitions span times 2 to 6 and 3 to 7.
Each segment has length four and charge three. Replacing either segment by a
same-duration path cannot reduce charge: the exact layered-DAG minimum is
also three, with two minimizing segments.

`REFUTED.` Simply deleting either repeated segment does not preserve causal
validity. Both proposed shortened paths first fail at their new time 5,
where coordinate zero is not a defect. This is forced by the definition of
\(\tau=9\) as the first centre defect.

The repeated directed transition at times 4 and 6 is not phase aligned.
Deleting it first asks for a defect at coordinate 2 in shifted time 5, which
does not exist.

`PROVED.` Equality of a local path label does not identify the intervening
spacetime slabs. Cycle deletion would require a temporal conjugacy or
periodicity of the full product neighbourhood, neither of which follows from
centre agreement.

## Domain-wide label audit

`PROVED_BOUNDED.` On the deterministic canonical minimum paths of all
1,048,512 cases with \(p\leq6,W\leq8\), maximum multiplicities were:

| label | maximum |
|---|---:|
| coordinate | 6 |
| coordinate + phase | 6 |
| coordinate + product | 4 |
| coordinate + phase + product | 3 |
| edge distance + phase | 6 |
| associated support cell | 7 |
| directed local transition | 4 |

No requested local label is injective on that domain. Coordinate + phase +
product is strongest among them, but its maxima by \(W=1,\ldots,8\) are

```text
1 1 1 1 1 2 2 3
```

so even its observed multiplicity does not stabilize.

`PROVED_BOUNDED.` There are 52 phase-free directed defect transition types
on either side. Of these, 36 are charged on the positive side and 32 on the
negative side. With four phases, the necessary local continuation graph has
208 nodes and 5,408 edges and is one strongly connected component. It is a
local over-approximation, but its charged cycles rule out a well-founded
potential depending only on that transition label.

Across repeated directed transitions in the exhaustive trajectories, the
fixed-edge distance increased 277 times, stayed equal 1,094 times, and
decreased 80 times.

`REFUTED.` Repetition therefore does not force strictly decreasing edge
distance or a non-cyclic phase order.

## Reproduction

```bash
python3 research/fixed_width_rigidity/scripts/causal_label_audit.py
.venv/bin/python -m pytest -q \
  research/fixed_width_rigidity/tests/test_causal_label_audit.py
```

The complete machine record is in `data/causal-label-audit.json` under
`tight_p4_W5`.
