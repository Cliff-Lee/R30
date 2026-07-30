"""Secondary exact product-state diagnostics for selected fibre examples."""

from __future__ import annotations

from collections import Counter
from collections.abc import Mapping
from typing import Any

from .rule30_literal import Bit, product_state_rows


def product_diagnostics(
    initial: Mapping[int, int | bool],
    time_shift: int,
    inclusive_depth: int,
) -> dict[str, Any]:
    """Count exact ``00,01,10,11`` product cells on occupied row unions."""

    rows = product_state_rows(initial, time_shift, inclusive_depth)
    records = []
    for time, row in enumerate(rows):
        counts = Counter(row.values())
        records.append(
            {
                "time": time,
                "counts": {
                    f"{first}{second}": counts[(first, second)]
                    for first in (0, 1)
                    for second in (0, 1)
                },
                "centre": row.get(0, (0, 0)),
                "defect_positions": sorted(
                    position
                    for position, pair in row.items()
                    if pair[0] != pair[1]
                ),
            }
        )
    return {
        "status": "OBSERVED",
        "role": "secondary diagnostic only",
        "time_shift": time_shift,
        "inclusive_depth": inclusive_depth,
        "rows": records,
    }
