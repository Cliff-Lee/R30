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

Alternating centre/right temporal data extend through one additional spatial
column exactly when the active sample word \(a\) or \(b\) avoids `11`.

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

## CONJECTURED

### Uniform zero-run bound for the completion map

For an alternating centre, the image left word under the completion map
\(\Phi_c\) may have a universal finite maximum zero-run length.

Status: no proof and no exact uniform finite-state quotient.  Genuine
infinite-line examples contain a run of length 17, so any such maximum is at
least 17.  Finite-depth SAT boundaries and solver behavior do not support an
infinite conclusion.

Strongest falsification range: exact completed configurations generated from
simple periodic and finite-support right halves, including the saved
17-zero factor.  These searches are not exhaustive over right halves.

### Height-independent finite-state quotient

The completion map might admit a finite-state representation that tracks
zero runs without retaining the full temporal columns.

Status: OPEN/CONJECTURED.  Exact finite-height pair graphs grow
exponentially, and the triangular frontier has unbounded raw input
dependency.  Neither fact disproves a sequential finite-state quotient.

## REFUTED

### Reconstruction alone bounds zero runs

False.  The triangular frontier allows an arbitrary word on one parity of
the reconstructed left half.  Long zero factors occur before imposing any
right-half origin.

### One-column right compatibility bounds zero runs

False.  The exact golden-mean filter still admits active words whose
reconstructed left factors contain long zero runs.  Thus extending through
site \(+2\) is not a substitute for a complete right half.

### A small universal maximum

Every proposed maximum below 17 is false.  A genuine phase-`10` completed
configuration has a flanked \(0^{17}\) factor.  The exact right support and
factor coordinates are recorded in
`counterexamples/reconstructed_zero_runs.json`.

### Period-two centre forces an eventually period-two neighbor

False without a left-tail hypothesis.  The smallest known example in this
stage is the verified seven-site period-four ring orbit already recorded in
`notes/defect_equations.tex`.

## OPEN

- Is the zero-run length in the image of \(\Phi_c\) uniformly bounded?
- Can \(\Phi_c\) produce arbitrarily long zero runs?
- Can any completed alternating-centre configuration have an
  eventually-zero left tail?
- Is there an exact height-independent sofic/transducer presentation of the
  relevant factor language?
- Can the complementary parity constraints in the triangular frontier be
  expressed by a synchronization or forbidden-block lemma?
