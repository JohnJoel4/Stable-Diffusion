# Stable Diffusion

[![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JohnJoel4/Stable-Diffusion/blob/main/notebooks/StableDiffusion_Experiment.ipynb)

## Overview

Generates an image from a natural-language prompt using a compact Stable Diffusion checkpoint suitable for experimentation.

- **Task:** Text-to-image generation
- **Pretrained checkpoint:** `segmind/tiny-sd`
- **Training:** This project uses existing pretrained weights for inference. It does not train or fine-tune the model.
- **Experiment notebook:** [Open in Google Colab](https://colab.research.google.com/github/JohnJoel4/Stable-Diffusion/blob/main/notebooks/StableDiffusion_Experiment.ipynb)

## Run the experiment

1. Open the Colab badge above.
2. Connect to your own Colab runtime. Select a GPU runtime when recommended and available.
3. Run the notebook cells from top to bottom.
4. Try additional inputs and prompts, then record the outputs and observations.

## What to investigate

- What does the model predict or generate?
- How does its output change across different inputs?
- How long does inference take in your runtime?
- What are its failure cases and practical limitations?

## Checkpoint format note

The `segmind/tiny-sd` run reported that no Safetensors checkpoint was available and the repository supplied standard PyTorch checkpoint weights. The notebook therefore sets `use_safetensors=False` so Diffusers can load the available checkpoint format. Only load checkpoint files from sources you trust.

## Limitations

Generation is stochastic and can produce artifacts or biased outputs. GPU is strongly recommended; CPU inference may be very slow.

## Model source

The notebook downloads the pretrained checkpoint from its upstream model repository when needed. Review the model card, license, and terms before redistribution or commercial use.

## Project status

The notebook and inference workflow are published for experimentation. Runtime results and evaluation findings will be added after the notebook has been executed and its outputs have been checked.
