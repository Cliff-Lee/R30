# Remaining open core

## Reduction achieved

The positive fallback is directly bounded:

\[
\text{no negative defect at }H
\quad\Longrightarrow\quad
H\leq W-p-1.
\]

Therefore an unbounded family of admissible cutoffs at fixed \(p,W\) would
eventually have a negative target.

Let

\[
q_H=\max\{i<0:d_i(H)=1\},
\]

and let \(P^{\rm out}\) be the ancestry obtained by repeatedly choosing the
minimum-coordinate actual defect parent of \(q_H\).

The literal remaining collision cases are:

* E-: a repeated charged empty cone-phase label;
* F-: a repeated charged full cone-phase label;
* C-: a repeated charged proper label, necessarily a ballistic `001` strip
  with a forced `00` diagonal.

## Smallest exact unifying lemma

The following statement would close all three cases.

> **Terminal shielding lemma (`UNKNOWN`).**
> If two charged arrivals on a negative outward-parent ancestry have the
> same clipped cone and phase, then the time-\(H\) defect layer contains a
> negative defect \(r\) satisfying
> \[
> i_H<r<0.
> \]

This contradicts \(i_H=q_H\), the closest negative target.

The statement is deliberately global: the companion defect must survive from
the collision slab to the terminal layer.

## Why the obvious implications stop

### Local companion defects

The negative outward-parent pattern is `001`.  It either sits behind, or
creates activity behind, the closest negative frontier.  The proved frontier
lemma sends that frontier inward at unit speed while it lies at most \(-2\).

This does not prove terminal shielding.  The frontier may reach the \(-1\)
gate before time \(H\).  At the gate, centre agreement forces centre product
state `00` and a defect at \(+1\), but it does not force a negative defect to
remain closer than the selected target at time \(H\).

No bound on the number of such gate episodes is known.

### Empty cone

An empty cone occurs only before one contact threshold, but a finite-support
left extreme supports a real, indefinitely pumpable empty outer ray.  The
ray fails selection only because another terminal defect is closer.

Thus “closer defect survives” is exactly the missing information.

### Full cone

After saturation, clipped cone and phase retain no coordinate or local
product state.  A real full collision can change both.  Reverse
reconstruction cannot start from equal boundary data because those data are
not equal.

### Proper ballistic cone

The `001`/`00` strip is locally consistent and occurs on the permanent left
extreme of a singleton orbit.  Its constant zero diagonal is not a
contradiction, and pumping it preserves finite initial support.

Again, only terminal target order distinguishes that ray from a hypothetical
selected strip.

## Weakest alternative

The terminal shielding lemma is stronger than necessary.  It would also
suffice to prove:

> `UNKNOWN.` There is a finite function \(G_-(p,W)\) such that every
> admissible negative-target cutoff has some real causal defect path with at
> most \(G_-(p,W)\) charged arrivals.

Then all cutoffs satisfy

\[
H\leq\max\left(W-p-1,\ W+p+2G_-(p,W)\right).
\]

No explicit \(G_-\) was obtained.

## Research decision

The obstruction is global and boundary-dependent, not local.  Continuing the
same truth-table, local automaton, cone-label enrichment, or broad-enumeration
program is not justified.

Further work on this route would be justified only by a genuinely new
terminal-order invariant that propagates a closer companion defect through
the \(-1\) gates.  No missing optional package materially changes that
proof obligation.
