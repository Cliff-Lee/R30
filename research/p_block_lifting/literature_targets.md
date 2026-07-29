# Literature targets and access audit

The page numbers below are printed/PDF pages in the local copies.  This is a
source map, not a claim that the cited papers prove the desired \(p=2\)
lifting lemma.

| Label | Local source | Material used | Audit result |
|---|---|---|---|
| SOURCE | `papers/kopra_2023_rle_tcs.pdf` | Rule 30 table p. 3; trace definition pp. 3–4; left expansivity p. 4; Lemma 3.2 p. 5; Theorem 3.5 and Corollaries 3.6–3.7 pp. 5–6 | Width \(2\) is essential in the stated Rule 30 result. |
| SOURCE | `papers/kopra_2022_rle_arxiv.pdf` | Preprint version of the same argument | Checked against the journal version; the journal version is used as authoritative here. |
| SOURCE-LIMITED | `papers/jen_1990_physicaD_landing.html` | ScienceDirect landing/error payload only | The local file is not Jen's article and contains no proposition text.  Jen is therefore used only through Kopra's explicit reproduction of Proposition 3 and Rowland's bibliographic discussion. |
| SOURCE | `papers/rowland_2006_local_nested_structure.pdf` | Lemmas 1–2, pp. 6–7; Rule 30 reindexing discussion | Gives a machine-checkable periodicity-propagation lemma for right-bijective one-sided rules, but its hypotheses do not start from one periodic centre column. |
| SOURCE | `papers/cervelle_formenti_guillon_2007_sofic_trace.pdf` | Definition 1 and trace-subshift definition, pp. 4–5 | Supplies standard trace vocabulary.  It does not supply the desired Rule 30 lifting. |
| SOURCE | `papers/cervelle_formenti_guillon_2010_ultimate_traces.pdf` | Traceability and ultimate-trace distinctions | Prevents conflating removal of a finite preperiod with an exact trace from time zero. |
| SOURCE | `papers/gajardo_nesme_theyssier_2019_pre_expansivity.pdf` | Asymptotic configurations and trace/pre-expansivity definitions | Pre-expansivity compares finitely different configurations.  No direct \(d_0\Rightarrow d_1\) consequence for Rule 30 was found. |
| SOURCE | `papers/coven_pivato_yassawi_2005_odometers.pdf` | Positive powers of left-permutive no-memory CA, §2 | Confirms that powers require attention to anticipation/range.  Its odometer results do not imply centre-column lifting for the centered Rule 30 system. |
| SOURCE | `papers/martin_odlyzko_wolfram_1984_algebraic_properties.pdf` | Additive polynomial formalism and Rule 90, §§2–3 | Supports the independent Rule 90 power-of-two calculation; Rule 30 is nonlinear, so the identity does not transfer. |
| SOURCE | `papers/rowland_yassawi_2014_automatic_columns.pdf` | Linear-CA column vocabulary and Rule 90 examples | Useful contrast only: automatic-column results concern linear CA and do not make Rule 30 defects linear. |

## Questions assigned to the sources

1. **Kopra:** Where does \(w=2\) enter, and why does a period-two centre
   trace not meet the hypothesis?
2. **Jen:** What exactly is excluded?  The auditable reproduced statement
   excludes a width-two trace, hence two adjacent eventually periodic
   columns; it does not exclude every single periodic column.
3. **Rowland:** How many already-periodic predecessor columns are required
   before periodicity propagates?
4. **Trace papers:** Which uses of “trace,” “ultimate trace,” and
   “finite-height trace” are legitimate?
5. **Additive/power papers:** Which algebraic identities survive taking
   powers, and which rely essentially on linearity?

## Access limitation

**OBSERVED.** The saved Jen HTML has 832,805 bytes but identifies itself only
as a ScienceDirect page and contains no usable article text.  No statement in
this directory is attributed to an unseen page of Jen.  The independent
truth-table proof in `notes/jen_rule30_audit.md` proves the width-two result
that Kopra explicitly labels as Jen's Proposition 3.
