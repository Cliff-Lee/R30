# Executive summary

Primary outcome:

```text
UNKNOWN_WITH_EXHAUSTED_CURRENT_ROUTES
```

1. **Was the deterministic selector proved?**
   No.  Charged-label injectivity remains `UNKNOWN`.

2. **Was it refuted?**
   No.  Every exact selector path tested remained injective.

3. **Were empty-cone collisions excluded?**
   No.  A genuine finite-support nonselected path has arbitrarily repeatable
   empty labels.  Selector-specific exclusion remains `UNKNOWN`.

4. **Were full-cone collisions excluded?**
   No.  A genuine finite-support nonselected full collision was replayed.
   Selector-specific exclusion remains `UNKNOWN`.

5. **Was the ballistic strip excluded?**
   No.  Both negative `001`/`00` and positive `100` strips occur on genuine
   finite-support nonselected extreme rays.

6. **Was any weaker sufficient theorem proved?**
   One branch was closed: if no negative cutoff defect exists, then
   \[
   H\leq W-p-1.
   \]
   This does not bound the remaining negative-target branch.

7. **Does the result imply \(M(p,W)<\infty\) for all \(p,W\)?**
   No.

8. **Does it prove the Rule 30 centre is not eventually periodic?**
   No.  Wolfram's first Rule 30 problem remains open.

9. **What is suitable for the existing paper?**
   After external review, the positive-fallback lemma, corrected four-case
   collision normal form, and local-cycle obstructions are suitable as a
   methodological negative/result note.  The selector conjecture is not
   suitable as a theorem.

10. **Should this route continue?**
    Not through more local automata, truth-table propagation, cone-label
    enrichment, or broad enumeration.  Resume only if a new global
    terminal-order invariant can propagate a closer negative defect through
    the \(-1\) gates.

The exact remaining lemma is the terminal shielding statement in
`theory/remaining-open-core.md`.
