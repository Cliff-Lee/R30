# Finite support and the moving right edge

Epistemic labels in this note are literal.  In particular, finite searches
are not used to settle eventual behavior.

## Phase transfer

**PROVED.** If a finite-support configuration has exact alternating centre
trace `01`, its image after one Rule 30 step has exact alternating centre
trace `10`, and conversely.  Rule 30 maps finite support to finite support.
It also maps an eventually-zero left or right tail to an eventually-zero
tail.

Thus existence of a finite-support alternating-centre configuration is
phase-independent.  This does not assert that Rule 30 is reversible: only
the forward image of a hypothetical example is used.

## A one-sided-support obstruction

**PROVED.** No configuration whose initial support is contained in
\(\{0,1,2,\ldots\}\) has an eternal exact alternating centre trace.

Write the Rule 30 rule as

\[
f(l,m,r)=l\mathbin{\mathsf{xor}}(m\mathbin{\mathsf{or}}r).
\]

For phase `10`, \(x_0^0=1\) and \(x_{-1}^0=0\), hence
\[
x_0^1=f(0,1,x_1^0)=1,
\]
contrary to the required next centre value zero.

For phase `01`, the required value \(x_0^1=1\) forces \(x_1^0=1\).  The
zero negative half gives \(x_{-1}^1=f(0,0,0)=0\).  Therefore
\[
x_0^2=f(0,1,x_1^1)=1,
\]
contrary to the required value zero.

The contradiction is independent of all more distant right-hand cells.
A standalone literal truth-table test exhausts the irrelevant nearby bits.

**Consequence.** Any finite-support alternating-centre example, if one
exists, must initially contain a 1 strictly to the left of the centre.
This is a genuine infinite-horizon obstruction for a substantial subclass,
but it does not settle two-sided finite support.

## Exact moving-right-edge recurrence

Assume a nonzero finite initial configuration has rightmost 1 at \(N\).
Define

\[
y_j^t=x_{N+t-j}^t,\qquad j\geq 0,
\]
and put \(y_{-1}^t=y_{-2}^t=0\).

**PROVED.** The rightmost 1 at time \(t\) is exactly at \(N+t\), and

\[
y_j^{t+1}
 =y_j^t\mathbin{\mathsf{xor}}
   (y_{j-1}^t\mathbin{\mathsf{or}}y_{j-2}^t).
\]

Indeed the cell immediately to the right of the rightmost 1 receives
\(f(1,0,0)=1\), while no still farther cell can become nonzero.  Substitution
of the moving coordinates into the local rule gives the recurrence.

### Fixed-prefix periodicity

**PROVED.** For every \(J\), the finite vector
\((y_0^t,\ldots,y_J^t)\) is purely periodic from time zero with period
dividing \(2^J\).

Proof is by induction.  The assertion is immediate for \(J=0\), since
\(y_0^t=1\).  Suppose the lower prefix has a period \(P\) dividing
\(2^{J-1}\).  During each block of \(P\) steps the recurrence toggles
\(y_J\) by the same fixed parity.  It therefore returns after either \(P\)
or \(2P\) steps.  The whole prefix consequently has period dividing
\(2^J\).

This does **not** make the centre trace periodic by a fixed bound: at time
\(t\), the centre is the moving coordinate \(y_{N+t}^t\), whose index grows
with \(t\).

**SOURCE CONNECTION.** Rowland's one-sided shearing of Rule 30 likewise
turns the rule into a one-sided permutive recurrence and propagates periods
across fixed columns; see `rowland_periodicity_propagation.md`.  The moving
coordinates and the explicit \(2^J\) prefix bound here are a direct local
specialization useful for this completion problem, not a claim that the
general periodicity mechanism is new.  Rowland's result also does not
control the growing diagonal \(j=N+t\).

### Triangular generation of the missing left half

Assume here that \(N\geq0\), as is automatic for phase `10` because the
centre is initially 1.  (A hypothetical phase-`01` finite-support example
can first be advanced to phase `10`.)  For fixed \(j\), induction in time gives

\[
y_j^t=y_j^0\mathbin{\mathsf{xor}}
H_{j,t}(y_0^0,\ldots,y_{j-1}^0)
\]

for a Boolean function \(H_{j,t}\).  Hence, once
\(y_0^0,\ldots,y_{N+t-1}^0\) are known, prescribing
\(c_t=y_{N+t}^t\) uniquely determines \(y_{N+t}^0=x_{-t}^0\).

**PROVED.** Under \(N\geq0\), this is an exact triangular moving-edge
formulation of the completion map for finite right support.  The standalone implementation in
`experiments/moving_right_edge.py` checks the recurrence directly from the
literal truth table and exhausts small triangular instances.

## Current finite-support status

**OPEN.** Does any two-sided finite-support configuration have eternal exact
centre trace `01` or `10`?

Equivalently, for either alternating phase, does some eventually-zero right
input have an eventually-zero image under the completion map?  No such
example and no impossibility proof is currently known.
