#!/bin/bash
# Convertit les .docx en PNG d'aperçu (LibreOffice) : bash produits/etsy/src/apercus-cv.sh
cd "$(dirname "$0")" && mkdir -p apercus && T=$(mktemp -d)
soffice --headless --convert-to pdf --outdir $T ../pack-cv/*.docx >/dev/null 2>&1
for f in $T/*.pdf; do n=$(basename "$f" .pdf); pdftoppm -r 150 -png -singlefile "$f" "apercus/$n" 2>/dev/null; done
rm -rf $T; ls apercus
