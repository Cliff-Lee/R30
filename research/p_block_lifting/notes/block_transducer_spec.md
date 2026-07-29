# \(p=2\) block transducer specification

## Blocked Rule 30 equations

Put

\[
 u_i^k=x_i^{2k},\qquad v_i^k=x_i^{2k+1},\qquad
 B_i(k)=(u_i^k,v_i^k).
\]

**PROVED.** The exact blocked equations are

\[
\begin{aligned}
v_i^k&=f(u_{i-1}^k,u_i^k,u_{i+1}^k),\\
u_i^{k+1}&=f(v_{i-1}^k,v_i^k,v_{i+1}^k),
\end{aligned}
\qquad f(a,b,c)=a\oplus(b\lor c).
\]

Thus \(F^2\) is a radius-two CA.  Fixing \(B_0(k)=01\) fixes
\(u_0^k=0,v_0^k=1\) for every \(k\), but it does not make \(B_i(k)\)
constant in \(k\) for \(i\ne0\).

## Exact finite-height spatial transducer

For an inclusive height \(T\), define the temporal column word

\[
 C_i=(x_i^0,x_i^1,\ldots,x_i^T)\in\{0,1\}^{T+1}.
\]

A triple \((L,C,R)\) is legal precisely when

\[
 C_{t+1}=f(L_t,C_t,R_t)\qquad(0\le t<T).
\tag{1}
\]

The spatial de Bruijn transducer has states \((L,C)\) and an edge

\[
 (L,C)\longrightarrow(C,R)
\]

for every legal triple.  This is an exact finite automaton for height \(T\).
It has \(2^{2(T+1)}\) possible states before pruning.

**PROVED.** Given \(C,R\), left permutivity uniquely determines
\[
 L_t=C_{t+1}\oplus(C_t\lor R_t),\qquad0\le t<T.
\]
Only the terminal bit \(L_T\), which participates in no transition inside the
finite rectangle, is free.  Hence the exact number of legal height-\(T\)
triples is

\[
 2^{T+1}\cdot2^{T+1}\cdot2=2^{2T+3}.
\]

The implementation calls the word length `height`, so its reported count for
word length \(h=T+1\) is \(2^{2h+1}\).  For \(h=4\), both direct enumeration
and reconstruction give 512 legal triples.

## Globally period-two quotient

If, in addition, every spatial column is globally period two, each column is
a single symbol \(B_i\in\{00,01,10,11\}\).  A triple \((L,C,R)\) is legal iff

\[
 C_1=f(L_0,C_0,R_0),\qquad
 C_0=f(L_1,C_1,R_1).
\tag{2}
\]

Exhausting the \(4^3=64\) triples leaves exactly:

```text
00 00 00
00 11 00   00 11 01   00 11 10   00 11 11
01 00 01
01 01 10   01 01 11
10 00 10
10 10 01   10 10 11
11 00 11
11 01 00   11 01 01
11 10 00   11 10 10
```

The pair-state graph has 16 states, 16 edges, and 15 SCCs.  Its only cyclic
SCCs are

```text
{00|00}
{00|11, 11|00}
```

**PROVED FOR THIS FINITE GRAPH.** No bi-infinite globally period-two Rule 30
spacetime diagram contains a column \(01\) or \(10\), because a bi-infinite
spatial path must remain in cyclic SCCs in both directions.

**LIMITATION.** This does not exclude a spacetime whose centre alone is
alternating.  The seven-site counterexample in `defect_equations.tex` is a
concrete reminder: the full orbit can have period four while its centre has
period two.

## Depth-200 interpretation

`experiments/build_block_transducer.py --depth 200` explores 200 spatial
steps in the globally period-two quotient and reports its SCCs.  The `depth`
argument does not change the graph and is recorded for reproducibility.
Explicit finite-height transducer enumeration is deliberately capped at word
length seven; the exact definition (1), rather than an infeasible
\(2^{402}\)-state expansion, is used at temporal depth 200.

The unrestricted depth-200 calculation is instead performed by the direct
finite-cone SAT encoder in `check_eventual_zero_tail.py`.
