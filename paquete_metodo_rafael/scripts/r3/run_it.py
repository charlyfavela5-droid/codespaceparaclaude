import modal, sys, time
from pathlib import Path
f = modal.Function.from_name('infinitetalk-rafael', 'hablar')
P = ("A friendly Mexican car salesman sits on a chair in front of a BYD dealership and talks naturally to the camera, "
     "warm smile, natural lip movements matching the speech, small natural head nods and relaxed hand gestures, eyes looking at the camera. "
     "Static camera, same face, same clothes, same lighting, sharp details.")
t = time.time()
out = f.remote(Path('r3/crop_480x853.png').read_bytes(), Path('r3/audio_0_3p4.wav').read_bytes(), P,
               "/w/lora/Lightx2v/lightx2v_I2V_14B_480p_cfg_step_distill_rank64_bf16.safetensors",
               "infinitetalk-480", int(sys.argv[2]) if len(sys.argv) > 2 else 8, int(sys.argv[3]) if len(sys.argv) > 3 else 42)
Path(sys.argv[1]).write_bytes(out); print('ok', sys.argv[1], round(time.time() - t), 's')
