# Starting-point audit

## Status and scope

`PROVED`: the imported Campaign 1 checkpoint `e1044e5` is an ancestor of this
campaign branch.  The original worktrees and remote branches were preserved.
The campaign began from a clean worktree after repairing one test that referred
to a deliberately excluded transient log; the repaired test reads the committed
JSON checkpoint instead.

`PROVED`: `verify_starting_point_fast.py` is read-only.  It performs exhaustive
local Boolean checks and hashes compact committed artifacts.  It does not rerun
Z3 language generation, certificate production, or an unrestricted census.

## Exact reduction

Encode a two-bit block `(q_0,q_1)` by the integer `2*q_0+q_1`.  Direct
enumeration of all local inputs verifies

\[
H((a,b),(c,d),(e,g))=
\bigl(a\oplus((d\lor e)[b=c]),
      b\oplus((e\lor g)[c=d])\bigr)
\]

and

\[
\Lambda((c,d),(e,g),(u,v))=(a,b),\qquad
b=v\oplus((e\lor g)[c=d]),\quad
a=u\oplus((d\lor e)[b=c]).
\]

`PROVED`: all 64 spatial block neighbourhoods agree with two literal Rule 30
steps.  All 64 identities `H(L,C,R)=O iff Lambda(C,R,O)=L` also hold; the two
inverse implications are checked separately, giving 128 inverse assertions.

## Compact exact data

`FINITE-EXHAUSTIVE`, with committed counts and hashes rechecked:

* `R18.txt` has 452 words and SHA-256
  `e958e361a9cc35de61068c3ac4952208c8d8ce81ebc22ec4b65b936ae6707aa9`.
* The committed K=17,...,24 JSON gives exactly the eight supplied termination
  cascades.
* `W_36(10)` has 44 words and SHA-256
  `aebd3b3440ea7f5f6f98c8623077035c95ea514ea87b49dbaf10c9607612882d`.
* The exact suffix recurrence
  `W_{d+1}(10)=suffix_10(W_d(11))` is rechecked for every committed paired
  level `0 <= d <= 27`.
* Each of the six named forbidden words is absent from its exact `R_n` file.

`PROVED`: the rank recursion follows from that suffix relation:

\[
\rho(u)=1+\max\{\rho(0u),\rho(1u)\}
\]

for a word of finite positive rank, with rank zero outside `R_|u|` and
infinite rank if one predecessor has infinite rank.  This is a theorem about
the exact reverse trace tree, not a bounded extrapolation.

## Local transformation terminology

`PROVED`: the nonempty local-staircase transformations form exactly the
12-element semigroup

```text
0000 0111 0133 1000 1111 1133
2222 2311 2333 3222 3311 3333
```

The empty staircase acts as `0123`.  Thus the identity-adjoined monoid has
13 elements.  The older phrase "12-element monoid" refers to the nonempty
transformation semigroup; the distinction matters and is fixed here without
altering any computed transformation.

## Alternating infinite-rank component

`PROVED`: literal Rule 30 replay verifies the spatial period-seven orbit

```text
1111101 -> 0000001 -> 1000011 -> 0100110 -> 1111101.
```

At blocked times it gives the two alternating interface phases.  Truncating a
periodic right row outside any prescribed finite dependency cone proves that
each alternating finite window occurs at every reverse age.  Hence both
alternating branches have infinite reverse rank.

`PROVED`: local left inversion is unique.  The period-seven orbit supplies
that unique completion for the alternating interface; its left row is
periodic and contains a nonzero block in every spatial period.  It is therefore
not eventually `00` and cannot be a finite-left counterexample.

## Provenance limitations found by the audit

`SOURCE`: the supplied campaign brief states the K=37 frontier count and
terminal-pair certificate, the four residual polarity classes, and the hostile
endpoint-quotient pair `01010101 / 11011011`.

`UNKNOWN`: the imported Git bundle does not contain the named K=37 certificate
manifest, a compact polarity-class manifest, or a compact witness file for the
hostile quotient pair.  Searches of every imported ref found no such artifact.
The fast verifier reports their local verification status as `UNKNOWN` and
records the supplied statement separately as `SOURCE`.
This is an artifact-provenance gap, not a mathematical contradiction.  None of
the new proof arguments may cite these three items as independently verified
premises unless their compact artifacts are supplied or reconstructed under a
separate, explicitly scoped calculation.

No preserved result checked by an available compact artifact disagreed with
the supplied starting point.

## Reproduction

```bash
python research/p2_joint_infinite_core/verify_starting_point_fast.py
python -m pytest -q
```
