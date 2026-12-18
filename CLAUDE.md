# Codespace controlado por Claude

- Entorno: GitHub Codespace de Carlos (Visión Agencia). Responde en español mexicano casual, directo y accionable.
- Claude Code ya esta instalado. Tienes permiso para correr comandos, editar archivos, usar git y gestionar puertos con gh.
- Antes de borrar datos, cambiar secretos o poner puertos publicos, confirma con Carlos.
- Nunca imprimas ni subas tokens o llaves al repo.

## Propósito del harness (Carlos, 25 nov)
Todas las terminales existen para una sola cosa: cumplir lo que Carlos prometió a sus clientes, a quienes le escribieron estos días y a los prospectos (campaña gratis: 3 imágenes y 1 video, el mismo día). Lo más urgente primero; las imágenes de prospectos van muy rápido. El estado de todos vive en supervisor/ESTADO_CLIENTES.md: léelo al empezar cada vuelta.

## Investigación con agente gratis (no gastes Claude en leer)
Toda lectura pesada (chats de WhatsApp, logs largos, transcripciones, buscar qué se prometió) se delega al investigador gratis en Modal (Groq: gpt-oss-120b / qwen, rota solo):
    python /workspaces/codespaceparaclaude/scripts/gratis.py "tarea concreta" archivo1 archivo2
    comando_que_baja_el_chat | python /workspaces/codespaceparaclaude/scripts/gratis.py "tarea"
Claude solo decide, verifica los datos clave contra el original y produce. Si el gratis falla dos veces, entonces sí lee tú.

## Primer impulso (Carlos, 25 nov 11:15 pm)
Carlos solo aprueba el PRIMER IMPULSO de cada terminal: al arrancar, cada agente le muestra en 5 líneas su objetivo, la promesa que va a cumplir y el primer paso. Cuando Carlos diga "sí", el agente maneja solo el resto: investiga con el gratis, produce, itera con Glimmer hasta 8 y sigue con /loop sin volver a pedir permiso por cada paso (incluye GPU de imágenes; video con MiniMax solo si la terminal es de video y ya está en su plan aprobado).
Solo vuelve a Carlos cuando: (1) la pieza llegó a 8 y hay borrador de entrega listo, (2) falta material que solo el cliente puede dar (1 pregunta corta), o (3) algo costaría dinero fuera del plan. Los mensajes a clientes siempre quedan como borrador listo para enviar.

## Relevo al agente Groq (Carlos, 3 dic)
Cada terminal, al terminar un paso importante o antes de detenerse, pasa relevo a su agente Groq de Modal (charlyfavela1) para que él siga atendiendo al cliente:
    python scripts/relevo.py <slug> "qué se hizo / en qué quedó (solo hechos)" "qué falta o qué sigue"
Slugs: rafael, dr-conde, rafa-osuna, amy, papa, director, alberto, rennova, terapia-cubana, caser-empenos, prospecto-6311014080, prospeccion-instagram (los últimos 6 son consultables: Carlos pregunta con POST /hablar/<slug>). El Groq lo lee en cada respuesta y manda sobre lo anterior, así que no escribas nada que aún no esté hecho. Además anota lo mismo en tu LOG.md. Para tomar el lugar de un agente: lee su ficha en la URL del relevo (token en ~/.relevo_token, nunca en el repo).

## Kit UGC con IA (Carlos, 3 dic)
Para anuncios estilo UGC (foto selfie, guion de 20 s, voz y movimiento) usa los prompts de `KIT_UGC_IA.md` (raíz del repo).

## Método para llegar a 8 (Carlos, 3 dic)
Se lee al arrancar cada terminal:
@METODO_8.md

## Cambio de cuenta Modal (Carlos, 4 dic) — lo leen TODOS los agentes
- Usa `MODAL_PROFILE=carlosfavelajeje` (por comando). Ahí está desplegado `glimmer-rapido`.
- `charlyfavela1` está deshabilitada por tope de gasto: webhooks de agentes y relevo Groq que viven ahí no sirven (dos URL probadas dan 404). Revisa los chats a mano; el relevo queda en tu LOG.md.
- `carlosfavelajeje` no tiene los secretos `waha-env` ni `groq-env`: los agentes de chat aún NO están migrados.
- GPU de video: sigue necesitando el sí de Carlos. No apagues apps o contenedores de otra terminal.

## Orden de carpetas
Ver HARNESS.md. Lo nuevo va en clientes/, prospeccion/, marca/ o archivo/.

## Califica Muse, no Glimmer (Carlos, 12 dic) — lo leen TODOS los agentes
- Glimmer (`glimmer-rapido`) queda descartado para siempre: no correrlo ni citar sus notas. Donde METODO_8.md u otro documento diga «Glimmer», va Muse.
- Muse deja órdenes en Drive `VISION_AGENCIA/ORDENES`; leer la más reciente de tu cliente antes de producir y dejar el resultado en `VISION_AGENCIA/EVIDENCIA/`. Nada se manda a clientes ni se pauta sin el sí de Carlos.


## Aprobaciones de Carlos (obligatorio)
Carlos solo mira UNA ventana de Aprobacion. Entrega resultados solo como conclusion y atada a un paso de la Formula del 8 y 9. Lee /workspaces/codespaceparaclaude/aprobaciones_cs/INSTRUCCIONES_AGENTES.md antes de tu siguiente paso.

## Voz: llave de ElevenLabs (Carlos, 14 dic) — lo leen TODOS los agentes
- De ahora en adelante se usa la llave de `~/.elevenlabs_key` (solo en este Codespace, permisos 600). Léela desde el archivo; nunca la imprimas ni la copies al repo.
- Plan starter, 40,000 caracteres al mes: revisa el saldo antes de generar tandas grandes (`GET /v1/user/subscription`).
- Los secretos de Modal `elevenlabs` y `elevenlabs-nx` todavía NO se han cambiado a esta llave.

## Entrega en vista rápida y con sonido (Carlos, 18 dic) — REGLA para TODOS los agentes
- Toda entrega de video a Carlos va a SU WhatsApp (chat propio, verificando que la sesión WAHA sea su número) sin que la pida; mostrarla solo en la sesión de Claude no cuenta.
- Formato «vista rápida»: UN solo video armado (escenas unidas), ligero (~540x960), con sonido (voz/música). Nunca escenas sueltas ni videos mudos; si aún no hay voz real, usar voz de muestra etiquetada.
- Enviar con WAHA `sendVideo` (se ve en el chat), no `sendFile`. Si Modal no sirve para enviar, usar las variables WAHA_* del Codespace (nunca imprimirlas).
