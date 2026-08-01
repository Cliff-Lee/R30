# Rule 120 constant-one fibre lemma

Status: `PROVED`.  The finite ordered-pair orbit is independently checked by
a literal triangular reconstruction.

## Literal recurrence

For Rule 120,

```text
f_120(a,b,c)=a + bc
```

over `F_2`.  With `u_(t,j)=F^t(x)_j`, left permutivity gives

```text
u_(t,j-1)=u_(t+1,j)+u_(t,j)u_(t,j+1).            (1)
```

Assume the centre column is constant one and the initial right tail is zero:

```text
C_0(t)=1  for t>=0,             x_j=0  for j>=1.
```

The proved Rule 120 boundary-column theorem gives

```text
C_1=(01101)^infinity.
```

Regard a period-five column as a function on the **labelled** phases
`t mod 5`; rotations are not identified.  If `sigma C(t)=C(t+1)`, (1) becomes

```text
C_(j-1)=sigma C_j + C_j C_(j+1),                 (2)
```

where the product is pointwise.  Hence the phase-labelled ordered pair evolves
deterministically as

```text
(C_j,C_(j+1)) -> (sigma C_j+C_j C_(j+1), C_j).  (3)
```

## Exact ordered reconstruction orbit

Starting from `(C_0,C_1)=(11111,01101)`, with bits written in phases
`0,1,2,3,4`, (3) gives:

| distance `k` | `C_(-k)` | right column |
|---:|:---:|:---:|
| 0 | `11111` | `01101` |
| 1 | `10010` | `11111` |
| 2 | `10111` | `10010` |
| 3 | `11101` | `10111` |
| 4 | `01110` | `11101` |
| 5 | `10000` | `01110` |
| 6 | `00001` | `10000` |
| 7 | `00010` | `00001` |
| 8 | `00100` | `00010` |
| 9 | `01000` | `00100` |
| 10 | `10000` | `01000` |
| 11 | `00001` | `10000` |

The phase-labelled pair at distance 11 is the pair at distance 6.  The ten
earlier pairs are distinct, so this is the first repeat.  Determinism of (3)
proves a five-cycle for every subsequent reconstructed column.  In particular,

```text
C_(-(k+5))=C_(-k)  for every k>=5.
```

The equality at `k=5` is displayed directly; the repeated ordered pair proves
the induction from `k=6` onward.

## Initial left fibre

Taking phase zero in the table gives the uniquely forced initial row:

```text
x_(-k)=1,  k=0,1,2,3;
x_(-4)=0;
x_(-k)=1 iff k=0 mod 5,  k>=5.                  (4)
```

Thus the left fibre is eventually spatially periodic with least tail period
five.  It has infinitely many occupied sites, including every coordinate
`-5m`, `m>=1`; it is not left-zero-tailed.  Since the reconstruction is unique,
there is no exceptional finite fibre.

## Necessary-and-sufficient finite-support statement

**Lemma (Rule 120 constant-one fibre).**  There is a unique Rule 120 spacetime
with initial right tail zero, centre column `C_0(t)=1` for every `t>=0`, and
the induced column `C_1=(01101)^infinity`.  Its left columns are exactly those
in the displayed ordered orbit, and its initial left half is (4).  Such a
spacetime arises from a finite-support initial configuration if and only if
the tail in (4) is eventually zero.  It is not; consequently no finite-support
configuration with zero initial right tail has an identically one Rule 120
centre trace.

Necessity is the repeated application of the invertible equation (1).
Sufficiency follows because (2) makes every local Rule 120 equation hold, and
the right half is the unique forward solution with boundary `C_0=1` and zero
initial data.  Reading phase zero therefore supplies an initial configuration
whose forward spacetime is precisely the constructed array.

## Independent audit

`experiments/rule120_fibre.py` implements the phase-labelled ordered-pair map.
Its first repeat is at step 11, returning to step 6, so the state period is
five.  A second implementation builds a finite right-half cone and applies
the literal cellwise inverse (1), without periodic wraparound.  It agrees with
the column orbit through distance 40 and with (4) through distance 80.

Those finite checks audit the table and indexing.  The unbounded conclusion is
the deterministic repeated-pair argument.
