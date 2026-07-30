# Direct bound for the positive fallback

## Statement

Let \(x\ne0\) have actual leftmost occupied coordinate \(L\), with
\(\operatorname{supp}(x)\subseteq[-W,W]\).  Let

\[
d_i(t)=F^t(x)_i\oplus F^{t+p}(x)_i.
\]

Assume \(d_0(H)=0\).

> `PROVED.` If the time-\(H\) defect layer has no negative defect, then
> \[
> H\leq L-p-1\leq W-p-1.
> \]

In particular, the selector's positive fallback is already confined to a
finite horizon.  It is not necessary to prove charged-label injectivity for
that branch in order to prove finiteness of \(M(p,W)\).

## Proof

Rule 30 sends the leftmost occupied cell one coordinate left at every step.
Indeed, if a row has leftmost one at \(j\), the neighbourhood at \(j-1\) is
`001`, whose output is one, while every coordinate further left has
neighbourhood `000`.  Induction gives leftmost coordinates

\[
L-t\quad\text{in }F^t(x),\qquad
L-t-p\quad\text{in }F^{t+p}(x).
\]

At

\[
j=L-H-p,
\]

the later row has value one.  The earlier row is zero there because its
leftmost occupied coordinate is \(L-H=j+p>j\).  Hence \(d_j(H)=1\).

If there is no negative defect, then \(j\geq0\).  Centre agreement excludes
\(j=0\), so \(j\geq1\).  Therefore

\[
L-H-p\geq1,
\]

which rearranges to \(H\leq L-p-1\).  Finally \(L\leq W\).

## Edge cases

* If \(W-p-1<0\), positive fallback is impossible at every admissible
  \(H\geq0\).
* The support need not touch \(-W\) or \(W\); the sharper bound uses the
  actual \(L\).
* Only agreement at time \(H\), not the whole interval \(0,\ldots,H\), is
  used.
* The nonzero hypothesis is essential to define \(L\).

## Consequence for the closure audit

`PROVED.` Any unbounded sequence of admissible horizons at fixed \(p,W\)
eventually lies in the preferred negative-target branch.  The asymmetric
positive `100` collision form remains part of the literal selector theorem,
but it is irrelevant to the weakest sufficient horizon theorem.
