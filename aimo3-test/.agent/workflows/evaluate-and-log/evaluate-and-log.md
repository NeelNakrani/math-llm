---
description: Stage 4 - Testing/Validation. Evaluate on all reference problems and log metrics.
---

# Evaluate and Log

Run this workflow once the solver is implemented.

1. Run the solver script against the entire validation set.
2. Compute accuracy and capture average latency.
3. Use the `experiment-logging` skill to ensure everything (predictions, score, failure cases) is saved into `experiments/experiment-YYYYMMDD-HHMM/`.
