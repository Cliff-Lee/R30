# SAT query definitions

No new SAT query was launched. The structural question selected for the
campaign—whether a period-two centre alone forces adjacent eventual period
two on the unrestricted full shift—was decided by an explicit period-four
orbit. A deeper finite cone cannot strengthen that infinite counterexample.

The reverified existing query fixes:

- the exact triangular dependency cone
  \(\{(t,j):0\le t\le T,\ |j|\le T-t\}\);
- an alternating centre at all times \(0,\ldots,T\);
- initial zeros on \([-T,-e]\);
- the six prime implicates of every Rule 30 transition.

At \(T=200,e=50\), both phases are certified UNSAT for this finite formula.
At \(e=200\), both are SAT. Sampled interior timeouts remain UNKNOWN. See
`../certs/README.md` for exact commands and scope.
