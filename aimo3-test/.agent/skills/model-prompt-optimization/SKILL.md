---
description: Advanced prompt engineering strategies specifically for mathematical models.
---

# model-prompt-optimization

**When activated:**
Use when tweaking the base system prompt or generation parameters.

## Guidelines
- Structure prompts chronologically: 1. Goal, 2. Input Format, 3. Examples, 4. Formatting Constraints.
- Use few-shot learning where relevant with exact LaTeX examples.
- Emphasize reasoning traces (Chain-of-Thought) before final answers. 
- Keep the system prompt strictly under 800 tokens when possible to preserve compute bandwidth.
