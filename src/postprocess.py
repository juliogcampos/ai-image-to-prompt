import os
from config import OUTPUT_DIR


def save_caption(filename, caption) -> str:
    name, _ = os.path.splitext(filename)
    output_path = os.path.abspath(os.path.join(OUTPUT_DIR, f"{name}.txt"))

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(caption)

    return output_path
