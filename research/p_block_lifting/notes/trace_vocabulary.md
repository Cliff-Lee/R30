# Trace vocabulary

## Exact terms used in this directory

Let \(F:A^{\mathbb Z}\to A^{\mathbb Z}\) be a cellular automaton and
\(x\in A^{\mathbb Z}\).

- **Centre trace:** \(\operatorname{Tr}_0(x)=(F^t(x)_0)_{t\ge0}\).
- **Column \(i\):** \(\operatorname{Tr}_i(x)=(F^t(x)_i)_{t\ge0}\).
- **Width-\(w\) spatial trace at \(i\):**
  \[
    \operatorname{Tr}_{[i,i+w-1]}(x)
    =(F^t(x)_{[i,i+w-1]})_{t\ge0}.
  \]
- **Eventually \(p\)-periodic:** there is a preperiod \(c\) such that
  \(z_{t+p}=z_t\) for all \(t\ge c\).
- **Exact period-two alternating trace:** from the selected time origin the
  trace is \(0101\ldots\) or \(1010\ldots\).  It may have least period two;
  “period dividing two” would also include constants.
- **Blocked column:**
  \(B_i(k)=(x_i^{2k},x_i^{2k+1})\).  Fixing \(B_0(k)=01\) for every \(k\)
  fixes one spatial column, not the neighboring blocked columns.
- **Finite-height temporal column:** the word
  \(C_i^{(T)}=(x_i^0,\ldots,x_i^T)\).  It is a finite observation, not an
  element of an infinite trace subshift.
- **Eventually-zero left tail:** \(x_i=0\) for all \(i<N\) for some \(N\).
  This does not require a zero right tail.

## Source alignment

**SOURCE.** Cervelle--Formenti--Guillon (2007), Definition 1, defines the
single-column trace map and the trace subshift obtained from all initial
conditions.

**SOURCE.** Kopra (2023), pp. 3–4, explicitly defines interval traces whose
alphabet consists of spatial words.  The width in Kopra's left-expansivity
argument is spatial width.

**SOURCE.** Cervelle--Formenti--Guillon (2010) distinguishes traces from
ultimate traces, where a finite initial part is ignored.  In this directory,
“remove the preperiod” means choose a later Rule 30 row as a new initial
configuration.  That row retains an eventually-zero left tail because finite
propagation preserves left asymptoticity.

## Non-equivalences that matter

- A width-one trace of time period two is not a width-two spatial trace.
- The two phases \(x_i^{2k}\) and \(x_i^{2k+1}\) at one site are not two
  adjacent spatial columns.
- \(F^2(x)_0=x_0\) along an orbit means \(d_0^t=0\); it does not imply
  \(F^2(x)=x\).
- A globally time-period-two spacetime diagram is a strict subclass of
  spacetime diagrams having only a period-two centre.
- A bounded zero interval in the dependency cone is not an infinite
  eventually-zero tail, although any infinite tail supplies such intervals
  at every larger time horizon.
