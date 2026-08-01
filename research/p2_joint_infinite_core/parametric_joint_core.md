# Parametric joint-core analysis

## Outcome

`UNKNOWN`: no finite list of parametric families `S_i(n)` has been found with
a proof of exact coverage.  In particular, no transition system with a
strictly decreasing unbounded parameter has been established.

The exact semantic state is known: it consists of two growing left
anti-diagonals and a labelled, ordered right staircase.  Naming those growing
objects is not a parametric classification.

## Fixed-suffix obstruction

`FINITE-EXHAUSTIVE` and `REFUTED`: for every suffix width `m=1,...,10`, there
are two exact right-realizable prefixes with the same last `m` interface bits
but different next actions under the left zero-tail equation.  For `m=10`,

```text
prefix A: 011010101010   next allowed symbol: 1
prefix B: 101010101010   next allowed symbol: 0
common suffix: 1010101010
```

Thus even the entire width-ten word used in `W_36(10)` does not determine the
left continuation.  Earlier anti-diagonal data remains relevant after the
interface suffix agrees.

The shortest right-realizable example occurs at prefix length three:

```text
010: next allowed symbol 0
110: no allowed symbol
```

The prefixes share suffix `10`.  This is a counterexample to that proposed
state description, not to the p=2 theorem.

## Transformation products

`PROVED`: the nonempty local staircase semigroup contains all four constant
maps `0000`, `1111`, `2222`, and `3333`.  Therefore a scalar charge depending
only on the current endpoint and preserved by every local transformation must
be constant: applying the four constant maps equates its values on all four
blocks.  Any useful charge must use additional path context or a restricted
joint sublanguage.

## Missing family

An acceptable parametric result would still need:

1. a semantic definition of each family in full staircase coordinates;
2. exact base cases;
3. exact predecessor and successor rules;
4. coverage of every finite-left, exact-right joint state;
5. a decreasing well-founded parameter or entry into the excluded period-7
   component.

No candidate met item 4.  Consequently `parametric_joint_core.json` records
an empty family list rather than a speculative grammar.
