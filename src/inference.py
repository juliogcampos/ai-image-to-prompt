import torch
from config import PROMPT, MAX_TOKENS


def generate_caption(image, model, processor) -> str:
    messages = [
        {
            "role": "user",
            "content": [
                {"type": "image", "image": image},
                {"type": "text", "text": PROMPT},
            ],
        }
    ]

    inputs = processor.apply_chat_template(
        messages,
        tokenize=True,
        add_generation_prompt=True,
        return_dict=True,
        return_tensors="pt",
    ).to(model.device)

    with torch.no_grad():
        output_ids = model.generate(**inputs, max_new_tokens=MAX_TOKENS)

    output_ids = output_ids[:, inputs.input_ids.shape[1]:]

    caption = processor.batch_decode(
        output_ids,
        skip_special_tokens=True,
        clean_up_tokenization_spaces=False,
    )[0]

    return caption.strip()


def trim_incomplete_sentence(text: str) -> str:
    text = text.strip()

    last_period = text.rfind(".")
    if last_period == -1:
        return text

    return text[: last_period + 1]
