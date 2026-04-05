---
description: Guidelines for setting up sampling and majority vote logic (Self-Consistency) ensemble methods.
---

# self-consistency-voting

**When activated:**
Use this skill whenever aggregating multiple generated outputs to find the consensus answer.

## Guidelines
- For math generation, set `temperature=0.7` to `1.0` and sample 8-16 answers.
- Implement a robust parsing step to extract exactly the final integer from every sample.
- Use Python's `collections.Counter` to find the majority valid answer.
- Handle edge cases: ties, empty answers, non-numeric extraction failures, and format variations.
- Provide logging of the voting distribution so we can diagnose generation spread.
