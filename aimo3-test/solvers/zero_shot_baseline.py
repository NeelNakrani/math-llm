"""
A simple zero-shot baseline for AIMO3 testing.
We will prompt the model with the LaTeX problem to get the answers directly.
"""

import os
import sys
from typing import Optional

try:
    from .model_utility import load_text_generation_model
    from .base_solver import BaseSolver
    from .prompts import DEFAULT_SYSTEM_PROMPT, extract_final_answer, get_zero_shot_prompt
except ImportError:
    from model_utility import load_text_generation_model
    from base_solver import BaseSolver
    from prompts import DEFAULT_SYSTEM_PROMPT, extract_final_answer, get_zero_shot_prompt

try:
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
    from config import (
        AIMO_MAX_NEW_TOKENS,
        AIMO_MODEL_NAME,
        AIMO_TEMPERATURE,
        AIMO_TOP_P,
        AIMO_USE_FEW_SHOT,
    )
except ImportError:
    AIMO_MODEL_NAME = os.getenv("AIMO_MODEL_NAME", "distilgpt2")
    AIMO_MAX_NEW_TOKENS = int(os.getenv("AIMO_MAX_NEW_TOKENS", "256"))
    AIMO_TEMPERATURE = float(os.getenv("AIMO_TEMPERATURE", "0.0"))
    AIMO_TOP_P = float(os.getenv("AIMO_TOP_P", "0.95"))
    AIMO_USE_FEW_SHOT = os.getenv("AIMO_USE_FEW_SHOT", "0").lower() in {"1", "true", "yes"}


class ZeroShotBaseline(BaseSolver):
    """
    Zero-shot LLM approach passing the prompt directly to the underlying model
    without external tools.
    """

    def __init__(self, model_name: Optional[str] = None, use_few_shot: bool = False):
        name = model_name or AIMO_MODEL_NAME
        self.model = load_text_generation_model(name)
        self.use_few_shot = use_few_shot or AIMO_USE_FEW_SHOT
        self._last_raw_response = ""

    def _build_zero_shot_prompt(self, latex_problem: str) -> str:
        return get_zero_shot_prompt(latex_problem, use_few_shot=self.use_few_shot)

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
                top_p=AIMO_TOP_P,
            )
            self._last_raw_response = raw_response
            return extract_final_answer(raw_response)
        except Exception as e:
            print(f"Error during model generation: {e}")
            self._last_raw_response = str(e)
            return None
