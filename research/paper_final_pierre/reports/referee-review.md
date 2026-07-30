# Referee-style review

This review was performed against the compiled PDF as a skeptical
cellular-automata reader.

## 1. Is the principal theorem clear by the end of page one?

`PROVED`: Yes.  The title is period-one-specific, and the full asymmetric
formula appears in the abstract.  The abstract ends by saying that
general-period finiteness and single-seed non-eventual-periodicity remain
open.

## 2. Is asymmetric support natural and consistent?

`PROVED`: Yes.  \([-\ell,r]\) is the first and primary support box.
Endpoints are enclosing bounds, not required occupied sites.  Every \(W\)
is explicitly introduced as a symmetric specialization.

## 3. Is the exact theorem distinguished from the conjecture?

`PROVED`: Yes.  The period-one result is Theorem 6.  All-period finiteness is
Conjecture 2, and no \(p>1\) unbounded case is claimed.

## 4. Is the implication to Wolfram's problem correct and restrained?

`PROVED`: Yes.  Proposition 3 first gives a fixed-box equivalence, then uses
a time shift, preservation of finite support, and nonextinction to exclude
eventual periodicity conditionally on all-period finiteness.  The wording is
“would answer,” not “answers.”

## 5. Does the width-two section answer Pierre's idea fairly?

`PROVED`: Yes.  It explains grouping by \(p\), proves width-two left
reconstruction, states the exact Jen/Kopra width-two conclusion, gives the
period-seven \(2\mapsto4\) full-shift obstruction, and explains why neither
that witness nor finite-prefix truncation settles fixed finite support.

## 6. Is the rapidly-left-expansive discussion cautious enough?

`PROVED`: Yes.  It identifies the Rule-30-specific Boolean prefix identity
and cites Kopra's Rule 90 counterexample to sufficiency of rapid left
expansivity alone.

## 7. Does the general-period reduction add value without displacing the main theorem?

`OBSERVED`: Yes.  It occupies about three pages after the exact theorem,
extremizers, computation, and width-two sections.  It gives a clean
conditional formula and a precise global open core rather than campaign
history.

## 8. Are all selector statements open?

`PROVED`: Yes.  The paper explicitly says that selector injectivity,
bounded multiplicity, and terminal shielding are open, and that the selector
is neither proved nor refuted.

## 9. Are finite calculations reproducible?

`PROVED_BOUNDED`: The parameter domain, semantic convention, solver/checker
versions, source revision, CSV hashes, and focused test commands are given.
`OBSERVED`: The current checkout omits the large certificate archive, and
the PDF discloses this.  Full DRAT replay requires that separate archive.

## 10. Is the paper short enough?

`OBSERVED`: The final compiled article is 12 pages including references.
The complete 240-entry table and selector experiment counts were omitted;
selected certified columns suffice for the narrative.

## 11. Were campaign details removed?

`PROVED`: Yes.  There are no campaign phases, agent references, broad search
counts, or speculative path heuristics in the paper.  Reproducibility
details are confined to one short section.

## 12. Are theorem names proportionate?

`PROVED`: Yes.  “Exact asymmetric period-one horizon” and “Classification
and enumeration” match their proofs.  The general statement is named
“Conditional bounded-multiplicity reduction.”  No theorem name contains
“aperiodicity” or “solution.”

## Hostile issue checks

- Quantifier order and contained support: passed.
- \(H\) inclusive versus first failure \(\tau\): passed.
- \(\ell\) versus actual leftmost \(a\): passed.
- Product bit order and parent direction: passed.
- Full shift versus finite support: passed.
- Exact versus eventual period: passed.
- Same period versus some multiple: passed.
- Negative versus positive collision forms: passed.
- Selector theorem status: passed.
- Bibliography and cross-references: passed after clean rebuild.

## Referee recommendation

`OBSERVED`: Ready for informal expert review by Pierre.  The main result is
self-contained and the open general-period material is clearly subordinate.
Before journal submission, obtain external novelty feedback on the
asymmetric formula and make the full certificate archive immutable and
public if the computational table is retained.
