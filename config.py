import os
from dotenv import load_dotenv

load_dotenv()

HF_ACCESS_TOKEN = os.getenv("HF_ACCESS_TOKEN")

INPUT_DIR = "data/input"
OUTPUT_DIR = "data/output"
os.makedirs(INPUT_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

PROMPT = "Describe this image in detail, in a single paragraph."

VALID_EXTENSIONS = (".jpg", ".jpeg", ".png", ".webp", ".bmp")

MODEL_ID = "Qwen/Qwen3-VL-8B-Instruct"  # or "Qwen/Qwen3-VL-2B-Instruct" for small GPUs

MAX_TOKENS = 128
# short caption: 64
# detailed_caption: 128
# large caption: 512
