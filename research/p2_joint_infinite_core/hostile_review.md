# Hostile review

## 1. Is the joint reverse-tree state exact and complete?

`PROVED` semantically: yes, for the state in equations (7), (10), and (11).
`UNKNOWN` computationally: no complete finite or parametric representation of
all such states has been proved.

## 2. Does every finite-support period-2 candidate give an infinite joint path?

`PROVED`: yes, after removing a finite preperiod and shifting an alternating
phase to `1010...`.

## 3. Does every infinite joint path correspond to compatible nested realizations?

`PROVED` for the exact fixed-support tree by its restriction edges.  This is
not proved for paths in any projected `W_d(L)` graph.

## 4. Is farther-right finite support fully quantified?

`PROVED` in the definition through the fixed bound `r` and labelled initial
word `q`.  `UNKNOWN` for the available age-36 word projection, which discarded
both.

## 5. Is the complete left anti-diagonal retained?

`PROVED` in the semantic state.  `UNKNOWN` in the available `W_36(10)` packet.

## 6. Are any states merged by bounded future lookahead?

No merge is used in the theorem-level definition.  `REFUTED`: using the last
1 through 10 interface bits as a state; exact right-realizable hostile pairs
require different left actions.

## 7. Can old staircase data become relevant after apparent synchronization?

`PROVED`: yes for the left side, by the width-ten hostile pair
`011010101010 / 101010101010`.  Preserved quotient counterexamples give the
same warning on the right.  Hence old data cannot be discarded here.

## 8. Is every proposed rank strictly decreasing?

`UNKNOWN`: no well-founded joint rank was found.

## 9. Does the classification cover every support boundary K?

`UNKNOWN`: the compact calculation covers only the preserved finite range;
there is no unbounded support induction.

## 10. Are both alternating phases covered?

`PROVED`: yes.  They are macrotime shifts of the replayed period-seven
component, and a one-step Rule 30 shift interchanges the original centre
phases while preserving finite support.

## 11. Is finite preperiod removed correctly by time shifting?

`PROVED`: if the centre is period two after time `T`, replace `x` by `F^T(x)`.
If necessary apply one more step to select phase `1010...`.

## 12. Does finite support remain finite under time shifting?

`PROVED`: a radius-one CA maps a finite-support row into a finite-support row;
iterate this for the finite shift.  If `m` is the leftmost one, its image has
a one at `m-1`, so a nonzero finite row cannot disappear during the shift.

## 13. Are the period-seven branches excluded because their unique left completion is non-finite?

`PROVED`: yes, by literal replay, spatial periodicity, and `Lambda` uniqueness.

## 14. Are all other infinite-core components similarly excluded?

`UNKNOWN`: no other exact component has been classified.

## 15. Has the final result been independently replayed in original Rule 30 coordinates?

`UNKNOWN` for a p=2 theorem because there is no final theorem.  `PROVED` only
for the period-seven excluded component and the block reduction.

## Verdict of hostile review

Items 4--5 fail for the preserved age-36 projection, and items 8--9 and 14--15
fail for the proof.  Under the campaign rules, any one of these failures
invalidates a p=2 claim.  No manuscript patch or theorem certificate may be
created.
