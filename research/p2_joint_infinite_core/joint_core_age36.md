# Age-36 joint-core diagnostic

## Decision

`UNKNOWN`: the exact age-36 **joint** core cannot be reconstructed from the
preserved `W_36(10)` word list.  The list is an exact right-language
projection, but it does not contain the witness data required by the exact
joint-state definition.

This is a negative diagnostic result, not a p=2 result and not a claim that
the joint core is empty.

## Verified right projection

`FINITE-EXHAUSTIVE`:

* `W_36(10)` contains 44 distinct words;
* its SHA-256 is
  `aebd3b3440ea7f5f6f98c8623077035c95ea514ea87b49dbaf10c9607612882d`;
* two projected words are alternating:
  `0101010101` and `1010101010`;
* the other 42 projected words are nonalternating.

The complete list is reproduced in `joint_core_age36.json` by the verifier.

## Why the requested lift is not determined

A word `u in W_36(10)` asserts the existence of at least one complete finite
right staircase whose interface window at age 36 is `u`.  Passing to the word
set discards:

1. the fixed right support bound;
2. the labelled right initial word;
3. the ordered internal staircase;
4. which age-35 predecessor extends which age-36 witness;
5. the complete left anti-diagonal at the beginning of its zero tail.

Two finite windows may therefore be individually realizable while using
incompatible right initial rows.  Likewise, two histories with the same
interface suffix may require different next symbols on the left.  Attaching a
suffix state, endpoint-map set, or bounded-lookahead signature would repeat
one of the already refuted quotient steps.

Consequently the requested fields have the following honest values:

| Field | Result |
|---|---:|
| total right words | 44 |
| total exact joint states | `UNKNOWN` |
| states dying on the left | `UNKNOWN` |
| states dying on the right | `UNKNOWN` |
| states entering polarity classes | `UNKNOWN` |
| remaining cycles | `UNKNOWN` |
| remaining nonalternating paths | `UNKNOWN` |
| alternating components | `UNKNOWN` |

The imported bundle also lacks the compact polarity-class manifest, so even a
projected polarity count cannot be independently replayed here.

## Separate K=36 checkpoint

`FINITE-EXHAUSTIVE`: the preserved forward calculation starts from all 7,747
words in `R_36`, imposes a left initial zero tail beyond block 36, and has
zero-tail survival histogram

```text
0:5544, 1:1635, 2:455, 3:91, 4:22.
```

Thus every state in that different bounded calculation dies within four
additional interface symbols.  This is useful evidence and rules out its
stated bounded domain.  It is not the age-36 reverse-core graph: it starts at
time zero with `R_36`, whereas `W_36(10)` is a window projection after 36
deleted predecessor layers.

## Gate 1

Gate 1 cannot be answered.  The exact joint graph has not been constructed,
so it would be invalid to say that it contains only alternating period-seven
components.  The two alternating right projections remain classified by the
proved period-seven argument; the 42 nonalternating projections have not been
lifted to compatible nested joint states.

## Reproduction

```bash
python research/p2_joint_infinite_core/verify_joint_core_age36.py \
  --emit research/p2_joint_infinite_core/joint_core_age36.json
```
