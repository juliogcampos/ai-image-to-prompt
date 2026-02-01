from PIL import Image


def preprocess_image(image_path):
    return Image.open(image_path).convert("RGB")
