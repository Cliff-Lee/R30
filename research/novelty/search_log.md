# Search log: Rule 30 finite-support centre-trace audit

**Search date:** 2026-07-16 (Asia/Shanghai)  
**Local file inspected:** `theorem_p1_exact.tex`  
**Cutoff:** sources and index records discoverable on the search date  
**Purpose:** novelty/priority audit, not a formal systematic review or legal opinion

## 1. Local claim extraction

The local theorem file was read in full before searching. No changes were made to it.

The claims were normalized as follows:

- Rule 30 local map `f(l,c,r)=l XOR (c OR r)`;
- nonzero configurations with support contained in `[-W,W]`;
- a horizon `H` means a constant centre word at times `0,…,H+1`;
- the maximal horizon is `W`;
- extremizers are all seeds meeting the support condition and realizing a constant word through time `W+1`;
- the proof uses (i) left-permutive finite-cone reconstruction, (ii) an all-one alternating left triangle, (iii) an all-zero prefix-OR/first-one formula, and (iv) zero-boundary compatibility at distance `W+1`.

This decomposition was used to test implication rather than relying on the project-specific notation `M(1,W)`.

## 2. Search systems and repositories used

- Publisher/primary sites: SpringerLink, ScienceDirect/Elsevier, Complex Systems, American Mathematical Society, Schloss Dagstuhl/LIPIcs, University of Turku repository, OSTI, Wolfram Research/Wolfram Community, SSRN.
- Scholarly indexes and metadata: Crossref API, Semantic Scholar API, DBLP, arXiv, general scholarly web search.
- Citation and reference chasing: reference lists in Wolfram (1986), Jen (1986, 1990), Rowland (2006), Cervelle–Formenti–Guillon (2007, 2010), Goles–Guillon–Rapaport (2011), and Kopra (2023); Semantic Scholar citing-paper lists for Jen (1986), Jen (1990), and Kopra (2023).
- Historical/secondary checks: Gray (2003), the Rule 30 prize site, books by Wolfram and Ilachinski, and the curated Rule 30 bibliography surfaced in web search.

Google Scholar result pages and full citation exports were not reliably accessible. Scopus, Web of Science, and MathSciNet were not available.

## 3. Query families

Queries were run with spelling and terminology variants. Representative literal queries are recorded below; results were then followed by author, title, DOI, references, and “cited by” searches.

### Rule 30 columns and finite seeds

- `"Rule 30" "center column"`
- `"Rule 30" "central column"`
- `"Rule 30" "centre column"`
- `"Rule 30" "temporal sequence"`
- `"Rule 30" "vertical sequence"`
- `"Rule 30" trace column`
- `"Rule 30" finite seed column`
- `"Rule 30" finite initial condition periodic column`
- `"Rule 30" finitely supported configuration trace`
- `"Rule 30" constant column`
- `"Rule 30" monochromatic trace`
- `"Rule 30" uniform temporal sequence`
- `"Rule 30" eventually periodic centre`
- `"Rule 30" fixed centre trace`

### Quantitative support/trace relations

- `cellular automaton trace duration support radius`
- `finite support constant trace cellular automaton`
- `finite seed prescribed temporal trace`
- `cellular automaton finite cone trace reconstruction`
- `cellular automaton boundary reconstruction trace`
- `cellular automaton computation triangle prescribed trace`
- `central column prefix finite configuration cellular automaton`
- `count configurations prescribed trace cellular automaton`
- `trace preimage counting cellular automata`
- `temporal preimage Rule 30`

### Permutivity, closing, expansivity, and reconstruction

- `left permutive cellular automaton trace reconstruction`
- `left-permutive prescribed trace bijection`
- `one-sided permutive finite trace cellular automaton`
- `left closing cellular automaton trace`
- `left expansive trace reconstruction cellular automata`
- `rapidly left expansive Rule 30`
- `Rule 30 inverse temporal sequence adjacent sites`
- `Rule 30 preimage reconstruction center column`

### Jen and citation-chain searches

- `Erica Jen Global Properties cellular automata periodic temporal sequences`
- `"Global Properties of Cellular Automata" citations`
- `Erica Jen Rule 30 constant temporal sequence`
- `Erica Jen periodic columns Rule 30`
- `"Aperiodicity in One-Dimensional Cellular Automata" citations`
- `"at most one periodic" "Rule 30"`
- `Jen Theorem 7a cellular automata constant nonzero temporal sequence`
- `papers citing Erica Jen Rule 30 periodic columns`

### Trace-language and preimage terminology

- `cellular automata trace subshift ultimate trace`
- `sofic trace cellular automaton prescribed trace`
- `ultimate traces cellular automata periodic`
- `finite sequence preimages Rule 30`
- `enumeration preimages Rule 30 Jen`
- `Rule 30 de Bruijn preimage`
- `Rule 30 cryptanalysis reconstruct temporal sequence`

### Recent/grey-literature checks

- `Rule 30 center column 2024 2025 2026`
- `Rule 30 central column proof preprint`
- `Rule 30 exact binomial Lucas centre column`
- `Rule 30 algebraic obstruction dual flow`
- searches in arXiv, SSRN, and Wolfram Community for `Rule 30` plus `center/centre column`, `trace`, `periodic`, `finite seed`, and `preimage`.

No query was treated as dispositive. Exact-title hits were used to locate theorem statements; negative keyword searches were used only as supporting evidence.

## 4. Primary-source inspection record

| Source | Access route and portions inspected | Result of inspection |
|---|---|---|
| Wolfram, *Random Sequence Generation by Cellular Automata* (1986) | Full PDF; text extraction; rendered page images for printed pp. 131, 133, 147 and Table 7.2 area | Found the Rule 30 inverse identity, sideways reconstruction from two adjacent temporal sequences, unrestricted equal-fibre observation, and the all-one-trace rigidity. No support-radius cutoff, general all-zero formula, or extremizer count found. |
| Jen, *Global Properties of Cellular Automata* (1986) | Official DOI/abstract; full OCR reproduction of printed pp. 219–242; Theorems 1–4 and 7a–d and definitions inspected | Found eventual-periodicity definitions, the at-most-one-periodic-column theorem covering Rule 30, diagonal periodicity, and classification of eventually constant nonzero columns. No quantitative finite-prefix bound or count. |
| Jen, *Aperiodicity in One-Dimensional Cellular Automata* (1990) | Open full PDF from OSTI/repository; text extraction; rendered images around lemma and Proposition 3 | Confirmed componentwise injectivity/permutivity formulation and Rule 30 application. No W-dependent bound/count. |
| Goles, Guillon & Rapaport, *Traced Communication Complexity of Cellular Automata* (2011) | Full paper PDF; trace definitions and §3.5 extracted; printed pp. 13–14 rendered | Found the finite centre-trace bijection for one-sided permutive CA. This is general prior art for the reconstruction lemma, but not the two-boundary calculation. |
| Kopra, *Rapid Left Expansivity...* (2023) | Published open PDF; full text extraction; §3 and pp. 4–6 rendered | Inspected Definition 3.4, Theorem 3.5, Corollaries 3.6–3.8, Remark 3.9, and Problem 3.10. Results are width-two/eventual for Rule 30, not width-one finite-horizon. |
| Cervelle, Formenti & Guillon, *Sofic Trace of a Cellular Automaton* (2007) | arXiv/full conference PDF; trace definitions and construction theorems; selected page images rendered | Trace-subshift realization over all configurations; no finite-support fibre result. Publication verified as CiE 2007, LNCS 4497, DOI 10.1007/978-3-540-73001-9_16. |
| Cervelle, Formenti & Guillon, *Ultimate Traces of Cellular Automata* (2010) | Official Dagstuhl PDF; Definitions and §§2, 4, 5; selected page images rendered | Ultimate coincidence explicitly discards finite prefixes; construction/undecidability results do not apply to the audited optimization. |
| Jen, *Scaling of Preimages* (1987) and *Enumeration of Preimages* (1989) | Complex Systems records/full PDF where available; definitions, Rule 30 material, and enumeration method inspected | These count spatial predecessor words, not temporal trace fibres. |
| Voorhees, *Predecessors... II* (1994) | Publisher metadata/abstract and reference list; Crossref full metadata | Confirms finite spatial-sequence preimage scope; no temporal trace theorem. |
| Rowland, *Local Nested Structure in Rule 30* (2006) | Author/Complex Systems full PDF; main theorem and §5 inspected | Rightful/half-infinite nestedness and left-diagonal period doubling; no two-sided finite-support constant-centre theorem. |
| Meier & Staffelbach (1991) | Springer record and accessible text/abstract portions | Temporal reconstruction occurs on finite cyclic cryptographic registers, not zero-background finite support on `Z`. |
| Hotanen dissertation (2024) | University repository full dissertation/metadata; trace-count definitions and relevant theorem inspected | Counts distinct trace words over all configurations, not the size of one prescribed-trace fibre. |
| Das (2022) | arXiv PDF and text extraction | Single-seed centre-column claim; no theorem matching arbitrary radius-W finite seeds or the parity enumeration. |
| Deva (2026) | SSRN metadata/abstract | Full PDF download returned HTTP 403. Abstract concerns algebraic obstruction and the single centre column; equivalence could not be ruled out from full text. |
| Nersissian (2026) | Wolfram Community manuscript/notebook PDF | Single-seed binomial–Lucas/dyadic-block framework; no arbitrary finite-support horizon/count located. |

PDFs central to the comparison were text-extracted and their relevant pages rendered for visual verification; the audit did not rely solely on search snippets or abstracts for Wolfram, Jen 1990, Goles et al., Kopra, or the two trace papers.

## 5. Exact theorem checks and implication tests

For every potentially close theorem, the following questions were applied:

1. Is the initial state arbitrary, finite-support, single-seed, one-sided infinite, periodic, or a finite cyclic register?
2. Is the observation one fixed column, two columns, a width-`k` block, a diagonal, a spatial word, or the whole trace language?
3. Is “periodic/constant” immediate from time zero, eventually true after a transient, or only a finite prefix?
4. Does the theorem control the transient numerically as a function of support radius?
5. Does it count trace words, spatial preimages, or initial configurations in one temporal-trace fibre?
6. Does the statement impose both zero exterior boundaries at distance `W+1`?

The closest generic bijection fails questions 4 and 6. Jen/Kopra fail questions 3–4 for this use. Trace-subshift papers fail questions 1 and 5–6. Spatial-preimage papers study a different map under question 2.

## 6. Reference and citation chasing

### Backward references

- Wolfram (1986) was followed to its Rule 30 introduction, prior CA papers, and the private Carl/Richard Feynman communication attached to Table 7.2. The private work was not accessible.
- Jen (1986) references were checked for temporal-sequence, inverse, invariant-string, and finite-seed material. Her companion invariant-string paper was added as a candidate but is spatial rather than temporal.
- Jen (1990) was checked against Jen (1986) and later Rule 30 uses.
- Cervelle–Formenti–Guillon (2007, 2010) references were followed to traceability and Rice/ultimate-trace work.
- Goles–Guillon–Rapaport (2011) references and the trace/expansivity section were inspected for stronger reconstruction statements.
- Kopra (2023) references were followed to Jen, fractional-multiplication trace work, closing/expansivity, and Boyle–Kitchens.

### Forward citations

Semantic Scholar API records inspected on 2026-07-16 returned 49 citations for Jen (1986), 67 for Jen (1990), and 0 for the published Kopra (2023) record. These counts are recorded only to identify the sampled citation sets; Semantic Scholar coverage is incomplete and duplicate/preprint links can split citations.

Within those lists and in ordinary title/author searches, the directly relevant later chain was:

- Jen (1986) → Jen (1990), Wolfram (1986), Gray (2003), Rowland (2006), and later CA dynamics papers;
- Jen (1990) → Rowland (2006), Kopra's fractional-trace work, and Kopra (2023);
- Kopra preprint/published version → trace-subshift and rapidly expansive CA discussions.

No citing-paper title/abstract or accessible full text in the sampled chain announced a support-radius-dependent constant-column theorem or parity enumeration. This is a negative finding with incomplete database coverage, not proof of absence.

## 7. Book and historical-source checks

- Wolfram (1983) was checked as the early Rule 30 source.
- Wolfram (1986) received the detailed theorem-level inspection described above.
- *A New Kind of Science* and the Rule 30 prize material were searched for central-column, periodicity, inverse, and nested-structure discussions.
- Ilachinski's *Cellular Automata: A Discrete Universe* was checked through searchable metadata/index references for Rule 30, permutivity, and preimages; no matching finite-support trace theorem was located.
- Gray (2003) was inspected as a historical account of what rigorous Rule 30 results were known; it identifies Jen's two-periodic-column result, not the audited formulas.

Book full-text search was not exhaustive, especially for non-digitized editions.

## 8. Important negative searches

The following equivalent result forms were specifically not located:

- “A finite Rule 30 seed supported in `[-W,W]` cannot have a constant centre column past time `W+1`.”
- “The longest constant prefix of a Rule 30 temporal column equals the seed radius plus two symbols/times.”
- “A constant centre trace forces an exterior nonzero cell by time/support parity.”
- “For an all-zero Rule 30 trace, the reconstructed left apex is the OR of a right prefix for odd depth and a first-one indicator for even depth.”
- “The number of radius-`W` seeds with constant centre trace through time `W+1` is `2^W` or `2^W-1`.”
- A theorem for general left-closing/left-permutive CA whose specialization computes those Rule 30 Boolean boundary values.

The absence of exact strings was not used as the novelty conclusion. The conclusion rests on the source-by-source hypothesis and implication comparison in `novelty_report.md` and `literature_matrix.csv`.

## 9. Access failures and coverage limitations

- Jen (1986): official Springer full text paywalled; full OCR reproduction used, cross-checked with official DOI metadata.
- Deva (2026): SSRN full PDF returned HTTP 403; abstract only.
- Carl/Richard Feynman private communication cited by Wolfram (1986): inaccessible.
- Google Scholar full results/citation export: unavailable; only ordinary web indexing and other citation APIs used.
- Scopus, Web of Science, MathSciNet: unavailable.
- Semantic Scholar: citation lists and counts are incomplete.
- ProQuest and institutional thesis full-text databases: not comprehensively accessible.
- Non-English sources, unpublished notes, source-code archives, notebooks, and newly posted 2026 work: not exhaustive.
- The search did not include private correspondence with authors.

## 10. Files and validation target

The audit produced:

- `novelty_report.md`: narrative theorem-level comparison and conclusion;
- `literature_matrix.csv`: one row per potentially relevant result/source, with scope, implication, method, risk, and confidence;
- `candidate_references.bib`: candidate bibliography with DOI/URL metadata where available;
- `search_log.md`: this reproducibility and limitations record.

The source theorem and manuscript were not modified.
