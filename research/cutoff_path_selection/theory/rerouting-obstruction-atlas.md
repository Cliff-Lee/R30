# Rerouting obstruction atlas

## O1. Synthetic permanent outer ray

Status: `REFUTED` as an abstract laminar-DAG selection theorem; not a Rule 30
counterexample.

Let the only vertex at layer \(t\) be

\[
i_t=W+p+t.
\]

The path stays off-centre, has a parent at every layer, starts within the
Phase-2 radius bound \(W+p\), and its cones are nested.  Every arrival is
charged, every cone is empty, and each phase repeats.  Its multiplicity is

\[
\left\lceil H/p\right\rceil.
\]

Thus finite branching, centre avoidance, the parent property, nested cones,
and the initial-radius bound do not imply S1.  A proof must use the other
defects forced by an actual Rule 30 product orbit.

## O2. Ballistic collision interval

Status: `PROVED_BOUNDED` Rule 30 motif.

Parameters:

```text
p=2, W=9, H=13
x={-9,-7,-1,5}
target=-1
```

Collision:

```text
time:        8  9 10
coordinate: -2 -3 -4
cone:       [-9,6] throughout
phase:       0  1  0
```

The two phase-zero arrivals collide.  The interval is the unique geodesic,
so repair requires a wider detour.  Among 16 minimum-charge paths to this
target, one collides and 15 are injective.

What it refutes:

* every minimum path is injective;
* equal labels permit direct cycle deletion;
* equal cone/phase/product state identifies a repeatable slab.

What it does not refute:

* existence of an injective path;
* minimum-charge existence;
* S1.

## O3. Positive tie-target trap

Status: `PROVED_BOUNDED`.

Parameters:

```text
p=2, W=9, H=12
word=40149
x={-9,-7,-5,-3,-2,1,2,3,6}
```

The closest cutoff defects are \(-2,+2\).  Independent literal enumeration
finds 4,955 total real paths.  Target statistics include:

| target | real paths | least multiplicity | least charge |
|---:|---:|---:|---:|
| \(+2\) | 25 | 2 | 8 |
| \(-2\) | 16 | 1 | 3 |

The stored injective path to \(-2\) is

```text
-9 -8 -7 -6 -5 -4 -3 -4 -3 -3 -4 -3 -2
```

This refutes the hard-coded positive nearest-target selector, including all
nonminimum paths to that selected target.

## O4. Unique-nearest target trap

Status: `PROVED_BOUNDED`.

Parameters:

```text
p=2, W=9
word=295170
x={-8,-1,6,9}
```

At \(H=12\), the unique nearest target is \(+2\).  All 32 paths to it have
least multiplicity 2.  Target \(+3\) also fails, while target \(-3\) has an
injective minimum path.  At \(H=13\), unique nearest \(+1\) fails and
\(-2\) succeeds.

This refutes selection from the globally nearest-radius target set.  It also
shows that target exchange can require radius overhead one.

Across every \(p=2,W=9\) admissible cutoff:

* overhead 0 suffices in 523,943 cases;
* overhead 1 is necessary and sufficient in 2 cases;
* no larger overhead was observed.

This is bounded evidence, not an overhead theorem.

## O5. Left/right selector asymmetry

Status: `PROVED_BOUNDED`.

Across all 523,945 admissible cutoffs at \(p=2,W=9\):

* the left-preferred closest-side target always has an injective
  minimum-charge path;
* the closest right target has no injective path in 391 cases;
* some minimum path to the closest left target collides in 171 cases, so
  path exchange remains necessary even on the good side.

“Left-preferred” means the closest negative defect when one exists and the
only available positive side otherwise.

The asymmetry is supported by a proof-level local mechanism: closest negative
frontiers at \(\le-2\) have a forced inward flight by left permutivity, while
the reflected statement is false.

## Catalogue conclusion

The obstructions separate three logically independent choices:

1. which target is selected;
2. whether charge is minimized;
3. which path among paths of the chosen scope is selected.

`REFUTED.` Fixing target before optimizing the colour objective is sound in
general.

`OBSERVED.` Minimum charge itself did not prevent injective selection on the
left-preferred target in the hostile domain, but “every minimum path” failed.

`UNKNOWN.` The surviving symbolic task is a left-frontier gate-exchange
theorem, not direct deletion of a repeated-colour interval.
