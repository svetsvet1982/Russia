#!/bin/bash
# usage: tools/build_ep.sh SRC.txt META.json OUTBASE   (e.g. s01/src/E06.txt s01/src/E06.json s01/S01E06_Slug)
set -e
cd "$(dirname "$0")/.."
python3 tools/validate.py "$1"
python3 tools/gen_ep.py "$1" "$2" "$3"
node tools/p.js "$(pwd)/$3.tmp.html" "$(pwd)/$3.pdf"
rm -f "$3.tmp.html"
pdfinfo "$3.pdf" | grep Pages
