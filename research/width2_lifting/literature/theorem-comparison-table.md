# Theorem comparison table

`SOURCE.` “Period” in this table includes a finite transient whenever the
source uses eventual periodicity.

| source and exact result | configuration class | trace width | period conclusion | finite support? | contribution to the bridge | missing hypothesis or step |
|---|---|---:|---|---|---|---|
| `SOURCE` Jen (1990), Proposition 3 | nonzero compact support on \(\mathbb Z\) | effectively 2: at most one periodic column | any finite periods; two columns need not share a stated period | yes | `PROVED` an eventually periodic neighbour would contradict the theorem | `UNKNOWN` why centre periodicity forces a neighbour periodic |
| `SOURCE` Kopra (2023), Lemma 3.2 | arbitrary full configurations | fixed RLE width \(w\) | propagates the same \(p\) one cell left | yes, but broader | `PROVED` propagates an already-periodic block | `UNKNOWN` how to enlarge width one to \(w\) |
| `SOURCE` Kopra (2023), Theorem 3.5 and Corollary 3.7 | nonzero eventual-zero left tail, arbitrary right tail | \(w=2\) for Rule 30 | excludes every finite eventual period | yes, but broader | `PROVED` final contradiction once an adjacent pair is periodic | `UNKNOWN` lifting step |
| `SOURCE` Wolfram (1986), Sections 3 and 7 | unrestricted full shift | 2 | no periodicity theorem; exact left reconstruction | local identity applies | `PROVED` explains why width two is structurally decisive | `UNKNOWN` how zero tails restrict the free neighbour |
| `SOURCE` Rowland (2006), Lemma 2 | rightful rows for a sheared right-bijective rule | \(d\) predecessor columns; \(d=2\) in its Rule 30 presentation | next period divides \(\operatorname{lcm}(1,\ldots,k)\operatorname{lcm}(p_i)\) | yes | `PROVED` explicit period multiplication after a pair exists | `UNKNOWN` construction of first pair |
| `SOURCE` Cervelle--Formenti--Guillon (2007), Definitions 1--2 and Theorems 3--8 | all configurations of a full shift | 1 or grouped/polytrace | language realization, not orbit periodicity | not specifically | `OBSERVED` supplies trace/sofic vocabulary | `UNKNOWN` finite-support restricted language need not be a sofic subshift |
| `SOURCE` Cervelle--Formenti--Guillon (2010), Definition 4.1 and Section 4 | full trace subshifts or partial CA | symbolic trace alphabets | common finite prefixes may be ignored | not specifically | `OBSERVED` formalizes ultimate traceability | `UNKNOWN` no individual Rule 30 lifting result |
| `SOURCE` Goles--Guillon--Rapaport (2011), Propositions 6--7 | finite computation triangles | centre plus candidate neighbour | finite-word compatibility only | no infinite tail | `OBSERVED` half-triangle neighbour sets resemble transducer states | `PROVED` local half-triangles may fail global extension |
| `SOURCE` Kopra (2021), Proposition 2.8 | fractional multiplication CA; positive-real configurations | 1 | excludes eventual periodicity | includes finite nonzero | `OBSERVED` analogous target succeeds for another RLE family | `UNKNOWN` arithmetic invariant has no Rule 30 analogue |
| `SOURCE` Kopra (2021), Corollary 3.19 / Theorem 3.21 | full trace subshift of fractional multiplication CA | 1 | not sofic and not synchronizing | not a finite-support restriction | `REFUTED` the general heuristic “expansive trace dynamics are finite state” | `UNKNOWN` Rule 30 zero tails might define a smaller finite-state relation |
| `SOURCE` Gajardo--Nesme--Theyssier (2019), pre-expansivity framework | asymptotic pairs differing finitely | observation window, not fixed here | separation/directional sensitivity | relevant to finite differences | `OBSERVED` formal language for persistent disagreements | `UNKNOWN` no Rule 30 periodic-centre propagation lemma |

## Domain separation

| domain | what the inspected theorems say | lifting status |
|---|---|---|
| spatially periodic rings | `SOURCE` finite state forces temporal periodicity; no Jen/Kopra zero-tail contradiction applies | `REFUTED` same-period lifting by the seven-site example |
| unrestricted bi-infinite full shift | `SOURCE` any one temporal word can occur under Rule 30; periodic spatial examples exist | `REFUTED` same-period lifting; `PROVED` the known example still has an eventually periodic pair |
| one-sided/eventual-zero left tail | `SOURCE` Kopra excludes eventually periodic width-two traces | `UNKNOWN` from width one |
| two-sided finite support | `SOURCE` Jen excludes two periodic columns; Kopra also applies | `UNKNOWN` from width one |
| single seed | `SOURCE` special case of finite support; centre problem explicitly open in Kopra Problem 3.10 | `UNKNOWN` |

## Period requirements

`PROVED.` If the centre has eventual period \(p\) and a neighbour has eventual
period \(r\), the adjacent pair has eventual period
\(\operatorname{lcm}(p,r)\), after the larger transient.

`PROVED.` Consequently the desired contradiction needs neither same-period
lifting nor a bound \(r\le f(p)\). Mere finiteness of one neighbour's eventual
period is enough.

`REFUTED.` Any statement that the neighbour must retain the centre's least
period is false on the unrestricted full shift: the seven-site example maps
least period \(2\) to least period \(4\).

`UNKNOWN.` No inspected source bounds neighbour period as a function of centre
period under finite support.

