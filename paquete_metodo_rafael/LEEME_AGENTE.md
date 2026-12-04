# Handoff: anuncio Rafael Hernández · BYD Azcapotzalco (Dolphin Mini)

Eres el agente que continúa este trabajo. Sigue EXACTAMENTE el método de `METODO_ESCENA.md` y la bitácora de `LOG.md`.

## Objetivo
Recrear el video actual (`ref/video_actual_carlos.mp4`: 720×1280, 19.04 s; su audio, tiempos y subtítulos son la base) con la calidad de la hoja `ref/storyboard_11.jpg` (11 tomas, 1080×1920). La calidad objetivo es la mitad derecha de `ref/calidad_nueva_vs_vieja.jpg`. Se trabaja escena por escena: no se pasa a la siguiente hasta que Glimmer apruebe la actual con honores, es decir ≥8 en dos lecturas seguidas (un 7 reinicia la cuenta).

## Reglas de Carlos (no negociables)
- Nunca cambiar la cara real de Rafael: misma estructura, pelo y barba.
- No inventar texto de oferta. Banner fijo: «BONO $30,000 / DEL 1 AL 31 DE DICIEMBRE / Dolphin Mini 380 km · A crédito · Aplican restricciones». Cierre: «Agenda tu prueba de manejo / WhatsApp 55 7386 9438 / Escríbele a Rafael».
- No inventar métricas ni calificaciones. Reportar las notas reales de Glimmer.
- GPU de Modal SOLO con un sí explícito de Carlos y con límite de tiempo. Cuenta: perfil `carlosfavelajeje`. No usar charlyfavela1, nexusfavela506 ni charlyfavela5, que está en pausa. Al terminar: `modal app stop` de lo que levantes, verificar con `modal container list` que queden 0 contenedores y reportar el costo con `modal billing report`. No tocar apps ajenas (vision-i2v-wan22, glimmer-r*).
- No mandar mensajes a nadie (clientes, WhatsApp) sin aprobación explícita de Carlos.

## Estado al 4 dic 2026
- Escena 1 «¿GASOLINA CARA?». Mejor nota: 6/10 con Muse-Glimmer-30B, que no es `glimmer-chat`. Esa app da 401 y le falta su clave.
  - r3b (`mejores/MEJOR_ronda3_escena1_r3b.mp4`): Rafael habla natural con InfiniteTalk, sin halo, pero el carro queda quieto.
  - Si se recorta a Rafael para mover el carro detrás de él, aparece un halo.
  - El criterio de WhatsApp sale entre 3 y 4 porque la toma 1 no lleva CTA.
- Decisiones abiertas de Carlos:
  1. ¿Va «WhatsApp 55 7386 9438» desde la toma 1?
  2. ¿Una hora más de GPU con un modelo que genere la escena completa con audio (LongCat-Video-Avatar, Wan 2.2 S2V, etc.) para no recortar a Rafael?
- Siguiente paso sugerido: darle a InfiniteTalk el cuadro con la placa limpia y el carro ya colocado, pedir el movimiento lateral del carro en el prompt, o usar un modelo de escena completa.

## Archivos
- `scripts/`: build_escena1.py (2.5D), glimmer_local.py (calificador CPU sustituto), glimmer_real.py (Muse-Glimmer-30B en Modal), prep_gr.py, r3/ (InfiniteTalk run + build).
- `scripts/apps/`: apps de Modal (qwen_edit_cfj, latentsync_cfj, infinitetalk_cfj, glimmer_muse_cfj, run_qwen, bajar_paralelo).
- `ref/`: storyboard, comparación de calidad, video actual, audio_full.wav y transcripcion_palabras.txt (tiempos por palabra).
- `mejores/`: el mejor video y su hoja de cuadros de cada ronda.
