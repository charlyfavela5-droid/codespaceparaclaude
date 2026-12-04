# Método para replicar la escena 1 en las otras 10 (estado 3 dic 2026)
1. Frame META por ángulo: 1080×1920 nativo con la cara real (para la toma 1 se usó la foto de Carlos, mitad derecha de `calidad_nueva_vs_vieja.jpg`). Para los ángulos B y C hace falta un frame equivalente (no existe aún; no se generó por la pausa de charlyfavela5).
2. `rembg` u2net_human_seg → máscara de Rafael; todo lo que está por debajo de la línea del piso del carro (y≥1305) se trata como primer plano fijo (silla, piernas).
3. Carro: hull convexo de píxeles lima (HSV H 25–45, S>120, V>90) + puntos de llantas; placa sin carro ni Rafael con `cv2.inpaint` TELEA radio 25.
4. Gag 2.5D: el carro escala de 0.84 a 0.97, anclado al centro inferior, línea de horizonte y=905, ease-out cúbico, frena en 1.05 s con cabeceo amortiguado (1.2 %), sombra elíptica debajo. Termina 0.97 = queda piso visible entre defensa y silla.
5. Rafael encima con respiración 0.4 % (periodo 1.6 s), cámara fija.
6. Banner y subtítulo en PIL (Montserrat Alternates Bold; 84/50/34 px; subtítulo 90 px lima con contorno 8 px, y=1500).
7. Audio: tramo correspondiente de `audio_full.wav` (tiempos por palabra en `transcripcion_palabras.txt`).
8. Comando: `venv/bin/python build_escena1.py v3 0.84 1.05 0.97` (generalizar foto/tiempos/subtítulo por toma).
9. Calificar: `GLIMMER_MODELO=Qwen/Qwen3-VL-4B-Instruct venv/bin/python glimmer_local.py ini.jpg fin.jpg cara.jpg`, dos lecturas con cuadros distintos.
Pendiente con GPU (cuando charlyfavela5 se reactive): LatentSync solo en boca (`apps/latentsync_app.py`, ya adaptado a charlyfavela5), placa limpia con FLUX.2 klein (pesos ya en volumen `modelos-hf`) en vez de inpaint OpenCV, y recalificar con el Glimmer original (`glimmer-rapido`).

## Ronda 2 (carlosfavelajeje, GPU) — lo que se agregó y lo que aprendimos
- Fondo limpio: `apps/qwen_edit_cfj.py` (Qwen-Image-Edit-2511, H100; torch 2.8 + torchvision 0.23 + diffusers y transformers de git) y `apps/run_qwen.py` con prompts A (quitar hombre y silla, dejar carro) y B (quitar hombre, silla y carro). OJO: Qwen mueve un poco la geometría; usar la placa B completa como fondo, no mezclarla con la foto original, salvo el asfalto bajo la silla con rampa 1335–1375 px.
- Boca: `apps/latentsync_cfj.py` sobre recorte 512×512 (x371,y571) de la foto 1080×1920, 25 pasos, guía 2.2; pegar solo la elipse de la boca (centro 255,322; radios 78×52; feather 12) → `LSDIR=ls/fb`.
- Construir: `DIP=0.035 TIRE_BOTTOM=1300 PLACAS=qwen LSDIR=ls/fb venv/bin/python build_escena1.py v9 0.50 1.00 0.80`.
- Calificar: `MODAL_PROFILE=carlosfavelajeje python3 glimmer_real.py salida.json ini.jpg mitad.jpg fin.jpg cara.jpg` (Muse-Glimmer-30B, app `apps/glimmer_muse_cfj.py`).
- Lo que Glimmer pide y el 2.5D no resuelve: (1) boca/gestos reales: una foto sonriente + LatentSync se ve como sonrisa fija; hace falta video real de Rafael hablando o InfiniteTalk/LongCat desde el frame; (2) gag: de frente se lee como «casi atropello tenso»; Glimmer sugiere que el Dolphin Mini entre en plano lateral y frene a distancia visible, sin invadir su espacio; (3) c3 (WhatsApp) siempre sale bajo en la toma 1 porque no tiene CTA.

## Ronda 3 — InfiniteTalk (lo que funciona para que Rafael HABLE)
1. Recorte nativo 9:16 de la foto META alrededor de Rafael (480×853 en x385,y690) — nunca reducir la foto completa (la cara quedaría de ~60 px).
2. Audio real del tramo, mínimo 3.24 s (81 cuadros); luego se corta a la duración de la toma.
3. `apps/infinitetalk_cfj.py` → `r3/run_it.py` (prompt en el archivo; 8 pasos con LoRA lightx2v rank64; seed 42). ~8 min por toma en H100 incluyendo carga en frío.
4. Pegar de vuelta en (395,690) 459×853 con rectángulo difuminado (NOMATTE=1) → sin halo (Glimmer c5=8).
5. Componer: `NOMATTE=1 venv/bin/python r3/build_r3.py VERSION it.mp4` (sin NOMATTE: recorte rembg + carro lateral, pero aparece halo).
Siguiente paso sugerido (no probado): darle a InfiniteTalk el cuadro con la placa limpia y el carro ya colocado en su posición final, y pedir el movimiento del carro en el prompt, o generar la escena completa con un modelo de video+audio para no tener que recortar a Rafael. La CTA de WhatsApp en la toma 1 es decisión de Carlos (el número es real: 55 7386 9438), no se agregó.
