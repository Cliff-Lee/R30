# Right-half completion and its limits

## Completion lemma

**PROVED (infinite horizon).** Let \(c=(c_t)_{t\ge0}\) be any binary temporal
word and prescribe any initial right half \(u_i=x_i^0\), \(i\ge1\).  There is
a unique Rule 30 spacetime on \(\mathbb Z\times\mathbb N\) with centre trace
\(c\) and initial right half \(u\).

Proof.  First evolve sites \(i\ge1\) forward, using the prescribed \(c_t\) as
the left boundary at site zero.  This uniquely constructs the right-half
spacetime.  Define

\[
x_{-1}^t=c_{t+1}\oplus(c_t\lor x_1^t)
\]

and, recursively for \(i\le0\),

\[
x_{i-1}^t=x_i^{t+1}\oplus(x_i^t\lor x_{i+1}^t).
\]

Each equation is the exact Rule 30 inverse in its left input, so every local
forward equation holds.  The time-zero row is a bi-infinite configuration;
determinism of Rule 30 makes the constructed spacetime its unique forward
orbit.  Left permutivity also makes every reconstructed column unique.
\(\square\)

This changes the role of “right-half extendability.”  It imposes no
restriction on the initial right half.  The central object is the
deterministic completion map

\[
\Phi_c:\{0,1\}^{\mathbb N_{\ge1}}\longrightarrow
       \{0,1\}^{\mathbb N_{\ge1}},\qquad
(x_i^0)_{i\ge1}\mapsto(x_{-j}^0)_{j\ge1}.
\]

The open issue is the zero-run structure of the image of \(\Phi_c\) for an
alternating \(c\).

## Exact finite-column representation

For temporal columns \(L,C\), a successor \(R\) exists exactly when

\[
C_t=1\Longrightarrow C_{t+1}=1-L_t
\]

for every relevant \(t\).  At a zero of \(C\), \(R_t=C_{t+1}\oplus L_t\) is
forced; at a one of \(C\), \(R_t\) is free.  This is a nearest-neighbor
finite-state constraint for one spatial extension.

For finite height \(T\), pair states \((L,C)\) and legal edges
\((L,C)\to(C,R)\) give an exact finite graph.  A state has an infinite
rightward extension at that fixed height iff it reaches a directed cycle.
An infinite-time right half exists iff compatible rectangles exist for
every \(T\), by finite branching and König's lemma.

**LIMITATION.** The state set has size exponential in \(T\).  No
height-independent quotient has been proved exact.  Projection of all
rightward columns is the substantive operation; the one-column constraint
must not be substituted for it.

## Genuine zero-run obstructions

The completion lemma promotes the following finite-factor checks to genuine
infinite-line configurations.

**PROVED (explicit factor).** For phase `01`, a right initial half with its
only 1 at site
\(+18\) reconstructs

\[
x_{-1418}^0\,x_{-1419}^0\cdots x_{-1433}^0\,x_{-1434}^0
=1\,0^{15}\,1.
\]

**PROVED (explicit factor).** For phase `10`, right-half ones at

\[
\{16,28,42,43,56,79,80\}
\]

reconstruct

\[
x_{-803}^0\,x_{-804}^0\cdots x_{-820}^0\,x_{-821}^0
=1\,0^{17}\,1.
\]

The script `experiments/reconstructed_left_word.py --counterexamples`
reconstructs the complete covering triangles and checks every local
equation.  The test suite also checks literal Rule 30 evolution independently
on all small right halves.

These examples prove that any universal maximum zero-run length, if one
exists, is at least 17.  Equivalently, they refute every proposed maximum
strictly below 17.  They do not prove unbounded zero runs.  The computed
factors do not determine whether either reconstructed tail is eventually
zero.  The original infinite-tail question remains open.
