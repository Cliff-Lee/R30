#!/usr/bin/env python3
"""Fast, read-only checks of the preserved p=2 campaign checkpoints.

This verifier deliberately does not regenerate Z3 languages or certificates.
It checks the compact committed artifacts and the algebraic identities on their
finite local domains.  Items for which the imported bundle contains no compact
artifact are reported as UNKNOWN with their supplied status recorded as
SOURCE, never silently accepted as a machine-verified checkpoint.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CAMPAIGN2 = ROOT / "campaign2_joint_infinite_core"
DATA = CAMPAIGN2 / "data"

EXPECTED_R18_SHA256 = (
    "e958e361a9cc35de61068c3ac4952208c8d8ce81ebc22ec4b65b936ae6707aa9"
)
EXPECTED_CASCADES = {
    17: [365, 108, 20, 5, 0],
    18: [452, 95, 23, 7, 2, 0],
    19: [549, 155, 45, 18, 0],
    20: [668, 232, 61, 15, 6, 0],
    21: [807, 241, 62, 12, 0],
    22: [976, 263, 75, 25, 12, 5, 0],
    23: [1162, 342, 112, 26, 6, 1, 0],
    24: [1382, 407, 119, 39, 21, 2, 0],
}
EXPECTED_NONEMPTY_STAIRCASE_SEMIGROUP = {
    "0000", "0111", "0133", "1000", "1111", "1133",
    "2222", "2311", "2333", "3222", "3311", "3333",
}
PERIOD7_ORBIT = ("1111101", "0000001", "1000011", "0100110")


def bits(z: int) -> tuple[int, int]:
    return z >> 1, z & 1


def h(left: int, centre: int, right: int) -> int:
    a, b = bits(left)
    c, d = bits(centre)
    e, g = bits(right)
    return ((a ^ ((d | e) & (b == c))) << 1) | (
        b ^ ((e | g) & (c == d))
    )


def lam(centre: int, right: int, output: int) -> int:
    c, d = bits(centre)
    e, g = bits(right)
    u, v = bits(output)
    b = v ^ ((e | g) & (c == d))
    a = u ^ ((d | e) & (b == c))
    return (a << 1) | b


def r30(left: int, centre: int, right: int) -> int:
    return left ^ (centre | right)


def literal_f2_central_block(
    left: int, centre: int, right: int
) -> int:
    """Apply literal Rule 30 twice to the middle pair of six cells."""

    row = [*bits(left), *bits(centre), *bits(right)]
    first = [
        r30(
            row[j - 1] if j else 0,
            row[j],
            row[j + 1] if j + 1 < len(row) else 0,
        )
        for j in range(len(row))
    ]
    second = [
        r30(
            first[j - 1] if j else 0,
            first[j],
            first[j + 1] if j + 1 < len(first) else 0,
        )
        for j in range(len(first))
    ]
    return (second[2] << 1) | second[3]


def ring_step(row: str) -> str:
    n = len(row)
    return "".join(
        str(r30(int(row[(j - 1) % n]), int(row[j]), int(row[(j + 1) % n])))
        for j in range(n)
    )


def code(transformation: tuple[int, ...]) -> str:
    return "".join(map(str, transformation))


def compose(f: tuple[int, ...], g: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(f[g[x]] for x in range(4))


def nonempty_transformation_semigroup() -> set[str]:
    generators = {
        tuple(h(left, centre, right) for right in range(4))
        for left in range(4)
        for centre in range(4)
    }
    closure = set(generators)
    changed = True
    while changed:
        changed = False
        for f in tuple(closure):
            for g in tuple(closure):
                fg = compose(f, g)
                if fg not in closure:
                    closure.add(fg)
                    changed = True
    return {code(f) for f in closure}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(*args: str) -> str:
    return subprocess.check_output(
        ["git", *args], cwd=ROOT, text=True, stderr=subprocess.DEVNULL
    ).strip()


def main() -> int:
    checks: dict[str, object] = {}

    branch = git("branch", "--show-current")
    head = git("rev-parse", "HEAD")
    base_is_ancestor = subprocess.run(
        ["git", "merge-base", "--is-ancestor", "e1044e5", "HEAD"],
        cwd=ROOT,
        check=False,
    ).returncode == 0
    assert branch == "research/p2-joint-infinite-core"
    assert base_is_ancestor
    checks["repository"] = {
        "status": "PROVED",
        "method": "Git ancestry and branch inspection",
        "branch": branch,
        "head": head,
        "campaign1_checkpoint_is_ancestor": base_is_ancestor,
    }

    for left in range(4):
        for centre in range(4):
            for right in range(4):
                assert h(left, centre, right) == literal_f2_central_block(
                    left, centre, right
                )
    for centre in range(4):
        for right in range(4):
            for output in range(4):
                left = lam(centre, right, output)
                assert h(left, centre, right) == output
        for left in range(4):
            for right in range(4):
                assert lam(centre, right, h(left, centre, right)) == left
    checks["H_and_Lambda"] = {
        "status": "PROVED",
        "F_squared_cases": 64,
        "inverse_cases": 128,
    }

    r18 = DATA / "R_to36" / "R18.txt"
    r18_words = r18.read_text().split()
    assert len(r18_words) == 452
    assert sha256(r18) == EXPECTED_R18_SHA256
    checks["R18"] = {
        "status": "FINITE-EXHAUSTIVE",
        "count": len(r18_words),
        "sha256": sha256(r18),
    }

    cascade_object = json.loads((DATA / "validation_K17_K24.json").read_text())
    cascades = {
        packet["K"]: packet["cascade"] for packet in cascade_object["packets"]
    }
    assert cascades == EXPECTED_CASCADES
    checks["K17_K24_cascades"] = {
        "status": "FINITE-EXHAUSTIVE",
        "cascades": cascades,
    }

    semigroup = nonempty_transformation_semigroup()
    assert semigroup == EXPECTED_NONEMPTY_STAIRCASE_SEMIGROUP
    assert "0123" not in semigroup
    checks["staircase_transformations"] = {
        "status": "PROVED",
        "nonempty_semigroup_size": len(semigroup),
        "elements": sorted(semigroup),
        "identity_adjoined_monoid_size": len(semigroup | {"0123"}),
        "terminology_note": (
            "The 12 listed nonempty transformations form a semigroup. "
            "Adjoining the empty-staircase identity gives a 13-element monoid."
        ),
    }

    forbidden = ("00", "11111", "010110", "1011010", "010101111", "101101110")
    for word in forbidden:
        language = set((DATA / "R_to36" / f"R{len(word)}.txt").read_text().split())
        assert word not in language
    checks["six_forbidden_words"] = {
        "status": "FINITE-EXHAUSTIVE",
        "words": forbidden,
    }

    summary = json.loads((ROOT / "data" / "campaign1_summary.json").read_text())
    w36 = ROOT / "data" / "W_d36_L10.txt"
    assert len(w36.read_text().split()) == 44
    assert sha256(w36) == summary["W10_hashes"]["36"]
    for d in range(28):
        child = set((ROOT / "data" / f"W_d{d + 1}_L10.txt").read_text().split())
        parents = set((ROOT / "data" / f"W_d{d}_L11.txt").read_text().split())
        assert child == {word[1:] for word in parents}
    checks["reverse_tree_windows"] = {
        "status": "FINITE-EXHAUSTIVE",
        "W36_L10_count": 44,
        "W36_L10_sha256": sha256(w36),
        "suffix_recursion_checked_ages": [0, 27],
    }

    for j, row in enumerate(PERIOD7_ORBIT):
        assert ring_step(row) == PERIOD7_ORBIT[(j + 1) % len(PERIOD7_ORBIT)]
    alternating_windows = {
        "01" * 5,
        "10" * 5,
    }
    assert alternating_windows <= set(w36.read_text().split())
    checks["alternating_period7_branch"] = {
        "status": "PROVED",
        "orbit": PERIOD7_ORBIT,
        "W36_alternating_windows_present": sorted(alternating_windows),
        "left_completion_eventually_zero": False,
    }

    # The imported Git bundle contains no compact files for these three named
    # Campaign-1 checkpoints.  Their statements remain SOURCE items from the
    # supplied campaign brief and are not used as machine-verified premises.
    checks["K37_frontier_certificate_manifest"] = {
        "status": "UNKNOWN",
        "source_status": "SOURCE",
        "reason": "Compact manifest unavailable in imported bundle",
    }
    checks["residual_polarity_class_manifest"] = {
        "status": "UNKNOWN",
        "source_status": "SOURCE",
        "reason": "Compact manifest unavailable in imported bundle",
    }
    checks["hostile_endpoint_quotient_pair"] = {
        "status": "UNKNOWN",
        "source_status": "SOURCE",
        "reason": "Compact witness unavailable in imported bundle",
        "pair": ["01010101", "11011011"],
    }

    print(json.dumps(checks, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
