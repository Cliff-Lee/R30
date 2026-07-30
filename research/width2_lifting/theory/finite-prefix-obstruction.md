# Finite-prefix indistinguishability

## The light-cone truncation lemma

`PROVED.` Let \(F\) be any one-dimensional cellular automaton of radius
\(r\), let \(S\subset\mathbb Z\) be finite, and let \(H\geq0\). The spacetime
cells

\[
\{(t,i):0\leq t\leq H,\ i\in S\}
\]

depend only on the initial cells in

\[
[\min S-rH,\max S+rH].
\]

Consequently, if an arbitrary bi-infinite initial configuration is replaced
by zero outside that finite interval, all columns in \(S\) agree through time
\(H\).

`PROVED.` The proof is induction on time. At time \(t\), a cell at \(i\)
depends only on initial sites in \([i-rt,i+rt]\). The union of those intervals
over \(i\in S\) and \(0\leq t\leq H\) is contained in the interval displayed
above. Truncation does not change any input in this dependency cone.

## Trace-language consequence

`PROVED.` For every fixed finite set of columns and every fixed finite
horizon, the temporal trace words realized by arbitrary bi-infinite
configurations are exactly the trace words realized by finite-support
configurations with two zero tails.

`PROVED.` One inclusion is immediate because finite-support configurations
are bi-infinite configurations. The reverse inclusion is the truncation lemma.

`PROVED.` In particular, finite-support configurations are dense in the full
shift in the product topology, but the set of finite-support configurations
is not closed. A sequence of finite-support truncations can converge to a
spatially periodic configuration that is not finite support.

## Application to the period-seven obstruction

`PROVED.` Start from the spatially period-seven row `1111101` and observe
columns \(-1,0,1\) through time \(H\). Truncate that periodic row to
\([-1-H,1+H]\) and set every other initial site to zero. The resulting
finite-support orbit has exactly the same three trace prefixes through time
\(H\).

`OBSERVED.` The standalone checker
`scripts/finite_prefix_density.py` verifies this at
\(H\in\{4,8,16,32,64\}\). Its tests check every spatial ring state of sizes
one through five at horizon four against an independently evolved
finite-support truncation.

`SOURCE.` Reproduction command:

```bash
python3 research/width2_lifting/scripts/finite_prefix_density.py \
  --horizons 4,8,16,32,64 \
  --source-commit SOURCE_COMMIT \
  --json research/width2_lifting/data/finite-prefix-density-period7.json
```

`PROVED.` This construction does not give one finite-support initial
configuration whose centre is periodic forever. Its support interval grows
with \(H\). It therefore does not refute finite-support lifting.

## Consequences for the campaign

`REFUTED.` No argument based solely on forbidding a finite temporal trace
word, with no fixed support bound, can distinguish finite support from the
full shift. In particular, a bounded compatibility tree whose nodes remember
only finite trace data cannot encode the global statement “the initial row
has finite support.”

`REFUTED.` There cannot be a uniform finite horizon, independent of support
width, at which the period-seven trace pattern is excluded merely by
requiring two zero tails. Every proposed horizon has a larger finite-support
truncation realizing that prefix.

`UNKNOWN.` This does not rule out a finite-state proof whose state carries a
sound global boundary witness, such as a certified support edge and enough
data to propagate it. It shows that the state cannot be a quotient of the
unrestricted finite trace prefix alone.

`CONJECTURED.` A successful zero-tail state should retain persistent identity
of the same finite-support configuration as time grows. Equivalently, it must
prevent the support boundary from receding with the requested horizon.
