# Local neighbour-trace transducer

## Exact local projection

Let

\[
a_t=x_0(t),\qquad b_t=x_1(t),\qquad c_t=x_2(t).
\]

`PROVED.` The Rule 30 equation at column \(1\) is

\[
b_{t+1}=a_t\mathbin{\mathsf{xor}}(b_t\lor c_t).
\]

For fixed \(a_t,b_t,b_{t+1}\), some \(c_t\in\{0,1\}\) exists exactly under
the following transition rule:

| \(b_t\) | allowed \(b_{t+1}\) |
|---:|---|
| 0 | 0 or 1 |
| 1 | \(1-a_t\) only |

`PROVED.` If \(a\) has period \(p\), this relation is represented by a graph
with states \((t\bmod p,b_t)\), hence \(2p\) states. The edge relation is
exactly the table above.

`PROVED.` Once \(a_t,a_{t+1},b_t\) are fixed, the left neighbour is uniquely
reconstructed by

\[
x_{-1}(t)=a_{t+1}\mathbin{\mathsf{xor}}(a_t\lor b_t).
\]

The eight-case tests in `test_neighbour_transducer.py` and
`test_finite_support_search.py` verify both identities in the repository
orientation.

## What this graph does not encode

`PROVED.` The graph is one-step complete for the single update equation at
column \(1\): every edge has at least one bit \(c_t\) witnessing that
equation. It is also necessary for every genuine Rule 30 spacetime.

`UNKNOWN.` A path need not extend to an entire right half-plane satisfying all
Rule 30 equations. Choices of the successive \(c_t\) columns can create new
compatibility conditions. The graph therefore is not claimed sound and
complete for arbitrary spacetime traces.

`REFUTED.` The \(2p\)-state graph does not encode a fixed finite-support
initial row or either zero tail. The finite-prefix indistinguishability lemma
shows that finite trace data alone cannot add that missing global condition.

`REFUTED.` “Every infinite path in a finite graph is eventually periodic” is
false. A finite graph with a recurrent SCC containing an internal branch
supports non-eventually-periodic paths. Only deterministic functional graphs,
or a stronger no-branching cycle property on the admissible recurrent part,
force eventual periodicity.

## Complete SCC classification of the local graph

`PROVED.` If the prescribed periodic word \(a\) is identically zero, every
local neighbour path is eventually periodic. While \(b=0\), either successor
is allowed; after the first choice \(b=1\), the rule forces \(b=1\) forever.
Thus a path is \(0^\infty\), \(1^\infty\), or has a single switch from zero to
one (with the harmless phase coordinate advancing modulo \(p\)).

`PROVED.` If \(a\) contains at least one 1, the full \(2p\)-state graph is
strongly connected. From a state with \(b=0\), choosing successor zero can
advance to any desired phase, and choosing successor one reaches a state with
\(b=1\). From a state with \(b=1\), the bit remains one at zero phases and is
forced back to zero upon reaching a phase where \(a=1\). Hence every state
reaches every other state.

`PROVED.` In the nonzero case, every \(b=0\) state has two successors inside
that strongly connected component. Concatenating two distinct returning
walks according to any non-eventually-periodic binary choice sequence produces
a non-eventually-periodic path. Therefore the local graph supports such a
path if and only if \(a\) is nonzero.

`REFUTED.` The smallest local \(2p\)-state transducer cannot prove neighbour
periodicity for any nonzero periodic centre. A successful finite-state proof
must add boundary information that removes all recurrent branching.

## Exhaustive local enumeration

`OBSERVED.` `scripts/neighbour_transducer.py` enumerates every binary centre
word of lengths \(1,\ldots,8\), builds the \(2p\)-state graph, classifies its
SCCs, and counts locally admissible neighbour prefixes through four temporal
blocks. It separately records the word's least period, so words of period
dividing \(p\) are not mislabeled exact period \(p\).

`SOURCE.` Reproduction command:

```bash
python3 research/width2_lifting/scripts/neighbour_transducer.py \
  --max-period 8 \
  --prefix-blocks 4 \
  --source-commit SOURCE_COMMIT \
  --json research/width2_lifting/data/neighbour-transducer.json \
  --csv research/width2_lifting/data/neighbour-transducer.csv
```

`PROVED.` For the period-seven orbit, \(a=10\) and the right-neighbour word
\(b=1001\) follows a cycle in the local graph. The reconstruction formula
gives the left word \(1110\), agreeing with the independent ring checker.

`UNKNOWN.` The finite-state Target C remains open. The local graph identifies
the precise missing state: a persistent, globally sound witness tying all
prefixes to the same finite support boundaries.
