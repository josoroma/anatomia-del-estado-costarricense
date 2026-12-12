#!/bin/sh
# Une los capítulos en un solo archivo: libro/Anatomia-del-Estado-costarricense.md
# Uso: sh herramientas/armar.sh   (desde la carpeta libro/)
set -e
cd "$(dirname "$0")/.."
salida="Anatomia-del-Estado-costarricense.md"
: > "$salida"
for f in capitulos/*.md; do
  sed 's#(\.\./img/#(img/#g' "$f" >> "$salida"
  printf '\n' >> "$salida"
done
echo "$(wc -w < "$salida" | tr -d ' ') palabras en $salida"
