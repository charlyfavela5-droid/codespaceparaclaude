import modal
f = modal.Function.from_name('infinitetalk-rafael', 'bajar_parte')
W = "/w/Wan2.1-I2V-14B-480P"; R = "Wan-AI/Wan2.1-I2V-14B-480P"
jobs = [(R, f"diffusion_pytorch_model-0000{i}-of-00007.safetensors", W) for i in [1, 2, 4, 5, 6, 7]]
jobs += [(R, "models_t5_umt5-xxl-enc-bf16.pth", W), (R, "models_clip_open-clip-xlm-roberta-large-vit-huge-14.pth", W), (R, "google/*", W), (R, "xlm-roberta-large/*", W),
         ("TencentGameMate/chinese-wav2vec2-base", "*", "/w/chinese-wav2vec2-base"),
         ("MeiGen-AI/InfiniteTalk", "single/infinitetalk.safetensors", "/w/InfiniteTalk"),
         ("Kijai/WanVideo_comfy", "Lightx2v/lightx2v_I2V_14B_480p_cfg_step_distill_rank64_bf16.safetensors", "/w/lora")]
calls = [f.spawn(*j) for j in jobs]
for c in calls:
    try: print(c.get())
    except Exception as e: print("ERR", e)
