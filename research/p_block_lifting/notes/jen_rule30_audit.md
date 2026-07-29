# Jen / Rule 30 audit

## Source limitation and exact attributed statement

**SOURCE-LIMITED.** The local ScienceDirect HTML is not the text of Erica
Jen's 1990 article.  Kopra (2023), Corollary 3.7, explicitly labels the
following width-two statement as Jen's Proposition 3:

> For a left-permutive, left-spreading elementary cellular automaton and a
> nonzero configuration with an eventually-zero left tail, no adjacent
> width-two trace is eventually periodic.

The derivation below is independent and uses only the Rule 30 table.

## Rule 90 power-of-two identity

Let \(R\) be Rule 90,

\[
  R(x)_i=x_{i-1}\oplus x_{i+1}.
\]

Represent a configuration formally by \(X(z)=\sum_i x_i z^i\).  One Rule 90
step multiplies by \(z+z^{-1}\) over \(\mathbb F_2\).  In characteristic two,
the Frobenius identity gives

\[
  (z+z^{-1})^{2^n}=z^{2^n}+z^{-2^n}.
\]

Therefore

\[
  R^{2^n}(x)_i=x_{i-2^n}\oplus x_{i+2^n}.
\]

**PROVED.** The identity follows by induction from
\((A+B)^2=A^2+B^2\) over \(\mathbb F_2\).  It is also the \(t=2^n\)
specialization of the additive-polynomial formalism in
Martin--Odlyzko--Wolfram (1984), §§2–3.

**REFUTED AS A RULE 30 METHOD.** Rule 30 contains the nonlinear term
\(x_ix_{i+1}\) in algebraic normal form:

\[
  f(a,b,c)=a\oplus b\oplus c\oplus bc.
\]

Hence no Frobenius cancellation justifies transferring the Rule 90 identity
to Rule 30.

## Table-based width-two proof for Rule 30

The Rule 30 table is

| \(abc\) | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| \(f(a,b,c)\) | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 0 |

For each fixed \(b,c\), changing \(a\) changes the output.  Reading the same
eight rows backward gives the exact inverse

\[
  a=f(a,b,c)\oplus(b\lor c).
\]

Now suppose the adjacent columns \(i,i+1\) are both eventually periodic.
Taking a common period \(p\) and common preperiod \(c\), the inverse

\[
  x_{i-1}^t=x_i^{t+1}\oplus(x_i^t\lor x_{i+1}^t)
\]

shows that column \(i-1\) is eventually \(p\)-periodic after \(c\).  Repeating
the argument propagates periodicity arbitrarily far left.

If the initial row is nonzero and has an eventually-zero left tail, its
leftmost 1 moves left exactly one site per step: the cell immediately to its
left sees \(001\mapsto1\), while cells farther left see \(000\mapsto0\).
Choose a sufficiently far-left column that is zero throughout the finite
window \(0,\ldots,c+p-1\).  Its propagated period makes it zero forever, but
the moving left edge must eventually make it 1.  Contradiction.

**PROVED.** No two adjacent columns can both be eventually periodic.

## The “at most one, not none” distinction

The proved statement says that within any adjacent pair, at most one column
can be eventually periodic.  It does **not** prove that every individual
column is aperiodic.  It also does not, without an additional propagation
lemma, exclude two nonadjacent periodic columns.  This directory therefore
does not paraphrase Jen/Kopra as “no periodic columns.”

For the \(p=2\) project, an alternating centre remains compatible with the
width-two result unless an adjacent column can also be proved eventually
periodic.
