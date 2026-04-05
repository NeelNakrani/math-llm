# Sprint Discussions Talking Points

## 1. Retrospective (Stage 5)
Run this after a sprint concludes to determine what's working and what's not.

**Key Topics:**
- **Pipeline Stability**: Did the smoke test run flawlessly from end-to-end? (Data iteration -> Prompting -> Answer extraction -> Verification -> Logging).
- **Code Quality**: Discuss the recent refactor. Does the separation of the `evaluation.py` loop and `BaseSolver` interface provide the flexibility needed for introducing TIR-based models?
- **Current Limitations**: DistilGPT2 is producing non-sensical or poorly formatted answers that break regex extractors. Should we shift focus to prompt-tuning, try few-shot prompting, or do we prioritize scaling up to Qwen/Llama first?
- **Action Item**: Suggest one concrete improvement for the next sprint (e.g., Implementing the code-execution tool logic in our base model).

## 2. Next Sprint Planning (Stage 1)
Run this to formally outline the upcoming phase goals.

**Key Topics:**
- **Goal Selection**: E.g., Set up a proper TIR (Tool-Integrated Reasoning) framework for script execution based on `baseline_tir.py`.
- **Hypothesis Evaluation**: 
  - *Hypothesis A*: Upgrading the LLM scale to Qwen2.5-Math will drastically improve zero-shot regex extraction.
  - *Hypothesis B*: Focusing exclusively on code generation & execution environments (TIR) bypasses the need for high-end reasoning. (RECOMMENDED)
- **Action Plan Execution**:
  1. Complete code scaffolding for TIR execution.
  2. Map out a robust sandboxed `run_command` environment for generated python code.
  3. Validate against a local subset (`smoke_test.csv`).
