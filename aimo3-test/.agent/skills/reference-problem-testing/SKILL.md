---
description: Pipeline and logic for testing submissions using known reference problems.
---

# reference-problem-testing

**When activated:**
Use this skill when checking the solver performance against the provided 10 AIMO3 reference problems.

## Guidelines
- Validate against the pre-parsed LaTeX JSON/CSV files precisely matching the Kaggle test set structure.
- Output a confusion matrix or list of pass/fail along with the failure reason (e.g., parsing, logic, timeout).
- Aim to achieve 0-shot accuracy first, then iterate with TIR.
