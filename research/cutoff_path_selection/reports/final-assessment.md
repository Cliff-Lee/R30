# Final assessment

## Executive conclusion

The campaign did not prove S1-S5.  It did isolate a deterministic selector
that survives every exact test and reduced its possible failure to three
explicit Rule 30 normal forms.

The selector is:

1. choose the closest negative cutoff defect when one exists, otherwise the
   closest positive defect;
2. backtrack using the most outward valid defect parent.

`PROVED_BOUNDED.` It is injectively coloured on 1,567,864 exact admissible
cutoffs: the complete \(p\le6,W\le8\) domain and the hostile \(p=2,W=9\)
domain.

`UNKNOWN.` Its injectivity for unbounded \(p,W,H\) is the single remaining
lemma.

## Required questions

### 1. Is S1 true, false, or unknown?

`UNKNOWN.` No finite-support S1 counterexample was found.  Every exact
instance tested admits an injective real cutoff path, but bounded computation
is not an unbounded theorem.

### 2. Is S2 true for any explicit \(k(p)\)?

`UNKNOWN.` No unbounded result was proved for any explicit \(k(p)\).

### 3. Is S3 true for any explicit \(k(p,W)\)?

`UNKNOWN.` No \(H\)-independent unbounded formula was proved.

### 4. What is the smallest unavoidable collision, if any?

No unavoidable collision for unrestricted S1 is known.

`PROVED_BOUNDED.` The first target-selection obstruction in the hostile
\(p=2\) width sequence occurs at \(W=9\).  Word 40149 at \(H=12\) has no
injective path to the positive tie-broken nearest target \(+2\), but does
have one to \(-2\).

Word 295170 at the same \((p,W,H)\) has a unique nearest target \(+2\) and no
injective path to it; target \(-3\), at radius overhead one, succeeds.

These are unavoidable only after the stated target restriction.

### 5. Does every tested instance admit an injective path?

`PROVED_BOUNDED.` Yes.  The exact optimal audit covers all 1,043,919
admissible cutoffs for \(p\le6,W\le8\).  The hostile \(p=2,W=9\) audit adds
523,945 cutoffs.  No unrestricted injective failure occurred.

### 6. Are minimum-charge paths unnecessarily restrictive?

For the theorem, yes: the horizon conversion needs bounded multiplicity, not
minimum charge.

Computationally, target choice was the sharper obstruction.  In 38 hostile
cutoffs, no path of any charge reaches the chosen nearest target injectively,
while another target works.  On the left-preferred target, an injective
minimum path always exists in the hostile domain, although 171 instances
also contain colliding minimum paths.

### 7. Was a valid exchange/rerouting lemma proved?

`PROVED.` Common-vertex suffix exchange and prefix-colour-set dominance are
valid.  One-dimensional crossing edges can also be uncrossed, but the
operation need not improve charge or multiplicity.

`UNKNOWN.` No general exchange theorem proves S1.

### 8. What exactly prevents the obvious splice operations?

Equal colours occur at different times, not at a common spacetime vertex.
For a proper clipped cone, the interval between equal-colour vertices is a
unit-speed outward segment and the unique geodesic between its endpoints.
It cannot be replaced locally.  Equal cone, phase, and product state also do
not determine equal Rule 30 neighbourhood slabs.

### 9. Does optimal multiplicity grow with \(H\)?

`OBSERVED.` No growth occurs in the completed exact domains:
\(\mu\in\{0,1\}\) everywhere.

`UNKNOWN.` Unbounded behaviour remains logically possible.

### 10. Was any fixed \(p>1\) solved for all \(W\)?

No.

### 11. Was any infinite family of periods solved?

No.

### 12. Does the result imply \(M(p,W)<\infty\) for any new class?

No new unbounded class.  Conditional on the outward-selector conjecture,

\[
M(p,W)\leq(4p+1)W+5p-1
\]

for every \(p,W\).

### 13. What is the strongest new `PROVED` theorem?

The left-frontier flight/gate theorem:

* if the closest negative defect is at \(\ell_t\le-2\) and the centre agrees,
  then \(\ell_{t+1}=\ell_t+1\);
* if it is at \(-1\) and the centre agrees at the next layer, then the centre
  product state is `00` and \(d_1(t)=1\).

For the deterministic selector, a proper clipped collision was also reduced
to a ballistic parent pattern `001` forcing an `00` product diagonal.

### 14. What is the strongest new `REFUTED` conjecture?

`REFUTED` in exact finite-support Rule 30 instances: selecting a target from
the globally nearest-radius cutoff defects is always sufficient for an
injective path.

The broader abstract claim that laminar cones plus the Phase-2 path axioms
force S1 is also refuted by the synthetic permanent outer ray.

### 15. Is there a publishable result?

Not yet at the stated threshold.  The frontier/gate theorem, exact selector
obstructions, and deterministic candidate form a useful proof package, but
without an unbounded selector or impossibility theorem they are better
treated as research infrastructure.

### 16. Should any result enter the current paper sent to Pierre?

Do not alter the main paper yet.  A concise research note to Pierre could
report:

* nearest-target selection is false;
* left/right behaviour is genuinely asymmetric;
* the left-frontier flight/gate theorem;
* the outward-parent selector and its three remaining collision normal
  forms.

The selector must remain labelled `CONJECTURED`.

### 17. What single lemma remains after this campaign?

Prove that the left-preferred outward-parent ancestry cannot realize any of:

1. repeated empty-cone phase;
2. repeated full-cone phase;
3. a proper clipped ballistic `001`/zero-diagonal strip.

Equivalently, prove that this deterministic real cutoff path has injective
charged cone-phase labels.

## Claim ledger

| Statement | Status |
|---|---|
| Inherited cutoff path theorem | `PROVED`, independently audited |
| Exact colour-antichain DP | `PROVED` |
| \(\mu\le1\) for \(p\le6,W\le8\) | `PROVED_BOUNDED` |
| \(\mu\le1\) for \(p=2,W=9\) | `PROVED_BOUNDED` |
| Every minimum path is injective | `REFUTED` |
| Positive nearest target always works | `REFUTED` |
| Some globally nearest target always works | `REFUTED` |
| Closest-right selector always works | `REFUTED` |
| Left-preferred/outward-parent selector always works | `CONJECTURED` |
| Left frontier flight/gate theorem | `PROVED` |
| S1, S2, S3 | `UNKNOWN` |

Each `REFUTED` selector has a literal finite-support witness; these are
genuine counterexamples to the stated universal selector, not merely bounded
absences of evidence.

## Reproduction

```bash
.venv/bin/python \
  research/cutoff_path_selection/scripts/audit_inherited.py

.venv/bin/python \
  research/cutoff_path_selection/scripts/optimal_multiplicity.py

.venv/bin/python \
  research/cutoff_path_selection/scripts/exchange_analysis.py

.venv/bin/python \
  research/cutoff_path_selection/scripts/minimum_scope_audit.py

.venv/bin/python \
  research/cutoff_path_selection/scripts/minimum_scope_audit.py \
  --only-p 2 --only-width 9 \
  --output research/cutoff_path_selection/data/minimum-scope-p2-w9.json

.venv/bin/python \
  research/cutoff_path_selection/scripts/tie_target_audit.py

.venv/bin/python \
  research/cutoff_path_selection/scripts/side_target_audit.py

.venv/bin/python \
  research/cutoff_path_selection/scripts/outward_selector.py
```

Validation:

```bash
.venv/bin/python -m compileall -q \
  research/cutoff_path_selection

.venv/bin/pytest -q \
  research/fixed_width_rigidity/tests \
  research/cutoff_path_selection/tests
```

No SAT result was needed, so this campaign generated no DRAT certificate.
All exact claims use literal witness replay or exhaustive path enumeration /
exact dynamic programming.

## Main-paper isolation

`PROVED.` No main-manuscript file was modified.
