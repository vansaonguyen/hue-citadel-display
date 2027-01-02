#!/bin/sh
# Builds every font file of a release from the UFO masters into build/fonts/.
# Needs Python 3.10 or newer: pip install -r sources/requirements.txt
set -e
cd "$(dirname "$0")"
OUT=../build/fonts
export SOURCE_DATE_EPOCH="${SOURCE_DATE_EPOCH:-1798848000}"   # fixed date, so the same sources give the same files
rm -rf "$OUT"; mkdir -p "$OUT/variable"
fontmake -m HueCitadelDisplay.designspace -i -o ttf otf --keep-overlaps --output-dir "$OUT/static" --verbose WARNING
fontmake -m HueCitadelDisplay.designspace -o variable --keep-overlaps --output-path "$OUT/variable/HueCitadelDisplay[wght].ttf" --verbose WARNING
fontmake -m HueCitadelDisplay.designspace -o variable-cff2 --output-path "$OUT/variable/HueCitadelDisplay[wght].otf" --verbose WARNING
python3 finish.py "$OUT"
rm -rf instances
