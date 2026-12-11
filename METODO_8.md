# Método para llegar a 8 (Visión Agencia)

Pedido de Carlos, 3 dic 2026, sacado de lo que fue pidiendo en el video de Rafael (BYD). Todo agente lo lee al arrancar.
Estado honesto: en Rafael la mejor versión (v38) sacó 7 en siete de ocho lecturas. El método todavía no tiene un 8 confirmado.

En este repo el relevo es el `LOG.md` de la carpeta. `scripts/relevo.py` y `scripts/memoria_grok.py` están en el repo privado, no aquí.

## Antes de producir
1. Escoger la BASE: el video que mejor logra el gancho o el gag con calidad, o una referencia aprobada por Carlos. Si pide réplica, copiar toma por toma.
2. Mirar todo el material del cliente (videos, audios, sonrisas) y definir desde el inicio su cara y su forma de hablar.
3. Hoja de personaje primero, desde fotos reales y con permiso escrito (cara y voz). Compararla con las fotos: parecido, realismo, ojos. Si la nueva sale peor, se queda la anterior.
4. Oferta confirmada por escrito (bono, crédito, vigencia, restricciones). Sin cifras, reseñas ni testimonios inventados.
5. Plan claro por pasos: qué se hace, qué cuesta, cómo se comprueba. Una prueba de una toma antes de rehacer todo.

## En cada vuelta
6. Cambiar lo que Glimmer señala y comparar la versión anterior contra la nueva en la misma llamada.
7. Revisar 8 ejes: gancho, visual, gag, subtítulos, beneficio, continuidad, energía, cierre. Mostrarlos en octágono con cómo corregir cada uno.
8. Un 8 solo vale confirmado en dos lecturas (varía 1 a 2 puntos y a veces inventa detalles; no ve movimiento ni oye).
9. Mandar las imágenes a Carlos para supervisar. Su «se ve mal» pesa más que la nota.
10. Registrar y decirle el gasto por ronda (estimado contra real).

## Piezas del anuncio
11. Oferta y fecha límite visibles desde el primer segundo, sin tapar el logo. Subtítulos por frase, sin repetir lo que ya está en pantalla.
12. Cierre: prueba o cita, WhatsApp y nombre de quien atiende.
13. Calidad: no ensanchar el recorte (hace halo); no estirar video de baja resolución; sombra de contacto; mismo color y luz que el fondo.

## Límites
14. Al cliente solo lo que Carlos ordene, con la nota real. Nunca prometer el 8 ni fechas. Revisar todo borrador antes de dejarlo listo.
15. GPU de video solo con el sí de Carlos. No publicar documentos internos del cliente.
16. Al terminar un paso: `LOG.md`. Para pasar el trabajo a otra IA: un markdown y un zip sin llaves, sin chats y sin crudos.

Prompts UGC: `KIT_UGC_IA.md`.

## Herramientas y lecciones del 3 dic
- Imágenes: Codex (`scripts/codex_img.py` en el repo privado); si llega a su límite, `imagenes-gpu` (FLUX.2 klein, prompt en inglés, hasta 4 referencias).
- Rafa hablando: InfiniteTalk. La cara cambia al hablar. Correrlo solo con orden de Carlos.
- Glimmer rechaza prompts muy grandes (varias imágenes anchas): reducirlas.
- La misma hoja o video recibe notas muy distintas: no declarar «la mejor» con una sola lectura.
