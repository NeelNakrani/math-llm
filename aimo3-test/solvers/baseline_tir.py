"""
Tool-Integrated Reasoning base solver scaffold.
"""

import os
import re
import sys
from typing import Optional

try:
    from .base_solver import BaseSolver
    from .model_utility import load_text_generation_model
    from .prompts import (
        DEFAULT_SYSTEM_PROMPT,
        extract_final_answer,
        get_tir_initial_prompt,
        get_tir_observation_prompt,
    )
except ImportError:
    from base_solver import BaseSolver
    from model_utility import load_text_generation_model
    from prompts import (
        DEFAULT_SYSTEM_PROMPT,
        extract_final_answer,
        get_tir_initial_prompt,
        get_tir_observation_prompt,
    )

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

try:
    from config import (
        AIMO_MAX_NEW_TOKENS,
        AIMO_MODEL_NAME,
        AIMO_TEMPERATURE,
        AIMO_TIR_EXEC_TIMEOUT,
        AIMO_TIR_MAX_EXEC_OUTPUT_CHARS,
        AIMO_TIR_MAX_ITERS,
        AIMO_TOP_P,
    )
except ImportError:
    AIMO_MODEL_NAME = os.getenv("AIMO_MODEL_NAME", "distilgpt2")
    AIMO_MAX_NEW_TOKENS = int(os.getenv("AIMO_MAX_NEW_TOKENS", "256"))
    AIMO_TEMPERATURE = float(os.getenv("AIMO_TEMPERATURE", "0.0"))
    AIMO_TOP_P = float(os.getenv("AIMO_TOP_P", "0.95"))
    AIMO_TIR_MAX_ITERS = int(os.getenv("AIMO_TIR_MAX_ITERS", "3"))
    AIMO_TIR_EXEC_TIMEOUT = int(os.getenv("AIMO_TIR_EXEC_TIMEOUT", "15"))
    AIMO_TIR_MAX_EXEC_OUTPUT_CHARS = int(os.getenv("AIMO_TIR_MAX_EXEC_OUTPUT_CHARS", "4000"))

try:
    from tools.python_executor import run_python_code
except ImportError:
    from ..tools.python_executor import run_python_code

class BaselineTIR(BaseSolver):
    """
    A foundational setup for executing code in loops.
    """
    def __init__(self, model_name: Optional[str] = None):
        name = model_name or AIMO_MODEL_NAME
        self.model = load_text_generation_model(name)
        self.max_iters = AIMO_TIR_MAX_ITERS
        self.exec_timeout = AIMO_TIR_EXEC_TIMEOUT
        self.max_exec_output_chars = AIMO_TIR_MAX_EXEC_OUTPUT_CHARS
        self._last_raw_response = ""
        self._last_execution_output = ""

    def _extract_code_blocks(self, text: str) -> Optional[str]:
        matches = re.findall(r"```python\s*(.*?)```", text, flags=re.DOTALL | re.IGNORECASE)
        if not matches:
            return None
        cleaned_blocks = [block.strip() for block in matches if block.strip()]
        if not cleaned_blocks:
            return None
        return "\n\n".join(cleaned_blocks)

    def solve(self, problem_latex: str) -> Optional[str]:
        prompt = get_tir_initial_prompt(problem_latex)
        last_response = ""
        self._last_raw_response = ""
        self._last_execution_output = ""

        for _ in range(self.max_iters):
            raw_response = self.model.generate(
                prompt,
                system_prompt=DEFAULT_SYSTEM_PROMPT,
                max_new_tokens=AIMO_MAX_NEW_TOKENS,
                temperature=AIMO_TEMPERATURE,
                top_p=AIMO_TOP_P,
            )
            self._last_raw_response = raw_response
            last_response = raw_response

            answer = extract_final_answer(raw_response)
            code_to_run = self._extract_code_blocks(raw_response)

            if answer is not None and code_to_run is None:
                return answer

            if code_to_run is None:
                return answer

            execution_output = run_python_code(
                code_to_run,
                timeout=self.exec_timeout,
                max_output_chars=self.max_exec_output_chars,
            )
            self._last_execution_output = execution_output
            prompt = get_tir_observation_prompt(prompt, raw_response, execution_output)

        return extract_final_answer(last_response)
