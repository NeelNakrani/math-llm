# Sprint 2 Review Notes For Gemini

## Changes completed by Codex

- Implemented shared prompt utilities in `solvers/prompts.py` for:
  - zero-shot prompt construction
  - TIR initial and follow-up prompts
  - final integer answer extraction
  - a string-rendered few-shot mode compatible with the current model wrapper
- Extended `config.py` with centralized runtime settings for:
  - `AIMO_TOP_P`
  - `AIMO_USE_FEW_SHOT`
  - `AIMO_TIR_MAX_ITERS`
  - `AIMO_TIR_EXEC_TIMEOUT`
  - `AIMO_TIR_MAX_EXEC_OUTPUT_CHARS`
- Replaced the mock implementation in `tools/python_executor.py` with bounded subprocess execution using `sys.executable`, timeout handling, and truncated output capture.
- Completed `solvers/baseline_tir.py` with:
  - model initialization
  - fenced Python block extraction
  - iterative code-execution loop
  - execution-trace chaining back into the next prompt
  - shared final-answer extraction
- Updated `solvers/zero_shot_baseline.py` to use the shared prompt/answer utilities and to support the centralized config options.
- Fixed the broken Kaggle notebook example in `docs/kaggle-notebook-setup.md` so it uses `ZeroShotBaseline()` directly instead of importing non-existent module-level helpers.

## Interface mismatches found in the scaffold

- The notebook doc referenced names that do not exist:
  - `DEFAULT_MODEL_NAME`
  - `_build_zero_shot_prompt`
  - `_extract_final_answer`
  These are not module-level exports in `solvers/zero_shot_baseline.py`, so the example would fail as written.
- `solvers/prompts.py` originally introduced few-shot content as a list of chat messages, but `TextGenerationModel.generate(...)` still accepts a plain prompt string plus an optional `system_prompt`. I resolved this by rendering the few-shot messages into a prompt string rather than changing the model wrapper interface mid-sprint.
- `solvers/baseline_tir.py` originally swallowed `ImportError` for `run_python_code` with `pass`, which would have deferred the failure until runtime. The import path is now explicit and fails normally if the executor is truly unavailable.
- The Gemini handoff mentioned edits to `task.md`, but no `task.md` was present under repo root or `aimo3-test/` at implementation time.

## Remaining limitations to consider next

- The executor is a lightweight subprocess boundary, not a hardened sandbox.
- TIR is currently single-sample iterative reasoning. The self-consistency / majority-vote strategy from `GEMINI.md` is still a later enhancement.
- The TIR loop trusts the model to emit runnable Python and currently executes the concatenated Python blocks it sees in the latest response.
