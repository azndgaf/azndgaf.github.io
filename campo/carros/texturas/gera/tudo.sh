#!/bin/sh
# Refaz tudo do zero (uns 4 minutos em 2 núcleos). Precisa: numpy scipy opencv-python-headless pillow numba playwright (com Chrome) e node.
set -e; cd "$(dirname "$0")"
python3 mascaras.py; python3 tecidos.py; python3 superficies.py; python3 fotos.py; python3 pneu.py; python3 lentes.py; python3 painel.py; python3 placa.py; python3 atlas.py; node tintas.mjs; rm -f ../indice.json.trava; python3 confere.py
