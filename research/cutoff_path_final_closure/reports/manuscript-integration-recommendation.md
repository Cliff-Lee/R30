# Manuscript integration recommendation

## Recommendation

Do not integrate a selector theorem or a claimed bound for \(M(p,W)\) into the
current manuscript.  Neither has been proved.

No main manuscript file was modified in this campaign.

## Material potentially suitable after external review

Three items are rigorous enough to consider as a short research note or
methodological appendix:

1. the direct positive-fallback bound
   \[
   H\leq W-p-1;
   \]
2. the corrected four-case algebraic collision classification, separating
   negative `001`/`00` from positive `100`;
3. explicit finite-support nonselected collision cycles proving that local
   zero-tail, truth-table, pumping, and finite-state exclusions cannot close
   the selector argument.

Their value is to isolate the global target-order nature of the remaining
problem.  They do not advance the headline theorem to proved status.

## Material not suitable as a theorem

* collision-free bounded selector counts;
* deterministic selector injectivity;
* bounded multiplicity for arbitrary \(p,W,H\);
* the conditional formula
  \[
  M(p,W)\leq(4p+1)W+5p;
  \]
* non-eventual-periodicity of the Rule 30 centre.

## Recommendation for the paper sent to Pierre

If the current paper already discusses the cutoff-path program, send a brief
separate memo rather than editing the theorem text:

* the positive branch is bounded;
* the negative normal form is correct only on the preferred side;
* genuine nonselected cycles defeat local strip exclusion;
* terminal shielding through the \(-1\) gates is the sole remaining lemma.

Otherwise, keep this closure package out of the current submission until an
external reader confirms that the methodological result is worth the added
scope.
