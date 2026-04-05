"""
Core definition of prompts and few-shot examples for solvers.
"""

import re
from typing import List, Optional

DEFAULT_SYSTEM_PROMPT = (
    "You are solving Olympiad-style math problems. "
    "Reason carefully, use exact arithmetic when possible, "
    "and end with a single non-negative integer answer."
)

FEW_SHOT_EXAMPLES = [
    {
        "role": "user",
        "content": "Solve the following competition math problem.\nReturn the final answer as a single non-negative integer on the last line.\n\nProblem:\nCalculate 2+2.\n\nFinal answer:"
    },
    {
        "role": "assistant",
        "content": "Let's think step by step. We know that 2 plus 2 equals 4.\n\n\\boxed{4}"
    }
]

def prep_few_shot_context(messages_list: list) -> list:
    """Prepend the few shot examples to the current active conversation block."""
    return FEW_SHOT_EXAMPLES + messages_list


def _render_messages(messages_list: List[dict]) -> str:
    rendered_chunks = []
    for message in messages_list:
        role = str(message.get("role", "user")).upper()
        content = str(message.get("content", "")).strip()
        rendered_chunks.append(f"{role}:\n{content}")
    return "\n\n".join(rendered_chunks)


def get_zero_shot_prompt(latex_problem: str, use_few_shot: bool = False) -> str:
    user_message = {
        "role": "user",
        "content": (
            "Solve the following competition math problem.\n"
            "Return the final answer as a single non-negative integer on the last line.\n\n"
            f"Problem:\n{latex_problem}\n\n"
            "Final answer:"
        ),
    }

    if use_few_shot:
        return _render_messages(prep_few_shot_context([user_message]))

    return (
        "Solve the following competition math problem.\n"
        "Return the final answer as a single non-negative integer on the last line.\n\n"
        f"Problem:\n{latex_problem}\n\n"
        "Final answer:"
    )


def get_tir_initial_prompt(latex_problem: str) -> str:
    return (
        "Solve the following competition math problem.\n"
        "You may write Python code inside ```python``` blocks when calculation helps.\n"
        "If you write code, ensure it prints the needed intermediate or final result.\n"
        "After reasoning, end with the final answer as \\boxed{n} where n is a non-negative integer.\n\n"
        f"Problem:\n{latex_problem}"
    )


def get_tir_observation_prompt(
    transcript: str,
    previous_response: str,
    execution_output: str,
) -> str:
    return (
        f"{transcript.rstrip()}\n\n"
        "Assistant response:\n"
        f"{previous_response.rstrip()}\n\n"
        "Execution result from the Python block:\n"
        "```text\n"
        f"{execution_output.strip()}\n"
        "```\n\n"
        "Continue solving the problem. "
        "If you need more computation, provide another ```python``` block. "
        "Otherwise, give the final answer as \\boxed{n}."
    )


def extract_final_answer(response_text: str) -> Optional[str]:
    boxed_matches = re.findall(r"\\boxed\{(\d+)\}", response_text)
    if boxed_matches:
        return boxed_matches[-1]

    final_line_matches = re.findall(r"(?im)^(?:final answer\s*[:\-]?\s*)?(\d+)\s*$", response_text)
    if final_line_matches:
        return final_line_matches[-1]

    integer_matches = re.findall(r"(?<!\d)(\d+)(?!\d)", response_text)
    if integer_matches:
        return integer_matches[-1]

    return None
