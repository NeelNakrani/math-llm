# Helper Information

This document contains miscellaneous notes, references, and ongoing improvements for the project.

## Code Quality Improvements
- **Typed Signatures**: Use type hints (from the `typing` module) for all new functions.
- **Documentation**: Add descriptive docstrings to complex logic blocks and extraction scripts.
- **Separation of Concerns**: Keep prompt engineering logic separated from core model loading and evaluation utility scripts.
- **Error Handling**: Build robust error handling for unexpected LLM generations that fail string-matching.

## Architecture Improvements
- **Abstract Interfaces**: Define abstract base classes for solvers if we proceed to add multiple solver types (e.g., zero-shot vs TIR-based).
- **Configuration Management**: Store all config variables (`AIMO_MODEL_NAME`, paths) in a config file (`config.yaml`) or a dedicated `config.py` structure rather than relying heavily on scattered `os.getenv`.
- **Modular Evaluation**: The evaluation and logging framework should be decoupled from the solver definition. A solver should just take `text` and return an `answer`, while `evaluation.py` manages the looping over CSV data.
