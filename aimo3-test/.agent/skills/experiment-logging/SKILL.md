---
description: Standardized logging schemas and metrics tracking for experiments.
---

# experiment-logging

**When activated:**
Always use this logging mechanism during testing, evaluation, and training.

## Guidelines
- Ensure that every experiment gets its own directory, e.g., `experiments/experiment-YYYYMMDD-HHMM/`.
- Log the executed code (e.g. `solver.py`), raw terminal outputs, and any metrics (score/10, average latency).
- Append results to a master tracker file or markdown file summarizing progress and lessons.
