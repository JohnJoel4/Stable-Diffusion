import torch, gradio as gr
from diffusers import AutoPipelineForText2Image
device="cuda" if torch.cuda.is_available() else "cpu"
dtype=torch.float16 if device=="cuda" else torch.float32
pipe=AutoPipelineForText2Image.from_pretrained("segmind/tiny-sd",torch_dtype=dtype,use_safetensors=True).to(device)
pipe.enable_attention_slicing()
def generate(prompt):
    if not prompt.strip(): raise gr.Error("Enter a prompt.")
    generator=torch.Generator(device=device).manual_seed(7)
    return pipe(prompt,num_inference_steps=25,guidance_scale=7.5,generator=generator).images[0]
gr.Interface(generate,gr.Textbox(lines=2,placeholder="Describe an image..."),gr.Image(),title="Stable Diffusion Text-to-Image").launch()
