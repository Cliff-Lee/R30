# The \(p=2\) lifting problem

**Status: CONJECTURED.** This directory does not prove the desired lifting
statement or a new Rule 30 theorem.

## Conventions

A configuration is \(x=(x_i)_{i\in\mathbb Z}\in\{0,1\}^{\mathbb Z}\).
Throughout this directory Rule 30 has the repository orientation

\[
  F(x)_i=f(x_{i-1},x_i,x_{i+1}),\qquad
  f(a,b,c)=a\oplus(b\lor c).
\]

Write \(x_i^t=F^t(x)_i\).  The centre trace is
\(c_t=x_0^t\), the right-neighbour trace is \(r_t=x_1^t\), and the blocked
column is

\[
  B_i(k)=(x_i^{2k},x_i^{2k+1}).
\]

An initial row has an eventually-zero left tail (is left asymptotic to zero)
if \(x_i=0\) for all sufficiently negative \(i\).  Finite support is stronger:
\(\{i:x_i=1\}\) is finite.

The exact \(p=2\) centre condition is

\[
  x_0^t=x_0^{t+2}\quad(t\ge0).
\]

After deleting a preperiod, a nonconstant binary trace satisfying this
condition is either \(0101\ldots\) or \(1010\ldots\).  Thus the symbolic stage
fixes \(B_0(k)=01\) or \(B_0(k)=10\) for every \(k\).  Constant traces belong
to the already separate \(p=1\) analysis and are not silently folded into the
alternating case.

## Desired lifting route

**SOURCE.** Kopra's rapidly-left-expansive theorem excludes an eventually
periodic *width-two spatial trace* for Rule 30 started from an eventually-zero
left tail.

**CONJECTURED.** A useful \(p=2\) lifting lemma would turn an eventually
period-two centre trace into enough periodic information in an adjacent
spatial column to create such a forbidden width-two trace.

Equivalently, put \(y=F^2(x)\) and

\[
  d_i^t=F^t(x)_i\oplus F^t(y)_i
       =x_i^t\oplus x_i^{t+2}.
\]

The centre hypothesis is \(d_0^t=0\) for all \(t\).  One possible lifting
claim would force \(d_1^t\) (or another adjacent defect) eventually to vanish
under an appropriate orbit and left-boundary hypothesis.

**REFUTED.** The implication \(d_0^t=0\) for all \(t\Rightarrow d_1^t=0\)
eventually is false for unrestricted spacetime diagrams.  The script
`experiments/check_lifting_candidates.py` finds a period-four Rule 30 orbit
on a seven-site ring whose centre alternates while its right neighbour is not
period two.  Any viable lemma must use a genuine infinite-line boundary or
orbit hypothesis, not only the local equation \(d_0=0\).

## Exact bounded question used here

For an inclusive time horizon \(T\) and an entry distance \(e\), the bounded
SAT query fixes

\[
  x_0^t=\begin{cases}t\bmod2,&01,\\1-(t\bmod2),&10,\end{cases}
  \quad 0\le t\le T,
\]

and fixes the initial cells

\[
  x_j^0=0\qquad(-T\le j\le-e).
\]

Cells \(-e+1,\ldots,-1\) and all cells on the right side of the dependency
cone remain free.  This is an exact finite-cone question.  It is not the
unbounded assertion that an eventually-zero left tail is impossible.

## What would constitute progress

- **PROVED:** the reconstruction and defect identities in this directory,
  because they follow from Boolean algebra and all finite truth-table cases
  are checked independently.
- **OBSERVED:** finite graph, SAT, SCC, and finite-ring search outputs.
- **CONJECTURED:** any extrapolation from the depth-200 reach calculation.
- **REFUTED:** a candidate implication accompanied by a literal counterexample.

The central open task is to identify a boundary-sensitive invariant that
survives the branching reconstruction to the left and converts one periodic
column into a forbidden width-two periodic trace.

## Current bounded frontier

**PROVED (exact finite CNFs).** At inclusive horizon \(T=200\), both phase
conventions are UNSAT at entry distance \(e=50\).  CaDiCaL 3.0.0 emitted
DRAT proofs for the six-prime-implicate encoding, and `drat-trim`
independently verified both.

**OBSERVED.** At the same horizon, short runs at
\(e=75,100,125,150,175,190\) remain UNKNOWN where sampled.  Both phases are
SAT at \(e=200\); their saved assignments pass every CNF clause and an
independent literal Rule 30 replay.  Monotonicity therefore gives only

\[
  e_{\min}(200)\in[51,200].
\]

The interval is deliberately not narrowed through UNKNOWN points.

**OBSERVED (lower-depth pattern).** Exact minimum SAT entries are

\[
\begin{array}{c|rrrr}
T&20&40&60&80\\ \hline
01&16&35&52&71\\
10&16&33&52&67
\end{array}
\]

The corresponding maximum permitted zero-interval lengths
\(T-e_{\min}+1\) are \(5,6,9,10\) for `01` and \(5,8,9,14\) for `10`.
This suggests studying the reconstructed far-left boundary word as the
structural object.  It is not evidence for a limiting slope or an infinite
tail theorem.

## Completion-map reformulation

**PROVED.** Fix any centre word \(c_t\) and any initial right half.  Evolving
the right half with \(c\) as boundary and then applying the left inverse
recursively produces a unique genuine bi-infinite Rule 30 orbit.  Therefore
the alternating-centre problem can be reformulated as the image problem for
the completion map

\[
\Phi_c:\{0,1\}^{\mathbb N_{\ge1}}\to\{0,1\}^{\mathbb N_{\ge1}}.
\]

The original eventual-zero question asks whether an alternating \(c\) can
make \(\Phi_c(u)\) eventually zero for some right half \(u\).

More precisely, the finite-support question asks for an eventually-zero
right input \(u\) whose image \(\Phi_c(u)\) is eventually zero.  Advancing
one time step transfers phase `01` to `10` and conversely while preserving
finite support, so existence is phase-independent.

**PROVED subclass obstruction.** No initial configuration supported on the
nonnegative half-line can have an eternal alternating centre.  For phase
`10` the first update already fails; for phase `01` the first required
update forces \(x_1^0=1\), after which the second update fails.  See
`notes/completion_map_finite_support.md`.

**PROVED structure.** For a finite configuration with rightmost 1 at \(N\),
the moving-edge variables \(y_j^t=x_{N+t-j}^t\) obey
\[
y_j^{t+1}=y_j^t\oplus(y_{j-1}^t\lor y_{j-2}^t).
\]
Every fixed prefix through \(y_J\) is purely periodic with period dividing
\(2^J\), while the centre samples the growing index \(J=N+t\).  When
\(N\geq0\) (automatic in phase `10`), this gives an exact triangular
construction of the missing initial left half, but not an eventual-zero
criterion.

**CONJECTURED/OPEN.** The image of \(\Phi_c\) might have a uniform zero-run
bound or a finite-state forbidden-factor description.

**PROVED obstruction.** Any such maximum is at least 17: an exact completed
phase-`10` configuration contains a flanked \(0^{17}\) factor.  This does not
show that zero runs are unbounded and does not settle eventual zero tails.
