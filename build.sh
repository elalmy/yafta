#!/bin/sh
# Rebuilds the UFO from the drawings, then the TTF and WOFF2.
set -e
cd "$(dirname "$0")"
python3 sources/build_sources.py
mkdir -p fonts/ttf fonts/webfonts
python3 -m fontmake -u sources/Yafta-Regular.ufo -o ttf --output-path fonts/ttf/Yafta-Regular.ttf --flatten-components --conversion-error 0.0007 --verbose WARNING
python3 sources/finish.py
