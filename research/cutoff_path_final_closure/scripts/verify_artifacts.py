#!/usr/bin/env python3
"""Verify closure-campaign JSON metadata, hashes, and aggregate counts."""

from __future__ import annotations

import hashlib
import json
import subprocess
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "research" / "cutoff_path_final_closure" / "data"
ARTIFACTS = (
    DATA / "collision-trichotomy-local-audit.json",
    DATA / "local-collision-cycle-witnesses.json",
    DATA / "adversarial-audit-summary.json",
)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def object_sha256(value: object) -> str:
    canonical = json.dumps(
        value, sort_keys=True, separators=(",", ":")
    ).encode()
    return hashlib.sha256(canonical).hexdigest()


def commit_exists(commit: str) -> bool:
    return (
        subprocess.run(
            ["git", "cat-file", "-e", f"{commit}^{{commit}}"],
            cwd=ROOT,
            capture_output=True,
        ).returncode
        == 0
    )


def verify_common(payload: dict[str, object]) -> None:
    assert payload["schema_version"] == 1
    assert payload["claim_status"] == "PROVED_BOUNDED"
    source_commit = str(payload["source_commit"])
    assert len(source_commit) == 40 and commit_exists(source_commit)
    source_script = ROOT / str(payload["source_script"])
    assert source_script.is_file()
    assert sha256_file(source_script) == payload["source_script_sha256"]


def merge_counts(records: list[dict[str, object]]) -> dict[str, int]:
    maximum_keys = {
        "maximum_charge",
        "maximum_multiplicity",
        "maximum_tested_horizon",
    }
    totals: Counter[str] = Counter()
    for record in records:
        for key, raw_value in record["counts"].items():
            value = int(raw_value)
            if key in maximum_keys:
                totals[key] = max(totals[key], value)
            else:
                totals[key] += value
    return dict(totals)


def verify_trichotomy(payload: dict[str, object]) -> None:
    geometric = payload["geometric"]
    counts = geometric["counts"]
    assert geometric["failure_count"] == 0
    assert counts["collisions"] == sum(
        counts[key]
        for key in (
            "empty",
            "full",
            "proper_negative_001_zero",
            "proper_positive_100",
        )
    )
    witnesses = payload["orientation_witnesses"]
    stored = witnesses["witness_sha256"]
    unhashed = dict(witnesses)
    del unhashed["witness_sha256"]
    assert object_sha256(unhashed) == stored


def verify_local_cycles(payload: dict[str, object]) -> None:
    witnesses = payload["witnesses"]
    assert payload["witness_count"] == len(witnesses) == 4
    for witness in witnesses:
        stored = witness["witness_sha256"]
        unhashed = dict(witness)
        del unhashed["witness_sha256"]
        assert object_sha256(unhashed) == stored
        assert witness["centre_agreement_through_H"]
        assert witness["path_is_real"]
        assert witness["charged_collisions"]
        assert not witness["stored_path_is_selector"]
        assert not witness["selector_collisions"]


def verify_adversarial(payload: dict[str, object]) -> None:
    input_table = ROOT / str(payload["input_table"])
    assert sha256_file(input_table) == payload["input_table_sha256"]
    result = payload["result"]
    domains = result["domains"]
    all_records = [
        record
        for domain in domains.values()
        for record in domain["cases"]
    ]
    assert merge_counts(all_records) == result["totals"]
    for domain in domains.values():
        assert merge_counts(domain["cases"]) == domain["totals"]
        if domain["mode"] == "exhaustive":
            for record in domain["cases"]:
                expected = (1 << (2 * record["W"] + 1)) - 1
                assert (
                    record["counts"]["configuration_periods"] == expected
                )
    assert result["totals"].get("selector_collisions", 0) == 0
    assert result["totals"]["maximum_multiplicity"] == 1
    assert not result["first_collisions"]


def verify_all() -> dict[str, object]:
    payloads = {
        path.name: json.loads(path.read_text(encoding="utf-8"))
        for path in ARTIFACTS
    }
    for payload in payloads.values():
        verify_common(payload)
    verify_trichotomy(
        payloads["collision-trichotomy-local-audit.json"]
    )
    verify_local_cycles(
        payloads["local-collision-cycle-witnesses.json"]
    )
    verify_adversarial(
        payloads["adversarial-audit-summary.json"]
    )
    return {
        "claim_status": "PROVED_BOUNDED",
        "verified_artifacts": len(payloads),
        "artifact_names": sorted(payloads),
    }


if __name__ == "__main__":
    print(json.dumps(verify_all(), indent=2, sort_keys=True))
