import torch
from huggingface_hub import login
from transformers import Qwen3VLForConditionalGeneration, AutoProcessor

from config import MODEL_ID, HF_ACCESS_TOKEN


def hf_login() -> None:
    if not HF_ACCESS_TOKEN:
        raise RuntimeError("HF_ACCESS_TOKEN not found in '.env' file")

    login(token=HF_ACCESS_TOKEN)


def load_model() -> tuple[Qwen3VLForConditionalGeneration, AutoProcessor]:
    model = Qwen3VLForConditionalGeneration.from_pretrained(
        MODEL_ID,
        dtype=torch.float16,
        device_map="auto",
    )

    processor = AutoProcessor.from_pretrained(MODEL_ID)
    return model, processor
