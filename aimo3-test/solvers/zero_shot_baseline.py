"""
A simple zero-shot baseline for AIMO3 testing.
We will prompt the model with the LaTeX problem to get the answers directly.
"""

import csv
import os
import re
import sys

try:
    from .model_utility import load_text_generation_model
except ImportError:
    from model_utility import load_text_generation_model

# Attempt to load logger
try:
    from experiments.evaluation import EvalLogger
except ImportError:
    # Handle direct execution from inside solvers/ dir
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
    from experiments.evaluation import EvalLogger


DEFAULT_MODEL_NAME = os.getenv("AIMO_MODEL_NAME", "distilgpt2")
DEFAULT_SYSTEM_PROMPT = (
    "You are solving Olympiad-style math problems. "
    "Reason carefully and end with a single non-negative integer answer."
)


def _build_zero_shot_prompt(latex_problem):
    return (
        "Solve the following competition math problem.\n"
        "Return the final answer as a single non-negative integer on the last line.\n\n"
        f"Problem:\n{latex_problem}\n\n"
        "Final answer:"
    )


def _extract_final_answer(response_text):
    boxed_matches = re.findall(r"\\boxed\{(\d+)\}", response_text)
    if boxed_matches:
        return boxed_matches[-1]

    integer_matches = re.findall(r"(?<!\d)(\d+)(?!\d)", response_text)
    if integer_matches:
        return integer_matches[-1]

    return None

def run_zero_shot_eval(filepath="../data/reference.csv"):
    log_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "outputs"))
    eval_logger = EvalLogger(log_dir=log_dir)
    eval_logger.logger.info(f"Loading data from {filepath}...")
    
    if not os.path.exists(filepath):
        eval_logger.logger.error(f"Data file {filepath} not found.")
        return

    try:
        model = load_text_generation_model(DEFAULT_MODEL_NAME)
    except Exception as exc:
        eval_logger.logger.error(f"Unable to load model '{DEFAULT_MODEL_NAME}'.")
        eval_logger.logger.error(f"Details: {exc}")
        return

    with open(filepath, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            problem_id = row['id']
            latex_problem = row['problem']
            expected_answer = str(row['answer']).strip()

            prompt = _build_zero_shot_prompt(latex_problem)
            raw_response = model.generate(
                prompt,
                system_prompt=DEFAULT_SYSTEM_PROMPT,
                max_new_tokens=int(os.getenv("AIMO_MAX_NEW_TOKENS", "256")),
                temperature=float(os.getenv("AIMO_TEMPERATURE", "0.0")),
            )
            predicted_answer = _extract_final_answer(raw_response)

            is_correct = predicted_answer == expected_answer
            eval_logger.log_problem(
                problem_id=problem_id, 
                expected=expected_answer, 
                predicted=predicted_answer, 
                is_correct=is_correct,
                raw_response=raw_response
            )

    summary = eval_logger.save_summary()
    return summary["correct"], summary["total"]

if __name__ == "__main__":
    run_zero_shot_eval("aimo3-test/data/smoke_test.csv")
