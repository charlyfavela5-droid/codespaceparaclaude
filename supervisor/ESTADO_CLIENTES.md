# Estado de clientes y prospectos · vuelta 4 · 26 nov 2026, 02:06 (hora Sonora)

**Fuentes de esta vuelta:** WhatsApp de 3 días vía `supervisor/bajar_wa.py` (Modal + WaAPI, solo lectura): 460 chats, 51 con actividad, texto legible en unos 15. El investigador gratis devolvió 5 líneas incompletas (ver fallas técnicas), así que leí el dump original (`scratchpad/wa_v4.txt`) y verifiqué todo ahí. Cruzado con `carril_imagenes_prospectos/cola_lote.md`, `rafael_video/LOG.md`, `entregas_jesus/LOG.md`, `cliente_jose/LOG.md`, `director_creativo/LOG.md`.

**Horas** = desde el último mensaje de texto del CLIENTE, hora Sonora (UTC − 7). Para chats sin texto legible se pone el último movimiento en hora Sonora.

**Lo que cambió contra la vuelta 3:**
- **Jesús:** el texto de v13 dice literalmente *«La imagen es suya, animada con IA a partir de su propio video»*. Eso choca con la regla CERO IA en la cara. Ya no es una duda: hay que decidir antes de mandar v13b.
- **Victor:** pidió *«cómo que te puedo enviar?»* (20:24 Sonora 25 nov) y no tiene respuesta. El 14 nov se le escribió *«anuncios de 8/10, ya activos en Meta»*, mientras la nota interna de ese día decía 6/10.
- **Plantilla «Calificación de la IA de Facebook: 9/10»:** ya fue a 4 prospectos en la misma noche (ver urgente #1).
- **Rafael:** la última frase del cliente es 21:12 Sonora 25 nov (la vuelta 3 la tenía bien, pero el «hay que mentir» fue 18:35). Además, las piezas Buen Fin de 8.0–8.5 se le mandaron a las 19:41 y dos horas después Glimmer las dio en 4/10. Hay que aclararle cuál vale.
- **656 557 2694 (jurídicos):** su último «Ok» es 23:07 Sonora (no 23:12, que es el pitch de Carlos).
- **Nuevo en el dump:** 998 331 6522 (chat con movimiento, sin texto).

---

## URGENTE HOY (decisiones de Carlos)

1. **Plantilla «📊 Calificación de la IA de Facebook: 9/10» a prospectos** · riesgo de reputación · **hoy**.
   - Enviada a 4 prospectos en la misma noche: 1 56 3278 1243 (21:17 Sonora 25 nov), 1 33 1966 7744 (23:11), 1 667 254 1001 (00:36), 1 222 323 0588 (00:54).
   - Problemas del texto: *«Facebook le da la calificación en automático»* no es cierto (el 9/10 es Glimmer, nuestro calificador). Además *«he visto resultados con todos mis clientes»* y el caso del abogado con divorcios de 20 mil no tienen prueba en el repo. A 1 33 1966 7744 se le dijo *«está en 6.5»*, un score interno.
   - **Decisión:** ¿pausamos esa plantilla ya? ¿Qué le decimos a los 4?

2. **Jurídicos 656 557 2694 (Cd. Juárez)** · fase 2 · promesa que vence hoy.
   - Prometido: *«Mañana le mando las primeras versiones 🫡»* (23:12 Sonora 25 nov). Último mensaje del cliente: *«Ok»* 23:07.
   - Falta: 3 imágenes + video (**nosotros**, sin terminal → producir en carril). Fotos del despacho (**cliente**): el propio chat dice que ayudan a la fórmula.
   - **Confirmar antes de producir:** 1 33 1966 7744 también escribió «servicios jurídicos» (00:02 Sonora). Puede ser el mismo negocio o no. Si no, son dos producciones.
   - Pregunta lista para el cliente: *«¿Tienes fotos tuyas o de tu despacho que podamos usar?»*

3. ⚠ **Victor Hugo Servilin** · cliente · promesa vencida, sin resultados y con cobro pendiente.
   - *«Hoy le entrego anuncios»* (15:26 Sonora 25 nov): no se entregó.
   - Victor (20:24 Sonora 25 nov): *«cómo que te puedo enviar?»*. Sin respuesta.
   - Su última campaña dio **0 clientes**: solo llegaron buscando empleo. Lo dijo él (17:09 Sonora 25 nov).
   - Del 15 al 16 nov se le pidió un pago por Mercado Pago para «activar» y «dejar al 100» un sistema que no se entregó. Ese cobro es el riesgo principal. No envié nada.
   - **Decisión:** ¿mantenemos el mes gratis (16 nov)? ¿Cobramos algo más, o primero entregamos la pieza? Sugerencia: sin cobros hasta entregar.
   - Pieza ≥8: **nosotros**. Sin terminal.

4. **Jesús (tatuador, Cancún)** · cliente · v13b 8.5 ✅ listo para mandar, con 4 decisiones antes.
   - a) **¿Mandamos v13b?** Sustituiría a v13.
   - b) **IA en la cara:** v13 usa imagen «animada con IA» de Jesús. v13b corrige labios, pero no hay constancia de que se quitó la IA. Decide si v13b sale tal cual o se rehace sin IA en la cara.
   - c) **Envíos no autorizados:** el chat muestra mensajes desde nuestra cuenta a Jesús: v13 (18:20 Sonora 25 nov), v13b (19:29), instrucciones de Meta (19:51) y el ID de Business Manager `717004648166977` (21:11). No hay autorización registrada en ningún LOG. Carlos no ha respondido a la pregunta del 22:55.
   - d) **WhatsApp del anuncio 55 2687 8812:** sin confirmar. Su nota de voz no la transcribe Whisper; hay que escucharla. Las notas de voz de 20:20–20:22 Sonora 25 nov siguen sin transcribir.
   - Jesús tiene que asignar el socio en Meta (lo hace él).
   - Último mensaje del cliente: notas de voz 25 nov 20:22 Sonora (≈5.7 h). Pedido desde 23 nov. Terminal: `entregas_jesus`.

5. **Rafael BYD** · cliente · fase 7 · último mensaje 21:12 Sonora 25 nov (≈4.9 h). Terminal: `rafael_video`.
   - Rafael dijo: *«no he entregado ningún BYD»*, *«no he vendido ninguno»*, *«unos 2 por mes»* y *«Hay que mentir bro»*. Carlos respondió que no se inventan cifras ni reseñas.
   - Glimmer: v14 4/10 (prueba social 0 y, sin eso, no pasa de 5). Lote 2 (`[PRUEBA]`) 4/10: piezas con apariencia de IA y sin prueba social.
   - **Decisiones:** (1) ¿quitamos del video el bono de $30,000, el crédito y «sin letras chiquitas» hasta tener confirmación escrita de la agencia? Rafael solo lo confirmó de palabra («vigente hasta el 31 de diciembre»). (2) ¿autorizas un 4.º intento o lo pausamos?
   - Falta de Rafael: capturas de reseñas reales o mensajes de clientes (con permiso) y la confirmación escrita.

6. ⚠ **José (Grupo JR, impermeabilización)** · fase 9 · sin terminal · sin texto desde 23 nov 19:05 Sonora (≈79 h).
   - Versiones contradictorias: v7 4/10 (vuelta 1 y chat de Carlos) contra `cliente_jose/LOG.md`, que dice **jose_v7f 6.5/10** y v3 réplica 7.0. Carlos decide qué se muestra.
   - El mensaje para José está en borrador, no enviado. Pregunta lista: *«¿Mandas tu antes y después real, o un clip tuyo hablando a cámara?»*

---

## IMÁGENES DE PROSPECTOS PENDIENTES (en orden de producción)

| # | Prospecto | Fase | Estado verificado | Falta · quién | Siguiente paso |
|---|---|---|---|---|---|
| 1 | **656 557 2694** · jurídicos Cd. Juárez | 2 | Prometido «mañana» (25 nov 23:12). Último «Ok» 23:07 | 3 imágenes + video · **nosotros**. Fotos · **cliente** | Confirmar duplicado con 33 1966 7744 y producir hoy |
| 2 | **56 4895 0284** · playeras | 2 | Sin texto. Último movimiento 20:03 Sonora 25 nov. `cola_lote.md` #1: fotos + oferta CH-3XL, envío a todo el país | 3 imágenes · **nosotros**. Verificar que el material esté en disco | Producir (cola #1) |
| 3 | **999 329 8746** · nacional | 2 | Sin texto. Último movimiento 20:11 Sonora 25 nov. `cola_lote.md` #2: ya mandó imágenes | 3 imágenes · **nosotros**. Verificar material | Producir después del #2 |
| 4 | **Lic. Giovanni Pulido** | 4 | Sin texto. Último movimiento 18:03 Sonora 24 nov. `cola_lote.md` #3: 3 imágenes ya en 8 | Borrador de entrega · **Carlos decide** | Borrador. Nada sale sin su OK |
| 5 | **744 909 2858** · tours La Paz | 2 | Sin texto. Último movimiento 19:27 Sonora 25 nov. `cola_lote.md` #4: material «mañana» | Material · **cliente** | Esperar material |

Fase 1 (pitch enviado, esperando info) no entra aquí: no tienen material todavía.

---

## ESPERANDO AL CLIENTE

Todo queda como borrador. Nada se manda sin OK de Carlos.

| Número | Fase | Último mensaje del cliente | Pregunta lista |
|---|---|---|---|
| **1 33 1966 7744** | 1 | *«No le entendí bien lo que me quiso decir»* · 00:02 Sonora 26 nov (≈2.1 h). Ya dijo «servicios jurídicos» | *«¿Qué servicio jurídico ofreces, en qué ciudad, y tienes fotos tuyas o de tu despacho?»* (ver urgente #1 antes de responder) |
| **1 667 254 1001** | 1 · NUEVO | *«¡Hola! Quiero más información»* · 00:31 Sonora 26 nov (≈1.6 h). Pitch y «9/10» enviados 00:36 | *«¿Qué vendes, cuál es tu oferta y en qué zona? Si ya tienes anuncios, mándamelos.»* (urgente #1) |
| **1 222 323 0588** | 1 · NUEVO | *«¡Hola! Quiero más información»* · 00:47 Sonora 26 nov (≈1.3 h). Pitch y «9/10» enviados 00:54 | Misma pregunta (urgente #1) |
| **1 662 282 1866** | 1 | *«En un momento»* · 22:47 Sonora 25 nov (≈3.3 h). Carlos contestó 22:48 | *«¿Qué vendes, oferta y zona?»* |
| **1 55 1899 6830** | 1 | *«¡Hola! Quiero más información»* · 23:11 Sonora 25 nov (≈3 h). Pitch 23:12 | Misma pregunta |
| **1 448 150 4008** | 1 | *«¡Hola! Quiero más información»* · 23:03 Sonora 25 nov (≈3.1 h). Pitch 23:04 | Misma pregunta |
| **1 477 647 3810** | 1 | *«¡Hola!»* · 21:20 Sonora 25 nov (≈4.8 h). Sin respuesta al pitch (22:46) | Misma pregunta |
| **1 56 3278 1243** | 1 | *«Okay»* · 21:14 Sonora 25 nov (≈4.9 h). Recibió el «9/10» a las 21:17 | *«¿Qué vendes, oferta y zona?»* (urgente #1 antes) |
| **Victor Hugo Servilin** | cliente | *«cómo que te puedo enviar?»* · 20:24 Sonora 25 nov (≈5.7 h) | *«Por aquí mismo por WhatsApp: mándame la información nueva que quieras en sus anuncios.»* (urgente #3 antes) |
| **Rafael BYD** | cliente | *«Gracias»* · 21:12 Sonora 25 nov (≈4.9 h) | Ver urgente #5 |

---

## TABLA COMPLETA (orden de urgencia)

⚠ = más de 2 días sin entrega, o sin terminal. Horas contadas a las 02:06 del 26 nov, hora Sonora.

| Nombre o número | Cliente/prospecto | Fase | Qué se prometió y cuándo | Qué falta y quién lo tiene | Terminal | Siguiente paso | Horas |
|---|---|---|---|---|---|---|---|
| **Jesús (tatuador)** ⚠ | Cliente · Cancún | 7 | *«Ya quedó en 8»* (25 nov 18:20 Sonora). v13b 8.5 | Sí de Carlos, IA en cara, envíos, WA 55 2687 8812 · **Carlos**. Socio en Meta · **Jesús** | `entregas_jesus` | Urgente #4 | ≈5.7 h (notas de voz) |
| **656 557 2694** | Prospecto · jurídicos Cd. Juárez | 2 | *«Mañana le mando las primeras versiones»* (25 nov 23:12) | Producir · **nosotros**. Fotos · **cliente** | sin terminal (carril) | Producir hoy | ≈3 h |
| **Victor Hugo Servilin** ⚠ | Cliente | 8 (sin resultados) | *«Hoy le entrego anuncios»* (25 nov 15:26); mes gratis (16 nov) | Pieza ≥8 · **nosotros**. Decisión y cobros · **Carlos** | sin terminal | Urgente #3 | ≈5.7 h |
| **Rafael BYD** | Cliente · BYD | 7 | *«Ahí me pondré a seguirle»* (25 nov 21:11 Sonora) | Sí/no de bono y prueba social · **Carlos**. Confirmación y reseñas reales · **Rafael** | `rafael_video` | Urgente #5 | ≈4.9 h |
| **José (Grupo JR)** ⚠ | Cliente · impermeabilización | 9 | Pidió depositar y arrancar (vuelta 1) | Versión a mostrar · **Carlos**. Antes/después o clip · **cliente** | sin terminal | Urgente #6 | ≈79 h (sin texto) |
| **Giovanni Pulido** ⚠ | Prospecto/cliente | 4 | 3 imágenes en 8 (cola #3) | Borrador de entrega · **nosotros** | sin terminal (`carril_imagenes_prospectos`) | Borrador para Carlos | ≈32 h (sin texto) |
| **Alberto / Dra. Ángeles (veneers)** ⚠ | Cliente | 4–6 | Compromisos vencidos; cobro sin comprobante (vuelta 1) | Comprobante de pago · **cliente** | sin terminal | Confirmar comprobante antes de piezas | último mov. 23 nov 18:44 (sin texto) |
| **GilSan** | Cliente/prospecto | 3 | Taller navideño 8/10 (pasa). Curso de velas 7.5/10 | Mes del curso · **cliente** | sin terminal | Esperar respuesta | último mov. 24 nov 20:21 (sin texto) |
| **Amy (VIP Taxis)** | Cliente | 8 | 29 nov: canceló la publicidad; solo quiere la app bien (no suena al caer servicio, ubicación imprecisa) | 1 dic: arreglo publicado (commit a5d0a67, amy-vip-taxi-1.onrender.com): auto-ping anti-sueño + GPS que se afina y punto arrastrable. Falta: choferes reabran la app y acepten avisos; servicio de prueba · **Carlos** | sin terminal | Mandar borrador de WA a Amy | 1 dic |
| **1 55 1355 0035** y **1 33 1667 2777** | Prospecto | 1 | Sin texto | Verificar a mano | sin terminal | Revisar en WhatsApp | último mov. 25 nov 21:05 |
| **449 524 5780** | Prospecto | 1 | Sin texto | Verificar a mano | sin terminal | Revisar en WhatsApp | último mov. 25 nov 18:48 |
| **668 200 5813** | Prospecto | 1 | Sin texto | Verificar a mano | sin terminal | Revisar en WhatsApp | último mov. 25 nov 20:03 |
| **33 3441 0780** | Prospecto | 1 | Sin texto | Verificar a mano | sin terminal | Revisar en WhatsApp | último mov. 25 nov 19:39 |
| **998 331 6522** | Prospecto · NUEVO en el dump | 1 | Sin texto | Verificar a mano | sin terminal | Revisar en WhatsApp | último mov. 25 nov 18:25 |
| **667 138 3433** | Prospecto | 1 | Sin texto | Verificar a mano | sin terminal | Revisar en WhatsApp | último mov. 25 nov 16:48 |
| **631 298 9539** | Sin identificar | ? | Sin texto | Identificar a quién pertenece | sin terminal | Revisar en WhatsApp | último mov. 24 nov 19:41 |
| **Sergio Chiltepinos** | Cliente · Nogales | sin dato | Credencial lista (25 nov 19:15 Sonora). Sin promesa abierta | Nada del lado nuestro · cerrado | sin terminal | Ninguno. Confirmar que llegó | ≈5.6 h |

Otros chats con actividad sin texto legible (último movimiento entre 23 y 25 nov): 744 909 2858 (en la tabla de imágenes), 56 4895 0284 y 999 329 8746 (también en imágenes), 33 1667 2777 y 55 1355 0035 (arriba), +34 930 48 27 15 (25 nov 02:01), 631 147 2965, 55 5232 5663, 729 819 0827, 56 6372 3123, Dr. Conde (23–24 nov). Mariano (Vizcaíno), José Luis Ortiz (Rennova), Fernando (Anegocios), Jesús Rivas (RIMO) y Ray (prospecto_ray) no tienen movimiento en la ventana de 3 días: siguen con lo de la vuelta 1, sin información nueva.

---

## BLOQUE 4 · FALLAS TÉCNICAS (no reparadas)

`../ISSUES_INFRA.md` no existe en el repo. Estas fallas quedan aquí:
- **Investigador gratis (`scripts/gratis.py`):** en esta vuelta devolvió 5 líneas de unos 15 chats con texto (modelo `openai/gpt-oss-120b`) y dijo «sin texto» en uno que sí lo tiene. Lleva cuatro vueltas seguidas fallando. Lo leí yo. Recomendación: pasarle un chat por llamada, con el texto ya filtrado.
- **Envíos desde nuestra cuenta sin autorización registrada:** Jesús (v13, v13b, instrucciones de Meta, ID de BM) y la plantilla «9/10» a prospectos. No se identificó qué script los manda. No se reparó nada.
- **WaAPI `fetch-messages`:** la mayoría de los chats con actividad no dan texto legible (media, notas de voz). Esos quedan «sin texto».
- **Timestamps de WaAPI:** vienen en UTC. Se restan 7 h para hora Sonora.
- **`modal run` con `python -I`:** falla con `ModuleNotFoundError: typing_extensions`. Sin `-I` funciona (así corrió `bajar_wa.py`).

---

## Qué no se pudo verificar
- Chats sin texto (Giovanni, Alberto, 999 329 8746, 56 4895 0284, 744 909 2858, etc.): su estado sale de `cola_lote.md` y de vueltas anteriores, **no del WhatsApp de hoy**.
- Notas de voz de Jesús (20:20–20:22 Sonora 25 nov): sin transcribir. Contienen el WhatsApp del anuncio según el chat, pero no se confirmó.
- José: qué versión (v7 o v7f) se le mostró y si la fecha del último mensaje del cliente es correcta.
- Si 1 33 1966 7744 y 656 557 2694 son el mismo negocio.
- Si la plantilla «9/10» se mandó automáticamente o a mano.
- Mariano, Rennova, Fernando, Jesús Rivas y Ray: sin actividad en 3 días; sin información nueva.

### Dr. Conde · 2 dic 2026
Agente `agente-dr-conde` activo (webhook WAHA + Groq). Se presentó en el chat y le mandó la calificación de su video del 1 dic: 6/10 (v2: 5/10). Para llegar a 8 faltan del doctor: cédula o años de experiencia, reseñas reales, zona y horario, y confirmar que los $900 siguen vigentes. Siguiente paso: cuando conteste, armar la v4 de 25-30 s.
- 2 dic: el agente no respondía a «Crea nueva version agente» (solo veía «agente» al inicio). Ya se arregló y ya contestó. La v4 (`cliente_dr_conde/v4_dr_conde.mp4`, 30 s, «$900 con ultrasonido» desde el s0) quedó en 6/10 con Glimmer: NO se ha enviado. Para llegar a 8 falta abrir con un gancho de dolor o duda y tener los datos del doctor (vigencia de los $900 y reseñas).
- 2 dic (tarde): v5 armada (`cliente_dr_conde/build_v5.py` → `v5_dr_conde.mp4`, 33 s, gancho de dolor + $900 desde s0, subtítulos por palabra sin cortes) pero NO sirve para enviar: el video que mandó el doctor ya trae subtítulos, panel y franja pegados y se duplican. Bloqueo: pedirle el video original sin letras (dijo «no lo tengo en el cel»). Borrador en `cliente_dr_conde/BORRADOR_MENSAJE_DR.md`.
- 2 dic (noche): el doctor mandó el video SIN editar. v5 lista con él (`cliente_dr_conde/v5_dr_conde.mp4`, 32 s, subtítulos sin cortes, gancho de dolor, $900 desde s0, tarjeta «Escribe CITA»): Glimmer 6/10. Para el 8 faltan datos del doctor (alcance/vigencia de $900, reseñas o años, zona y horario, 3 s de apertura). Borrador listo en BORRADOR_MENSAJE_DR.md, sin enviar.
