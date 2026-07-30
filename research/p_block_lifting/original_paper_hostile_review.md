# Hostile referee review of the revised manuscript

## Recommendation

**Major revision before submission, principally for novelty verification.**
No critical mathematical gap was found in the theorem package.

## Findings

### CRITICAL

None found after the asymmetric count was independently enumerated and the
boundary cases \(R=0\), \(R=L+1\), \(R=L+2\), and \(R>L+2\) were checked
separately.

An earlier draft incorrectly said that any nonzero zero-trace row must have
a positive 1.  For short horizons an unseen negative cell could make the row
nonzero.  The proof now separates \(T\leq L\), where the desired upper bound
is immediate, before invoking that implication for \(T>L\).  This repair
does not change the theorem or count.

### MAJOR

1. **Novelty remains externally unconfirmed.**
   The asymmetric formula and count were not separate targets of the earlier
   search.  The manuscript uses “to the best of our literature audit” and
   does not make an unconditional priority claim.  Specialist review is
   required before submission.

2. **The reconstruction mechanism is prior art.**
   The revision now identifies it explicitly as background and locates the
   contribution in the Rule-30-specific zero-boundary fibre calculation.

3. **A general left-permutive framing would be false.**
   Rule 60 supplies a minimal counterexample.  The manuscript makes no such
   general claim.

4. **The original computational architecture diluted the theorem.**
   The revised paper omits the large higher-shift SAT grid.  No theorem now
   depends on a solver, certificate checker, or implementation-provenance
   chain.

### MINOR

1. The extremizer proof initially compressed three geometric sums.  They are
   now displayed explicitly.
2. The title must not suggest eventual traces.  “Constant finite traces”
   and “asymmetric support” accurately describe the scope.
3. A specialist may prefer a small boundary diagram.  The current proof is
   fully readable without one; no unverified figure was added.
4. Final venue style, author affiliation, archival link, and acknowledgments
   remain author decisions.

### PRESENTATIONAL

1. British “centre” and American bibliographic titles coexist intentionally;
   mathematical prose consistently uses “centre.”
2. The computational-assistance statement is explicit that automated review
   is not peer review.
3. The p=2 discussion is confined to limitations and does not read as a
   failed-search diary.

## Twenty-point audit

1. Main theorem correct: **YES**, conditional only on ordinary mathematical
   review, not computation.
2. Proof complete without code: **YES**.
3. Contribution identifiable: **YES**—two-boundary fibre calculation,
   asymmetric cutoff, count.
4. Already known: **UNKNOWN**; no inspected source states it.
5. Hidden assumptions: none found.
6. Constants and indices: checked exhaustively for \(L,R\leq5\).
7. Strongest proved form: asymmetric rather than symmetric.
8. Abstract exaggeration: no.
9. Classical-problem implication: explicitly denied.
10. p=2 accuracy: open.
11. Finite versus one-sided support: separated.
12. Eventual versus finite observations: separated.
13. Blocking: no invalid lifting claimed.
14. Rapid left expansivity: related work only.
15. Completion: standard background.
16. Publication substance: plausible focused specialist paper, subject to
    novelty review.
17. Computational section necessary: no; removed.
18. Failed proof attempts included: no.
19. Literature comparisons exact: based on the existing theorem-level audit;
    asymmetric novelty remains uncertain.
20. Further shortening: possible only by moving the extremizer count to an
    appendix, which would weaken the visible structural package.

## Final classification

**B. VIABLE SPECIALIST PAPER**, provided an external cellular-automata
specialist confirms novelty and the author completes venue/archival details.
