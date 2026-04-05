import os

AIMO_MODEL_NAME = os.getenv("AIMO_MODEL_NAME", "distilgpt2")
AIMO_DEVICE_MAP = os.getenv("AIMO_DEVICE_MAP", "auto")
AIMO_MAX_NEW_TOKENS = int(os.getenv("AIMO_MAX_NEW_TOKENS", "256"))
AIMO_TEMPERATURE = float(os.getenv("AIMO_TEMPERATURE", "0.0"))
