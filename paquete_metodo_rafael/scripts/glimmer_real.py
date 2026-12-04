"""Glimmer = modelo Muse-Glimmer-30B (volumen muse-glimmer-30b de carlosfavelajeje) vía app glimmer-muse-rafael. El endpoint glimmer-chat respondió 401 (pide clave), por eso se cargan los mismos pesos en app propia.
Uso: python glimmer_real.py salida.json img1 img2 ..."""
import sys, json, base64, re, urllib.request
U = "https://carlosfavelajeje--glimmer-chat-glimmer-web.us-east.modal.run/chat"
PROMPT = """Eres Glimmer, el evaluador de anuncios de Meta para negocios locales en México (fórmula del 8: nada pasa a pauta si no saca 8/10).
Te muestro cuadros clave en orden de la ESCENA 1 (1.75 s, cámara fija) de un anuncio vertical 9:16 de Rafael, asesor de BYD Azcapotzalco: imagen 1 = inicio , imagen 2 = mitad, imagen 3 = final, imagen 4 = acercamiento a la cara mientras habla. Glimmer no oye audio: la voz dice «¿Gasolina cara?».
Banner fijo: BONO $30,000 / DEL 1 AL 31 DE DICIEMBRE / Dolphin Mini 380 km · A crédito · Aplican restricciones. Gag: el Dolphin Mini verde entra rodando DE LADO por detrás de él y se estaciona lejos a su espalda (nunca va hacia él); debe leerse como broma segura. Es la primera de 11 tomas; el cierre con WhatsApp va en la toma 11.
Califica de 1 a 10: c1 freno del scroll, c2 claridad de la oferta, c3 probabilidad de que un interesado mande WhatsApp, c4 calidad y naturalidad de la cara (boca hablando), c5 sin halos, manchas ni recortes visibles, c6 el gag se lee como broma.
Reglas: no inventes cifras ni texto de oferta nuevo.
Responde EXACTAMENTE:
CRITERIOS: c1=N c2=N c3=N c4=N c5=N c6=N
CALIFICACIÓN TOTAL: N/10
RAZONES: (2 líneas concretas sobre lo que ves)
CORREGIR: (1 cambio concreto)"""
import modal
import os
if os.environ.get("GAG"): PROMPT = PROMPT.replace("Gag: el Dolphin Mini verde entra rodando DE LADO por detrás de él y se estaciona lejos a su espalda (nunca va hacia él); debe leerse como broma segura.", os.environ["GAG"])
fotos = [open(p, "rb").read() for p in sys.argv[2:]]
txt = modal.Cls.from_name("glimmer-muse-rafael", "Glimmer")().calificar.remote(PROMPT, fotos, 3500)
j = None
m = re.search(r"CALIFICACI[ÓO]N TOTAL:\s*\**\s*([\d.]+)", txt)
res = {"nota": float(m.group(1)) if m else None, "texto": txt, "crudo": j}
open(sys.argv[1], "w").write(json.dumps(res, ensure_ascii=False, indent=2)); print(txt); print("NOTA", res["nota"])
