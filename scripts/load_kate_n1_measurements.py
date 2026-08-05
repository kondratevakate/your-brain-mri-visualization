#!/usr/bin/env python3
"""Load Kate n=1 2026 measurement summaries for visualization/reporting.

This script intentionally reads small derived CSV tables only. It does not touch
raw MRI volumes, FreeSurfer subject folders, or any face-reconstructable data.
"""

from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MEASUREMENTS = ROOT / "data" / "kate_n1_2026" / "measurement_summary.csv"


def load_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def as_nested_summary(rows: list[dict[str, str]]) -> dict[str, Any]:
    summary: dict[str, Any] = {
        "dataset": "kate_n1_2026",
        "branches": defaultdict(lambda: defaultdict(list)),
    }

    for row in rows:
        branch = row["branch"]
        family = row["metric_family"]
        summary["branches"][branch][family].append(
            {
                "metric": row["metric"],
                "value": _parse_value(row["value"]),
                "unit": row["unit"],
                "comparison": row["comparison"],
                "interpretation": row["interpretation"],
                "source_file": row["source_file"],
            }
        )

    summary["branches"] = {
        branch: dict(families) for branch, families in summary["branches"].items()
    }
    return summary


def _parse_value(value: str) -> int | float | str:
    try:
        as_float = float(value)
    except ValueError:
        return value
    if as_float.is_integer():
        return int(as_float)
    return as_float


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--measurements",
        type=Path,
        default=DEFAULT_MEASUREMENTS,
        help="Path to measurement_summary.csv",
    )
    parser.add_argument(
        "--format",
        choices=("json", "table"),
        default="json",
        help="Output format",
    )
    args = parser.parse_args()

    rows = load_rows(args.measurements)
    if args.format == "json":
        print(json.dumps(as_nested_summary(rows), indent=2, sort_keys=True))
    else:
        for row in rows:
            print(
                f"{row['branch']}\t{row['metric_family']}\t"
                f"{row['metric']}\t{row['value']} {row['unit']}"
            )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

