#!/usr/bin/env bash
# Revisa que este repo público no se lleve secretos, chats ni renders de prueba.
# Vacía tmp/. No para apps de Modal: eso se hace a mano, solo con las que tú levantaste.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

if [ -d tmp ]; then
  find tmp -mindepth 1 -maxdepth 1 ! -name .gitkeep -exec rm -rf {} +
fi

find . -type d -name __pycache__ -prune -exec rm -rf {} +
find . -type d -name .pytest_cache -prune -exec rm -rf {} +

fallas=0
marcar() {
  echo "limpieza: $1" >&2
  fallas=1
}

# Solo lo nuevo (stage o sin trackear). El material que ya está en ref/, mejores/ y una_cosa_director/ se queda.
candidatos() {
  git diff --cached --name-only --diff-filter=A
  git ls-files --others --exclude-standard
}

medio_permitido() {
  case "$1" in
    paquete_metodo_rafael/mejores/*|paquete_metodo_rafael/ref/*|una_cosa_director/*) return 0 ;;
    *) return 1 ;;
  esac
}

while IFS= read -r f; do
  [ -n "$f" ] || continue
  case "$f" in
    orquestacion/clientes/.gitkeep|orquestacion/entradas/audios/.gitkeep|tmp/.gitkeep)
      ;;
    *.credentials.json|.claude-cuentas/*|*/.claude-cuentas/*|.env|*/.env|*/.env.*|tokenmodal|Tokenbuenowaapi|*/slack_vision.env|orquestacion/entradas/*.csv|orquestacion/entradas/*.json|orquestacion/CUBETAS.md|orquestacion/cubetas.json|orquestacion/clientes/*)
      marcar "no se sube (secreto o dato de gente): $f"
      ;;
    *.mp4|*.mov|*.wav|*.mp3|*.ogg|*.m4a)
      if ! medio_permitido "$f"; then
        marcar "medio nuevo fuera de ref/, mejores/ o una_cosa_director/: $f"
      fi
      ;;
  esac
done < <(candidatos | sort -u)

if git diff --cached -U0 -- . 2>/dev/null | grep -E -q 'BEGIN (RSA |OPENSSH |EC )?PRIVATE KEY|xox[baprs]-|sk-ant-|AKIA[0-9A-Z]{16}'; then
  marcar "el stage trae una llave o un token. Quítalo antes de commitear."
fi

if [ "$fallas" -ne 0 ]; then
  echo "limpieza: no está listo para commit." >&2
  exit 1
fi

echo "limpieza: tmp vacío, sin secretos trackeados."
echo "Si prendiste Modal, apaga solo tus apps y confirma 0 contenedores tuyos."
