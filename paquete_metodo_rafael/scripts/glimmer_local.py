"""Calificador EQUIVALENTE a Glimmer (NO es el Glimmer original: glimmer-rapido@charlyfavela5 no responde porque el workspace está en pausa).
Modelo: Qwen/Qwen3-VL-2B-Instruct (Apache-2.0), CPU en el box, greedy (do_sample=False). Uso: python glimmer_local.py hoja.jpg [cara.jpg]"""
import sys, re, json, torch
from transformers import Qwen3VLForConditionalGeneration, AutoProcessor
from PIL import Image
PROMPT = """Eres Glimmer, evaluador estricto de anuncios de Meta para negocios locales en México (fórmula del 8: nada pasa a pauta si no saca 8/10).
Te muestro cuadros clave en orden: imagen 1 = inicio (carro más lejos), imagen 2 = final (carro ya frenado) de la ESCENA 1 (1.75 s) de un anuncio vertical 9:16 de Rafael, asesor de BYD Azcapotzalco. La voz dice: «¿Gasolina cara?». Banner fijo: BONO $30,000, del 1 al 31 de diciembre, Dolphin Mini 380 km, a crédito, aplican restricciones. Gag: el Dolphin Mini verde detrás avanza hacia él y frena con distancia («casi atropello», debe leerse como broma, no como atropello). La última imagen es un acercamiento a la cara de Rafael.
Califica de 1 a 10 cada criterio: 1) freno del scroll, 2) claridad de la oferta, 3) probabilidad de que un interesado mande WhatsApp, 4) calidad y naturalidad de la cara, 5) sin halos ni recortes visibles, 6) el gag se lee como broma.
Sé honesto: usa toda la escala (1 = inservible, 10 = perfecto). Escribe NÚMEROS en lugar de N. Responde EXACTAMENTE:
CRITERIOS: c1=N c2=N c3=N c4=N c5=N c6=N
CALIFICACIÓN TOTAL: N/10
RAZONES: (2 líneas concretas sobre lo que ves)
CORREGIR: (1 cambio concreto)"""
import os
MID = os.environ.get("GLIMMER_MODELO","Qwen/Qwen3-VL-2B-Instruct")
torch.set_num_threads(8)
model = Qwen3VLForConditionalGeneration.from_pretrained(MID, torch_dtype=torch.bfloat16)
proc = AutoProcessor.from_pretrained(MID)
imgs = [Image.open(p).convert("RGB") for p in sys.argv[1:]]
content = [{"type": "image", "image": im} for im in imgs] + [{"type": "text", "text": PROMPT}]
msgs = [{"role": "user", "content": content}]
inp = proc.apply_chat_template(msgs, tokenize=True, add_generation_prompt=True, return_dict=True, return_tensors="pt")
with torch.no_grad():
    out = model.generate(**inp, max_new_tokens=220, do_sample=False)
txt = proc.batch_decode(out[:, inp["input_ids"].shape[1]:], skip_special_tokens=True)[0]
print(txt)
m = re.search(r"CALIFICACI[ÓO]N TOTAL:\s*([\d.]+)", txt)
print(json.dumps({"nota": float(m.group(1)) if m else None}))
