# Full-cone local exclusion is false

## Exact scope

`REFUTED.` The following possible lemma is false:

> No real finite-support causal defect path under finite centre agreement can
> repeat a charged full cone-phase label.

This is not a selector counterexample.  It shows that clipping to the full
support interval loses information which finite support does not restore
locally.

## Finite-support witness

Take

\[
x=\{-1\},\qquad p=2,\qquad W=1,\qquad H=4.
\]

Literal Rule 30 evolution verifies centre agreement through \(H\).  The
coordinate sequence

\[
(1,1,1,1,2)
\]

is a real off-centre causal defect path.  The charged arrivals at times \(2\)
and \(4\) both have label

\[
([-1,1],0).
\]

The local product neighbourhood changes between the two visits:

```text
t=2, i=1: product neighbourhood 00 10 00
t=4, i=2: product neighbourhood 00 01 10
```

Thus equal full cone and phase imply neither equal coordinate nor equal local
product state.

The deterministic selector follows

\[
(-3,-4,-3,-2,-1)
\]

to the preferred negative target \(-1\), and is collision-free.

## Assessment of routes F1--F4

### F1: translation and time separation

`REFUTED.` Equality of full labels does not force equal selector position or
zero displacement.  Clipping has discarded both raw endpoints.

### F2: product-state pumping

`REFUTED.` A repeated full label alone does not repeat the local product
state, so there is no pumpable state.  Adding a local state component would
remain finite for fixed \(p,W\), but no symbolic nonrepetition theorem for the
selected ancestry is known.

### F3: finite-state automaton

`UNKNOWN.` An automaton containing only selector position, one local
neighbourhood, phase, and target side is not known to be complete: future
valid-parent sets depend on an expanding product spacetime region.  Making
the entire finite initial word part of the state gives a finite graph for a
fixed \(W\), but the time-shift product orbit is deterministic and can still
cycle only if the underlying finite-support orbit cycles; its spatial support
expands, so absolute-coordinate information is unbounded.

### F4: reverse reconstruction

`REFUTED.` Equal full labels do not give equal boundary data for a sideways
or temporal predecessor reconstruction.  The witness supplies two distinct
compatible local slabs.

## Remaining selector-specific issue

`UNKNOWN.` It remains possible that the closest-negative target and
outward-parent tie rule globally prevent a full collision.  Any proof must
use that target ancestry, not merely the fact that the cone covers the
initial support.

## Reproduction

```bash
.venv/bin/python \
  research/cutoff_path_final_closure/scripts/replay_local_collision_cycles.py
```
