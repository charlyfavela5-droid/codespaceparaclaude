"""Glimmer = Muse-Glimmer-30B (Apache-2.0) cargado directo del volumen muse-glimmer-30b de carlosfavelajeje.
Se usa porque el endpoint glimmer-chat pide una clave (401) que no tengo. Mismos pesos, sin el system prompt de glimmer-chat."""
import modal
app = modal.App("glimmer-muse-rafael")
vol = modal.Volume.from_name("muse-glimmer-30b")
image = (modal.Image.debian_slim(python_version="3.11").apt_install("git")
    .pip_install("torch==2.8.0", "torchvision==0.23.0", "accelerate", "pillow", "safetensors", "sentencepiece")
    .pip_install("git+https://github.com/huggingface/transformers"))

@app.cls(image=image, volumes={"/m": vol}, gpu="H100", timeout=1500, scaledown_window=120, max_containers=1)
class Glimmer:
    @modal.enter()
    def load(self):
        import torch
        from transformers import AutoProcessor, AutoModelForImageTextToText
        p = "/m/Muse-Glimmer-30B"
        self.proc = AutoProcessor.from_pretrained(p)
        self.model = AutoModelForImageTextToText.from_pretrained(p, dtype=torch.bfloat16, device_map="cuda")
    @modal.method()
    def calificar(self, prompt: str, fotos: list, tokens: int = 700) -> str:
        import io, torch
        from PIL import Image
        content = [{"type": "image", "image": Image.open(io.BytesIO(f)).convert("RGB")} for f in fotos] + [{"type": "text", "text": prompt}]
        msgs = [{"role": "user", "content": content}]
        inp = self.proc.apply_chat_template(msgs, tokenize=True, add_generation_prompt=True, return_dict=True, return_tensors="pt").to("cuda")
        with torch.no_grad():
            out = self.model.generate(**inp, max_new_tokens=tokens, do_sample=True, temperature=0.6, top_p=0.95)
        return self.proc.batch_decode(out[:, inp["input_ids"].shape[1]:], skip_special_tokens=True)[0]
