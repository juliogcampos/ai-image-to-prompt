from PIL import Image, ImageFile


def preprocess_image(image_path) -> ImageFile:
    return Image.open(image_path).convert("RGB")
