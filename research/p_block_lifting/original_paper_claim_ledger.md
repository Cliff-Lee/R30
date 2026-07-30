# Claim ledger for the original and revised paper

| Location/claim | Status | Exact scope and support | Proof audit | Literature class | Action |
|---|---|---|---|---|---|
| Rule 30 is \(f(\ell,c,r)=\ell\oplus(c\lor r)\). | PROVED | Definition; all eight rows. | Complete. | Rule-30-specific. | Retain. |
| Radius-one finite dependence. | PROVED | \(F^t(x)[0]\) depends on `[-t,t]`. | Standard induction. | General radius-one CA. | Retain briefly. |
| Finite-cone sideways reconstruction from trace plus right initial word. | PROVED | Every finite binary trace; exact compatibility at the apex. | Complete, including converse extension. | KNOWN IN EQUIVALENT FORM; Wolfram and one-sided-permutive trace literature. | Retain as background lemma, not novelty. |
| Constant-one trace forces alternating negative columns. | PROVED | Through any finite time \(T\). | Complete induction. | Known in substance from Wolfram 1986. | Retain as explicit lemma. |
| Constant-zero reconstruction formula \(P_k\). | PROVED | Every finite right word and every \(t+k\leq T\). | Complete Boolean induction using prefix nonerasure. | APPARENTLY NEW / novelty uncertain externally. | Retain and foreground. |
| \(M(1,W)=W\). | PROVED | Nonzero rows supported in symmetric `[-W,W]`, all \(W\ge0\). | Complete. | APPARENTLY NEW after existing audit; external confirmation required. | Retain as corollary of stronger theorem. |
| Symmetric extremizer count \(2^W\) or \(2^W-1\). | PROVED | All \(W\ge0\). | Complete necessity and converse construction. | APPARENTLY NEW; external confirmation required. | Retain as corollary. |
| Asymmetric formula \(M_1(L,R)\). | PROVED | Nonzero rows supported in `[-L,R]`, \(L,R\ge0\). | Complete after explicitly separating short zero traces \(T\le L\); exhaustive audit only supplementary. | NOVELTY UNCERTAIN. | Make headline theorem. |
| Asymmetric extremizer count. | PROVED | Same domain, piecewise exact formula. | Complete first-one classification; exhaustive audit supplementary. | NOVELTY UNCERTAIN. | Include as structural theorem. |
| Higher-shift 12-by-20 table. | OBSERVED / certified finite proposition | Exactly \(1\le p\le12\), \(1\le W\le20\). | CNF equivalence plus witnesses and DRAT checks; trusted-tool caveats. | Project-specific finite computation. | Omit from revised theorem paper; preserve original. |
| Grid bound \(M(p,W)\le2W+3\). | OBSERVED / certified finite corollary | Only the certified grid. | Correct finite extraction. | No infinite theorem. | Omit. |
| Uniform higher-shift linear bound. | CONJECTURED | Arbitrary \(p,W\). | No proof. | OPEN. | Omit from theorem package. |
| All finite-support traces are nonperiodic. | OPEN | Arbitrary period and finite support. | Not proved. | Classical-width-one context. | State only as open. |
| Finite-support alternating-centre impossibility. | OPEN | Exact p=2, two-sided finite support. | No proof or counterexample. | Novelty unresolved. | Mention only as limitation. |
| Nonnegative-half-line alternating-centre obstruction. | PROVED | Support contained in \(\{0,1,\ldots\}\). | Two-step literal proof. | Likely elementary specialization. | Optional remark, not a central theorem. |
| Fixed-edge dyadic periodicity. | PROVED | Finite moving-frame seeds, fixed edge offset. | Complete induction. | SPECIALIZATION of Rowland-style shearing; novelty uncertain. | Exclude from main theorem paper. |
| Long zero suffix implies eventual termination. | REFUTED | Explicit finite reconstructions revive. | Exact counterexamples. | Not a literature theorem. | Exclude except from internal audit. |
| Width-one periodicity forces adjacent periodicity. | REFUTED unrestricted | Seven-site ring counterexample. | Exact finite orbit. | Width-two distinction known. | State warning only if blocking is discussed. |

## Quantifier audit

- “Constant through horizon \(H\)” means centre times \(0,\ldots,H+1\).
- Support in `[-L,R]` is containment, not equality with the interval.
- Extremizer counts include all rows supported in the interval and exclude
  the zero row.
- Completion is unique only after both the prescribed trace and the entire
  initial right half are fixed.
- Certified SAT/UNSAT statements are finite and do not imply eternal
  behaviour.
