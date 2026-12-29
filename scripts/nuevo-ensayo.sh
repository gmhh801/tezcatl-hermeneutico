#!/usr/bin/env bash
# Licencia: MIT (ver LICENSE-CODE en la raíz del repositorio)
# Crea un nuevo proyecto de ensayo/investigación desde resources/ensayo-abierto
# Uso: ./nuevo-ensayo.sh <slug-carpeta> ["Título provisional"] [directorio-destino]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PLANTILLA="${SCRIPT_DIR}/../resources/ensayo-abierto"
DESTINO_BASE="${3:-${HOME}/Proyectos/escritura}"

if [[ $# -lt 1 ]]; then
  echo "Uso: $0 <nombre-carpeta> [\"Título provisional\"] [directorio-destino]"
  echo "Ejemplo: $0 mi-ensayo \"Título provisional de mi ensayo\""
  exit 1
fi

SLUG="$1"
TITULO="${2:-$SLUG}"
FECHA="$(date +%Y-%m-%d)"
DESTINO="${DESTINO_BASE}/${SLUG}"

if [[ ! -d "$PLANTILLA" ]]; then
  echo "Error: no se encontró la plantilla en '$PLANTILLA'" >&2
  exit 1
fi

if [[ -e "$DESTINO" ]]; then
  echo "Error: ya existe '$DESTINO'" >&2
  exit 1
fi

mkdir -p "$DESTINO_BASE"
cp -r "$PLANTILLA" "$DESTINO"

python3 - "$DESTINO" "$TITULO" "$FECHA" <<'PY'
import pathlib, sys
dest, titulo, fecha = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3]
for name in ["README.md", "semilla.md", "fuentes.md", "borrador.md", "METODOLOGIA_IA.md", "BITACORA_PROCESO.md"]:
    p = dest / name
    if p.exists():
        text = p.read_text(encoding="utf-8")
        text = text.replace("{{TITULO}}", titulo).replace("{{FECHA}}", fecha)
        p.write_text(text, encoding="utf-8")
PY

cd "$DESTINO"
git init -q
git add .
git commit -q -m "Inicio de semilla orgánica: ${TITULO}"

echo "Proyecto creado en: ${DESTINO}"
echo "Siguiente paso: coloca tus grabaciones en '${DESTINO}/audio/' y registra sus huellas SHA-256."
