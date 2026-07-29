# Theorem candidates and adversarial status

## PROVED

### Arbitrary-boundary completion lemma

For every infinite binary centre word \(c_t\) and every initial right half
\((x_i^0)_{i\ge1}\), there is a unique bi-infinite Rule 30 spacetime with
that centre trace and right initial half.

Proof sketch: evolve the right half using \(c_t\) as its boundary, then apply
the exact left inverse recursively to columns \(0,-1,-2,\ldots\).  Every
local equation holds, and Rule 30 determinism identifies the result with the
orbit of its time-zero row.

Computational dependency: none.  Exhaustive small-patch and literal
simulator checks are independent audits only.

### Parity-erasure reconstruction lemma

With centre phase `01`, the reconstructed left half depends on the
right-neighbor trace only through \(a_k=x_1^{2k}\).  With phase `10`, it
depends only through \(b_k=x_1^{2k+1}\).

Proof sketch: the first inverse column is respectively
\((U_1,V_1)=(\neg a,1)\) or \((1,\neg b)\); the exact block recurrence then
contains no erased sample.

Computational dependency: none; exhaustive parity replacement is tested
through depth nine.

### Triangular frontier lemma

For every \(M\),

\[
(a_0,\ldots,a_M)\mapsto(z_1,z_3,\ldots,z_{2M+1})
\]

in phase `01`, and

\[
(b_0,\ldots,b_M)\mapsto(z_2,z_4,\ldots,z_{2M+2})
\]

in phase `10`, are Boolean bijections.

Proof sketch: causal induction shows that the newest active variable occurs
exactly once, linearly, through the shifted term of the reconstruction
recurrence; all unshifted terms involve earlier samples.  The maps are
therefore triangular with diagonal one.

Computational dependency: none; all maps through five samples are enumerated
as an audit.

### One-column golden-mean lemma

An active sample word \(a\) or \(b\) admits **some** assignment of the
inactive temporal samples and **some** successor spatial column exactly when
it avoids `11`.

Proof sketch: solve Rule 30 for its right input.  When the middle input is
zero the right input is forced; when it is one, compatibility fixes the next
middle value and leaves the right input free.  Two successive phase
constraints give \(q_k=1\Rightarrow q_{k+1}=0\), and this condition is also
sufficient.

Computational dependency: none; active words through length eight are
exhaustively checked.

### Lower bound on any universal zero-run maximum

If a universal maximum zero-run length exists for alternating-centre
completed configurations, it is at least 17.

Proof sketch: apply the completion lemma to the phase-`10` initial right
support \(\{16,28,42,43,56,79,80\}\).  Exact reconstruction gives the
flanked factor \(1\,0^{17}\,1\) at left distances 803 through 821.

Computational dependency: the finite factor is obtained by deterministic
reconstruction.  The covering left triangle and boundary-driven right
triangle are exhaustively audited equation by equation, and their output
hashes are saved in `counterexamples/reconstructed_zero_runs.json`.

### Phase transfer for finite support

Rule 30 advances an exact `01` centre trace to `10` and an exact `10` trace
to `01`.  It preserves finite support.  Hence existence of a finite-support
configuration with eternal exact alternating centre is phase-independent.

Computational dependency: none.

### Nonnegative-half-line obstruction

No configuration initially supported in \(\{0,1,2,\ldots\}\) has an eternal
exact alternating centre trace.

Proof sketch: in phase `10`, \(f(0,1,r)=1\), contradicting the required
second centre bit.  In phase `01`, the first required 1 forces \(x_1^0=1\);
the negative half remains zero at site \(-1\) for that step, so the next
centre output is forced to 1 instead of 0.

Computational dependency: none; a standalone literal-table exhaustion is
an audit only.

### Moving-right-edge recurrence and fixed-prefix periods

For finite nonzero support with rightmost initial 1 at \(N\), put
\(y_j^t=x_{N+t-j}^t\).  Then the rightmost 1 is at \(N+t\),
\[
y_j^{t+1}=y_j^t\oplus(y_{j-1}^t\lor y_{j-2}^t),
\]
and each prefix \(y_0,\ldots,y_J\) is purely periodic with period dividing
\(2^J\).

If \(N\geq0\), prescribing the centre successively determines the new
initial bits \(y_{N+t}^0=x_{-t}^0\) triangularly.  This restriction is
automatic in phase `10`; phase transfer reduces a hypothetical phase-`01`
finite-support example to that case.

Proof sketch and exact indexing are in
`notes/completion_map_finite_support.md`.

Computational dependency: none; exhaustive small-frame tests are audits.

### Moving-edge support and fixed-edge periodicity

For a finite moving-frame seed with outer support index \(M_t\),
\(M_{t+1}=M_t+2\).  At fixed distance \(k\) behind that edge,
\[
e_k^{t+1}=e_{k-2}^t\oplus(e_{k-1}^t\lor e_k^t),
\]
and every sequence \(t\mapsto e_k^t\) is eventually periodic with a
power-of-two period.

Proof sketch: the cell two indices beyond the edge is forced by the previous
edge bit.  For fixed \(k\), induct on lower edge offsets.  Over a common
dyadic period of \(e_{k-1},e_{k-2}\), either an occurrence of
\(e_{k-1}=1\) resets \(e_k\) independently of its old value, or the
period-map is \(e_k\mapsto e_k\oplus C\).

Computational dependency: none.

### Exact generating-polynomial identity

For finite moving-frame rows,
\[
Y_{t+1}=(1+X+X^2)Y_t+X^2A_t,\qquad
A_t=\sum_i y_i^ty_{i+1}^tX^i
\]
over \(\mathbb F_2\).

Proof sketch: substitute \(a\lor b=a+b+ab\) into the literal moving-frame
recurrence and collect shifts.

Computational dependency: none.

## OPEN

### Uniform zero-run bound for the completion map

It is unknown whether the image left word under the alternating completion
map \(\Phi_c\) has a universal finite maximum zero-run length.  Genuine
infinite-line examples contain a run of length 17, so any such maximum is at
least 17.  Finite-depth SAT boundaries and solver behavior do not support an
infinite conclusion.

Strongest falsification range: exact completed configurations generated from
simple periodic and finite-support right halves, including the saved
17-zero factor.  These searches are not exhaustive over right halves.

### Height-independent finite-state quotient

It is unknown whether the completion map admits a finite-state
representation that tracks zero runs without retaining the full temporal
columns.  Exact finite-height pair graphs grow
exponentially, and the triangular frontier has unbounded raw input
dependency.  Neither fact disproves a sequential finite-state quotient.

### Does reconstruction alone uniformly bound zero runs?

The triangular frontier allows an arbitrary word on one parity of the
reconstructed left half, and finite long zero factors occur before imposing
any right-half origin.  Neither observation proves an unbounded family of
contiguous zero runs.  The universal boundedness question remains open.

### Does existential one-column compatibility uniformly bound zero runs?

The exact golden-mean filter admits active words whose reconstructed left
factors contain finite long zero runs.  No unbounded family is proved, so
universal boundedness remains open.  In any case, extending through site
\(+2\) is not a substitute for a complete right half.

- Is the zero-run length in the image of \(\Phi_c\) uniformly bounded?
- Can \(\Phi_c\) produce arbitrarily long zero runs?
- Can any completed alternating-centre configuration have an
  eventually-zero left tail?
- Is there an exact height-independent sofic/transducer presentation of the
  relevant factor language?
- Can the complementary parity constraints in the triangular frontier be
  expressed by a synchronization or forbidden-block lemma?
- Does there exist an eventually-zero right input whose completion-map
  image is eventually zero?
- Equivalently, does a two-sided finite-support Rule 30 configuration with
  eternal exact alternating centre exist?
- Can the infinite vanishing conditions in the triangular reconstruction be
  controlled directly along the slope-one bulk diagonal?

## REFUTED

### A small universal maximum

Every proposed maximum below 17 is false.  A genuine phase-`10` completed
configuration has a flanked \(0^{17}\) factor.  The exact right support and
factor coordinates are recorded in
`counterexamples/reconstructed_zero_runs.json`.

### Period-two centre forces an eventually period-two neighbor

False without a left-tail hypothesis.  The smallest known example in this
stage is the verified seven-site period-four ring orbit already recorded in
`notes/defect_equations.tex`.

### Short alternating prefix forces eternal alternation

False: the singleton initial configuration at site \(-1\) has centre prefix
`0101010` and fails at time 7.

### A long terminal zero suffix proves reconstruction termination

False.  Exact phase-`10` reconstructions have zero suffixes of lengths
4, 13, and 16 followed immediately by another reconstructed 1.  See
`counterexamples/apparent_termination_failures.json`.

### Total parity and naive dyadic linearization

Total parity is not invariant, adjacency-free data need not remain in a
linear regime, and the exact polynomial evolution contains the nonlinear
adjacent-pair term \(X^2A_t\).
