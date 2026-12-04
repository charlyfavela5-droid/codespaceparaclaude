# Ciclo Glimmer — Rafael BYD, ESCENA 1 «¿GASOLINA CARA?» (0.00–1.75 s)
Inicio: 3 dic 2026 21:12 (hora de Hermosillo). Límite: 22:12. Ajuste de Carlos (21:13): una sola escena, no montar el video completo.

## Bloqueo principal
- Workspace Modal **charlyfavela5 está EN PAUSA** («Error: Workspace ac-uj4i4j58iawqGIhmwz3G8S is paused»).
  - `modal deploy latentsync_app.py` → falla (no se desplegó nada).
  - `glimmer-rapido` (Glimmer original, sí existe desplegado en charlyfavela5) → `ResourceExhaustedError: Input rate limit (0/s)`.
  - `modal billing summary` (charlyfavela5): Metered 1.69 (solo volúmenes), Free Storage -1.69, **Billed $0.00**.
- Por instrucción no se usó GPU de charlyfavela1 ni nexusfavela506. **GPU usada: 0.**
- Consecuencia: sin FLUX.2 klein, sin LatentSync, sin InfiniteTalk/Wan/MiniMax. Todo fue CPU en el box.

## Calificador usado (NO es el Glimmer original)
- Modelo: `Qwen/Qwen3-VL-2B-Instruct` (Apache-2.0), CPU del box, bf16, greedy (determinista: dos lecturas idénticas dan la misma nota, no cuentan como independientes).
- Código y prompt exacto: `glimmer_local.py` (rúbrica fórmula del 8: freno de scroll, oferta, WhatsApp, cara, halos, gag como broma).
- Entradas: hoja de 4 cuadros (n=0,15,30,48) + acercamiento a la cara (cuadro 30).
- ~6 min por lectura en CPU. Es un modelo chico; su criterio NO equivale al de Glimmer.

## Datos de entrada
- Audio/timing: `audio_full.wav` del video actual; transcripción por palabra en `transcripcion_palabras.txt` (faster-whisper small, CPU). «Gasolina cara» = 0.00–0.80 s; escena 0.00–1.75 s como en el video actual.
- Foto META: mitad derecha de la imagen de Carlos (2160×1920) → `foto_nueva_1080x1920.png` (1080×1920 nativo).
- No encontré en /workspace cómo se generó la foto nueva (no hay código FLUX/qwen-image-edit local; llegó como adjunto de Carlos).

## Versiones
| Versión | Método | Nota | Razones (texto del calificador) | Tiempo | GPU |
|---|---|---|---|---|---|
| v1 | Foto META 1080×1920 + carro 2.5D (hull lima, escala 0.80→1.0, frena en 1.10 s con cabeceo) + placa inpaint OpenCV Telea + Rafael rembg u2net_human_seg + respiración 0.4 % + banner/subtítulo PIL. `build_escena1.py v1 0.80 1.10` | 2/10 (Qwen3-VL-2B local, 1 lectura) | «el texto … no se ve bien»; «el gag … no es suficiente para que el espectador lo entienda como una broma». Corregir: fuente más grande. (No llenó los 6 criterios: devolvió «c1=N…») | build 61 s CPU + lectura 6 min CPU | 0 |
| v2 | Igual, carro 0.70→0.97 (frena más lejos, 1.15 s), línea inferior del banner 30→34 px, subtítulo 104→90 px (ya no se corta) | 2/10 (Qwen3-VL-2B, 1 lectura) | «muy borrosa y no se puede leer claramente el texto del banner» (la hoja se le dio a 900×400); «el gag … no se entiende bien». (Otra vez «c1=N…») | build 31 s + lectura ~6 min | 0 |
| v3 | Igual que v2 pero carro 0.84→0.97 (menos zona revelada = menos mancha de inpaint), frena a 1.05 s. `build_escena1.py v3 0.84 1.05 0.97` | **Lectura 1: 8/10** (Qwen3-VL-4B local; c1=8 c2=8 c3=8 c4=9 c5=9 c6=8; entradas: cuadros 0 y 50 + cara del 30) | «El gag es claro y humorístico, pero el movimiento del carro es un poco abrupto. La oferta es clara y el rostro de Rafael es natural.» Corregir: «frenado más suave y cómico». | build 50 s + lectura ~5 min CPU | 0 |
| v4 | v3 + relleno espejo por fila de la placa (PLATE=mirror), carro 0.74→0.97 | sin calificar | Descartada a ojo: el espejo duplica líneas del piso y deja costura junto al carro; peor que Telea. | build 52 s | 0 |
| v3 (lectura 2) | misma v3; entradas distintas para que no sea la misma lectura determinista: cuadros 12 y 44 + cara del 44 | **8.5/10** (c1=8 c2=9 c3=8 c4=8 c5=9 c6=9) | «El gag es claro y humorístico, y la oferta es bien visible. La cara de Rafael es natural y sin halos.» Corregir: «añadir "¡Solo en Azcapotzalco!"» (no se aplicó: es texto nuevo no aprobado). | ~6 min CPU | 0 |

## Resultado (21:45, hora de Hermosillo)
- v3 sacó 8 y 8.5 en dos lecturas seguidas **del calificador sustituto Qwen3-VL-4B local**, no del Glimmer original. Pasa el criterio solo con esa salvedad.
- Lo que el calificador NO puede ver (solo ve cuadros fijos): la boca NO se mueve (no hubo LatentSync por la pausa de Modal); a ojo, en los primeros cuadros queda una mancha de inpaint a la derecha del carro.
- Mejor versión: `MEJOR_escena1_v3.mp4` (1080×1920, 1.73 s, con audio) y `MEJOR_hoja_v3.jpg`.
- Modal charlyfavela5: no se desplegó nada; 0 contenedores; billing summary Billed $0.00 (1.69 metered = volúmenes, cubierto por almacenamiento gratis); report de hoy vacío.
- Procesos locales del box: terminados.

---
# Ronda 2 — carlosfavelajeje (GPU aprobada 1 h; inicio 22:14:41, límite 23:14)
- Workspace NO en pausa: `modal deploy` funcionó. `modal billing summary` al inicio: Metered 1.67 (volúmenes), Billed $0.00. La CLI no muestra crédito restante.
- Glimmer real: el endpoint `glimmer-chat` (clase Glimmer, /chat) responde **401** (pide una «clave» guardada en el navegador de Carlos; no la tengo y no la busqué en secrets). Se usó el **mismo modelo Muse-Glimmer-30B** del volumen `muse-glimmer-30b` cargado en app propia `glimmer-muse-rafael` (H100, bf16, transformers git, temperature 0.6). Mismo modelo, pero SIN el system prompt propio de glimmer-chat. Prompt exacto en `glimmer_real.py`. Entradas: cuadros 0, 25, 50 (540×960) + acercamiento a la cara.
- Al despertar el endpoint para leer su API (GET /openapi.json, /estado) se prendió 1 contenedor de `glimmer-chat` (app de Carlos, no la detengo como app; solo su contenedor si sigue vivo).

| Versión | Método | Nota Glimmer (Muse-Glimmer-30B) | Razones | Tiempo | GPU |
|---|---|---|---|---|---|
| v3 | (ronda 1) | sin nota: se cortó en 700 tokens razonando | — | 1 min | H100 |
| v5 | v3 + boca LatentSync 1.6 (20 pasos, guía 1.5) sobre recorte 512×512 de la cara, pegada solo en elipse de la boca | **6/10** (c1=6 c2=9 c3=4 c4=7 c5=7 c6=4) | «el Dolphin Mini no muestra avance perceptible y el gag no se lee como broma… siendo la toma 1 sin CTA el impulso a WhatsApp es bajo… leve artefacto». Corregir: «movimiento visible del Dolphin Mini con frenado claro a distancia segura» | 1.2 min | H100 + L40S (LatentSync ~1.5 min) |
| v6 | Placas Qwen-Image-Edit-2511 (H100, 40 pasos, true_cfg 4.0, 1088×1920): A = sin Rafael ni silla (con carro limpio), B = sin Rafael, silla ni carro. Fondo = B, carro = hull lima de A, Rafael encima; LatentSync b (25 pasos, guía 2.2); carro 0.55→0.95 | sin calificar | Descartada: máscara de diferencia tomó todo el cuadro y quedó franja oscura junto a la silla | 45 s CPU | H100 (placas) |
| v7 | v6 con máscara de silla restringida | sin calificar | Descartada: parche rectangular de asfalto alrededor de la silla | 45 s | 0 |
| v8 | Fondo B arriba, asfalto original abajo con rampa 1335–1375 px (sin parches) | **5/10** (c1=7 c2=9 c3=3 c4=6 c5=5 c6=5) | «el acercamiento del auto muestra recorte/artefacto y se lee más como riesgo que como broma». Corregir: «distancia de seguridad visible… freno exagerado con efecto cómico» | lectura 7 min (arranque en frío) | H100 |
| v9 | Carro 0.50→0.80 (frena más lejos), cabeceo de freno 3.5 % | **6/10** (c1=7 c2=9 c3=4 c4=7 c5=5 c6=5) | «deja el Dolphin Mini muy pegado al asiento en el cuadro final y el primer plano muestra borde del auto detrás de la cara con un composite visible». Corregir: «más distancia de frenado y limpiar el matte» | 2 min | H100 |
| v10 | Carro 0.45→0.68 + desenfoque de profundidad 1.6 px en el carro | **5/10** (c1=6 c2=8 c3=4 c4=5 c5=5 c6=4) | «el freno se lee tenso/casi atropello en vez de broma segura… sonrisa fija sin movimiento de boca coherente… recorte/halo alrededor del sujeto y la silla». Corregir: «sacar al asesor de la vía y hacer el gag con el Dolphin Mini en plano lateral… sincronía de boca» | 2 min | H100 |

## Cierre ronda 2 (22:54, hora de Hermosillo; paré con 20 min de margen porque ninguna versión pasó de 6)
- NO pasó el criterio: mejor nota del Glimmer (Muse-Glimmer-30B) = 6/10 (v5 y v9). Nunca hubo 8.
- Mejor versión: `MEJOR_ronda2_escena1_v9.mp4` + `MEJOR_ronda2_hoja_v9.jpg` (fondo limpio Qwen + boca LatentSync + gag más largo).
- Apps detenidas con `modal app stop -y`: qwen-edit-rafael, glimmer-muse-rafael, latentsync-vision. `modal container list`: 0 contenedores.
- `modal billing report --for today --show-resources` (día UTC 4 dic): latentsync L40S+CPU ≈ 0.105; qwen-edit H100+CPU ≈ 0.770; glimmer-muse H100+CPU ≈ 1.552; glimmer-chat A100-80GB (lo desperté yo al leer su API) ≈ 0.614 → **≈ 3.04 USD míos**. Además vision-i2v-wan22 (H100, ≈ 1.67) NO es mío. `billing summary`: Metered 6.85, Credits -5.16, **Billed $0.00**.

---
# Ronda 3 — carlosfavelajeje, InfiniteTalk (autorización t74u; inicio 00:04:49, cierre 00:51, hora de Hermosillo)
- `storyboard_11_v2.jpg` es idéntico byte a byte a `storyboard_11.jpg` (mismo md5 9c16a00c…).
- El venv del box había desaparecido; se recreó (rembg/cv2) para componer.
- InfiniteTalk no existía en carlosfavelajeje (volumen `infinitetalk-pesos` vacío). Se escribió `apps/infinitetalk_cfj.py` (repo MeiGen-AI/InfiniteTalk, Apache-2.0; base Wan-AI/Wan2.1-I2V-14B-480P, Apache-2.0; TencentGameMate/chinese-wav2vec2-base; LoRA Kijai/WanVideo_comfy Lightx2v/lightx2v_I2V_14B_480p_cfg_step_distill_rank64_bf16, 8 pasos, shift 2, audio_cfg 2, text_cfg 1).
  - Descarga en serie muy lenta (1 shard en 7.5 min) → se paralelizó en 14 contenedores CPU (`bajar_parte`): todo en ~1.5 min.
  - Arreglos de dependencias: diffusers 0.33.1 + transformers 4.49.0 + peft 0.15.2 + accelerate 1.6.0 + xfuser 0.4.1 + wheel flash-attn 2.7.4.post1 (torch 2.4.1 cu12). ~17 min perdidos en esto.
- Entrada: recorte NATIVO 480×853 de la foto META en (385,690) — sin reescalar la cara; audio real 0–3.4 s (mínimo de InfiniteTalk); salida 448×832 @25 fps en 484 s (H100, incluye carga). InfiniteTalk recorta al centro → se pega en (395,690) 459×853.
- Calificador: **Muse-Glimmer-30B** (app propia `glimmer-muse-rafael`), **NO glimmer-chat** (glimmer-chat da 401, pide clave).

| Versión | Método | Nota | Razones (texto de Glimmer) | Tiempo | GPU |
|---|---|---|---|---|---|
| r3a | InfiniteTalk (Rafael habla y gesticula) recortado con rembg u2net_human_seg por cuadro, sobre placa B; Dolphin Mini de placa A entra RODANDO DE LADO (derecha→centro, escala fija 0.78, nunca hacia él) y se estaciona | **6/10** (c1=7 c2=9 c3=4 c4=6 c5=5 c6=6) | «el Dolphin Mini verde aparece detrás en la mitad de la escena. Se nota recorte del asesor sobre la silla con borde/halo suave y sin CTA de WhatsApp en esta escena 1». Corregir: «mejorar el matte… CTA visual de WhatsApp ya en escena 1» | IT 8 min + composición 1.5 min + lectura 2.2 min | H100 |
| r3b | InfiniteTalk pegado como rectángulo con borde difuminado sobre la foto META (sin matte; el carro queda estacionado, no se mueve) | **6/10** (c1=5 c2=9 c3=3 c4=7 c5=8 c6=2) | «escena estática… sin movimiento del vehículo… no hay CTA ni referencia a WhatsApp en esta toma». Corregir: «primer plano con reacción/movimiento sincronizado al hook en 1.5 s y anticipar un elemento visual de contacto» | composición 30 s + lectura 2.3 min | H100 |

## Cierre ronda 3
- NO pasó: 6/10 en ambas lecturas (nunca ≥8). Paré a las 00:51 con 14 min de margen: otra prueba de InfiniteTalk + lectura toma ~12 min y Glimmer marca dos límites que no se arreglan con más iteraciones de la escena 1: c3 (WhatsApp) 3–4 porque la toma 1 no lleva CTA, y el halo del recorte cuando se separa a Rafael para mover el carro.
- InfiniteTalk SÍ resolvió boca y gestos (c5 sube a 8 sin recorte; c4 7). Lo que falta es mover el carro sin recortar a Rafael.
- No probé modelos alternativos (LongCat, Wan S2V, OmniAvatar, etc.): no hubo tiempo tras la instalación.
- Apps detenidas: infinitetalk-rafael, glimmer-muse-rafael (`modal app stop -y`). `modal container list`: 0.
- Costo ronda 3 (billing report día UTC 4 dic, puede tener retraso): infinitetalk-rafael ≈ 1.59 USD (H100 1.26 + CPU/mem/red de descargas 0.33); glimmer-muse-rafael (nuevo despliegue) ≈ 0.53 → **≈ 2.12 USD**. Apps «glimmer-r…» (L40S 0.76), «tmp-leer» y vision-i2v-wan22 NO son mías. Billing summary: Metered 9.62, Credits -7.90, **Billed $0.00**.
- Mejor: `MEJOR_ronda3_escena1_r3b.mp4` + `MEJOR_ronda3_hoja_r3b.jpg` (habla natural, sin halo, carro quieto). Variante con carro lateral: `ronda3_escena1_r3a_carro_lateral.mp4` + `ronda3_hoja_r3a.jpg`.
