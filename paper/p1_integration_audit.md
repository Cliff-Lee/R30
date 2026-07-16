# Period-one theorem integration audit

This audit compares the integrated manuscript proof against the authoritative
standalone source `research/p1_exact/theorem_p1_exact.tex`.  The comparison was
performed clause by clause after the manuscript build, not by comparing only
the displayed theorem statements.

## Source-to-manuscript map

| Authoritative source lines | Mathematical content | Integrated location | Result |
|---|---|---|---|
| 4--37 | configurations on `{0,1}^Z`; synchronous Rule 30; support; `X_W`; inclusive definition of `M(1,W)` and its extra trace endpoint | `sections/definitions.tex`, lines 4--49 | Preserved; specialized definitions were deduplicated into the manuscript's general `M(p,W)` notation. |
| 39--108 | finite-cone trace reconstruction, compatibility, uniqueness, existence, and arbitrary-extension statement | `sections/trace_reconstruction.tex`, lines 10--74 | Preserved. |
| 110--160 | exact theorem and alternating-ray lower bound, including first discrepancy at `-W-2` | `sections/period_one.tex`, lines 8--53 | Preserved. |
| 163--185 | constant-one reconstruction | `sections/period_one.tex`, lines 56--79 | Preserved. |
| 187--220 | definitions of `A_k`, `E_k`, and `P_k`, and constant-zero reconstruction statement | `sections/period_one.tex`, lines 82--119 | Preserved. |
| 224--291 | prefix-OR lemma, Boolean recurrence, and both parity branches | `sections/period_one.tex`, lines 121--186 | Preserved. |
| 293--326 | contradiction at horizon `W+1`; constant-one and constant-zero cases; explicit `W=0,1` cases | `sections/period_one.tex`, lines 188--224 | Preserved. |
| 328--398 | definition of `A_W` and `N_W`; parity-dependent enumeration; converse constructions; `W=0,1,2` and onset of nonuniqueness | `sections/extremizers.tex`, lines 4--73 | Preserved. |

## Adaptations

The integration makes only notational and expository adaptations:

- The standalone definitions are not repeated.  Its period-one definition is
  the `p=1` specialization of the manuscript's existing `M(p,W)` definition,
  with the inclusive endpoint stated explicitly.
- Coordinate notation changes from `x_j` and `F(x)_j` to the manuscript's
  `x[j]` and `F(x)[j]`.  Boolean `\oplus` and `\lor` are rendered through the
  manuscript's `xor` and `or` operators.  These are notation changes only.
- The reconstruction lemma is separated into its own section and attributed to
  the prior sideways/one-sided-permutive literature.  Its finite-cone
  hypotheses, compatibility condition, uniqueness, existence, and extension
  conclusion are unchanged.
- The horizon theorem and extremizer theorem are split into consecutive
  sections.  Cross-reference labels and equation labels were adapted to avoid
  collisions with the manuscript's existing notation.
- Some algebraic lines are compressed where two immediately adjacent Boolean
  equalities have the same conclusion.  No case, hypothesis, or implication is
  removed.

No computation, SAT result, exhaustive search, certificate, or test is used as
an input to either theorem.  No change was made to the authoritative standalone
proof.
