#!/bin/sh
# Builds the static and the variable fonts from the Light and Bold masters.
# Needs Python 3 and fontmake: pip install fontmake
set -e
cd "$(dirname "$0")"
fontmake -m HueCitadelDisplay.designspace -i -o otf --output-dir ../build
fontmake -m HueCitadelDisplay.designspace -o variable-cff2 --output-path "../build/HueCitadelDisplay[wght].otf"
rm -rf instances
