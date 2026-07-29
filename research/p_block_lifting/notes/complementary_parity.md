# Selected and complementary reconstructed parities

Let \(z_j=x_{-j}^0\), \(j\geq1\).  For phase `01` write the active temporal
samples as \(a_m=x_1^{2m}\), and for phase `10` write
\(b_m=x_1^{2m+1}\).

## Exact triangular inverse

**PROVED.** At every finite length the selected-parity maps

\[
(a_0,\ldots,a_M)\longmapsto(z_1,z_3,\ldots,z_{2M+1})
\]

and

\[
(b_0,\ldots,b_M)\longmapsto(z_2,z_4,\ldots,z_{2M+2})
\]

have the form

\[
y_m=q_m\mathbin{\mathsf{xor}}P_m(q_0,\ldots,q_{m-1}).
\]

Their inverse is therefore the exact recursion

\[
q_m=y_m\mathbin{\mathsf{xor}}
P_m(q_0,\ldots,q_{m-1}),
\]

where earlier \(q_i\) have already been recovered.  This proves bijectivity
for every finite truncation.  It does not claim that arbitrary infinite
selected and complementary words can be chosen independently.

For orientation, direct ANF reduction begins as follows.

Phase `01`:
\[
a_0=1+y_0,\qquad a_1=1+y_1,\qquad
a_2=1+y_0+y_0y_1+y_2.
\]

Phase `10`:
\[
b_0=y_0,\qquad b_1=y_1,\qquad
b_2=y_0+y_1+y_2.
\]

All arithmetic in these displays is over \(\mathbb F_2\).  These finite
formulas are examples of the proved recursive inverse, not evidence for an
unstated closed-form degree law.

## What the complementary parity does

**PROVED.** At finite index \(m\), the complementary reconstructed bit is a
Boolean function of the selected prefix available by that point.  In phase
`01`, \(z_{2m+2}\) depends only on selected outputs through \(z_{2m+1}\);
in phase `10`, \(z_{2m+1}\) depends only on selected outputs through
\(z_{2m}\) (with the initial boundary bit handled separately).

This follows by substituting the triangular inverse into the exact
left-column reconstruction recurrence.  It gives a causal sequential
description, but its raw prefix length grows.  No height-independent
finite-state quotient follows.

The first complementary formulas illustrate the nonlinear obstruction.  If
\(y_m\) denotes the selected output, phase `01` begins

\[
z_2=1+y_0,\qquad z_4=(1+y_0)(1+y_1),
\]

whereas phase `10` begins

\[
z_1=1,\qquad z_3=1+y_0,\qquad z_5=1+y_0.
\]

## Exact phase-shift relation

For any completed phase-`01` initial row, let \(z'_j\) be the reconstructed
left word after one Rule 30 step.  Then the new centre phase is `10` and

\[
z'_j
=z_{j+1}\mathbin{\mathsf{xor}}(z_j\mathbin{\mathsf{or}}z_{j-1}),
\qquad z_0=0.
\]

For a phase-`10` row the same identity holds with \(z_0=1\), and the new
phase is `01`.  This is simply the literal spatial local rule, but it
provides an exact relation between the two completion maps after the
right-half input is advanced one time step.

**OPEN.** No exact finite-memory law for the complementary parity, no
eventual-zero criterion, and no scale-two recursion proving or disproving
finite support has been obtained.
