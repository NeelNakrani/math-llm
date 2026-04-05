---
description: Best practices for generating Kaggle CSV submissions and manual upload checklists.
---

# kaggle-submission

**When activated:**
Use this to prepare final submission files predicting the integer answers for the public/private test splits.

## Guidelines
- Format output as a CSV containing `id` and `answer` columns identically matching `sample_submission.csv`.
- Validate that all `answer`s are integers (modulo 1000 if that is the competition rule).
- Ensure row order exactly matches `test.csv`.
- Create a backup of your generated submissions locally in `outputs/`.
