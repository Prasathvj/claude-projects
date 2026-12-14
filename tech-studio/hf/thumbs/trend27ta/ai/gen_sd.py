"""Photo-real thumbnail plates with SDXL-Turbo on CPU (free, local). Usage: python3 gen_sd.py <key> [seed ...]"""
import sys, time, torch
from diffusers import AutoPipelineForText2Image
torch.set_num_threads(4)
NEG = "text, letters, words, watermark, logo, cartoon, illustration, 3d render, drawing, blurry, deformed, extra fingers, lowres"
P = {
 'a': "macro product photograph of one computer RAM memory stick, plain green circuit board, eight black chips, gold pins, no labels, no stickers, placed on the right side, glowing hot red and orange like it is burning, sparks flying, empty dark navy blue background on the left, cyan rim light, dramatic studio lighting, ultra sharp",
 'b': "cinematic film still, a sleek white humanoid robot with a glossy face standing in a dark modern kitchen on the right side, behind it a shadowy man wearing a glowing purple virtual reality headset holding up his hands controlling it, glowing purple threads from his fingers to the robot like a puppet, empty dark area on the left, moody purple and teal light",
 'c': "epic photograph of planet earth from space at night, glowing city lights over India, a big satellite with gold foil and blue solar panels on the right, deep black space on the left, dramatic sun flare, ultra detailed",
 'r': "product photograph of a single long desktop computer RAM memory module, thin rectangular green printed circuit board with a row of black memory chips and a long row of gold contacts along the bottom edge, isolated on a plain white background, straight side view, sharp, high detail",
 'p1': "professional photo of a surprised young Indian man with short black hair and a light beard, mouth wide open, eyes wide open, wearing a red polo shirt, plain light grey studio background, soft studio lighting, waist up, sharp focus, real skin texture",
 'p2': "professional photo of a confident smiling young Indian woman with long black hair, wearing a black business suit and white shirt, pointing to the right with her index finger, plain light grey studio background, waist up, studio lighting, sharp focus",
 'p3': "professional photo of a shocked young Indian man with a short beard, wearing a plain white t-shirt, mouth wide open in shock, eyes wide, plain light grey studio background, studio lighting, waist up, sharp focus, real skin texture",
 'f': "close-up portrait photograph of a shocked young Indian man in his twenties, mouth wide open, eyes wide open, both hands on his cheeks, black t-shirt, bright studio light on face, dark blue background, sharp focus, real skin texture",
}
pipe = AutoPipelineForText2Image.from_pretrained("stabilityai/sdxl-turbo", dtype=torch.bfloat16, variant="fp16")
key = sys.argv[1]; seeds = [int(s) for s in sys.argv[2:]] or [1]
for sd in seeds:
    t = time.time()
    img = pipe(prompt=P[key], negative_prompt=NEG, num_inference_steps=4, guidance_scale=0.0, width=1024, height=576,
               generator=torch.Generator().manual_seed(sd)).images[0]
    img.save(f'{key}_{sd}.png'); print(key, sd, round(time.time() - t), 's', flush=True)
