# Asymmetric-notation audit

## Primary convention

`PROVED`: The final paper defines
\[
\mathcal X_{\ell,r}
=\{x\ne0:\operatorname{supp}(x)\subseteq[-\ell,r]\}
\]
before defining
\[
M_p(\ell,r)=\sup\{H:c_x(t)=c_x(t+p),\ 0\le t\le H\}.
\]
The support is contained in the box; endpoints need not be occupied.
\(\ell=0\) and \(r=0\) are allowed.  The horizon is inclusive.

## Audited replacements

| Old symmetric expression | Asymmetric expression in the final paper | Justification |
|---|---|---|
| `[-W,W]` | \([-\ell,r]\) | Primary support box |
| \(M(p,W)\) | \(M_p(\ell,r)\) | Primary extremal function |
| \(2W+2\) | \(\ell+r+2\) | \(\ell+r+1\) support cells plus possible empty clipped cone |
| \(W+p\) | \(\ell+p\) on a negative path; \(r+p\) on a positive path | Initial disagreement support is \([-\ell-p,r+p]\) |
| \((4p+1)W+5p\) | \(\ell+p+2p(\ell+r+2)\) for injective negative-selector labels | Re-derived with \(k=1\) |
| \((4kp+1)W+(4k+1)p\) | \(\ell+p+2kp(\ell+r+2)\) for the negative branch | Re-derived, not text substitution |
| \(W-p-1\) | \(a-p-1\le r-p-1\), \(a=\min\supp(x)\) | Positive fallback uses the actual leftmost occupied coordinate |
| \(W+\!p+2n\) | \(\ell+p+2n\) negative, \(r+p+2n\) positive | Side-specific charge bound |

## Exact period-one result

`PROVED`: The verified asymmetric theorem is not \(M_1(\ell,r)=\ell\) in
all boxes.  It is
\[
M_1(\ell,r)=
\begin{cases}
\ell,&r=0,\ \ell\text{ even},\\
\ell-1,&r=0,\ \ell\text{ odd},\\
\max\{\ell,r-2\},&r\ge1.
\end{cases}
\]
The right extent affects both the maximum and the extremizer family.

## Justified occurrences of \(W\)

In `paper/final_pierre/main.tex`, every \(W\) occurs in one of three
explicitly marked symmetric contexts:

1. Corollary 8, the specialization \(\ell=r=W\);
2. Section 7, where \(\widehat M_p(W)=M_p(W,W)\) denotes the actually
   certified symmetric grid;
3. the symmetric specialization of the conditional selector inequality.

There is no primary definition using \(W\).

## Obsolete formula search

- `+5p-1`: absent.
- `B-1`: absent.
- an inclusive bound followed by an extra subtraction of one: absent.
- an unqualified \(M(p,W)\): absent.

`PROVED`: A bound \(H\le B\) is consistently converted to \(M_p\le B\).
The subtraction \(H=\tau-1\) appears only when explicitly introducing the
first failure time \(\tau\).
