# Literature and novelty audit: two finite-support Rule 30 centre-trace results

**Audit date:** 2026-07-16  
**Object audited:** `theorem_p1_exact.tex` (read only; not modified)  
**Claims:**

\[
M(1,W)=W\quad(W\ge 0),
\qquad
N_W=\begin{cases}2^W,&W\text{ even},\\2^W-1,&W\text{ odd}.
\end{cases}
\]

Here a horizon `H` means that a nonzero binary configuration supported in
`[-W,W]` has a constant Rule 30 centre column at times `0,…,H+1`.
`N_W` counts all configurations attaining `H=W`.

## Executive conclusion

**Conclusion 3: related qualitative results exist, but the exact bound or enumeration appears new.**

That conclusion must be read narrowly. Two substantial ingredients of the manuscript proof are prior art:

1. **Sideways/finite-cone reconstruction is not new.** Wolfram (1986) writes the Rule 30 inverse relation and explains that two adjacent temporal sequences determine the spacetime to their left. Goles, Guillon, and Rapaport (2011) state the finite-word bijection for one-sided permutive cellular automata; after left/right reflection, it is the abstract version of the reconstruction lemma used here.
2. **The all-one trace rigidity is not new in substance.** Wolfram (1986) observes that when the position-0 temporal sequence is all ones, the left triangle is independent of the position-1 sequence. The manuscript's alternating formula for the negative sites makes this observation explicit.

No inspected source states, or was found to imply without an additional Rule-30-specific boundary calculation,

- the sharp finite-support obstruction exactly at radius `W`,
- an equivalent theorem saying that a constant centre word of length `W+2` is realizable with both exterior cells forced to zero but no constant word of length `W+3` is,
- the all-zero reconstruction formula `x_{-k}=A_k` for odd `k` and `x_{-k}=E_k` for positive even `k`, or
- the parity-dependent fibre count `2^W` versus `2^W-1`.

Jen's theorems and Kopra's generalization are important but qualitative: they concern eventual periodicity and, for Rule 30, generally require a width-two trace. They provide no support-radius-dependent transient bound and no enumeration. Thus the strongest defensible claim is not that the whole proof mechanism is new, but that the **intersection of the constant-trace fibres with the two zero support boundaries, including its sharp cutoff and exact cardinality, was not found in prior literature**.

This is a literature audit, not a guarantee of priority. The inaccessible and incomplete searches are listed below and in `search_log.md`.

## 1. Claim normalization and alternate terminology

The notation `M(1,W)` appears project-specific, so the search was conducted through equivalent formulations:

- centre/central/middle/origin column, vertical sequence, temporal sequence, site history, one-cell trace, width-one trace;
- constant, fixed, uniform, monochromatic, periodic, ultimately/eventually periodic column;
- finite seed, finite initial condition, finite configuration, quiescent/zero background, compact/finitely supported configuration;
- light cone, dependency cone, computation triangle, finite cone, boundary reconstruction, sideways evolution;
- left permutive, injective in the left component, closing, expansive direction, rapid left expansivity;
- trace preimage, trace fibre, temporal preimage, prescribed trace, reconstruction from observations;
- spatial word preimage/predecessor, de Bruijn graph, finite-word preimages.

The exact audited property is easy to miss because it combines three restrictions that much of the trace literature separates:

1. a **single fixed automaton** (Rule 30),
2. a **single temporal column** with a prescribed constant finite word, and
3. an **initial condition with zero boundary on both sides** at a specified radius.

The distinction between finite duration and eventual behaviour is decisive. Jen and Kopra use “periodic” to mean eventual periodicity after a finite transient. The audited theorem instead optimizes the length of an initial constant prefix, with the transient length compared quantitatively to support radius.

## 2. Closest prior results

### 2.1 Wolfram (1986): Rule 30 inverse evolution and temporal fibres

**Source.** Stephen Wolfram, “Random Sequence Generation by Cellular Automata,” *Advances in Applied Mathematics* 7 (1986), 123–169, DOI [10.1016/0196-8858(86)90028-X](https://doi.org/10.1016/0196-8858(86)90028-X).

For Rule 30, Wolfram writes the forward rule and the inverse-in-space identity (notation normalized here)

\[
a_{i-1}(t)=a_i(t+1)\oplus\bigl(a_i(t)\lor a_{i+1}(t)\bigr).
\]

He explains that a spacetime can be extended spatially from “the temporal sequence of values of two adjacent sites” (p. 131). He further states that, under the uniform ensemble of unconstrained initial configurations, iteration of the inverse identity gives the same number of initial configurations for every temporal word (p. 133).

In the reconstruction discussion (pp. 147–148), the relevant exact content is:

- prescribe the position-0 temporal sequence;
- use the position-1 temporal sequence as the remaining data;
- the inverse identity determines the triangular region to the left;
- the dependence of the triangle's apex on the position-1 temporal word depends on the prescribed position-0 word.

For the special all-one trace, Wolfram says that “the whole triangle of sites is completely determined” and is independent of the position-1 sequence (p. 147). Table 7.2 tabulates Boolean-dependence statistics for all temporal words through small lengths, based on work credited to Carl and Richard Feynman, but it does not state a general all-zero closed form.

**Hypotheses and scope.** The construction is for Rule 30 and finite spacetime triangles, but its ensemble statement allows arbitrary initial data; it does not require finite support or zero exterior cells. It concerns one prescribed column plus data from an adjacent column/right side. It is a finite trace statement, not an eventual-trace theorem.

**Relation to `M(1,W)`.** This is the closest Rule-30-specific antecedent to the manuscript's reconstruction lemma. It substantially anticipates the proof mechanism, and the all-one branch of the manuscript should be presented as an explicit boundary consequence of known rigidity, not as a wholly new reconstruction phenomenon. It does **not** force `x_{W+1}=x_{-(W+1)}=0`, optimize over `W`, or state the failure at `W+2` equalities. It therefore does not by itself imply `M(1,W)=W`.

**Relation to `N_W`.** Equal fibre sizes over the unrestricted ensemble do not give the cardinality after intersecting with the two zero support boundaries. Table 7.2 does not give the formula `2^W` / `2^W-1`. It is relevant prior art but does not imply the enumeration.

**Method comparison.** Both proofs evolve Rule 30 sideways through left permutivity. The manuscript adds exact boundary evaluation: the all-one trace gives alternating negative cells, while the all-zero trace gives the prefix-OR/first-one Boolean formula. Those formulas determine whether the reconstructed apex agrees with the forced exterior zero.

### 2.2 Goles–Guillon–Rapaport (2011): a finite-trace bijection

**Source.** Eric Goles, Pierre Guillon, and Ivan Rapaport, “Traced Communication Complexity of Cellular Automata,” *Theoretical Computer Science* 412 (2011), 3906–3916, DOI [10.1016/j.tcs.2011.02.025](https://doi.org/10.1016/j.tcs.2011.02.025).

They define, for a radius-one local rule and `w ∈ A^{[-n,n]}`, the centre trace

\[
T_f(w)=\bigl(f^t(w)_0\bigr)_{0\le t\le n}\in A^{n+1}.
\]

The exact relevant result is stated in their §3.5. For a right-permutive rule and every fixed `u ∈ A^{[-n,-1]}`,

\[
T_f\big|_{uA^{[0,n]}}:uA^{[0,n]}\longrightarrow A^{n+1}
\]

is a bijection. The paper explicitly says this means the relevant half of the initial finite word can be rebuilt uniquely from the trace. By left/right symmetry, for a left-permutive rule such as Rule 30, fixing the right half and prescribing the centre trace uniquely reconstructs the left half.

**Hypotheses and scope.** Arbitrary finite words over a finite alphabet; a one-sided permutive radius-one rule; a single finite centre trace of length `n+1`. There is no quiescent extension requirement and no eventual-periodicity assumption.

**Relation to `M(1,W)`.** This gives the abstract uniqueness/existence part of the manuscript's finite-cone lemma. It does not evaluate the reconstructed exterior cell under constant traces, so it does not imply the sharp horizon. The theorem reduces the Rule 30 problem to a trace-fibre/boundary-intersection calculation.

**Relation to `N_W`.** The bijection gives uniform unrestricted fibres after one side is fixed. It does not count fibres satisfying zero conditions at both `W+1` and `-(W+1)`, exclude the zero configuration, or produce the parity split. No implication of `N_W` was found.

**Method comparison.** The same computation-triangle/permutivity mechanism is used. The manuscript's additional work is the Rule-30-specific Boolean evaluation of the left boundary for the two constant traces.

### 2.3 Jen (1986): periodic columns from finite initial conditions

**Source.** Erica Jen, “Global Properties of Cellular Automata,” *Journal of Statistical Physics* 43 (1986), 219–242, DOI [10.1007/BF01010579](https://doi.org/10.1007/BF01010579).

Jen defines a finite initial condition by zeros outside some `[M,N]`, with the endpoint cells nonzero. A temporal sequence is “periodic” when it is eventually periodic: for site `i`, there exist `T_i,p_i` with `x_i^{t+p_i}=x_i^t` for all `t≥T_i`. A “constant” sequence is likewise eventually constant.

The relevant statements, transcribed with notation normalized, are:

**Theorem 1.** If columns `i<j` are eventually periodic, every column `k` with `i<k<j` is eventually periodic; a period divides a bound built from `lcm(p_i,p_j)` and the finite intervening state space.

**Lemma 2.** For a class-(a) rule—permutive in the right input in Jen's orientation—two adjacent periodic columns propagate periodicity to all columns on the determined side, with controlled preperiod and period.

**Theorem 2a.** A class-(a) rule with `f(1,0,0)=1`, from any finite initial condition, has at most one periodic temporal sequence.

**Theorem 2b.** The reflected class-(b) rule with `f(0,0,1)=1` has the same conclusion.

Jen lists Rule 30 among the rules covered. In the manuscript's orientation Rule 30 is left-permutive and has the required spreading transition. Therefore, from an arbitrary nonzero finite Rule 30 seed, **at most one spatial column can be eventually periodic**.

**Theorem 4.** For every elementary rule and finite initial condition, both boundary-following diagonal sequences are eventually periodic. These are diagonals, not fixed spatial columns.

**Theorem 7a.** Suppose `a_0=0` and `a_1=a_4=1`. A finite initial condition generates an eventually all-one column if and only if one of four local-pattern alternatives holds: (i) a stable `11` mechanism; (ii) a stable `10/01` mechanism with `101→0`; (iii) a specified isolated-column rule with a symmetric seed; or (iv) another isolated-column rule with odd length and eventual symmetry. The paper gives the exact coefficient conditions `a_j` and seed-pattern conditions. Rule 30 has

\[
(a_0,\ldots,a_7)=(0,1,1,1,1,0,0,0),
\]

and satisfies none of the four alternatives. Thus Theorem 7a rules out an eventually all-one column for every finite Rule 30 seed. Jen notes symmetric results for constant-zero sequences, but a colour symmetry changes the rule/background and must not be silently applied as if it preserved this exact Rule 30 finite-support class.

**Configuration and trace scope.** Theorems 1, 2, and 7 concern arbitrary finite-support initial configurations and fixed vertical columns, with eventual periodicity/constancy. Theorem 4 concerns boundary diagonals. The results are not restricted to the single-seed initial condition.

**Relation to `M(1,W)`.** Theorem 2 shows that two eventually periodic columns are impossible, while Theorem 7a excludes an eventually all-one Rule 30 column. Neither bounds a finite constant prefix in terms of support radius. A column may have an arbitrarily long finite constant prefix without being eventually periodic, so these results do not yield `M(1,W)=W`.

**Relation to `N_W`.** None. Jen classifies existence/nonexistence of eventual behaviour, not the number of finite seeds realizing a prescribed finite prefix.

**Method comparison.** Jen propagates periodicity sideways from two columns and contradicts the moving finite-support boundary. That is conceptually related to left-permutive reconstruction, but it tracks eventual periods and spreading, not exact Boolean data in a finite cone. The manuscript instead solves a finite inverse problem and tests one reconstructed boundary bit.

### 2.4 Jen (1990): aperiodicity restated and generalized

**Source.** Erica Jen, “Aperiodicity in One-Dimensional Cellular Automata,” *Physica D* 45 (1990), 3–18, DOI [10.1016/0167-2789(90)90169-P](https://doi.org/10.1016/0167-2789(90)90169-P).

Jen reformulates permutivity as being “injective in [a] component.” The relevant exact statement is Proposition 3 (notation normalized): if a rule is injective in the appropriate outer component and has the corresponding outward-spreading transition `100→1` (or `001→1`), then any finite initial condition has at most one eventually periodic temporal column. The paper explicitly applies the proposition to Rule 30.

Its preceding lemma says that the columns between two eventually periodic columns are eventually periodic, with period dividing the least common multiple and with a uniform bound on transience across the finite interval.

**Scope and implications.** This covers arbitrary finite initial conditions and fixed vertical columns. It strengthens and clarifies the qualitative aperiodicity framework but gives no bound involving the support radius and no finite-trace fibre count. Its proof is the same periodicity-propagation/boundary contradiction as the 1986 work, not the exact finite-cone Boolean reconstruction used here.

### 2.5 Kopra (2023): rapidly left expansive cellular automata

**Source.** Johan Kopra, “Rapid Left Expansivity, a Commonality Between Wolfram's Rule 30 and Powers of `p/q`,” *Theoretical Computer Science* 946 (2023), article 113668, DOI [10.1016/j.tcs.2022.12.018](https://doi.org/10.1016/j.tcs.2022.12.018). This is the published version of the 2022 preprint.

Kopra lets `L_0(A)` consist of configurations with a leftmost nonzero symbol; they may extend infinitely far to the right, so this class strictly contains finite seeds. His exact central result is:

**Theorem 3.5.** If `F:A^Z→A^Z` is rapidly left expansive with trace width `w>0` and `x∈L_0(A)`, then every width-`w` trace `Tr_[i,i+w-1](x)` is not eventually periodic.

**Corollary 3.6.** If `F` is `(m,n)` left-permutive and left-spreading and `x∈L_0(A)`, every width-`(m+n)` trace is not eventually periodic.

**Corollary 3.7 (Jen).** For a left-permutive, left-spreading elementary CA and `x∈L_0`, every width-two trace is not eventually periodic.

Rule 30 is in this class. Kopra then states **Problem 3.10**: for the single-one Rule 30 seed, is the width-one centre trace eventually periodic? The paper emphasizes that width two is covered but width one remains outside the theorem.

**Relation to `M(1,W)`.** The result is about infinite time and width-two observations, not the maximal duration of a constant width-one trace. It cannot imply the exact horizon. Indeed, the explicit open problem demonstrates that rapid left expansivity alone does not settle even eventual periodicity of a single Rule 30 column.

**Relation to `N_W`.** None.

**Method comparison.** Kopra propagates eventual periodicity sideways through left expansivity. It compares the linear growth of the preperiod region with the speed of the leftmost nonzero boundary. The manuscript works at exact finite time and reconstructs individual bits; no asymptotic speed comparison appears.

## 3. Trace and ultimate-trace literature

### 3.1 Cervelle–Formenti–Guillon (2007)

**Source.** Julien Cervelle, Enrico Formenti, and Pierre Guillon, “Sofic Trace of a Cellular Automaton,” in *Computation and Logic in the Real World (CiE 2007)*, LNCS 4497, 152–161, DOI [10.1007/978-3-540-73001-9_16](https://doi.org/10.1007/978-3-540-73001-9_16).

For a CA `F`, the trace is the subshift

\[
\tau_F=\{(F^t(x)_0)_{t\ge0}:x\in A^{\mathbb Z}\}.
\]

The paper asks which one-sided subshifts occur as traces. Its principal construction results show that specified classes of sofic shifts/SFTs are traceable or polytraceable (possibly after encoding). The configuration class is all of `A^Z`, and the object is the **set of all infinite traces**, not the finite-support fibre above one trace word.

It is therefore related terminology and trace-language theory, but it neither implies a support-radius horizon nor counts initial configurations.

The companion Cervelle–Guillon MFCS 2007 paper proves a Rice-style undecidability theorem for broad classes of trace-subshift properties. It is a meta-result about whole trace languages and has no finite-seed or fibre-count implication here.

### 3.2 Cervelle–Formenti–Guillon (2010)

**Source.** Julien Cervelle, Enrico Formenti, and Pierre Guillon, “Ultimate Traces of Cellular Automata,” *LIPIcs STACS 2010* 5, 155–166, DOI [10.4230/LIPIcs.STACS.2010.2451](https://doi.org/10.4230/LIPIcs.STACS.2010.2451).

Definition 4.1 says that a subshift `Σ` is ultimately traceable when some CA trace subshift agrees with `Σ` after deleting a finite initial temporal prefix. The paper gives sufficient construction results and an undecidability theorem for nontrivial trace properties stable under ultimate coincidence.

This notion deliberately discards the finite prefix that `M(1,W)` measures. Its theorems concern trace subshifts over all configurations or constrained subshifts, not one finite seed or the cardinality of a prescribed finite-trace fibre. They are unrelated to the quantitative claims beyond establishing standard terminology.

### 3.3 Later trace entropy work

Hotanen's 2024 dissertation defines the width-`k` trace shift and counts the number `P_k(j)` of distinct length-`j` trace words over **all configurations**, using these counts to approximate topological entropy as `k→∞`. This counts trace words, not configurations mapping to one fixed trace word, and supplies no Rule 30 finite-support bound.

Kopra's 2021 paper on fractional multiplication automata identifies and counts language features of an entire trace subshift. It is an important precursor to rapid-left-expansivity work, but its configuration class and automaton differ from Rule 30 and it does not count initial states above one prescribed temporal word.

The traced-communication-complexity literature is more directly relevant because it works with finite computation triangles. Among the inspected papers, however, only the one-sided-permutive bijection above approaches the manuscript's reconstruction lemma; none evaluates the zero-boundary intersection needed here.

## 4. Spatial preimages are not temporal-trace preimages

Several Rule 30 sources use “preimage,” but for a different map.

### 4.1 Jen (1987, 1989)

Jen's “Scaling of Preimages in Cellular Automata” (1987) and “Enumeration of Preimages in Cellular Automata” (1989) count finite **spatial words** that map in one time step to another spatial word, using de Bruijn/transfer-matrix methods. In the 1989 paper, Rule 30's one-step preimage counts follow from its permutivity; boundary symbols account for a fixed multiplicity for a finite output word.

These are horizontal predecessor fibres `F^{-1}(y)`, not the map

\[
x\longmapsto (F^t(x)_0)_{t=0}^{T}
\]

studied here. They do not impose a fixed support radius around the observed cell or count seeds producing a constant temporal word.

### 4.2 Voorhees (1994) and cryptanalytic reconstruction

Voorhees' “Predecessors of Cellular Automata States II. Pre-images of Finite Sequences” extends finite spatial-word predecessor analysis. Meier and Staffelbach (1991) study reconstruction/cryptanalysis for Rule-30-type generators on finite cyclic registers. The latter has temporal observations, but the state space, periodic boundary, and cryptanalytic objective differ from a zero-background finite seed on `Z`. Neither source states the audited horizon or extremizer count.

**Novelty implication.** Spatial preimage enumeration is methodologically adjacent—both are finite constraint-counting problems—but it does not make `N_W` a known preimage formula.

## 5. Other Rule 30 central-column and finite-seed literature

### Rowland (2006)

Eric Rowland's “Local Nested Structure in Rule 30” analyzes nested structure and eventual periodicity for half-infinite/eventually periodic configurations. Its propositions concern spatial/diagonal repetition and period-doubling mechanisms. It does not bound a constant centre prefix by a two-sided support radius or enumerate prescribed-trace fibres.

### Gray (2003) and the Rule 30 problem history

Lawrence Gray's historical survey reports Jen's result as the principal rigorous theorem then known about Rule 30 columns: for a finite seed, two columns cannot both be periodic. Wolfram's later Rule 30 prize formulation and Kopra's Problem 3.10 likewise distinguish the unresolved width-one, single-seed eventual-periodicity question from Jen's width-two result. These sources confirm the historical importance of Jen but do not address the audited finite-horizon optimization.

### Recent preprints and computational claims

Das (2022) claims to solve the single-seed centre-column problem using probabilistic/counting heuristics; it contains no theorem equivalent to the two-sided finite-support horizon or its extremizer count. Deva (2026) claims new algebraic information about the single-seed centre column, but the full SSRN PDF returned HTTP 403 during this audit, so only metadata/abstract could be checked. Nersissian's 2026 Wolfram Community notebook studies exact binomial–Lucas support formulas for the single-seed evolution and still treats the centre-column problem as future work. A 2026 preprint by Chan-López and Martín-Ruiz concerns symmetric nonlinear cellular automata and uses Rule 30 mainly for comparison. None of the accessible texts states the present theorem.

These are lower-confidence negative findings than the primary-source comparisons because some are preprints, notebooks, or inaccessible in full.

## 6. Left-closing and general symbolic-dynamical results

One-sided permutivity implies strong one-sided reconstruction properties and is related to closing/expansive directions. However, the general results inspected do not supply the missing boundary calculation:

- Boyle and Kitchens (1999) prove periodic-point results for onto/closing cellular automata. Their objects are global periodic configurations, not finite temporal prefixes from zero-background seeds.
- Kari, Salo, and Worsch (2020) characterize cellular automata that can be sequentialized by a one-way sweep; left-closing and an information-flow invariant are central. This concerns representation by sliders, not trace fibres or support-radius horizons.
- General trace entropy and expansive-direction theorems bound information growth or guarantee reconstruction. They do not determine which reconstructed word meets prescribed zero boundary conditions.

Consequently, “Rule 30 is left-permutive/left-closing” is enough for uniqueness of one side given the trace and the other side, but it is not enough for either audited formula. The parity count comes from the detailed truth table of Rule 30, especially the all-zero prefix identity, not from left-closing alone.

## 7. Exact novelty comparison with the manuscript proof

The proof can be decomposed into five components:

| Component | Prior-art assessment | Closest source |
|---|---|---|
| Prescribed centre trace + right initial data uniquely reconstruct the left finite cone | Known in substance and in a general finite-word form | Wolfram (1986); Goles–Guillon–Rapaport (2011) |
| All-one centre trace makes the left triangle independent of right data | Known in substance | Wolfram (1986), p. 147 |
| Explicit alternating negative initial cells for the all-one trace | Apparently an elementary unpacking of the known observation; not located as a named theorem | Wolfram (1986) is the high-risk antecedent |
| All-zero formula `P_k=A_k` for odd `k`, `P_k=E_k` for even `k` | Not found | No equivalent in Table 7.2 or later trace papers located |
| Two zero-boundary test, sharp `W` cutoff, and exact parity-dependent count | Not found | No source located |

The cleanest conceptual formulation of the remaining contribution is this. For trace length `T+1`, one-sided permutivity identifies each prescribed trace with a full fibre parametrized by one side of the initial cone. Finite support of radius `W` does not merely choose a fibre: it intersects that fibre with **two affine/Boolean boundary conditions** at distances `W+1`. The manuscript computes those intersections exactly for the two constant trace words. For one parity, the all-one fibre survives with `W` free positive bits; for the other, the all-zero fibre survives except for the all-zero seed. At the next time, neither fibre can meet both support boundaries nontrivially.

That boundary-fibre computation is the part for which no precedent was found.

## 8. Does any known theorem imply the claims?

### `M(1,W)=W`

- **Jen 1986/1990:** no. Eventual aperiodicity does not bound finite constant prefixes.
- **Kopra 2023:** no. The theorem requires width two for Rule 30 and is asymptotic.
- **Trace/ultimate-trace theorems:** no. They concern languages of traces over all configurations and usually ignore finite prefixes.
- **One-sided permutive reconstruction:** no by itself. It gives a bijection but not compatibility with two zero boundaries.
- **Wolfram 1986:** not by itself. It gives the inverse mechanism and the all-one special case but not the all-zero boundary formula or sharp cutoff.

Thus the exact bound does not appear to “follow readily” from a single known theorem. It follows after a nontrivial Rule-30-specific evaluation of a known reconstruction framework.

### `N_W`

No inspected theorem gives the extremizer count. Unrestricted equal-fibre results cannot be substituted for the desired count because finite support imposes additional boundary conditions and excludes the zero configuration. The odd/even split is precisely information lost at the level of a generic permutivity theorem.

## 9. Novelty risks

The residual risks are ranked as follows.

1. **High:** Wolfram's Table 7.2 and the underlying unpublished Carl/Richard Feynman calculations may contain an unprinted general Boolean formula. The published table was inspected, but the private communication was not accessible.
2. **Medium-high:** notebooks, code archives, or internal Wolfram Research material may have enumerated constant trace fibres without a conventional publication.
3. **Medium:** older theses or non-English cellular-automata literature may use “temporal sequence,” “vertical sequence,” or “site history” without searchable Rule 30 metadata.
4. **Medium:** papers citing Jen may contain sharpened finite-transient estimates not visible in titles/abstracts. The citation chain was sampled through Semantic Scholar and reference lists, but Scopus/Web of Science/MathSciNet full citation exports were unavailable.
5. **Low-to-medium:** general closing/expansive CA theory could contain a quantitative finite-cone lemma. Even if so, the exact Rule 30 all-zero formula and parity enumeration would still require a rule-specific computation unless that source evaluates the trace fibre explicitly.

## 10. Inaccessible or incomplete material

- The official Springer full text of Jen (1986) was paywalled. A full OCR reproduction was inspected and checked against the official bibliographic record, but page-image verification of every formula was not possible from the official site.
- The 2026 Deva SSRN manuscript could not be downloaded (HTTP 403); only the abstract and metadata were inspected.
- Google Scholar result pages/citation exports, Scopus, Web of Science, and MathSciNet were not available for systematic exhaustive citation analysis.
- Semantic Scholar citation lists are incomplete and its citation counts should not be treated as exhaustive.
- The private Feynman communication cited in Wolfram (1986) was inaccessible.
- Books and proceedings without full-text indexing, non-English theses, code repositories, and unpublished notebooks cannot be exhaustively excluded.
- Searches were current through 2026-07-16; very recent 2026 work may not yet be indexed.

## 11. Recommended author/specialist checks before a public priority claim

Ask whether they know an explicit finite-support constant-trace bound or fibre enumeration:

- **Erica Jen**, for unpublished extensions of the 1986/1990 periodic-column work;
- **Johan Kopra**, for rapidly left expansive CA and Rule 30 trace literature;
- **Pierre Guillon** and **Eric Goles**, for finite-trace reconstruction/fibre results;
- **Eric Rowland**, for exact Rule 30 combinatorics;
- **Jarkko Kari** and **Ville Salo**, for closing/permutive CA theory;
- **Stephen Wolfram / the Rule 30 prize editors**, specifically about the Feynman computations behind Table 7.2;
- **Toni Hotanen**, for recent trace-shift/entropy bibliography.

A suitable cautious manuscript claim would be:

> Sideways reconstruction for Rule 30 and the special rigidity of an all-one temporal column are classical. We have not found a prior sharp finite-support cutoff or enumeration for constant centre traces; our contribution is the exact zero-boundary fibre calculation yielding `M(1,W)=W` and the parity formula for `N_W`.

## Final determination

**3. Related qualitative results exist, but the exact bound or enumeration appears new.**

This determination is stronger than “no exact search hit” because it follows a theorem-level comparison with the closest reconstruction, periodic-column, rapid-expansivity, trace-language, and preimage results. It remains provisional for the access and coverage reasons above.
