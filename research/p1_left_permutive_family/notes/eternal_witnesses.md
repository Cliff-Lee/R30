# Eternal finite-support constant-trace witnesses

Status: `PROVED`.  Each entry below is an all-time symbolic proof.  Finite
replays are independent audits only.

Write `e_j` for the configuration with a single one at site `j`.  All sums in
Boolean algebra are over `F_2`.

## Rule 60: a constant-one additive source

- Rule: `f_60(a,b,c)=a+b`.
- Initial configuration: `e_0`.
- Centre trace: one for every `t>=0`.
- Proof: the half-line `i<0` is initially zero and remains zero because the
  rule ignores the right input.  Hence
  `x_0(t+1)=x_(-1)(t)+x_0(t)=x_0(t)=1`.
- Support: the actual hull is `[0,t]`; the interior is the Pascal pattern
  modulo two.  This is additive, neither stationary nor rigidly translating.
- Box consequence: `e_0` belongs to every `X_(ell,r)`, so
  `M_60(1,ell,r)=infinity` for every `ell,r`.

## Rule 90: symmetric additive cancellation

- Rule: `f_90(a,b,c)=a+c`.
- Initial configuration: `e_(-1)+e_1`.
- Centre trace: zero for every `t>=0`.
- Proof: Rule 90 commutes with reflection, so the symmetric initial row remains
  symmetric.  Its two neighbours at the origin agree at every time, and
  `x_0(t+1)=x_(-1)(t)+x_1(t)=0`.  The initial centre is zero.
- Support: the extreme occupied sites are `-1-t` and `1+t`.  The mechanism is
  additive cancellation, not stationarity or translation.
- Box consequence: `M_90(1,ell,r)=infinity` whenever `ell>=1` and `r>=1`.

## Rule 120: a translating singleton behind a zero shield

- Rule: `f_120(a,b,c)=a+bc`.
- Initial configuration: `e_1`.
- Centre trace: zero for every `t>=0`.
- Proof: if all sites `i<=0` vanish, then for each such site
  `f_120(0,0,c)=0`; this half-line is invariant.  More explicitly, a row with
  no adjacent ones satisfies `bc=0` at every site, so Rule 120 copies the left
  input.  Thus `F_120^t(e_1)=e_(1+t)`.
- Support: a singleton translating right at speed one.
- Box consequence: `M_120(1,ell,r)=infinity` whenever `r>=1`.

## Rule 150: a constant-one symmetric seed

- Rule: `f_150(a,b,c)=a+b+c`.
- Initial configuration: `e_0`.
- Centre trace: one for every `t>=0`.
- Proof: Rule 150 commutes with reflection, hence the two neighbours of the
  origin remain equal.  Therefore
  `x_0(t+1)=x_(-1)(t)+x_0(t)+x_1(t)=x_0(t)`.  Since `x_0(0)=1`, the trace is
  identically one.
- Support: the extreme sites are `-t` and `t`; the mechanism is additive
  cancellation around a persistent centre, not a stationary configuration.
- Box consequence: `e_0` lies in every box, so
  `M_150(1,ell,r)=infinity` for every `ell,r`.

## Rule 180: a nonlinear one-sided zero shield

- Rule: `f_180(a,b,c)=a+b+bc=a+b(1+c)`.
- Initial configuration: `e_1`.
- Centre trace: zero for every `t>=0`.
- Proof: `f_180(0,0,c)=0` for both `c`, so an initially zero half-line
  `i<=0` remains zero.  The witness is behind this invariant shield.  More
  precisely, direct local substitution gives
  `F_180(e_j)=e_j+e_(j+1)` and
  `F_180(e_j+e_(j+1))=e_(j+2)`.
- Support: at even time `t` it is the singleton `e_(t+1)`; at odd time it is
  `e_t+e_(t+1)`.  This is a nonlinear two-phase translating pattern, not a
  one-step rigid translate.
- Box consequence: `M_180(1,ell,r)=infinity` whenever `r>=1`.

## Rule 210: Rule 90 on a parity subspace

- Rule: `f_210(a,b,c)=a+c+bc`.
- Initial configuration: `e_(-1)+e_1`.
- Centre trace: zero for every `t>=0`.
- Proof: initially every occupied site has odd parity.  If a row is supported
  on one parity class, it has no adjacent occupied sites, so `bc=0` at every
  update site.  Rule 210 then equals Rule 90 on that row, and the next row is
  supported on the opposite parity class.  Induction shows that the complete
  Rule 210 orbit is the Rule 90 orbit of the same symmetric pair.  The Rule 90
  symmetry argument therefore makes the centre zero for all time.
- Support: extremes `-1-t` and `1+t`; a nonlinear rule restricted to an
  additive parity subdynamics.
- Box consequence: `M_210(1,ell,r)=infinity` whenever `ell>=1` and `r>=1`.

## Rule 240: a projection shift

- Rule: `f_240(a,b,c)=a`.
- Initial configuration: `e_1`.
- Centre trace: zero for every `t>=0`.
- Proof: `F_240(x)_i=x_(i-1)`, so
  `F_240^t(e_1)=e_(1+t)` directly.
- Support: a singleton translating right at speed one.
- Box consequence: `M_240(1,ell,r)=infinity` whenever `r>=1`.

## Scope

These witnesses prove the displayed infinite regions but do not by themselves
classify the remaining boundary boxes.  They also prove that Rule 30 is the
only member of the eight-rule family whose time-zero period-one horizon is
finite in every box.  The stronger classification of **every** eventually
constant finite-support trace requires the separate time-shift bridge and
constant-fibre analysis.
