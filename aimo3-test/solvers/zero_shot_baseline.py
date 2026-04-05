"""
A simple zero-shot baseline for AIMO3 testing.
We will prompt the model with the LaTeX problem to get the answers directly.
"""

import os
import re
import sys
from typing import Optional

try:
    from .model_utility import load_text_generation_model
    from .base_solver import BaseSolver
except ImportError:
    from model_utility import load_text_generation_model
    from base_solver import BaseSolver

try:
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
    from config import AIMO_MODEL_NAME, AIMO_MAX_NEW_TOKENS, AIMO_TEMPERATURE
except ImportError:
    AIMO_MODEL_NAME = os.getenv("AIMO_MODEL_NAME", "distilgpt2")
    AIMO_MAX_NEW_TOKENS = int(os.getenv("AIMO_MAX_NEW_TOKENS", "256"))
    AIMO_TEMPERATURE = float(os.getenv("AIMO_TEMPERATURE", "0.0"))


DEFAULT_SYSTEM_PROMPT = (
    "You are solving Olympiad-style math problems. "
    "Reason carefully and end with a single non-negative integer answer."
)


class ZeroShotBaseline(BaseSolver):
    """
    Zero-shot LLM approach passing the prompt directly to the underlying model
    without external tools.
    """

    def __init__(self, model_name: Optional[str] = None):
        name = model_name or AIMO_MODEL_NAME
        self.model = load_text_generation_model(name)

    def _build_zero_shot_prompt(self, latex_problem: str) -> str:
        return (
            "Solve the following competition math problem.\n"
            "Return the final answer as a single non-negative integer on the last line.\n\n"
            f"Problem:\n{latex_problem}\n\n"
            "Final answer:"
        )

    def _extract_final_answer(self, response_text: str) -> Optional[str]:
        boxed_matches = re.findall(r"\\boxed\{(\d+)\}", response_text)
        if boxed_matches:
            return boxed_matches[-1]

        integer_matches = re.findall(r"(?<!\d)(\d+)(?!\d)", response_text)
        if integer_matches:
            return integer_matches[-1]

        return None

    def solve(self, problem_latex: str) -> Optional[str]:
        """
        Prompts the model with the problem text and extracts the final integer answer.
        """
        prompt = self._build_zero_shot_prompt(problem_latex)
        try:
            raw_response = self.model.generate(
                prompt,
                system_prompt=DEFAULT_SYSTEM_PROMPT,
                max_new_tokens=AIMO_MAX_NEW_TOKENS,
                temperature=AIMO_TEMPERATURE,
            )
            self._last_raw_response = raw_response  # Store it for evaluation logging if needed
            return self._extract_final_answer(raw_response)
        except Exception as e:
            print(f"Error during model generation: {e}")
            self._last_raw_response = str(e)
            return None
