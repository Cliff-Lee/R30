# Catalogue of quiescent binary left-permutive elementary rules

Status: truth-table and elementary dynamical statements below are `PROVED`; box-by-box formulas not yet stated are `PENDING`.

## Convention and independent derivation

For a Wolfram elementary rule, the neighbourhood `(a,b,c)` has index
`4a+2b+c`, and the bit of weight `2^(4a+2b+c)` is `f(a,b,c)`.  Equivalently,
the displayed Wolfram word is

```text
f(111) f(110) f(101) f(100) f(011) f(010) f(001) f(000).
```

Left permutivity is equivalent, over `F_2`, to

```text
f(a,b,c) = a + g(b,c).
```

Quiescent zero requires `g(0,0)=0`.  The three remaining bits of `g` are
free, so there are exactly `2^3=8` rules.  Evaluating the Wolfram integer from
these bits gives, independently of the expected list,

```text
30, 60, 90, 120, 150, 180, 210, 240.
```

Thus the list in the campaign prompt is correct.

Throughout this note `+` is XOR and multiplication is Boolean multiplication.

## Truth tables and algebraic normal forms

The `g` word is ordered as `g(00)g(01)g(10)g(11)`.

| Rule | Wolfram output word | `g` word | `g(b,c)` | Algebraic normal form `f(a,b,c)` | Type |
|---:|:---:|:---:|---|---|---|
| 30 | `00011110` | `0111` | `b+c+bc` (`b OR c`) | `a+b+c+bc` | nonlinear; depends on all inputs |
| 60 | `00111100` | `0011` | `b` | `a+b` | additive; centre-permutive; ignores `c` |
| 90 | `01011010` | `0101` | `c` | `a+c` | additive; bipermutive; ignores `b` |
| 120 | `01111000` | `0001` | `bc` | `a+bc` | nonlinear; product-gated dependence on `b,c` |
| 150 | `10010110` | `0110` | `b+c` | `a+b+c` | additive; centre-permutive and bipermutive |
| 180 | `10110100` | `0010` | `b+bc=b(1+c)` | `a+b+bc` | nonlinear; right input is gated by `b` |
| 210 | `11010010` | `0100` | `c+bc=c(1+b)` | `a+c+bc` | nonlinear; centre input gates `c` |
| 240 | `11110000` | `0000` | `0` | `a` | additive, degenerate projection; right shift |

All additive rules are affine as well.  There is no affine-but-nonadditive rule
in this zero-quiescent family: a nonzero affine constant would violate
`f(0,0,0)=0`.

For reference, the full table is:

| Rule | 111 | 110 | 101 | 100 | 011 | 010 | 001 | 000 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 30  | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 |
| 60  | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 0 |
| 90  | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| 120 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 0 |
| 150 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 |
| 180 | 1 | 0 | 1 | 1 | 0 | 1 | 0 | 0 |
| 210 | 1 | 1 | 0 | 1 | 0 | 0 | 1 | 0 |
| 240 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |

## Permutivity, quiescent states, and symmetries

- Every row is left-permutive by construction.
- The right-permutive (hence bipermutive) rows are 90 and 150.
- The centre-permutive rows are 60 and 150.
- Zero is quiescent for every row.  One is also quiescent precisely for Rules
  150, 180, 210, and 240.

Let `R^rev` be left-right reflection,
`f^rev(a,b,c)=f(c,b,a)`.  Let `255-R` be output complementation.  State
conjugacy by the bit flip is

```text
f^C(a,b,c) = 1 + f(1+a,1+b,1+c).
```

These are distinct operations.  Direct truth-table evaluation gives:

| Rule | Reflection | Output complement | State conjugate |
|---:|---:|---:|---:|
| 30  | 86  | 225 | 135 |
| 60  | 102 | 195 | 195 |
| 90  | 90  | 165 | 165 |
| 120 | 106 | 135 | 225 |
| 150 | 150 | 105 | 150 |
| 180 | 166 | 75  | 210 |
| 210 | 154 | 45  | 180 |
| 240 | 170 | 15  | 240 |

Consequently reflection fixes Rules 90 and 150 but usually leaves the
left-permutive orientation.  Within the eight-rule zero-quiescent family,
state conjugacy swaps 180 with 210 and fixes 150 and 240; the other conjugates
have a different quiescent-state convention.

## Universal reconstruction and edge dynamics

If `y=F(x)`, left permutivity gives the pointwise inverse recurrence

```text
x_(i-1) = y_i + g(x_i,x_(i+1)).
```

This reconstruction is universal in the family.  The special simplification
of iterated zero and one fibres in the baseline Rule 30 proof is not.

Let a nonzero finite configuration have leftmost and rightmost occupied sites
`L` and `R`.

1. At site `R+1`, the neighbourhood is `100`, whose output is always one.
   Nothing farther right can be born in one step.  Hence the right edge is
   exactly `R+t` at time `t` for every rule.
2. At site `L-1`, the neighbourhood is `001`, whose output is `g(0,1)`.
   Thus Rules 30, 90, 150, and 210 expand their left edge exactly one cell per
   step.  Rules 60, 120, 180, and 240 do not create a cell immediately to the
   left of the current support.
3. For the latter four rules, the entire half-line `i<=0` remains zero if it
   is initially zero: `g(0,c)=0` for both `c`.  Therefore information strictly
   to the right of the origin is invisible to the centre trace.

Item 3 is a precise one-sided zero-shielding property.  Calling it simply
“zero spreading” would obscure its orientation, so later structural statements
should name the invariant half-line explicitly.

## Finite stationary and one-step rigid translating patterns

There is no nonzero finite stationary configuration for any of the eight
rules: the universal right-edge identity would move `R` to `R+1`.

Use `T(x)_i=x_(i-1)` for translation one site to the right.  If a nonzero
finite configuration travels rigidly in one step, the right-edge identity
forces `F(x)=T(x)`.  This equality is equivalent to

```text
g(x_i,x_(i+1))=0 for every i.
```

Checking the four possible adjacent pairs gives the complete classification
of one-step rigid translations by (+1):

- Rule 120: exactly the nonzero finite configurations with no adjacent ones
  travel right at speed one.
- Rule 240: every nonzero finite configuration travels right at speed one.
- Rules 30, 60, 90, 150, 180, and 210: no nonzero finite one-step rigid
  translator exists.

This is not a classification of temporally periodic translating patterns.
In particular, the Rule 180 singleton returns to its shape after two steps
translated two cells right.

For Rules 30, 90, 150, and 210, the padded left-boundary pair `01` already
violates the condition.  For Rule 60 any occupied centre violates it, and for
Rule 180 the padded right-boundary pair `10` violates it.  These arguments are
unbounded proofs, not bounded searches.

## Immediate period-one mechanisms

The following statements use the baseline convention that configurations are
nonzero and supported *within* `[-ell,r]`.

| Rule | Proven constant-trace mechanism | Immediate consequence |
|---:|---|---|
| 30 | The preserved baseline theorem gives a finite exact `M_1(ell,r)` in every box. | No nonzero finite-support eventually constant centre trace. |
| 60 | If all sites left of the origin vanish, then `x_0(t+1)=x_(-1)(t)+x_0(t)=x_0(t)`. In particular, the singleton at the origin has trace identically one. | `M_1(ell,r)=infinity` for every `ell,r`. |
| 90 | The seed with ones at `-1` and `1` is reflection-symmetric with zero centre. Additivity preserves symmetry and the two neighbours cancel at the centre. | `M_1(ell,r)=infinity` whenever `ell,r>=1`. |
| 120 | Any nonzero configuration supported in `[1,r]` is hidden; in particular, a single one there translates right. | `M_1(ell,r)=infinity` whenever `r>=1`. |
| 150 | Reflection symmetry is preserved and the centre update is `left+centre+right`; for the singleton at the origin the neighbours cancel and the centre stays one. | `M_1(ell,r)=infinity` for every `ell,r`. |
| 180 | Any nonzero configuration supported in `[1,r]` is hidden behind the invariant zero half-line. | `M_1(ell,r)=infinity` whenever `r>=1`. |
| 210 | Starting from ones at `-1` and `1`, every occupied site has one parity. Hence no adjacent pair `11` occurs, the nonlinear term `bc` vanishes, and the orbit is exactly the Rule 90 orbit with zero centre. | `M_1(ell,r)=infinity` whenever `ell,r>=1`. |
| 240 | `F=T`; any nonzero configuration strictly right of the origin has identically zero centre trace. | `M_1(ell,r)=infinity` whenever `r>=1`. |

These mechanisms already prove that Rule 30 is the **unique** member of the
eight-rule family for which `M_1(ell,r)` is finite for every asymmetric box.
They do not yet give the finite values in the remaining boundary boxes; that
is the next exact computational and algebraic task.

## Structural indications, not yet a theorem

Two truth-table filters separate Rule 30 from the displayed counterexamples:

- `g(0,1)=1` excludes the invariant-zero-half-line mechanism but still leaves
  Rules 90, 150, and 210.
- Among those four rules, Rule 30 alone has `g(1,1)=1`; equivalently, a right
  neighbour equal to one forces `g(b,1)=1` independently of the centre.

This makes the implication

```text
g(0,1)=g(1,1)=1  =>  finite period-one horizon in every box
```

an exact characterization *within these eight truth tables*, because its only
member is Rule 30 and the Rule 30 theorem is already proved.  At present this
is a finite-family characterization, not yet a satisfactory structural
subclass theorem.  Its boundary-dynamical meaning and any extension beyond
elementary binary rules remain `PENDING`.

### Correction found by the first bounded run

The initial catalogue draft recorded only Rule 60's strictly-right hidden
configurations.  The first `0<=ell,r<=4` run returned a censored singleton in
box `(0,0)`, and inspection gave the stronger invariant above: the singleton
has constant-one trace for all time.  The table and certified-witness code now
use this proof.  No finite window was promoted to infinity.

## Audit provenance

The family enumeration, truth tables, and three transformations were evaluated
independently from the Wolfram bit convention.  They will be cross-checked
again by the generic experiment framework and its algebraic-normal-form
implementation in Phase 4.
