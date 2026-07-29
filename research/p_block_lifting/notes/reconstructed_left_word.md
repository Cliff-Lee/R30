# Reconstructed initial left word

## Exact column recurrence

Let

\[
 A_j(t)=x_{-j}^t,\qquad A_0=c,\qquad A_{-1}=r,
\]

and put \(z_j=A_j(0)=x_{-j}^0\).  Left permutivity gives

\[
\boxed{
A_j(t)=A_{j-1}(t+1)\oplus
       \bigl(A_{j-1}(t)\lor A_{j-2}(t)\bigr).}
\tag{R}
\]

In algebraic normal form,

\[
A_j(t)=A_{j-1}(t+1)\oplus A_{j-1}(t)\oplus A_{j-2}(t)
       \oplus A_{j-1}(t)A_{j-2}(t).
\]

**PROVED.** This is the Rule 30 left inverse.  The tests check its truth
table, exhaust finite assignments, and compare the reconstructed row with a
separately implemented literal Rule 30 evolution.

For two-time blocks

\[
 U_j(k)=A_j(2k),\qquad V_j(k)=A_j(2k+1),
\]

the recurrence is exactly

\[
\begin{aligned}
U_j(k)&=V_{j-1}(k)\oplus
        \bigl(U_{j-1}(k)\lor U_{j-2}(k)\bigr),\\
V_j(k)&=U_{j-1}(k+1)\oplus
        \bigl(V_{j-1}(k)\lor V_{j-2}(k)\bigr).
\end{aligned}
\tag{B}
\]

## Parity erasure and exact dependency frontier

For phase `01`, put \(a_k=r_{2k}\).  The first inverse column is

\[
U_1(k)=\neg a_k,\qquad V_1(k)=1.
\]

Thus all subsequent reconstructed columns are independent of every odd
sample \(r_{2k+1}\).

For phase `10`, put \(b_k=r_{2k+1}\).  Then

\[
U_1(k)=1,\qquad V_1(k)=\neg b_k,
\]

so every even sample \(r_{2k}\) is erased.

**PROVED.** More precisely,

\[
\begin{aligned}
z_j^{01}&\text{ depends only on }
 a_0,\ldots,a_{\lfloor(j-1)/2\rfloor},\\
z_j^{10}&\text{ depends only on }
 b_0,\ldots,b_{\lfloor(j-2)/2\rfloor}.
\end{aligned}
\]

At the dependency frontier,

\[
\begin{aligned}
z_{2m+1}^{01}
 &=a_m\oplus G_m(a_0,\ldots,a_{m-1}),\\
z_{2m+2}^{10}
 &=b_m\oplus H_m(b_0,\ldots,b_{m-1}).
\end{aligned}
\tag{F}
\]

Proof: \(A_j(t)\) can depend only on right-trace times at most \(t+j-1\).
The newest time \(t+j-1\) occurs only through the shifted term
\(A_{j-1}(t+1)\); both unshifted terms stop one time earlier.  Induction
therefore gives a unique uncancelled linear occurrence of the newest active
sample.  Parity erasure gives the displayed active indices.

**PROVED.** Consequently the finite maps

\[
(a_0,\ldots,a_M)\mapsto(z_1,z_3,\ldots,z_{2M+1})
\]

and

\[
(b_0,\ldots,b_M)\mapsto(z_2,z_4,\ldots,z_{2M+2})
\]

are triangular Boolean bijections.  This is independently checked through
five active samples.  It proves that reconstruction alone places no
restriction on the indicated parity of the left word.  It does not rule out
a finite-state sequential transducer, and it says nothing by itself about
which traces arise from a right half.

## One-column right-extension filter

Solving \(y=f(L,C,R)\) for the right input gives

\[
\begin{cases}
R=L\oplus y,&C=0,\\
y=\neg L\text{ and }R\text{ is free},&C=1.
\end{cases}
\tag{E}
\]

For either alternating phase, an active word \(q=a\) or \(q=b\) admits
**some** choice of inactive temporal samples and **some** spatial column
\(+2\) exactly when \(q\) avoids `11`.  Hence this existential one-column
extension problem is the two-state golden-mean shift.

**PROVED.** The implication follows twice around each two-time block.
Conversely, when `11` is absent, choose each inactive sample forced after or
before an active 1; over `00` the unused choice is free.  Equation (E) then
defines column \(+2\).  Exhaustive tests check active words through length
eight.

**OPEN AS A BOUNDED-RUN METHOD.** The golden-mean constraint permits finite
long reconstructed zero runs, but no unbounded family has been proved.
Full right-half compatibility, rather than one additional column, is
indispensable for the original completion-map question.

The existential quantifier is essential.  For phase `01`, the fully
prescribed pair \(c=0101\), \(r=1000\) has active projection `10`, which
avoids `11`, but has no successor column: \(r_0=1\) would require
\(r_1=\neg c_0=1\).

## Interpretation

The recurrence (R) is an exact infinite-state transducer on pairs of temporal
columns.  Its finite-height quotients are finite but grow exponentially with
height.  No sound uniform finite-state quotient for arbitrary infinite
temporal columns has been found.  Treating a finite-height quotient as a
fixed automaton would be an invalid promotion from bounded to infinite time.
