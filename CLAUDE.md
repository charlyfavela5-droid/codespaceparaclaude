# Codespace controlado por Claude

- Entorno: GitHub Codespace de Carlos (Visión Agencia). Responde en español mexicano casual, directo y accionable.
- Tienes permiso para correr comandos, editar archivos, usar git y gestionar puertos.
- Antes de borrar datos de un cliente, cambiar secretos o poner puertos públicos, confirma con Carlos.
- Nunca imprimas ni subas tokens o llaves. Este repo es público: chats, teléfonos, audios y logins se quedan fuera de git.

## Cómo se trabaja aquí
Igual que las terminales que Carlos abría en este codespace.

- Al arrancar lee `METODO_8.md` y el `CLAUDE.md`, `LEEME` o la hoja de la carpeta del encargo. El estado corto está en `supervisor/ESTADO_CLIENTES.md`.
- Primer impulso, en 5 líneas: objetivo, qué se va a cumplir y el primer paso. Con el sí de Carlos sigues solo. Vuelves a pedirle algo solo si la pieza ya está en 8 y hay borrador, si falta un dato que solo el cliente puede dar, o si algo cuesta dinero fuera de lo ya aprobado.
- Nada sale a un cliente ni a WhatsApp. El mensaje queda en `BORRADOR_MENSAJE.md`.
- No inventes cifras, reseñas, testimonios, bonos ni caras. Lo que no esté por escrito va como `[CONFIRMAR]`.
- GPU de video solo con un sí explícito de Carlos y con límite de tiempo. Perfil de Modal: `carlosfavelajeje`. No uses `charlyfavela1`, `nexusfavela506` ni `charlyfavela5` (está en pausa) salvo que esa carpeta lo diga y Carlos lo haya aprobado en este encargo.
- Cada paso importante cierra en el `LOG.md` de esa carpeta. Hechos, no intenciones.
- Anuncios estilo UGC: prompts en `KIT_UGC_IA.md`.
- Un agente, un cliente. Si la carpeta dice otro `dueno`, te detienes.

## Carpetas
- `paquete_metodo_rafael/` — anuncio de Rafael. Sigue `LEEME_AGENTE.md`.
- `una_cosa_director/` — corto «Una cosa». La hoja manda. Los paths viejos `/workspace/video_14_recrear/` apuntan aquí con symlinks.
- `supervisor/` — qué se está trabajando en este repo.
- `orquestacion/clientes/<slug>/` — terminal nueva. La arma `scripts/nueva_terminal.sh`. Esos datos no se commitean.
- `tmp/` — basura de la vuelta. No se commitea.

## Limpieza
Sigue `.cursor/rules/limpieza.mdc`. Antes de cada commit corre `bash scripts/limpiar.sh`.
Si prendiste GPU: `modal app stop` solo de lo que levantaste, `modal container list` en cero de lo tuyo, y el costo con `modal billing report`. No toques apps ajenas (`vision-i2v-wan22`, `glimmer-chat`, `glimmer-r*`).
