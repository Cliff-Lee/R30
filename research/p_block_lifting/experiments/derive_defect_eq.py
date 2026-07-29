#!/usr/bin/env python3
"""Derive and exhaustively check the Rule 30 two-shift defect equation."""

from __future__ import annotations

import argparse
import itertools
import json

from p2_common import rule30


def defect_rhs_anf(
    d_left: int,
    d_centre: int,
    d_right: int,
    x_centre: int,
    x_right: int,
) -> int:
    return (
        d_left
        ^ d_centre
        ^ d_right
        ^ (x_centre & d_right)
        ^ (x_right & d_centre)
        ^ (d_centre & d_right)
    )


def verify_defect_equation() -> int:
    checked = 0
    for x_left, x_centre, x_right in itertools.product((0, 1), repeat=3):
        for y_left, y_centre, y_right in itertools.product((0, 1), repeat=3):
            d_left = x_left ^ y_left
            d_centre = x_centre ^ y_centre
            d_right = x_right ^ y_right
            direct = rule30(x_left, x_centre, x_right) ^ rule30(
                y_left, y_centre, y_right
            )
            symbolic = defect_rhs_anf(
                d_left, d_centre, d_right, x_centre, x_right
            )
            assert direct == symbolic
            checked += 1
    return checked


def verify_centre_phase_split() -> int:
    checked = 0
    for centre in (0, 1):
        for d_left, d_right in itertools.product((0, 1), repeat=2):
            rhs = defect_rhs_anf(d_left, 0, d_right, centre, 0)
            if rhs == 0:
                assert d_left == (d_right & (1 ^ centre))
            checked += 1
    return checked


def emitted_tex() -> str:
    return r"""\[
d_i^{t+1}
=d_{i-1}^{t}\oplus d_i^{t}\oplus d_{i+1}^{t}
 \oplus x_i^t d_{i+1}^{t}
 \oplus x_{i+1}^t d_i^{t}
 \oplus d_i^t d_{i+1}^t .
\]
With \(D_i^k=d_i^{2k}\), \(E_i^k=d_i^{2k+1}\),
\(u_i^k=x_i^{2k}\), and \(v_i^k=x_i^{2k+1}\), this is
\[
\begin{aligned}
E_i^k&=D_{i-1}^k\oplus D_i^k\oplus D_{i+1}^k
 \oplus u_i^kD_{i+1}^k\oplus u_{i+1}^kD_i^k
 \oplus D_i^kD_{i+1}^k,\\
D_i^{k+1}&=E_{i-1}^k\oplus E_i^k\oplus E_{i+1}^k
 \oplus v_i^kE_{i+1}^k\oplus v_{i+1}^kE_i^k
 \oplus E_i^kE_{i+1}^k.
\end{aligned}
\]"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--p", type=int, default=2)
    parser.add_argument("--emit-tex", action="store_true")
    args = parser.parse_args()
    if args.p != 2:
        parser.error("this research script is deliberately restricted to p=2")
    rows = verify_defect_equation()
    phase_rows = verify_centre_phase_split()
    if args.emit_tex:
        print(emitted_tex())
    else:
        print(
            json.dumps(
                {
                    "status": "PROVED_BY_EXHAUSTIVE_LOCAL_CHECK",
                    "neighbourhood_pairs_checked": rows,
                    "centre_phase_cases_checked": phase_rows,
                },
                indent=2,
                sort_keys=True,
            )
        )


if __name__ == "__main__":
    main()
