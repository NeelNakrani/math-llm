import os

# Detect Kaggle environment presence
IS_KAGGLE = "KAGGLE_KERNEL_RUN_TYPE" in os.environ

if IS_KAGGLE:
    DEFAULT_MODEL = "Qwen/Qwen2.5-Math-7B-Instruct"
else:
    DEFAULT_MODEL = "distilgpt2"

AIMO_MODEL_NAME = os.getenv("AIMO_MODEL_NAME", DEFAULT_MODEL)
AIMO_DEVICE_MAP = os.getenv("AIMO_DEVICE_MAP", "auto")
AIMO_MAX_NEW_TOKENS = int(os.getenv("AIMO_MAX_NEW_TOKENS", "256"))
AIMO_TEMPERATURE = float(os.getenv("AIMO_TEMPERATURE", "0.0"))
AIMO_TOP_P = float(os.getenv("AIMO_TOP_P", "0.95"))
AIMO_USE_FEW_SHOT = os.getenv("AIMO_USE_FEW_SHOT", "0").lower() in {"1", "true", "yes"}
AIMO_TIR_MAX_ITERS = int(os.getenv("AIMO_TIR_MAX_ITERS", "3"))
AIMO_TIR_EXEC_TIMEOUT = int(os.getenv("AIMO_TIR_EXEC_TIMEOUT", "15"))
AIMO_TIR_MAX_EXEC_OUTPUT_CHARS = int(os.getenv("AIMO_TIR_MAX_EXEC_OUTPUT_CHARS", "4000"))
