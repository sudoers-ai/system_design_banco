#!/usr/bin/env bash
# Reexporta em PNG todos os .drawio de templates/diagramas/ (quem mantem o
# repositorio). Precisa de Docker; usa a imagem rlespinasse/drawio-export,
# que traz o draw.io Desktop. Os alunos exportam pelo proprio draw.io.
set -euo pipefail
cd "$(dirname "$0")/../templates/diagramas"
saida=$(mktemp -d)
docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp -v "$PWD":/data -v "$saida":/saida -w /data \
  rlespinasse/drawio-export -f png -b 20 --remove-page-suffix -o /saida --output-mode absolute /data
find "$saida" -name '*.png' -exec cp {} . \;
rm -rf "$saida"
ls -l ./*.png
