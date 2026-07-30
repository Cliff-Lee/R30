# Ballistic strips: reduced open core

## Correct normal forms

Let equal charged proper cone-phase labels occur at times \(s<t\) on an
outward-parent path.

`PROVED.` Nested raw cones force one of two ballistic plateaux.

### Negative preferred side C-

\[
i_{u+1}=i_u-1,\qquad s\leq u<t.
\]

At a child \(c=i_{u+1}\), the defect-parent indicators at
\((c-1,c,c+1)\) are

\[
001.
\]

For

\[
f(a,b,c)=a\mathbin{\oplus}(b\lor c)
\]

and \(d=A\oplus B\), the exact disagreement update is

\[
d'_c=d_{c-1}\oplus d_c\oplus d_{c+1}
\oplus A_c d_{c+1}\oplus A_{c+1}d_c
\oplus d_cd_{c+1}.
\]

Substituting `001` gives \(d'_c=1\oplus A_c\).  Since the child is a
defect, \(A_c=0\), and because \(d_c=0\), the parent-layer product centre is
`00`.  This is the ballistic `001` strip with a forced `00` diagonal.

### Positive fallback side C+

\[
i_{u+1}=i_u+1.
\]

The parent indicators are `100`.  Left permutivity gives \(d'_c=1\)
independently of the equal centre state.  No zero diagonal follows.

`REFUTED.` C+ is not obtained from C- by reflection, because reflection is
not a Rule 30 symmetry.

## Real finite-support strips

`REFUTED.` Neither local truth tables, zero tails, finite support, nor centre
agreement alone exclude C- or C+.

For C-, take \(x=\{-10\}\), \(p=2\), declared \(W=14\), and

\[
i_t=-12-t,\qquad0\leq t\leq4.
\]

The clipped cone is constantly \([-14,-12]\); phases repeat; the
defect-parent pattern is `001`; and the parent-layer product centre is `00`
at every arrival.

For C+, take \(x=\{10\}\) with the same \(p,W,H\), and

\[
i_t=12+t.
\]

The clipped cone is constantly \([12,14]\) and the parent pattern is `100`.

Both are real time-shift product paths of finite-support orbits.  In both
cases the deterministic selector instead chooses the inner ray:

```text
C- stored:   -12 -13 -14 -15 -16
C- selected:  -8  -7  -6  -5  -4

C+ stored:    12  13  14  15  16
C+ selected:   8   7   6   5   4
```

Thus these examples are obstructions to local strip exclusion, not
counterexamples to the selector theorem.

## Route audit B1--B7

### B1: local truth-table contradiction

`REFUTED.` The C- and C+ finite-support witnesses satisfy every local truth
table.  No purely local Boolean propagation can contradict the interior of
the strip.

### B2: forced-flight endpoints

`UNKNOWN.` The inner endpoint is the only promising location.  The selected
target is closer to the centre than either permanent extreme ray in the
explicit witnesses.  No theorem currently shows that every selector
ballistic segment exposes such a closer same-time defect.

The known gate lemma—arrival at \(-1\) forces centre product `00` and a
defect at \(+1\)—does not address a segment wholly outside \(-1\).

### B3: diagonal recurrence

`REFUTED.` The constant zero diagonal is compatible with a nonzero finite
support orbit for arbitrarily long finite strips and, along the extreme ray,
for all future times.  Solving that diagonal recurrence alone gives the zero
solution but no contradiction.

### B4: periodic pumping

`REFUTED.` Pumping produces the already-realized infinite outward extreme
ray.  Such a ray does not imply nonfinite initial support; finite-support Rule
30 fronts propagate forever.

### B5: minimal counterexample

`UNKNOWN.` Deleting unused declared support cells changes the clipped cone
label and can turn proper into empty.  Deleting the actual singleton destroys
the nonzero orbit.  Shifting does not preserve the fixed centre-agreement
strip.  None of these operations gives a valid smaller selector
counterexample.

### B6: local finite automaton

`REFUTED.` Every faithful local strip automaton has reachable C- and C+
cycles, realized by the singleton witnesses.  A ranking function can exist
only after adding global closest-target information.

### B7: targeted falsification

`PROVED_BOUNDED.` Exact inherited and closure audits have found no selector
collision.  This does not generalize.  The replay witnesses validate both
proper local cycles independently and show why an UNSAT search restricted to
local strip variables would encode a false claim.

## Smallest surviving lemma

The remaining obstruction is global:

> `UNKNOWN.` A closest-negative (or positive-fallback) time-\(H\) defect
> cannot have an outward-parent ancestry containing a phase-repeated
> clipped-cone plateau.

Equivalently, a selector-respecting ballistic plateau must force a strictly
closer same-side defect in its terminal layer, contradicting target choice,
or must be bounded by another target-order resource.

No such implication has been proved.  The explicit extreme-ray cycles show
that the phrase “selector-respecting” and the terminal closest-target
condition are indispensable.

## Reproduction

```bash
.venv/bin/python \
  research/cutoff_path_final_closure/scripts/replay_local_collision_cycles.py
```
