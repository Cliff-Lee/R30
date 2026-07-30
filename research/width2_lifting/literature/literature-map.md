# Literature map for width-one to width-two lifting

## Search and source policy

`OBSERVED.` The focused search was conducted on 2026-07-30 using the
repository's stored papers, publisher/author copies, arXiv, OSTI, Dagstuhl
DROPS, journal landing pages, and DOI metadata.

`OBSERVED.` Full primary text was inspected for Jen (1990), Wolfram (1986),
Rowland (2006), Cervelle--Formenti--Guillon (2007, 2010),
Goles--Guillon--Rapaport (2011), Kopra (2021, 2023), and
Gajardo--Nesme--Theyssier (2019).

`OBSERVED.` The public Jen scan was downloaded from OSTI because the
pre-existing local file
`research/p_block_lifting/papers/jen_1990_physicaD_landing.html` is only a
ScienceDirect landing/error page. The inspected 22-page scan has SHA-256
`eb88bcc4a65cdaecc56d7f177bd6199a4dc9ebd699e88ce8bbf8f59d6947dcf5`.

`OBSERVED.` Search strings included combinations of:

```text
Rule 30 temporal trace eventual periodicity adjacent columns
Erica Jen Aperiodicity in One-Dimensional Cellular Automata
rapidly left expansive Rule 30 trace width
width-two multi-column cellular automaton trace
traceability ultimate traceability sofic trace
finite-support number-like configuration cellular automaton
de Bruijn temporal trace transducer
sideways inverse-in-space Rule 30 reconstruction
permutive periodicity propagation adjacent columns
blocking words equicontinuity traced communication complexity
period multiplication cellular automaton columns
```

`OBSERVED.` No primary source located in this scoped search states the desired
Rule 30 implication from one eventually periodic finite-support column to an
eventually periodic adjacent pair.

`UNKNOWN.` The absence of such a source in this search is not a proof of
novelty. A specialist citation review remains appropriate before publication.

## Exact source records

### Erica Jen, 1990

**Citation:** `SOURCE.` Erica Jen, “Aperiodicity in One-Dimensional Cellular
Automata,” *Physica D* 45 (1990), 3--18,
<https://doi.org/10.1016/0167-2789(90)90169-P>. Public report scan:
<https://www.osti.gov/biblio/7230855>.

**Exact theorem/proposition:** `SOURCE.` Proposition 3 states that a binary
nearest-neighbour rule injective in its right input with \(f(100)=1\), or
injective in its left input with \(f(001)=1\), can have at most one periodic
temporal sequence from an arbitrary finite initial condition. Rule 30 is listed
among the rules satisfying the hypotheses.

**Hypotheses:** `SOURCE.` The paper defines a finite initial condition as a
nonzero compactly supported configuration on the infinite lattice, with
leftmost and rightmost 1s. Its definition of a temporal sequence “periodic of
period \(p\) with transience \(T\)” is eventual periodicity.

**Conclusion:** `PROVED.` For Rule 30 from nonzero finite support, at most one
spatial column can be eventually periodic.

**Does it apply to finite support?** `PROVED.` Yes; finite support is the
stated configuration class.

**Does it require width two or greater?** `PROVED.` The proposition is phrased
as “at most one periodic column.” An eventually periodic adjacent width-two
trace supplies two eventually periodic columns and is therefore impossible.

**Could it combine with centre periodicity?** `PROVED.` Yes, if one proves
eventual periodicity of either neighbour. The neighbour period may differ from
the centre period.

**What precise lemma is still missing?** `UNKNOWN.` One must force at least
one adjacent column to be eventually periodic from the assumed centre
periodicity and finite-support zero tails.

`SOURCE.` The proof assumes two periodic columns, uses a lemma to make every
intermediate column periodic, then uses one-sided injectivity to propagate
periodicity past one of them to the expanding support edge, where a fixed
transient bound is impossible.

### Johan Kopra, 2023

**Citation:** `SOURCE.` Johan Kopra, “Rapid Left Expansivity, a Commonality
between Wolfram's Rule 30 and Powers of \(p/q\),” *Theoretical Computer
Science* 946 (2023), 113668,
<https://doi.org/10.1016/j.tcs.2022.12.018>.

**Exact theorem/proposition:** `SOURCE.` Lemma 3.2 propagates an eventually
\(p\)-periodic width-\(w\) trace one cell left without changing \(p\).
Theorem 3.5 excludes eventually periodic width-\(w\) traces for a rapidly left
expansive CA of width \(w\) on any configuration in \(\mathcal L_0\).
Corollary 3.7 specializes this to width two for left-permutive,
left-spreading elementary CA and attributes the special case to Jen's
Proposition 3.

**Hypotheses:** `SOURCE.` The configuration is bi-infinite, nonzero, and
eventually zero to the left; its right tail may be arbitrary. Rule 30 is
\((1,1)\) left permutive and left spreading.

**Conclusion:** `PROVED.` Every adjacent width-two trace of Rule 30 is not
eventually periodic on that class.

**Does it apply to finite support?** `PROVED.` Yes. Nonzero finite support is
a subclass of \(\mathcal L_0\).

**Does it require width two or greater?** `PROVED.` For an \((m,n)\)
left-permutive rule, Corollary 3.6 uses width \(m+n\); Rule 30 has
\(m+n=2\).

**Could it combine with centre periodicity?** `PROVED.` Yes, if a lifting
lemma supplies any eventually periodic adjacent pair.

**What precise lemma is still missing?** `UNKNOWN.` Theorem 3.5 does not
promote width one to width two. Problem 3.10 explicitly leaves the
single-seed width-one problem open.

`SOURCE.` The period need only be finite. Neither Theorem 3.5 nor Corollary
3.7 requires a specified period or the centre period.

### Stephen Wolfram, 1986

**Citation:** `SOURCE.` Stephen Wolfram, “Random Sequence Generation by
Cellular Automata,” *Advances in Applied Mathematics* 7 (1986), 123--169,
<https://doi.org/10.1016/0196-8858(86)90028-X>. Author-hosted PDF:
<https://content.wolfram.com/sw-publications/2020/07/random-sequence-generation-cellular-automata.pdf>.

**Exact theorem/proposition:** `SOURCE.` Section 3 writes Rule 30 as
\(a'_i=a_{i-1}\mathbin{\mathrm{xor}}(a_i\mathbin{\mathrm{or}}a_{i+1})\)
and solves it for \(a_{i-1}\). Section 7 states that \(t\) samples from two
adjacent temporal columns determine the initial configuration through \(t\)
sites to the left by iterating this inverse.

**Hypotheses:** `SOURCE.` Literal Rule 30 on the unrestricted infinite
configuration space; no zero-tail condition is used in the inverse identity.

**Conclusion:** `PROVED.` A genuine adjacent width-two trace determines the
entire left half-plane and the initial left tail.

**Does it apply to finite support?** `PROVED.` The local identity applies, but
the paper's full-shift reconstruction statement does not itself force a
neighbour trace to be periodic.

**Does it require width two or greater?** `PROVED.` The direct sideways
reconstruction uses the centre and its right neighbour.

**Could it combine with centre periodicity?** `UNKNOWN.` A periodic centre
leaves the right-neighbour trace free; the inverse alone does not give a
finite-state quotient.

**What precise lemma is still missing?** `UNKNOWN.` A proof that two zero
tails restrict the free neighbour trace to eventual periodicity, or otherwise
make a periodic centre impossible.

`SOURCE.` Section 4 also says that every one-column temporal sequence occurs
for some unrestricted full-shift initial condition. This makes a zero-tail
hypothesis indispensable.

### Eric S. Rowland, 2006

**Citation:** `SOURCE.` Eric S. Rowland, “Local Nested Structure in Rule 30,”
*Complex Systems* 16 (2006), 239--258,
<https://doi.org/10.25088/ComplexSystems.16.3.239>.

**Exact theorem/proposition:** `SOURCE.` Lemma 2 states that for a
right-bijective \(k\)-colour range-\([-d,0]\) rule, periodicity of the \(d\)
predecessor columns forces periodicity of the next column, with period
dividing
\[
\operatorname{lcm}(1,\ldots,k)
\operatorname{lcm}(p_{m-d},\ldots,p_{m-1}).
\]
Theorem 1 derives local nested structure for rightful rows.

**Hypotheses:** `SOURCE.` A sheared/reflected one-sided presentation, positional
bijectivity, and already-periodic predecessor columns. Theorem 1 additionally
uses a rightful row and an infinite rightful history.

**Conclusion:** `PROVED.` Periodicity propagates once a complete predecessor
neighbourhood is periodic; its period may multiply.

**Does it apply to finite support?** `PROVED.` Central finite configurations
are rightful, but the lemma does not create the first periodic neighbour.

**Does it require width two or greater?** `PROVED.` For the shifted Rule 30
presentation used in the paper, \(d=2\), so two already-periodic columns are
needed.

**Could it combine with centre periodicity?** `UNKNOWN.` Not from one column
alone. Once an adjacent pair is periodic, the lemma provides further
periodicity propagation with an explicit factor.

**What precise lemma is still missing?** `UNKNOWN.` Initial pair creation
from one periodic centre plus zero tails.

### Cervelle, Formenti, and Guillon, 2007

**Citation:** `SOURCE.` Julien Cervelle, Enrico Formenti, and Pierre Guillon,
“Sofic Trace of a Cellular Automaton,” CiE 2007, 152--161,
<https://doi.org/10.1007/978-3-540-73001-9_16>;
<https://arxiv.org/abs/math/0703241>.

**Exact theorem/proposition:** `SOURCE.` Definitions 1--2 define an individual
column trace and the full trace subshift. Theorems 3--8 give sufficient
traceability results for several SFT/sofic classes.

**Hypotheses:** `SOURCE.` The trace subshift ranges over every configuration in
the full shift; the paper studies which symbolic subshifts can be realized as
complete CA trace sets.

**Conclusion:** `SOURCE.` Trace languages can be represented using standard
symbolic-dynamics factors and, for sofic systems, finite labelled graphs.

**Does it apply to finite support?** `UNKNOWN.` The finite-support-restricted
trace set is not the full-shift trace factor studied there and need not be
closed.

**Does it require width two or greater?** `SOURCE.` The primary trace notion
has width one; grouped/polytrace constructions use larger alphabets.

**Could it combine with centre periodicity?** `UNKNOWN.` No cited theorem
incorporates Rule 30's two zero tails.

**What precise lemma is still missing?** `UNKNOWN.` Sound and complete finite
state recognition for the finite-support neighbour language, if such a
presentation exists.

### Cervelle, Formenti, and Guillon, 2010

**Citation:** `SOURCE.` Julien Cervelle, Enrico Formenti, and Pierre Guillon,
“Ultimate Traces of Cellular Automata,” STACS 2010, 155--166,
<https://doi.org/10.4230/LIPIcs.STACS.2010.2451>;
<https://arxiv.org/abs/1001.0251>.

**Exact theorem/proposition:** `SOURCE.` Definition 4.1 formalizes ultimate
traceability by equality of trace subshifts after deleting a common finite
prefix. Propositions 4.3 and 4.5 and Corollaries 4.6 and 4.9 give sufficient
ultimate-traceability conditions.

**Hypotheses:** `SOURCE.` The object is an entire trace subshift or partial CA,
not a single orbit with finite support.

**Conclusion:** `SOURCE.` Ignoring finite transients is a language-realization
operation distinct from exact time-zero traceability.

**Does it apply to finite support?** `UNKNOWN.` Not directly.

**Does it require width two or greater?** `SOURCE.` No fixed Rule 30 width is
asserted.

**Could it combine with centre periodicity?** `UNKNOWN.` It supplies vocabulary
and constructions, not the lifting bridge.

**What precise lemma is still missing?** `UNKNOWN.` A Rule 30
finite-support-specific constraint on an individual ultimate trace.

### Goles, Guillon, and Rapaport, 2011

**Citation:** `SOURCE.` Eric Goles, Pierre Guillon, and Ivan Rapaport, “Traced
Communication Complexity of Cellular Automata,” *Theoretical Computer
Science* 412 (2011), 3906--3916,
<https://doi.org/10.1016/j.tcs.2011.02.025>;
<https://arxiv.org/abs/1102.3522>.

**Exact theorem/proposition:** `SOURCE.` Propositions 6--7 bound communication
using possible neighbour columns compatible with a fixed finite centre trace.
The paper explicitly warns that a locally built right half-triangle need not
extend to a full computation triangle.

**Hypotheses:** `SOURCE.` Finite computation triangles, arbitrary CA, and a
fixed finite trace word.

**Conclusion:** `SOURCE.` Neighbour-trace sets are useful finite objects, but
one-sided local compatibility can contain globally unrealizable candidates.

**Does it apply to finite support?** `UNKNOWN.` Its finite word input does not
impose infinite zero tails.

**Does it require width two or greater?** `SOURCE.` The protocol tracks a
centre trace and an adjacent column, but does not assert temporal periodicity.

**Could it combine with centre periodicity?** `CONJECTURED.` Its compatibility
sets motivate a transducer only if global completion and zero-tail conditions
can be encoded faithfully.

**What precise lemma is still missing?** `UNKNOWN.` A height-independent
realizability state that rejects half-triangles lacking a two-sided
finite-support completion.

### Johan Kopra, 2021

**Citation:** `SOURCE.` Johan Kopra, “On the Trace Subshifts of Fractional
Multiplication Automata,” *Theoretical Computer Science* 851 (2021), 92--110,
<https://doi.org/10.1016/j.tcs.2020.11.010>;
<https://arxiv.org/abs/2005.05112>.

**Exact theorem/proposition:** `SOURCE.` Proposition 2.8 proves width-one trace
aperiodicity for configurations representing positive reals, including nonzero
finite configurations. Corollary 3.19 proves that the whole trace subshift is
not sofic; Theorem 3.21 strengthens this to nonsynchronizing.

**Hypotheses:** `SOURCE.` Fractional multiplication CA, not Rule 30.

**Conclusion:** `PROVED.` Rapid left expansivity does not imply that its trace
language has a finite-state presentation.

**Does it apply to finite support?** `PROVED.` Proposition 2.8 does, for the
different automaton.

**Does it require width two or greater?** `SOURCE.` Width one suffices for
fractional multiplication CA because their rapid-left-expansive width is one.

**Could it combine with centre periodicity?** `UNKNOWN.` Not for Rule 30.

**What precise lemma is still missing?** `UNKNOWN.` A Rule 30-specific
zero-tail mechanism beyond rapid left expansivity.

### Gajardo, Nesme, and Theyssier, 2019

**Citation:** `SOURCE.` Anahí Gajardo, Vincent Nesme, and Guillaume Theyssier,
“Pre-Expansivity in Cellular Automata,” arXiv:1603.07215v3 (2019),
<https://arxiv.org/abs/1603.07215>.

**Exact theorem/proposition:** `SOURCE.` The paper defines pre-expansivity as
positive expansivity restricted to asymptotic pairs, meaning pairs differing
at finitely many sites, and proves general propagation results including
directional sensitivity.

**Hypotheses:** `SOURCE.` Pairs of complete configurations with finite
disagreement; no prescribed single-column temporal period.

**Conclusion:** `SOURCE.` Difference fronts for finite perturbations have an
established dynamical framework.

**Does it apply to finite support?** `SOURCE.` Finite-support configurations
can form asymptotic pairs with zero, but Rule 30-specific pre-expansivity is
not established by the cited paper.

**Does it require width two or greater?** `SOURCE.` No fixed trace width.

**Could it combine with centre periodicity?** `UNKNOWN.` No theorem found
turns a permanently hidden centre disagreement into neighbour periodicity.

**What precise lemma is still missing?** `UNKNOWN.` A constrained Rule 30
disagreement-front theorem tied to periodic centre data and both zero tails.

## Answers to the bridge questions

1. `PROVED.` Jen proves that Rule 30 from a nonzero finite-support initial
   configuration has at most one eventually periodic column. She does not
   prove that every individual column, including the centre, is aperiodic.
2. `PROVED.` Kopra proves non-eventual-periodicity of every width-\(w\) trace
   for rapidly left expansive width-\(w\) CA on configurations with a leftmost
   nonzero symbol. Rule 30 has \(w=2\).
3. `PROVED.` The directly available Rule 30 contradiction requires width two.
4. `PROVED.` Jen assumes nonzero finite support. Kopra allows an eventual-zero
   left tail with an arbitrary right tail.
5. `PROVED.` Eventual periodicity of either adjacent pair suffices for
   contradiction, because Kopra's conclusion holds for every spatial
   position; Jen's “at most one” also excludes any two adjacent periodic
   columns.
6. `PROVED.` The pair needs merely some finite eventual period. It need not
   equal, divide, or be bounded by the centre period.
7. `OBSERVED.` No width-one-to-width-two lifting theorem was located. Kopra's
   Problem 3.10 explicitly identifies width one as open, while Rowland's
   propagation lemma begins only after the required predecessor columns are
   already periodic.
8. `OBSERVED.` Standard trace subshifts, sofic presentations, half-triangle
   compatibility sets, and de Bruijn/preimage graphs are known formulations.
   None of the inspected sources supplies a finite-state presentation of the
   Rule 30 finite-support lifting bridge. Kopra's 2021 nonsoficity result warns
   that expansivity alone does not imply finite-state trace dynamics.
9. `PROVED.` Fractional multiplication CA have width-one aperiodicity, whereas
   Kopra notes that Rule 90 is rapidly left expansive but the single seed
   produces an eventually periodic width-one column. Rapid left expansivity
   alone therefore cannot solve the Rule 30 centre problem.
10. `CONJECTURED.` Potentially useful Rule 30-specific ingredients are its
    nonlinear left-permutive inverse, quiescent zero background, deterministic
    moving support edges, and simultaneous left and right zero tails. No
    inspected source proves that these yield bounded memory or neighbour
    periodicity.

## Most precise missing bridge

`UNKNOWN.` Let \(x\) be a nonzero finite-support Rule 30 configuration and
suppose \(t\mapsto F^t(x)_0\) is eventually periodic. Prove that at least one
of \(t\mapsto F^t(x)_{-1}\) and \(t\mapsto F^t(x)_1\) is eventually periodic.

`PROVED.` This one-neighbour formulation is equivalent to producing an
eventually periodic adjacent width-two trace: two individually eventually
periodic binary sequences have a common eventual period given by the least
common multiple of valid periods.

