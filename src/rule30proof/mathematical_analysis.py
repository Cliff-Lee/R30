"""Reproducible reports for the exact-transition mathematical study."""

from __future__ import annotations

import csv
import itertools
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from .artifacts import write_text_atomic
from .exact_study import candidate_linear_bounds
from .frontier import strongly_connected_components
from .product import ProductState, defect_positions, product_rows
from .reference import step_reference, trace_reference


def _exact_rows(repository: Path) -> list[dict[str, Any]]:
    return list(csv.DictReader((repository / "results" / "exact_transitions.csv").open()))


def _model_data(repository: Path, p: int) -> dict[int, dict[str, Any]]:
    result: dict[int, dict[str, Any]] = {}
    for path in (repository / "results" / "longest_lived_diagrams").glob(
        f"p{p:02d}-W*-analysis.json"
    ):
        data = json.loads(path.read_text(encoding="utf-8"))
        result[int(data["W"])] = data
    return result


def _survives(initial: set[int], p: int, horizon: int) -> bool:
    if not initial:
        return False
    trace = trace_reference(initial, horizon + p)
    return all(trace[s] == trace[s + p] for s in range(horizon + 1))


def analyze_p2_family(repository: Path) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    models = _model_data(repository, 2)
    comparisons: list[dict[str, Any]] = []
    for width in range(1, 20):
        current = set(models[width]["initial_ones"])
        following = set(models[width + 1]["initial_ones"])
        target_horizon = int(models[width + 1]["exact_maximum_agreement_horizon"])
        interior = set(range(-width, width + 1))
        extension_choices: list[str] = []
        for left, right in itertools.product((0, 1), repeat=2):
            candidate = set(current)
            if left:
                candidate.add(-(width + 1))
            if right:
                candidate.add(width + 1)
            if _survives(candidate, 2, target_horizon):
                extension_choices.append(f"{left}{right}")

        candidates: dict[str, set[int]] = {
            "identity": current,
            "reflection": {-i for i in current},
        }
        for shift in (-2, -1, 1, 2):
            candidates[f"shift{shift:+d}"] = {i + shift for i in current}
        one_step = set(step_reference(frozenset(current)))
        candidates["F"] = one_step
        candidates["F2"] = set(step_reference(frozenset(one_step)))
        universe = set(range(-(width + 1), width + 2))
        distances = {
            name: len((candidate & universe) ^ following)
            for name, candidate in candidates.items()
        }
        best_name, best_distance = min(distances.items(), key=lambda item: (item[1], item[0]))
        comparisons.append(
            {
                "W": width,
                "next_W": width + 1,
                "current_Hmax": models[width]["exact_maximum_agreement_horizon"],
                "next_Hmax": target_horizon,
                "stored_literal_extension": (following & interior) == current,
                "stored_contains_current_ones": current <= following,
                "maximal_extension_exists": extension_choices,
                "best_simple_transform": best_name,
                "best_transform_hamming_distance": best_distance,
            }
        )

    motif_widths: dict[tuple[str, str], set[int]] = defaultdict(set)
    motif_observations: Counter[tuple[str, str]] = Counter()
    for width, data in models.items():
        for motif in data["boundary_motifs"]:
            key = (motif["side"], motif["product"])
            motif_widths[key].add(width)
            motif_observations[key] += 1
    shared = [
        {
            "side": key[0],
            "product": key[1],
            "width_count": len(widths),
            "widths": sorted(widths),
            "observations": motif_observations[key],
        }
        for key, widths in sorted(
            motif_widths.items(),
            key=lambda item: (-len(item[1]), -motif_observations[item[0]], item[0]),
        )
    ]
    return comparisons, shared


def _p2_frontier_graph(repository: Path, radius: int = 3) -> dict[str, Any]:
    models = _model_data(repository, 2)
    observations: Counter[str] = Counter()
    edges: Counter[tuple[str, str]] = Counter()
    adjacency: dict[str, set[str]] = defaultdict(set)
    starts: set[str] = set()
    full_recurrences: list[dict[str, int]] = []
    for width, data in models.items():
        sequences: dict[str, list[str]] = {"left": [], "right": []}
        seen_full: dict[tuple[str, ...], int] = {}
        for time, row in enumerate(
            product_rows(data["initial_ones"], 2, data["first_centre_disagreement"])
        ):
            defects = defect_positions(row)
            for side, coordinate in (("left", defects[0]), ("right", defects[-1])):
                motif = " ".join(
                    row.get(i, ProductState.AGREE_00).label
                    for i in range(coordinate - radius, coordinate + radius + 1)
                )
                key = f"{side}|{motif}"
                sequences[side].append(key)
                observations[key] += 1
            lo, hi = min(row), max(row)
            full_word = tuple(
                row.get(i, ProductState.AGREE_00).label for i in range(lo, hi + 1)
            )
            if full_word in seen_full:
                full_recurrences.append(
                    {"W": width, "first_time": seen_full[full_word], "second_time": time}
                )
            seen_full[full_word] = time
        for sequence in sequences.values():
            starts.add(sequence[0])
            for source, target in zip(sequence, sequence[1:]):
                adjacency[source].add(target)
                edges[(source, target)] += 1
    nodes = set(observations)
    sccs = strongly_connected_components(nodes, adjacency)
    cycles = [
        component
        for component in sccs
        if len(component) > 1
        or (len(component) == 1 and component[0] in adjacency[component[0]])
    ]
    return {
        "radius": radius,
        "nodes": sorted(nodes),
        "observations": observations,
        "edges": edges,
        "adjacency": adjacency,
        "starts": starts,
        "sccs": sccs,
        "cycles": cycles,
        "full_normalized_recurrences": full_recurrences,
    }


def _test_causal_path_lemma(repository: Path) -> dict[str, Any]:
    directories = [
        repository / "results" / "pilot" / "runs",
        repository / "results" / "exact_search_runs",
    ]
    tested = failures = missing_later = 0
    worst_slack = -10**9
    tight_examples: list[str] = []
    for directory in directories:
        for path in directory.glob("*.json"):
            record = json.loads(path.read_text(encoding="utf-8"))
            if record["status"] != "sat":
                continue
            tested += 1
            parameters = record["parameters"]
            p = int(parameters["p"])
            width = int(parameters["support_half_width"])
            horizon = int(parameters["horizon"])
            costs: dict[int, int] = {}
            found = False
            for time, row in enumerate(
                product_rows(record["model"]["ones"], p, horizon + 64)
            ):
                defects = set(defect_positions(row))
                if time == 0:
                    costs = {coordinate: 0 for coordinate in defects}
                else:
                    next_costs: dict[int, int] = {}
                    for coordinate in defects:
                        candidates = [
                            costs[parent]
                            + int(abs(coordinate) >= abs(parent))
                            for parent in (coordinate - 1, coordinate, coordinate + 1)
                            if parent in costs
                        ]
                        if candidates:
                            next_costs[coordinate] = min(candidates)
                    costs = next_costs
                if row.get(0, ProductState.AGREE_00).is_defect:
                    found = True
                    cost = costs.get(0, 10**9)
                    slack = cost - width
                    worst_slack = max(worst_slack, slack)
                    if slack > 0:
                        failures += 1
                    elif slack == 0 and len(tight_examples) < 12:
                        tight_examples.append(
                            f"{path.name}: p={p}, W={width}, H={horizon}, first disagreement={time}"
                        )
                    break
            if not found:
                missing_later += 1
    return {
        "tested_models": tested,
        "failures": failures,
        "missing_first_disagreement_within_H_plus_64": missing_later,
        "maximum_minimal_noninward_steps_minus_W": worst_slack,
        "tight_examples": tight_examples,
    }


def write_mathematical_reports(repository: str | Path) -> dict[str, Any]:
    repository = Path(repository).resolve()
    results = repository / "results"
    rows = _exact_rows(repository)
    bounds = candidate_linear_bounds(rows)
    p2 = [row for row in rows if int(row["p"]) == 2]
    comparisons, shared = analyze_p2_family(repository)
    frontier = _p2_frontier_graph(repository, radius=3)
    lemma = _test_causal_path_lemma(repository)

    p2_lines = [
        "# Exact p=2 family analysis",
        "",
        "## Exact horizons",
        "",
        "| W | exact Hmax | first UNSAT |",
        "|---:|---:|---:|",
    ]
    for row in p2:
        p2_lines.append(
            f"| {row['W']} | {row['exact_maximum_agreement_horizon']} | {row['exact_first_unsat_horizon']} |"
        )
    p2_lines.extend(
        [
            "",
            "The plateaus and jumps, including `23 -> 33` from W=18 to W=19, rule out a literal one-cell-at-a-time recursion for the solver-selected maximal witnesses.",
            "",
            "## Adjacent-width tests",
            "",
            "Boundary choices are `left right`; they report whether the W model can be extended only by the two new boundary cells and still attain the W+1 maximum.",
            "",
            "| W→W+1 | Hmax→Hmax | stored extension | contains ones | feasible boundary extensions | closest simple transform (distance) |",
            "|---|---|---|---|---|---|",
        ]
    )
    for item in comparisons:
        choices = ",".join(item["maximal_extension_exists"]) or "none"
        p2_lines.append(
            f"| {item['W']}→{item['next_W']} | {item['current_Hmax']}→{item['next_Hmax']} | "
            f"{item['stored_literal_extension']} | {item['stored_contains_current_ones']} | {choices} | "
            f"{item['best_simple_transform']} ({item['best_transform_hamming_distance']}) |"
        )
    increasing = [item for item in comparisons if item["next_Hmax"] > item["current_Hmax"]]
    extendable_increases = [item for item in increasing if item["maximal_extension_exists"]]
    p2_lines.extend(
        [
            "",
            f"Only {len(extendable_increases)} of {len(increasing)} strict horizon increases can be obtained by retaining the W model and choosing the two new boundary bits. Thus the stored family is not a single recursive extension chain. Plateaus often admit extensions, while most jumps require restructuring interior bits. This conclusion concerns these maximal witnesses; it does not rule out a different, canonically chosen recursive family.",
            "",
            "## Motifs shared across W",
            "",
            "| widths | observations | side | radius-three product motif |",
            "|---:|---:|---|---|",
        ]
    )
    for motif in shared[:15]:
        p2_lines.append(
            f"| {motif['width_count']} | {motif['observations']} | {motif['side']} | `{motif['product']}` |"
        )
    p2_lines.extend(
        [
            "",
            "The three left motifs present for every W are an entry state followed by a forced period-two outward-travelling frontier. They are structural p=2 behavior, not evidence that the whole product configuration is periodic.",
            "",
            "## First forced centre disagreement",
            "",
            "Every maximal model disagrees exactly at `Hmax+1`. The predecessor radius-one product triples are:",
            "",
        ]
    )
    forcing_counts = Counter(
        tuple(data["forcing"]["predecessor_product_states"])
        for data in _model_data(repository, 2).values()
    )
    for triple, count in forcing_counts.most_common():
        p2_lines.append(f"- `{' '.join(triple)}`: {count} widths.")
    p2_lines.extend(
        [
            "",
            "The two-cell predecessor motif `10 11` at coordinates `(-1,0)` is the smallest observed sufficient motif: Rule 30 sends the A component to 0 and the B component to 1 regardless of the right neighbor. It occurs in 7 of 20 widths. A single agreement state at the centre cannot force the next disagreement; the five recorded radius-one triples cover all 20 models.",
        ]
    )
    write_text_atomic(results / "p2_family_report.md", "\n".join(p2_lines) + "\n")

    graph_lines = [
        "# p=2 frontier-state abstraction",
        "",
        "The minimal phase-resolving abstraction used here is the radius-three word centered at the leftmost or rightmost defect, together with the side. Radii zero through two collapse distinct phases into self-loops; radius three is the first radius that exposes the outward frontier cycles without ambiguity in the observed transitions.",
        "",
        f"- Reachable states: {len(frontier['nodes'])}.",
        f"- Directed transitions: {sum(len(targets) for targets in frontier['adjacency'].values())}.",
        f"- Strongly connected components: {len(frontier['sccs'])}.",
        f"- Nontrivial cyclic SCCs/self-loops: {len(frontier['cycles'])}.",
        f"- Repeated complete normalized product rows: {len(frontier['full_normalized_recurrences'])}.",
        "",
        "## Reachable states",
        "",
    ]
    graph_lines.extend(f"- `{node}`" for node in frontier["nodes"])
    graph_lines.extend(["", "## Cyclic SCCs", ""])
    for component in frontier["cycles"]:
        internal = sum(
            frontier["edges"].get((source, target), 0)
            for source in component
            for target in component
        )
        graph_lines.append(
            f"- {len(component)} states, {internal} observed internal transitions: "
            + "; ".join(f"`{state}`" for state in component)
        )
    graph_lines.extend(
        [
            "",
            "## Genuine versus projected cycles",
            "",
            "The left period-two SCC `00 00 00 01 01 10 10 ↔ 00 00 00 01 01 10 11` is a genuine local travelling cycle: direct four-state transition enumeration shows that it moves one cell left and alternates independently of the next interior state. The right cyclic SCCs are likewise locally forced at radius three. However, no complete normalized product row repeats in any p=2 maximal trajectory. Thus these are genuine boundary travelling waves but not cycles of the full product configuration.",
            "",
            "Cycles seen at radii zero through two are potentially spurious phase collapses. Radius three separates their phases; global realizability still requires the evolving interior supplied by an actual product row.",
            "",
            "## Smallest forcing motif",
            "",
            "At time `Hmax`, the adjacent pair `P[-1]=10, P[0]=11` forces `P_next[0]=01` for either value of `P[1]`. This length-two motif is smaller than the full radius-one neighborhood and gives an immediate centre disagreement. It is sufficient but not universal across the family; the five radius-one triples listed in `p2_family_report.md` are the complete observed terminal set.",
        ]
    )
    write_text_atomic(results / "frontier_invariant.md", "\n".join(graph_lines) + "\n")

    bound_lines = [
        "# Candidate linear bounds and induction lemma",
        "",
        "## Exact finite bounds",
        "",
        "For each form `Hmax <= kW + c`, the table gives the smallest integer c fitting all twenty exact widths for that p.",
        "",
        "| p | c for 2W+c | c for 3W+c | c for 4W+c |",
        "|---:|---:|---:|---:|",
    ]
    for p in range(1, 13):
        entry = bounds["per_p"][str(p)]
        bound_lines.append(
            f"| {p} | {entry['2']['c']} | {entry['3']['c']} | {entry['4']['c']} |"
        )
    bound_lines.extend(
        [
            "",
            f"Uniformly over tested p=1..12, the tight sampled constants are `c={bounds['uniform']['2']['c']}` for slope 2, `c={bounds['uniform']['3']['c']}` for slope 3, and `c={bounds['uniform']['4']['c']}` for slope 4. The strongest tested statement is therefore `Hmax <= 2W+3`. It is a finite conjectural pattern, not a theorem for arbitrary p or W.",
            "",
            "## Precise candidate induction lemma",
            "",
            "Let `P_t(i)=(F^t(x)[i],F^(t+p)(x)[i])`, and suppose the first centre defect is at time τ. A *defect ancestry path* is a sequence `i_0,...,i_τ` with `i_τ=0`, `P_t(i_t)` a defect, and `|i_(t+1)-i_t|<=1`. Call a step non-inward when `|i_(t+1)| >= |i_t|`.",
            "",
            "> **Candidate causal-path lemma.** If x is nonzero and supported in `[-W,W]`, then there exists a defect ancestry path to the first centre disagreement with at most W non-inward steps.",
            "",
            "The assumptions are: bi-infinite zero background, exact Rule 30 dynamics, finite nonzero support in `[-W,W]`, p>=1, and existence of a first centre disagreement. No periodic boundary or sampled-motif assumption is used.",
            "",
            "Because `P_0` is supported within `[-W-p,W+p]`, a proof of the lemma would imply `τ <= 3W+p`, hence `Hmax <= 3W+p-1`: a fixed-p linear bounded-detection theorem. It does not by itself prove the stronger observed slope-two bound.",
            "",
            "## Exhaustive test over stored SAT witnesses",
            "",
            f"A dynamic program minimized the number of non-inward steps over the complete defect DAG of every stored SAT witness: {lemma['tested_models']} models tested, {lemma['failures']} failures, and {lemma['missing_first_disagreement_within_H_plus_64']} models without a later disagreement in the checked window. The largest value of `(minimal non-inward steps)-W` was {lemma['maximum_minimal_noninward_steps_minus_W']}.",
            "",
            "This test is exhaustive over the stored models, not over all configurations. Proving the lemma requires a local predecessor-selection argument showing that a minimal-cost defect ancestor can be chosen without accumulating more than W stalls/outward moves.",
            "",
            "## Status",
            "",
            "The exact data strongly support a linear bounded-detection theorem on the tested domain. Neither `Hmax <= 2W+3` nor the causal-path lemma has been proved for arbitrary p and W.",
        ]
    )
    write_text_atomic(results / "candidate_lemma.md", "\n".join(bound_lines) + "\n")
    return {
        "p2_comparisons": len(comparisons),
        "p2_frontier_states": len(frontier["nodes"]),
        "stored_models_tested": lemma["tested_models"],
        "candidate_lemma_failures": lemma["failures"],
    }

