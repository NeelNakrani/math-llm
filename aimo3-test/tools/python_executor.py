"""
Isolates arbitrary execution of Python code block into a subprocess timeout sandbox.
"""

import subprocess
import sys

def _truncate(text: str, limit: int) -> str:
    if len(text) <= limit:
        return text
    return text[: limit - 15] + "\n...[truncated]"


def run_python_code(code_string: str, timeout: int = 15, max_output_chars: int = 4000) -> str:
    """
    Executes the given python code block securely in an isolated subprocess.
    Returns the stdout and stderr in a compact combined string.
    """
    try:
        completed = subprocess.run(
            [sys.executable, "-c", code_string],
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout or ""
        stderr = exc.stderr or ""
        timeout_output = (
            f"Execution timed out after {timeout} seconds.\n"
            f"STDOUT:\n{stdout.strip() or '<empty>'}\n"
            f"STDERR:\n{stderr.strip() or '<empty>'}"
        )
        return _truncate(timeout_output, max_output_chars)
    except Exception as exc:
        return _truncate(f"Execution failed before start: {exc}", max_output_chars)

    stdout = (completed.stdout or "").strip()
    stderr = (completed.stderr or "").strip()

    if completed.returncode == 0:
        output = stdout or "<no stdout>"
        return _truncate(output, max_output_chars)

    failure_output = (
        f"Execution failed with return code {completed.returncode}.\n"
        f"STDOUT:\n{stdout or '<empty>'}\n"
        f"STDERR:\n{stderr or '<empty>'}"
    )
    return _truncate(failure_output, max_output_chars)
