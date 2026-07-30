# Empty-cone local exclusion is false

## Exact scope

`REFUTED.` The following possible lemma is false:

> No real finite-support causal defect path under finite centre agreement can
> repeat a charged empty cone-phase label.

This does **not** refute the deterministic outward selector.  The witness path
is deliberately not the path chosen by the closest-target rule.

## Geometry

Write

\[
L_t=i_t-t,\qquad R_t=i_t+t,\qquad
K_t=[L_t,R_t]\cap[-W,W].
\]

Both endpoints are monotone:

\[
L_{t+1}\leq L_t,\qquad R_{t+1}\geq R_t.
\]

Consequently:

* `PROVED.` Empty cones form an initial segment of every causal path.
* `PROVED.` Once a cone touches the support interval, it never becomes empty
  again.
* `REFUTED.` This one-threshold fact does not prevent repeated empty labels
  before first contact.

On the negative side, emptiness means \(R_t<-W\).  An outward step
\(i_{t+1}=i_t-1\) keeps \(R_t\) constant.  Thus a ballistic outer ray can
remain empty for arbitrarily many path steps even though the cone sequence is
nested.

## Finite-support witness

Take

\[
x=\{-10\},\qquad p=2,\qquad W=10,\qquad H=4.
\]

The centre is zero in both compared orbits through the cutoff.  The later
component \(F^{t+2}(x)\) has a permanent left extreme, giving the real defect
path

\[
i_t=-12-t,\qquad 0\leq t\leq4.
\]

Every arrival is charged and every cone is empty.  Hence phases \(1\) and
\(0\) each repeat:

```text
path:             -12 -13 -14 -15 -16
selected path:     -8  -7  -6  -5  -4
repeated labels:  (empty,1) at 1,3; (empty,0) at 2,4
```

The stored path is real, off-centre, and finite-support.  It is not selected:
at time \(H\), the closest negative defect is \(-4\), not the stored outer
target \(-16\).

## Assessment of routes E1--E4

### E1: geometric monotonicity

`PROVED.` There is one emptiness threshold.

`REFUTED.` Raw endpoint monotonicity alone bounds neither time spent empty nor
charged repetitions: the witness has constant \(R_t\).

### E2: selector ancestry

`UNKNOWN.` The exact remaining possibility is that a closest time-\(H\)
target could have an outward ancestry segment before later turning inward.
The permanent extreme ray does not supply such an example because it is never
the closest target.

### E3: zero-tail reconstruction

`REFUTED.` A zero tail does not kill an empty-cone defect ray.  Outside the
earlier \(A\)-cone, \(A=0\) and the defect is simply occupancy of the later
component.  Rule 30 propagates a finite-support extreme at speed one forever.

### E4: finite-state pumping

`REFUTED.` The smallest local state graph necessarily contains a reachable
ballistic cycle: the `001` negative extreme (and symmetrically the distinct
`100` positive extreme).  It is reachable from genuine finite support.

`UNKNOWN.` A useful automaton would therefore need global target-order data,
not merely local tail and parent state.  No bounded local summary of that data
has been proved.

## Reproduction

```bash
.venv/bin/python \
  research/cutoff_path_final_closure/scripts/replay_local_collision_cycles.py
```

The machine-readable record is
`data/local-collision-cycle-witnesses.json`.
