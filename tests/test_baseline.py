from pathlib import Path

from reproduction_baseline import load_dataset, majority_label


def test_dummy_dataset_majority_label() -> None:
    dataset = Path(__file__).resolve().parents[1] / "data" / "dummy_dataset.csv"
    rows = load_dataset(dataset)
    summary = majority_label(rows)

    assert summary.rows == 4
    assert summary.labels == ("negative", "positive")
    assert summary.majority == "negative"
