"""InfiniteTalk (MeiGen-AI, Apache-2.0) en carlosfavelajeje — ronda 3 Rafael. Pesos en volumen infinitetalk-pesos.
Base Wan2.1-I2V-14B-480P (Apache-2.0) + InfiniteTalk single + chinese-wav2vec2-base + LoRA lightx2v (pocos pasos)."""
import modal
app = modal.App("infinitetalk-rafael")
vol = modal.Volume.from_name("infinitetalk-pesos", create_if_missing=True)
image = (modal.Image.from_registry("nvidia/cuda:12.4.1-cudnn-devel-ubuntu22.04", add_python="3.10")
    .apt_install("git", "ffmpeg", "libgl1", "libglib2.0-0", "build-essential")
    .pip_install("torch==2.4.1", "torchvision==0.19.1", "torchaudio==2.4.1", index_url="https://download.pytorch.org/whl/cu121")
    .pip_install("xformers==0.0.28", index_url="https://download.pytorch.org/whl/cu121")
    .run_commands("git clone --depth 1 https://github.com/MeiGen-AI/InfiniteTalk /opt/it")
    .run_commands("cd /opt/it && grep -v -i -E '^(torch|xformers|flash)' requirements.txt > /tmp/r.txt && pip install -r /tmp/r.txt")
    .pip_install("misaki[en]", "ninja", "psutil", "packaging", "librosa", "pyloudnorm", "huggingface_hub[hf_transfer]", "hf_transfer", "soundfile")
    .pip_install("diffusers==0.33.1", "transformers==4.49.0", "peft==0.15.2", "accelerate==1.6.0", "xfuser==0.4.1")
    .pip_install("https://github.com/Dao-AILab/flash-attention/releases/download/v2.7.4.post1/flash_attn-2.7.4.post1+cu12torch2.4cxx11abiFALSE-cp310-cp310-linux_x86_64.whl")
    .env({"HF_HUB_ENABLE_HF_TRANSFER": "1"}))

@app.function(image=image, volumes={"/w": vol}, timeout=3000, cpu=8, memory=16384)
def bajar():
    from huggingface_hub import hf_hub_download, snapshot_download, list_repo_files
    snapshot_download("Wan-AI/Wan2.1-I2V-14B-480P", local_dir="/w/Wan2.1-I2V-14B-480P")
    snapshot_download("TencentGameMate/chinese-wav2vec2-base", local_dir="/w/chinese-wav2vec2-base")
    hf_hub_download("TencentGameMate/chinese-wav2vec2-base", "model.safetensors", revision="refs/pr/1", local_dir="/w/chinese-wav2vec2-base")
    hf_hub_download("MeiGen-AI/InfiniteTalk", "single/infinitetalk.safetensors", local_dir="/w/InfiniteTalk")
    fs = [f for f in list_repo_files("Kijai/WanVideo_comfy") if "lightx2v" in f.lower() and f.endswith(".safetensors")]
    pick = [f for f in fs if "i2v" in f.lower() and "480" in f and "rank64" in f] or [f for f in fs if "i2v" in f.lower()] or fs
    p = hf_hub_download("Kijai/WanVideo_comfy", pick[0], local_dir="/w/lora")
    vol.commit(); return {"lora": p, "opciones": fs[:20]}

@app.function(image=image, volumes={"/w": vol}, gpu="H100", timeout=2400, max_containers=1)
def hablar(img: bytes, audio: bytes, prompt: str, lora_path: str = "", size: str = "infinitetalk-480", pasos: int = 8, seed: int = 42,
           audio_cfg: float = 2.0, text_cfg: float = 1.0) -> bytes:
    import json, subprocess, tempfile, pathlib, glob
    t = pathlib.Path(tempfile.mkdtemp())
    (t / "in.png").write_bytes(img); (t / "in.wav").write_bytes(audio)
    (t / "in.json").write_text(json.dumps({"prompt": prompt, "cond_video": str(t / "in.png"), "cond_audio": {"person1": str(t / "in.wav")}}))
    cmd = ["python", "generate_infinitetalk.py", "--ckpt_dir", "/w/Wan2.1-I2V-14B-480P", "--wav2vec_dir", "/w/chinese-wav2vec2-base",
           "--infinitetalk_dir", "/w/InfiniteTalk/single/infinitetalk.safetensors", "--input_json", str(t / "in.json"),
           "--size", size, "--sample_steps", str(pasos), "--mode", "streaming", "--motion_frame", "9", "--base_seed", str(seed),
           "--sample_audio_guide_scale", str(audio_cfg), "--sample_text_guide_scale", str(text_cfg), "--save_file", str(t / "out")]
    if lora_path:
        cmd += ["--lora_dir", lora_path, "--lora_scale", "1.0", "--sample_shift", "2"]
    r = subprocess.run(cmd, cwd="/opt/it", capture_output=True, text=True)
    outs = glob.glob(str(t / "out*.mp4"))
    if not outs:
        raise RuntimeError("InfiniteTalk falló:\n" + r.stdout[-3000:] + "\n" + r.stderr[-5000:])
    return pathlib.Path(outs[0]).read_bytes()

@app.function(image=image, volumes={"/w": vol}, timeout=3000, cpu=4, memory=8192)
def bajar_parte(repo: str, patron: str, destino: str, revision: str = None):
    import os, time
    from huggingface_hub import snapshot_download
    t = time.time()
    snapshot_download(repo, local_dir=destino, allow_patterns=[patron], revision=revision, max_workers=4)
    vol.commit(); return (patron, round(time.time() - t))
