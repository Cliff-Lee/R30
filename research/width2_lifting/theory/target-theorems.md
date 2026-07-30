# Target theorem hierarchy

## Common definitions and reductions

`SOURCE.` Let \(F\) be Rule 30 in the repository orientation
\[
F(x)_i=x_{i-1}\oplus(x_i\lor x_{i+1}).
\]
For a finite interval \(I\subset\mathbb Z\), define
\[
\operatorname{Tr}_I(x)(t)=F^t(x)|_I,\qquad t\in\mathbb N.
\]

`SOURCE.` A sequence \(u\) is eventually \(p\)-periodic if there is
\(T\in\mathbb N\) such that \(u(t+p)=u(t)\) for all \(t\ge T\).
The adjective “exact” means that \(p\) is the least eventual period.

`PROVED.` Deleting an eventual-period transient is legitimate for the
finite-support problem: if \(x\) is nonzero and finite support, then so is
\(F^T(x)\). Rule 30 preserves finite support, and the cell immediately left
of the leftmost 1 becomes 1, so a nonzero finite-support state never evolves
to zero.

`PROVED.` If two individual columns have eventual periods \(p\) and \(r\),
their width-two pair has eventual period dividing
\(\operatorname{lcm}(p,r)\), after the larger transient.

`SOURCE.` Jen's Proposition 3 and Kopra's Corollary 3.7 imply:

> No nonzero finite-support Rule 30 configuration has an eventually periodic
> trace on any adjacent pair of columns.

`PROVED.` Therefore it is enough to derive eventual periodicity of one
neighbour of an assumed eventually periodic centre. The neighbour period
need not equal or be bounded in terms of the centre period for this
contradiction.

## Target A: strongest lifting theorem

`CONJECTURED.` For every nonzero finite-support \(x\in\{0,1\}^{\mathbb Z}\),
if \(\operatorname{Tr}_{\{0\}}(x)\) is eventually \(p\)-periodic for some
\(p\ge1\), then \(\operatorname{Tr}_{\{0,1\}}(x)\) is eventually periodic.

`SOURCE.` An equally useful left-handed variant replaces \(\{0,1\}\) by
\(\{-1,0\}\). A disjunction saying that at least one of the two adjacent pairs
is eventually periodic would also suffice.

**Known result that would complete the proof:** `PROVED.` Jen Proposition 3
or Kopra Corollary 3.7 immediately contradicts the conclusion.

**Already established implication:** `PROVED.` Eventual periodicity of the
right neighbour implies eventual periodicity of the pair by the lcm argument.

**Missing implication:** `UNKNOWN.` Centre eventual periodicity plus two
finite zero tails \(\Rightarrow\) right-neighbour eventual periodicity.

**Known counterexamples under weakened hypotheses:** `REFUTED.` Requiring the
neighbour to have the same period is false on the unrestricted full shift.
`UNKNOWN.` No unrestricted full-shift example currently recorded here has a
periodic centre and a genuinely non-eventually-periodic right neighbour.

**Period-seven relevance:** `PROVED.` The spatially period-seven example does
not refute Target A. It is not finite support, and its width-two trace is
itself period four.

**Can finite support rescue it?** `UNKNOWN.` This is precisely the proposed
zero-tail rigidity mechanism.

## Target B: bounded period multiplication

`CONJECTURED.` There is a function \(f:\mathbb Z_+\to\mathbb Z_+\),
independent of support width and transient, such that if a nonzero
finite-support centre trace is eventually \(p\)-periodic, then the adjacent
pair at \(\{0,1\}\) has least eventual period at most \(f(p)\).

**Known result that would complete the proof:** `PROVED.` Target B implies
Target A, after which Jen or Kopra gives the contradiction.

**Already established implication:** `PROVED.` If the neighbour has period
\(r\), the pair has a period at most \(\operatorname{lcm}(p,r)\).

**Missing implication:** `UNKNOWN.` A support-width-independent bound on the
neighbour period.

**Known counterexamples under weakened hypotheses:** `REFUTED.` The choice
\(f(p)=p\) fails for unrestricted full-shift configurations.

**Period-seven relevance:** `PROVED.` Any version extended to the full shift
would need \(f(2)\ge4\). The example does not exclude another finite \(f(2)\)
and does not constrain the finite-support-only function.

**Can finite support rescue it?** `UNKNOWN.` Two zero tails may eliminate
period-inflating cycles, but no proof is known.

## Target C: finite-state neighbour theorem

`CONJECTURED.` For each \(p\ge1\) and prescribed \(p\)-periodic centre word
\(A\), there is a finite state system, independent of support width, whose
infinite orbits are in sound and complete correspondence with
right-neighbour traces arising from genuine nonzero finite-support Rule 30
configurations with centre \(A^\infty\), and every such orbit is eventually
periodic.

`PROVED.` Merely presenting candidates as paths in a finite directed graph is
not enough. A finite graph can have nonperiodic infinite paths whenever a
reachable recurrent component permits branching between cycles.

`PROVED.` A deterministic finite functional graph does force every orbit to
be eventually periodic. More generally, a nondeterministic presentation must
separately prove that every admissible recurrent component permits only
eventually periodic label sequences.

**Known result that would complete the proof:** `PROVED.` Soundness,
completeness, support-width-independent finiteness, and the no-nonperiodic-path
property imply Target A.

**Already established implication:** `PROVED.` A genuine centre/right
width-two trace reconstructs the complete left half-plane by the Rule 30
inverse.

**Missing implication:** `UNKNOWN.` A bounded state that simultaneously
certifies the genuine initial row and both eventual-zero spatial tails.

**New obstruction:** `PROVED.` Every finite full-shift trace prefix has a
finite-support realization by light-cone truncation. Therefore a state based
only on a bounded temporal prefix cannot certify that all heights come from
the same finite-support row.

**Smallest local graph:** `PROVED.` The \(2p\)-state graph
\((t\bmod p,b_t)\) exactly represents the existence of the next right input
for the column-one update. For every nonzero centre word it has recurrent
internal branching and supports non-eventually-periodic paths. It is not
Target C.

**Known counterexamples under weakened hypotheses:** `REFUTED.` A state
containing only phase modulo \(p\) and a bounded temporal suffix cannot be
assumed sufficient; prior alternating-centre reconstruction has triangular
dependence on arbitrarily old active neighbour samples. `SOURCE.` Goles,
Guillon, and Rapaport explicitly note that a locally valid half-triangle may
fail to extend to a complete computation triangle.

**Period-seven relevance:** `PROVED.` It supplies a recurrent full-shift
cycle that any sound unrestricted state graph must contain. It does not show
that the finite-support subgraph has a nonperiodic path.

**Can finite support rescue it?** `UNKNOWN.` The zero tails must be encoded as
more than a finite-height boundary check unless a new compression lemma is
proved.

## Target D: direct extremal theorem

`CONJECTURED.` For every \(p\ge1\) and \(W\ge0\),
\[
M(p,W)<\infty,
\]
where \(M(p,W)\) is the supremum of inclusive horizons \(H\) for which some
nonzero \(x\) supported in \([-W,W]\) satisfies
\[
F^t(x)_0=F^{t+p}(x)_0\qquad(0\le t\le H).
\]

**Known result that would complete the proof:** `PROVED.` Target D directly
excludes an exact \(p\)-periodic centre from time zero at every finite support
width. Applying it to \(F^T(x)\) after a putative transient excludes eventual
periodicity.

**Already established implication:** `PROVED.` \(M(1,W)=W\) for all
\(W\ge0\). `PROVED (bounded computation).` Every value on
\(1\le p\le12,\ 1\le W\le20\) is finite and certificate-verified.

**Missing implication:** `UNKNOWN.` A proof for arbitrary \(p,W\), or a
general upper bound such as \(M(p,W)\le C_pW+D_p\).

**Known counterexamples under weakened hypotheses:** `REFUTED.` Without a
fixed support width, arbitrarily long finite prefixes do not by compactness
yield a finite-support infinite witness; support may escape to infinity.
Spatial rings always have periodic orbits and are a different model.

`PROVED.` More strongly, every finite prefix of the period-seven obstruction
is realized by a finite-support truncation whose support radius grows with the
horizon. Hence any proof of Target D must use its fixed \(W\), not merely the
existence of two zero tails.

**Period-seven relevance:** `PROVED.` None directly: rings are not included
in \(M(p,W)\).

**Can finite support rescue it?** `CONJECTURED.` Target D is a direct
formulation of that rescue.

## Target E: single-seed-only theorem

`CONJECTURED.` For the configuration \(\delta_0\) with a single 1 at the
origin, \(\operatorname{Tr}_{\{0\}}(\delta_0)\) is not eventually periodic.

**Known result that would complete the proof:** `SOURCE.` This is the Rule 30
centre-column problem itself; no additional theorem is required.

**Already established implication:** `PROVED.` Any of Target A or Target D
implies Target E. A single-seed-specific contradiction need not establish
either stronger target.

**Missing implication:** `UNKNOWN.` A property special to the orbit of
\(\delta_0\) that rules out all eventual periods.

**Known counterexamples under weakened hypotheses:** `SOURCE.` Rapid left
expansivity alone is insufficient: Kopra notes that rapidly left expansive
Rule 90 has an eventually periodic width-one column from the single seed.

**Period-seven relevance:** `PROVED.` It is a different initial
configuration class and does not refute Target E.

**Can finite support rescue it?** `SOURCE.` The single seed has the strongest
possible two-sided zero-tail condition, plus exact expanding support edges.
`UNKNOWN.` No inspected theorem converts those special features into centre
aperiodicity.

## Implication diagram

```text
Target B ─────► Target A ─────► Jen/Kopra contradiction
                   ▲
Target C ──────────┘

Target D ─────────────────────► no finite-support eventual period
  │
  └───────────────────────────► Target E

Target A ─────────────────────► Target E
```

`PROVED.` The arrows above are logical implications. No reverse arrow is
currently established.

## Current priority

`CONJECTURED.` The most economical bridge is weaker than Target A:

> If a nonzero finite-support Rule 30 configuration has an eventually periodic
> centre, then at least one adjacent neighbour column is eventually periodic.

`PROVED.` This weaker disjunctive statement is already sufficient by Jen.

`UNKNOWN.` The best candidate proof mechanism is a zero-tail boundary lemma
showing that persistent neighbour ambiguity forces a spatially periodic or
non-eventually-zero tail.
