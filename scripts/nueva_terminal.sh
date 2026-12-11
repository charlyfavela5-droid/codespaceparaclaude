#!/usr/bin/env bash
# Arma la carpeta de una terminal, como en el codespace.
# Uso: bash scripts/nueva_terminal.sh <slug> "lo que ya se sabe"
# La carpeta queda en orquestacion/clientes/<slug>/ y NO se commitea.
set -euo pipefail

if [ "$#" -lt 2 ]; then
  echo "Uso: bash scripts/nueva_terminal.sh <slug> \"lo que ya se sabe\"" >&2
  exit 1
fi

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
slug="$1"
info="$2"
dest="$ROOT/orquestacion/clientes/$slug"

if [[ ! "$slug" =~ ^[a-z0-9][a-z0-9-]{0,40}$ ]]; then
  echo "El slug va en minúsculas, números y guiones." >&2
  exit 1
fi

mkdir -p "$dest/material" "$dest/piezas" "$dest/preliminar"

if [ ! -f "$dest/CLAUDE.md" ]; then
  cat > "$dest/CLAUDE.md" <<EOF
# Terminal · ${slug}

Lo que se sabe: ${info}

Trabajas solo para este cliente. Si un archivo dice otro dueno, te detienes.
Lee el CLAUDE.md y METODO_8.md de la raíz, y esta carpeta.

- Objetivo: cumplir lo que Carlos ya prometió, con material real, hasta 8 en dos lecturas.
- Nada sale al cliente. El mensaje va en BORRADOR_MENSAJE.md.
- GPU solo con un sí explícito de Carlos.
- Cada paso cierra en LOG.md. Lo no confirmado queda como [CONFIRMAR].
EOF
fi

[ -f "$dest/LOG.md" ] || printf '# LOG · %s\n' "$slug" > "$dest/LOG.md"
[ -f "$dest/ESTADO.md" ] || printf '# Estado · %s\nfase: INICIO\nnota: -\nsiguiente: leer el encargo\n' "$slug" > "$dest/ESTADO.md"
[ -f "$dest/BORRADOR_MENSAJE.md" ] || printf '# Borrador · %s\n\n(Todavía no hay mensaje. Nada se envía desde aquí.)\n' "$slug" > "$dest/BORRADOR_MENSAJE.md"

echo "Lista: $dest"
echo "No se commitea. Al cerrar, corre bash scripts/limpiar.sh"
