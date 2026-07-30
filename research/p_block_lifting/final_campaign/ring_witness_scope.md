# Scope of the seven-site witness

## Exact cycle

Let each word list sites \(0,1,\ldots,6\). Literal Rule 30 sends

\[
1111101\to0000001\to1000011\to0100110\to1111101.
\]

Hence site zero has trace \(1010\), of exact period two, while site one has
trace \(1001\), of exact period four. In particular the neighbour is not
eventually period two.

## Full-shift lift

**PROVED.** Periodically repeat each row with spatial period seven on
\(\mathbb Z\). Every radius-one neighbourhood in the repeated row is the
corresponding neighbourhood modulo seven. Therefore the four displayed ring
updates are also literal Rule 30 updates on the full two-sided shift.

Consequently:

> There is a spatially seven-periodic Rule 30 orbit on the full shift whose
> centre trace has exact period two and whose right-neighbour trace has exact
> period four.

This is a human-checkable obstruction theorem: it requires only the four
displayed local transitions. It refutes, on the unrestricted full shift,
both “period-two centre forces period-two neighbour” and “period-two centre
forces eventually-period-two neighbour.”

## Minimal ring statement

**PROVED BY FINITE ENUMERATION.** No ring of size \(1,\ldots,6\) has a cycle
with an exact alternating site-zero trace and a site-one trace that fails
period two. Size seven is therefore minimal for this precisely stated ring
property.

The checker enumerates every state, computes its eventual cycle, and uses two
separately written forms of the local rule: a literal eight-row table and
\(l\mathbin{\mathsf{xor}}(c\lor r)\). Both enumerations agree. The size-seven
cycle is then lifted and checked over several spatial copies.

## What it does not show

The spatially periodic lift has infinitely many nonzero cells in both
directions. It is not:

- finite support;
- an eventually-zero left or right tail;
- a finite perturbation of the zero configuration.

It therefore does **not** refute any finite-support or zero-tail lifting
claim. It also does not settle whether some additional finite-support
hypothesis forces adjacent periodicity.
