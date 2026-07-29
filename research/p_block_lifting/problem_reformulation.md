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
