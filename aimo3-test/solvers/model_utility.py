"""
Utility helpers for loading local text-generation models used by solver baselines.
"""

import os
from typing import Optional, Any, Dict

class TextGenerationModel:
    """
    A unified wrapper for a Hugging Face text-generation model and its tokenizer.
    """
    def __init__(self, model: Any, tokenizer: Any):
        self.model = model
        self.tokenizer = tokenizer

    def _build_input_text(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """
        Constructs the final input string by applying the tokenizer's chat template
        if available, otherwise falls back to a simple string concatenation.
        """
        chat_template = getattr(self.tokenizer, "chat_template", None)
        if hasattr(self.tokenizer, "apply_chat_template") and chat_template:
            messages = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            messages.append({"role": "user", "content": prompt})
            try:
                return self.tokenizer.apply_chat_template(
                    messages,
                    tokenize=False,
                    add_generation_prompt=True,
                )
            except Exception:
                pass

        if system_prompt:
            return f"{system_prompt}\n\n{prompt}"
        return prompt

    def generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        max_new_tokens: int = 256,
        temperature: float = 0.0,
        top_p: float = 0.95,
    ) -> str:
        """
        Generates text output from the underlying model based on the given prompt.
        """
        import torch

        input_text = self._build_input_text(prompt, system_prompt=system_prompt)
        model_inputs = self.tokenizer(input_text, return_tensors="pt")

        device = next(self.model.parameters()).device
        model_inputs = {key: value.to(device) for key, value in model_inputs.items()}

        do_sample = temperature > 0.0
        generation_kwargs: Dict[str, Any] = {
            "max_new_tokens": max_new_tokens,
            "do_sample": do_sample,
            "pad_token_id": self.tokenizer.pad_token_id,
        }
        if do_sample:
            generation_kwargs["temperature"] = temperature
            generation_kwargs["top_p"] = top_p

        with torch.no_grad():
            generated = self.model.generate(**model_inputs, **generation_kwargs)

        prompt_length = model_inputs["input_ids"].shape[-1]
        completion_tokens = generated[0][prompt_length:]
        return self.tokenizer.decode(completion_tokens, skip_special_tokens=True).strip()


def load_text_generation_model(
    model_name: str,
    device_map: Optional[str] = None,
    torch_dtype: str = "auto",
    trust_remote_code: bool = False,
) -> TextGenerationModel:
    """
    Loads a pretrained causal language model and tokenizer from Hugging Face.
    """
    try:
        from transformers import AutoModelForCausalLM, AutoTokenizer
    except ImportError as exc:
        raise ImportError(
            "transformers is required to load a text-generation model. "
            "Install it with `pip install transformers`."
        ) from exc

    tokenizer = AutoTokenizer.from_pretrained(
        model_name,
        trust_remote_code=trust_remote_code,
    )
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token = tokenizer.eos_token

    try:
        # Import centralized config if available
        import sys
        sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
        from config import AIMO_DEVICE_MAP
        resolved_device_map = device_map or AIMO_DEVICE_MAP
    except ImportError:
        resolved_device_map = device_map or os.getenv("AIMO_DEVICE_MAP", "auto")

    model = AutoModelForCausalLM.from_pretrained(
        model_name,
        torch_dtype=torch_dtype,
        device_map=resolved_device_map,
        trust_remote_code=trust_remote_code,
    )

    return TextGenerationModel(model=model, tokenizer=tokenizer)
