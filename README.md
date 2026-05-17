# Attention-all-you-need-coding-lab

Clean-room research reproduction scaffold. It includes a tiny dummy classification dataset, a baseline implementation, and pytest checks so agents can validate code before replacing the placeholder with the paper-specific method.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[test]
pytest
python -m reproduction_baseline data/dummy_dataset.csv
```

## Next steps

1. Replace or extend `data/dummy_dataset.csv` with the user-provided dataset.
2. Implement the paper method incrementally in `src/reproduction_baseline/`.
3. Add regression tests for preprocessing, training, and evaluation.
