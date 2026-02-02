from src.hf import hf_login, load_model
from src.loader import load_images
from src.preprocess import preprocess_image
from src.inference import generate_caption, trim_incomplete_sentence
from src.postprocess import save_caption


def main():
    hf_login()
    model, processor = load_model()

    for filename, image_path in load_images():
        print(f"Processing: {filename}")

        try:
            image = preprocess_image(image_path)
            caption = generate_caption(image, model, processor)
            caption = trim_incomplete_sentence(caption)
            output_path = save_caption(filename, caption)

            print(f"✔ Caption saved: {output_path}")

        except Exception as e:
            print(f"✖ Error {filename}: {e}")


if __name__ == "__main__":
    main()
