"""Sinh ảnh AI cho Day 17 trên Google Colab.

Cách dùng:
1. Colab → Runtime → Change runtime type → T4 GPU.
2. Dán toàn bộ file này vào một cell và chạy.
3. Nhập Hugging Face token khi được hỏi (ô nhập ẩn, token không được lưu vào notebook).
4. Chờ ~3–5 phút, file ai_images.zip tự tải về. Giải nén vào thư mục gốc của repo.

Ảnh được đặt tên g1_01.png, g2_01.png… theo đúng yêu cầu đề bài. Kèm provenance.json ghi model, prompt, seed.
"""
import json
import os
import subprocess
import sys
from getpass import getpass

subprocess.run([sys.executable, "-m", "pip", "install", "-q", "diffusers", "transformers", "accelerate"], check=True)

import torch  # noqa: E402
from diffusers import AutoPipelineForText2Image  # noqa: E402

MODEL = "stabilityai/sdxl-turbo"
N_PER_GROUP = 8          # sinh dư để loại ảnh hỏng, mỗi nhóm cần giữ ≥ 4
GROUPS = ["g1", "g2", "g3", "g4", "g5"]   # muốn sinh lại nhóm nào thì chỉ để nhóm đó
OUT = "ai_images"
PROMPTS = {
    "g1": "dashcam photo from a car, a yellow city bus parked at the right side of a Vietnamese residential street, "
          "a small child stepping out into the road from in front of the parked bus, shophouses, "
          "motorbikes parked on sidewalk, overcast daytime, realistic",
    "g2": "dashcam photo from a car, Hanoi street at night, heavy rain, two pedestrians with umbrellas crossing the road "
          "in front of the car, cars and a bus ahead with red taillights, wet road reflections, street lights, realistic",
    "g3": "dashcam photo from a car, narrow Vietnamese alley in daytime, several people walking, "
          "two cars parked along the wall, motorbikes, shophouses, overhead electric wires, realistic",
    "g4": "dashcam photo from a car, Vietnamese road in dense fog, a city bus and two cars ahead, "
          "a person standing on the roadside, low visibility, early morning, realistic",
    "g5": "dashcam photo from a car, crowded Vietnamese city street at rush hour, many pedestrians crossing, "
          "a city bus and several cars in traffic, motorbikes, evening, realistic",
}

assert torch.cuda.is_available(), "Chưa bật GPU: Runtime → Change runtime type → T4 GPU"
token = getpass("Hugging Face token (Enter để bỏ qua): ").strip() or None

pipe = AutoPipelineForText2Image.from_pretrained(
    MODEL, torch_dtype=torch.float16, variant="fp16", token=token).to("cuda")
pipe.set_progress_bar_config(disable=True)

os.makedirs(OUT, exist_ok=True)
log = []
for group in GROUPS:
    for i in range(1, N_PER_GROUP + 1):
        seed = 5000 + int(group[1]) * 100 + i
        image = pipe(PROMPTS[group], num_inference_steps=4, guidance_scale=0.0, width=1024, height=576,
                     generator=torch.Generator("cuda").manual_seed(seed)).images[0]
        name = f"{group}_{i:02d}.png"
        image.save(f"{OUT}/{name}")
        log.append({"file": name, "group": group, "model": MODEL, "prompt": PROMPTS[group], "seed": seed,
                    "steps": 4, "guidance_scale": 0.0, "size": [1024, 576]})
        print("ok", name, flush=True)

with open(f"{OUT}/provenance.json", "w", encoding="utf-8") as f:
    json.dump(log, f, indent=1, ensure_ascii=False)
subprocess.run(["zip", "-qr", "ai_images.zip", OUT], check=True)
print(f"Xong {len(log)} ảnh → ai_images.zip")
try:
    from google.colab import files
    files.download("ai_images.zip")
except ImportError:
    pass
