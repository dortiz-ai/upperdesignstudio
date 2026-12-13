#!/usr/bin/env bash
# Crea una copia independiente y limpia del repositorio, lista para subir a otra cuenta de GitHub.
# No arrastra el historial ni archivos ignorados (salidas/, node_modules/, entradas del agente).
#
# Uso:
#   bash scripts/exportar-repo.sh <carpeta-destino> [url-del-repo-nuevo]
# Ejemplo:
#   bash scripts/exportar-repo.sh ../studio-otra-marca https://github.com/otra-cuenta/studio-otra-marca.git
#
# Si das la URL, configura el remoto "origin" y sube la rama main (el repo nuevo debe existir y estar vacío).
set -euo pipefail
DEST="${1:?Indica la carpeta destino}"
URL="${2:-}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
if [ -e "$DEST" ] && [ -n "$(ls -A "$DEST" 2>/dev/null)" ]; then echo "La carpeta $DEST ya existe y no está vacía." >&2; exit 1; fi
mkdir -p "$DEST"
# Solo los archivos versionados del último commit
git -C "$ROOT" archive --format=tar HEAD | tar -x -C "$DEST"
cd "$DEST"
git init -q -b main
git add -A
git commit -q -m "Copia inicial de Upper Studio (motor + paquete de marca Upper)"
echo "Copia creada en $(pwd) con $(git ls-files | wc -l | tr -d ' ') archivos."
if [ -n "$URL" ]; then
  git remote add origin "$URL"
  git push -u origin main
  echo "Subida a $URL"
else
  echo "Para subirla: git -C \"$(pwd)\" remote add origin <url> && git -C \"$(pwd)\" push -u origin main"
fi
