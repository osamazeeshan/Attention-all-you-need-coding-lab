"""Dummy-dataset baseline used to smoke-test reproduction work."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class DatasetSummary:
    rows: int
    labels: tuple[str, ...]
    majority: str


def load_dataset(path: str | Path) -> list[dict[str, str]]:
    with Path(path).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def majority_label(rows: list[dict[str, str]], label_column: str = "label") -> DatasetSummary:
    if not rows:
        raise ValueError("dataset must contain at least one row")
    counts: dict[str, int] = {}
    for row in rows:
        label = row[label_column]
        counts[label] = counts.get(label, 0) + 1
    majority = sorted(counts.items(), key=lambda item: (-item[1], item[0]))[0][0]
    return DatasetSummary(rows=len(rows), labels=tuple(sorted(counts)), majority=majority)


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Summarize a reproduction dataset.")
    parser.add_argument("dataset", type=Path)
    args = parser.parse_args()
    print(majority_label(load_dataset(args.dataset)))


if __name__ == "__main__":
    main()
