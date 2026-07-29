# Kopra width-two audit

Primary source: Johan Kopra, *Rapid left expansivity, a commonality between
Wolfram's Rule 30 and powers of \(p/q\)*, TCS 946 (2023), local copy
`../papers/kopra_2023_rle_tcs.pdf`.

## Where width two enters

**SOURCE.** On p. 4, an \((m,n)\) left-permutive CA is shown left expansive
with dimensions \((0,1,m+n)\).  Rule 30 has \(m=n=1\), so this construction
has

\[
  (h,d,w)=(0,1,2).
\]

The reconstruction cell is obtained from a rectangle containing two adjacent
spatial cells and the next-time output.  In repository notation the inverse is

\[
  x_{i-1}^t=x_i^{t+1}\oplus(x_i^t\lor x_{i+1}^t).
\]

Both columns \(i\) and \(i+1\) occur.  There is no width-one version of this
local inverse.

**SOURCE.** Lemma 3.2 on p. 5 says that an eventually \(p\)-periodic
width-\(w\) trace propagates one cell left.  Theorem 3.5 then combines that
propagation with left spreading.  Corollary 3.7 on p. 6 specializes the
result to a width-two trace for left-permutive, left-spreading elementary CA.

## Independent Rule 30 specialization

**PROVED.** If the two adjacent traces \(x_i^t,x_{i+1}^t\) have a common
eventual period \(p\) after time \(c\), the inverse formula shows immediately
that \(x_{i-1}^t\) has the same eventual period after \(c\).  Iteration gives
the same conclusion for every column to the left.

For a nonzero initial row with an eventually-zero left tail, choose a far-left
column that is zero for times \(0,\ldots,c+p-1\); finite propagation permits
this.  Its eventual periodicity then makes it zero for all time.  But the
Rule 30 table contains \(f(0,0,1)=1\), and the other cells strictly to the
left of the leftmost 1 are zero.  Hence the leftmost 1 moves one step left at
every time.  It eventually reaches the chosen column, a contradiction.

This is exactly a width-two argument.

## Why width one does not upgrade

**PROVED (logical audit).** If only \(x_i^t\) is eventually period two, the
inverse formula still contains the unconstrained trace \(x_{i+1}^t\).
Consequently Lemma 3.2 cannot be invoked: its input rectangle is not known
periodic.  A width-one trace is therefore not silently promotable to the
width-two trace in Corollary 3.7.

**SOURCE.** Kopra's Problem 3.10 and the paragraph following it explicitly
contrast the open width-one Rule 30 question with the width-two result.
Kopra also notes that rapidly left expansive Rule 90 can have a single
eventually periodic column, ruling out a class-wide width-one conclusion.

## Test with \(y=F^2x\)

Put \(G=F^2\).  The identity \(G^t(x)_0=x_0^{2t}\) selects only the even
subsequence of the Rule 30 centre trace.  Even if the full centre alternates,
this gives a fixed width-one \(G\)-trace.  It gives neither:

1. the adjacent Rule 30 spatial column \(x_1^t\), nor
2. a width-two \(G\)-trace.

**PROVED (range calculation).** \(G\) has radius two.  Its extreme-left input
is still permutive, but the generic left-expansive rectangle obtained from
left permutivity now has spatial width four, not one.  Thus passing to \(F^2\)
makes the generic width requirement larger.

**CONJECTURED.** A special Rule 30 identity might reduce that width under the
orbit constraint \(F^2(x)_0=x_0\).  No such reduction is proved here.

## Conclusion

Kopra supplies the contradiction once a width-two periodic spatial trace has
been obtained.  The unsolved step is precisely the lift from one alternating
centre column to enough adjacent periodic data.  None of Kopra's stated
lemmas performs that lift.
