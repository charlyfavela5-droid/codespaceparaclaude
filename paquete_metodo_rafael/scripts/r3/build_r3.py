"""Ronda 3 escena 1: Rafael animado por InfiniteTalk (recorte nativo 480x853 en x385,y690 de la foto 1080x1920, sin reescalar)
compuesto sobre placa B (Qwen, sin carro) + Dolphin Mini (placa A) que RUEDA DE LADO detrás de él y se estaciona lejos (escala fija), nunca hacia él.
Uso: venv/bin/python r3/build_r3.py VERSION it.mp4 [car_scale] [x_inicio_offset]"""
import sys, os, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from rembg import remove, new_session
V, ITV = sys.argv[1], sys.argv[2]
CS = float(sys.argv[3]) if len(sys.argv) > 3 else 0.78
XOFF = float(sys.argv[4]) if len(sys.argv) > 4 else 700
W, H, FPS, DUR = 1080, 1920, 30, 1.75
X0, Y0, CW, CH = 395, 690, 459, 853  # InfiniteTalk recorta al centro a 448x832 (0.538)
src = np.array(Image.open('foto_nueva_1080x1920.png').convert('RGB'))
pa = np.array(Image.open('placa_A.png').convert('RGB')); pb = np.array(Image.open('placa_B.png').convert('RGB'))
# carro limpio de placa A
hsvA = cv2.cvtColor(pa, cv2.COLOR_RGB2HSV)
l = ((hsvA[..., 0] > 25) & (hsvA[..., 0] < 45) & (hsvA[..., 1] > 120) & (hsvA[..., 2] > 90)).astype(np.uint8); l[:600] = 0; l[1500:] = 0
n, lab, st, _ = cv2.connectedComponentsWithStats(l); k = 1 + np.argmax(st[1:, 4]); x0, y0, ww, hh = st[k, :4]
b = l.copy(); b[:y0] = 0; b[:, :x0] = 0; b[:, x0 + ww:] = 0
pts = np.column_stack(np.where(b > 0))[:, ::-1]; pts = np.vstack([pts, [[x0 + 15, 1300], [x0 + ww - 15, 1300]]]).astype(np.int32)
cm0 = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(cm0, cv2.convexHull(pts), 255)
car = cv2.GaussianBlur(cm0, (5, 5), 0).astype(np.float32) / 255
ys, xs = np.where(car > 0.5); bot, cx = ys.max(), (xs.min() + xs.max()) / 2
HOR = 905.0
# frames de InfiniteTalk
os.makedirs(f'r3/it_{V}', exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', ITV, '-t', str(DUR + 0.1), '-vf', f'fps={FPS},scale={CW}:{CH}:flags=lanczos', f'r3/it_{V}/%03d.png'], check=True)
sess = new_session('u2net_human_seg')
font = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/sand-box/google/Montserrat Alternates/MontserratAlternates-Bold.ttf', s)
ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
def box(cy, txt, fs, bg, fgc, padx=34, pady=16):
    f = font(fs); bb = d.textbbox((0, 0), txt, font=f); w, h = bb[2] - bb[0], bb[3] - bb[1]
    x0_ = (W - w) // 2 - padx; y0_ = cy - h // 2 - pady
    d.rounded_rectangle([x0_, y0_, x0_ + w + 2 * padx, y0_ + h + 2 * pady], radius=22, fill=bg)
    d.text(((W - w) // 2 - bb[0], y0_ + pady - bb[1]), txt, font=f, fill=fgc)
box(98, 'BONO $30,000', 84, (18, 18, 18, 235), (190, 240, 40, 255))
box(212, 'DEL 1 AL 31 DE DICIEMBRE', 50, (190, 240, 40, 255), (15, 15, 15, 255))
box(300, 'Dolphin Mini 380 km · A crédito · Aplican restricciones', 34, (18, 18, 18, 235), (255, 255, 255, 255), padx=26, pady=14)
sub = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sub); f = font(90); t = '¿GASOLINA CARA?'
bb = ds.textbbox((0, 0), t, font=f, stroke_width=8); ds.text(((W - (bb[2] - bb[0])) // 2 - bb[0], 1500), t, font=f, fill=(190, 240, 40, 255), stroke_width=8, stroke_fill=(10, 10, 10, 255))
ramp = np.clip((np.arange(H) - 1335) / 40.0, 0, 1)[:, None] * np.ones((1, W), np.float32)
os.makedirs(f'r3/fr_{V}', exist_ok=True)
N = int(DUR * FPS); TSTOP = 1.0
for i in range(N):
    tt = i / FPS; u = min(tt / TSTOP, 1); e = 1 - (1 - u) ** 3
    dx = XOFF * (1 - e)                                  # rueda de lado (derecha -> centro), escala fija = lejos
    sway = 0.0 if tt < TSTOP else 6 * np.exp(-(tt - TSTOP) * 8) * np.sin((tt - TSTOP) * 25)
    bot_s = HOR + (bot - HOR) * CS
    M = np.float32([[CS, 0, cx - CS * cx + dx + sway], [0, CS, bot_s - CS * bot]])
    cimg = cv2.warpAffine(pa, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)
    cm = cv2.warpAffine(car, M, (W, H))[..., None]
    fr = pb.astype(np.float32)
    sh = np.zeros((H, W), np.float32); cv2.ellipse(sh, (int(cx + dx + sway), int(bot_s - 4)), (int(330 * CS), int(22 * CS)), 0, 0, 360, 1.0, -1)
    fr = fr * (1 - 0.45 * cv2.GaussianBlur(sh, (0, 0), 12)[..., None])
    fr = fr * (1 - cm) + cimg * cm
    # asfalto/silla originales abajo
    fr = fr * (1 - ramp[..., None]) + src * ramp[..., None]
    if os.environ.get('NOMATTE'):
        fr = src.astype(np.float32).copy()
    itf = Image.open(f'r3/it_{V}/{min(i + 1, len(os.listdir(f"r3/it_{V}"))):03d}.png').convert('RGB')
    if os.environ.get('NOMATTE'):
        m = np.zeros((CH, CW), np.float32); m[30:CH - 30, 30:CW - 30] = 1; m = cv2.GaussianBlur(m, (0, 0), 12)[..., None]
        m[CH - 60:] = np.maximum(m[CH - 60:], 0)
    else:
        m = np.array(remove(itf, session=sess, only_mask=True)).astype(np.float32) / 255
        m = cv2.GaussianBlur(m, (3, 3), 0)[..., None]
    reg = fr[Y0:Y0 + CH, X0:X0 + CW]
    fr[Y0:Y0 + CH, X0:X0 + CW] = reg * (1 - m) + np.array(itf, np.float32) * m
    im = Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).convert('RGBA'); im.alpha_composite(ov)
    if tt < 1.40: im.alpha_composite(sub)
    im.convert('RGB').save(f'r3/fr_{V}/{i:03d}.png')
out = f'r3/escena1_{V}.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'r3/fr_{V}/%03d.png', '-ss', '0', '-t', str(DUR), '-i', 'audio_full.wav',
                '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-vf', 'select=eq(n\\,0)+eq(n\\,15)+eq(n\\,30)+eq(n\\,48),scale=540:960,tile=4x1', '-frames:v', '1', '-vsync', '0', f'r3/hoja_{V}.jpg'], check=True)
for n_, k_ in [(0, 'a'), (25, 'b'), (50, 'c')]:
    Image.open(f'r3/fr_{V}/{n_:03d}.png').convert('RGB').resize((540, 960)).save(f'r3/gr_{V}_{k_}.jpg', quality=90)
Image.open(f'r3/fr_{V}/012.png').convert('RGB').crop((380, 760, 700, 1080)).resize((448, 448)).save(f'r3/gr_{V}_d.jpg', quality=90)
print(out)
