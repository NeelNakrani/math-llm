# AIMO3 Competition Setup

This project uses the Antigravity Kaggle Sprint Cycle (AKSC) framework.

## Structure
- `solvers/` - core model and logic scripts.
- `experiments/` - running evaluations and pipelines.
- `data/` - datasets.
- `docs/` - project documentation and guides.
- `outputs/` - generated logs and results.
- `.agent/` - system workflows.
- `.human/` - human-in-the-loop task lists and references.

## Getting Started
The current reference approach uses a `zero_shot_baseline.py` in the solvers dir.
To run a local smoke test:
```bash
python solvers/zero_shot_baseline.py
```
