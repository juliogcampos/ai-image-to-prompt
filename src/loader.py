import os
from config import INPUT_DIR, VALID_EXTENSIONS


def load_images():
    for filename in os.listdir(INPUT_DIR):
        if filename.lower().endswith(VALID_EXTENSIONS):
            yield filename, os.path.join(INPUT_DIR, filename)
