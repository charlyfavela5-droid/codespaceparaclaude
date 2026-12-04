"""Qwen-Image-Edit-2511 (Apache-2.0) en carlosfavelajeje, pesos del volumen qwen-image-edit-2511. Ciclo Glimmer Rafael escena 1."""
import modal
app = modal.App("qwen-edit-rafael")
vol = modal.Volume.from_name("qwen-image-edit-2511")
image = (modal.Image.debian_slim(python_version="3.11")
    .pip_install("torch==2.8.0", "torchvision==0.23.0", "accelerate", "safetensors", "pillow", "sentencepiece", "protobuf")
    .apt_install("git").pip_install("git+https://github.com/huggingface/diffusers", "git+https://github.com/huggingface/transformers"))

@app.cls(image=image, volumes={"/w": vol}, gpu="H100", timeout=1500, scaledown_window=60, max_containers=1)
class Editor:
    @modal.enter()
    def load(self):
        import torch
        from diffusers import QwenImageEditPlusPipeline
        self.pipe = QwenImageEditPlusPipeline.from_pretrained("/w/Qwen-Image-Edit-2511", torch_dtype=torch.bfloat16).to("cuda")
    @modal.method()
    def editar(self, img: bytes, prompt: str, seed: int = 7, pasos: int = 40, w: int = 1088, h: int = 1920) -> bytes:
        import torch, io
        from PIL import Image
        im = Image.open(io.BytesIO(img)).convert("RGB")
        out = self.pipe(image=[im], prompt=prompt, negative_prompt=" ", true_cfg_scale=4.0, guidance_scale=1.0,
                        num_inference_steps=pasos, width=w, height=h,
                        generator=torch.Generator("cuda").manual_seed(seed)).images[0]
        b = io.BytesIO(); out.save(b, "PNG"); return b.getvalue()
