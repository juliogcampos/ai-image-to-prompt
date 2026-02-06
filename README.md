# AI Image-to-Prompt

- This application, developed in Python, uses artificial intelligence to generate captions for images using the vision language model: [Qwen3-VL-8B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct).
- It automatically generates captions for images stored in the "**data/input**" repository. The generated captions are saved in the "**data/output**" repository.

## Configurations

### Hardware

- GPU: [NVIDIA GeForce RTX 5060 Ti (16 GB)](https://www.nvidia.com/pt-br/geforce/graphics-cards/50-series/rtx-5060-family/)

### Software

- Python version: **3.12.10**. Install Python 3.10 or later in: [https://www.python.org/downloads/](https://www.python.org/downloads/)
- CUDA Version: **13.1**. Install CUDA Toolkit 13.1 or later in: [https://developer.nvidia.com/cuda-downloads](https://developer.nvidia.com/cuda-downloads)

## Hugging Face Credentials

- Get your access at Hugging Face: [https://huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
- Put your access token in **".env "copy"** file. Change the "XXXXXXXXXXXXXXXXXXXXXXXXXX" by your token
- Important! Rename "**.env copy**" for "**.env**"

## Installation

- Create a virtual enviroment (venv) with the command:

```bash
    python -m venv .venv
```

- Activate your .venv with this command:

```bash
    .venv\scripts\activate
```

- Now, run the command for install the python packages:

```bash
    pip install -r requirements.txt
```

### Install PyTorch

- Latest stable PyTorch requires Python 3.10 or later!
- Check your CUDA version executing the command:

```bash
    nvidia-smi
```

- For **CUDA 13.0** version, run this command:

```bash
    pip3 install torch torchvision --index-url https://download.pytorch.org/whl/cu130
```

- Check for support for other versions at: [https://pytorch.org/](https://pytorch.org/).

## Execution

- Run the application with this command:

```bash
    python run.py
```

## Demonstration

- **Image** (demo.jpeg):
  ![Demo image](./data/input/demo.jpeg)
- **Caption** (demo.txt): On a serene beach at either sunrise or sunset, a young woman with long, dark hair sits cross-legged in the sand, smiling warmly as she interacts with a golden Labrador Retriever. The dog, wearing a colorful patterned harness and attached to a red leash, sits attentively and raises its front paw to gently touch the woman’s outstretched hand, suggesting a moment of affectionate play or training. The woman, dressed in a plaid shirt and dark pants, wears a white watch and appears to be offering a small treat or toy from her other hand.

## Observations

- You can use a smaller version of the model if your GPU is unable to load it. Simply access the "**config.py**" file in root directory and set the "**MODEL_ID**" variable to "**Qwen/Qwen3-VL-2B-Instruct**", which requires less VRAM. See more details about this model in: [https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct). This model is compatible with NVIDIA GeForce GTX 1650, which has 4GB of VRAM. You can also test other Hugging Face models!
- You can increase the caption length by changing the value of the **MAX_TOKENS** variable in the **config.py** file. Keep in mind that increasing the value will require more memory from your GPU.
