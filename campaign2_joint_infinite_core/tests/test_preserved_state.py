import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

EXPECTED_R_COUNTS = {
    17: 365, 18: 452, 19: 549, 20: 668,
    21: 807, 22: 976, 23: 1162, 24: 1382,
    25: 1646, 26: 1947, 27: 2288, 28: 2671,
    29: 3098, 30: 3578, 31: 4122, 32: 4699,
    33: 5348, 34: 6054, 35: 6850, 36: 7747,
}

EXPECTED_CASCADES = {
    17: [365,108,20,5,0],
    18: [452,95,23,7,2,0],
    19: [549,155,45,18,0],
    20: [668,232,61,15,6,0],
    21: [807,241,62,12,0],
    22: [976,263,75,25,12,5,0],
    23: [1162,342,112,26,6,1,0],
    24: [1382,407,119,39,21,2,0],
}


def words(n: int) -> list[str]:
    return (DATA / "R_to36" / f"R{n}.txt").read_text().split()


def test_right_language_counts():
    for n, expected in EXPECTED_R_COUNTS.items():
        ws = words(n)
        assert len(ws) == expected
        assert ws == sorted(set(ws))
        assert all(len(w) == n and set(w) <= {"0", "1"} for w in ws)


def test_exact_r18_hash():
    payload = (DATA / "R_to36" / "R18.txt").read_bytes()
    assert hashlib.sha256(payload).hexdigest() == "e958e361a9cc35de61068c3ac4952208c8d8ce81ebc22ec4b65b936ae6707aa9"


def test_validation_cascades():
    text = (DATA / "validation_K17_K24.log").read_text()
    for k, cascade in EXPECTED_CASCADES.items():
        needle = f"K={k} R={cascade[0]} cascade " + " ".join(map(str, cascade))
        assert needle in text


def test_joint_tree_checkpoint():
    obj = json.loads((DATA / "joint_tree_to36.json").read_text())
    assert obj["K_min"] == 1
    assert obj["K_max"] == 36
    assert len(obj["levels"]) == 36
