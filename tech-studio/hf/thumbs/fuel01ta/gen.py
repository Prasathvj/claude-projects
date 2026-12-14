"""fuel01ta cover photo with SDXL-Turbo on CPU (Canva image generation was failing). Usage: python3 gen.py seed..."""
import sys, time, torch
from diffusers import AutoPipelineForText2Image
torch.set_num_threads(4)
NEG = "text, letters, words, watermark, logo, cartoon, illustration, 3d render, drawing, blurry, deformed, extra fingers, lowres"
P = ("professional photo, night petrol station, a shocked young Indian man with short black hair and light beard, "
     "mouth open, eyes wide, looking at camera, holding a fuel pump nozzle inserted into a car fuel tank, "
     "glowing cyan light at the nozzle tip, warm station lights, dark navy night sky in the upper part, "
     "cinematic lighting, sharp focus, real skin texture")
pipe = AutoPipelineForText2Image.from_pretrained("stabilityai/sdxl-turbo", dtype=torch.bfloat16, variant="fp16")
for sd in [int(s) for s in sys.argv[1:]]:
    t = time.time()
    img = pipe(prompt=P, negative_prompt=NEG, num_inference_steps=4, guidance_scale=0.0, width=576, height=1024,
               generator=torch.Generator().manual_seed(sd)).images[0]
    img.save(f'f_{sd}.png'); print(sd, round(time.time() - t), 's', flush=True)
