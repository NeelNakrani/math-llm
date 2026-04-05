---
description: Expert Tool-Integrated Reasoning (TIR) for IMO-level math problems using Python and SymPy.
---

# math-tir-solver

**When activated:** 
Use this skill when developing or debugging solvers capable of creating and evaluating Python logic loops (TIR) to solve complex math problems.

## Guidelines
- Write the Python code concisely; focus on mathematical formulation and leveraging `sympy`.
- Use variables systematically; structure logic cleanly to run line-by-line without errors.
- Always output a clear `print(final_integer)` at the end of the script to extract the answer.
- Anticipate typical SymPy exceptions (timeout, unsolvable polynomial roots) and design robust fallbacks.
- Never loop infinitely; explicitly bound while loops or iterations.