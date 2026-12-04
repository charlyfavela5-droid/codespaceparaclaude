"""LatentSync 1.6 (ByteDance) en Modal charlyfavela5 (copia para ciclo Glimmer Rafael). Lip sync de un video con un audio. Solo perfil charlyfavela5."""
import modal
app = modal.App("latentsync-vision")
pesos = modal.Volume.from_name("latentsync-pesos", create_if_missing=True)
image = (modal.Image.debian_slim(python_version="3.10")
    .apt_install("git", "ffmpeg", "libgl1", "libglib2.0-0")
    .run_commands("git clone --depth 1 https://github.com/bytedance/LatentSync /opt/LatentSync")
    .pip_install("torch==2.5.1", "torchvision==0.20.1", index_url="https://download.pytorch.org/whl/cu121")
    .run_commands("cd /opt/LatentSync && grep -v -E '^(torch|torchvision|--extra|gradio)' requirements.txt > /tmp/req.txt && pip install -r /tmp/req.txt")
    .pip_install("openai-whisper"))

def _ckpts():
    import os, subprocess
    os.makedirs("/pesos/checkpoints/whisper", exist_ok=True)
    if not os.path.exists("/pesos/checkpoints/latentsync_unet.pt"):
        from huggingface_hub import hf_hub_download
        for f in ("whisper/tiny.pt", "latentsync_unet.pt"):
            hf_hub_download("ByteDance/LatentSync-1.6", f, local_dir="/pesos/checkpoints")
        pesos.commit()
    if not os.path.islink("/opt/LatentSync/checkpoints"):
        subprocess.run(["rm", "-rf", "/opt/LatentSync/checkpoints"])
        os.symlink("/pesos/checkpoints", "/opt/LatentSync/checkpoints")

@app.function(image=image, volumes={"/pesos": pesos}, gpu="L40S", timeout=1800, max_containers=1, scaledown_window=30)
def sincronizar(video: bytes, audio: bytes, pasos: int = 20, guia: float = 1.5, semilla: int = 1247) -> bytes:
    import os, subprocess, tempfile, pathlib
    os.environ["HF_HOME"] = "/pesos/hf"
    _ckpts()
    with tempfile.TemporaryDirectory() as t:
        v = pathlib.Path(t) / "in.mp4"; a = pathlib.Path(t) / "in.wav"; o = pathlib.Path(t) / "out.mp4"
        v.write_bytes(video); a.write_bytes(audio)
        r = subprocess.run(["python", "-m", "scripts.inference", "--unet_config_path", "configs/unet/stage2_512.yaml",
            "--inference_ckpt_path", "checkpoints/latentsync_unet.pt", "--inference_steps", str(pasos),
            "--guidance_scale", str(guia), "--enable_deepcache", "--seed", str(semilla),
            "--video_path", str(v), "--audio_path", str(a), "--video_out_path", str(o)],
            cwd="/opt/LatentSync", capture_output=True, text=True)
        pesos.commit()
        if r.returncode != 0 or not o.exists():
            raise RuntimeError("LatentSync falló:\n" + r.stdout[-3000:] + "\n" + r.stderr[-4000:])
        return o.read_bytes()

@app.function(image=image, volumes={"/pesos": pesos}, gpu="L40S", timeout=900, scaledown_window=30)
def transcribir(audio: bytes, modelo: str = "medium") -> dict:
    import whisper, tempfile, pathlib
    p = pathlib.Path(tempfile.mkdtemp()) / "a.wav"; p.write_bytes(audio)
    m = whisper.load_model(modelo, download_root="/pesos/whisper")
    pesos.commit()
    r = m.transcribe(str(p), language="es", word_timestamps=False)
    return {"texto": r["text"], "segmentos": [{"ini": s["start"], "fin": s["end"], "texto": s["text"]} for s in r["segments"]]}
