#!/bin/bash
# Mudou o corpo? Troque os numeros em medidas_ele.json (cm, nomes do criador do MetaHuman) e rode:
#   pip install bpy numpy scipy pillow matplotlib ; bash refaz.sh [tamanho da textura, 4096]
# Pede uns 7 GB de memoria em 4096; em 2048, uns 3.
set -e
cd "$(dirname "$0")"; T=${1:-4096}; mkdir -p tex
gcc -O3 -march=native -ffast-math -shared -fPIC pano.c -o pano.so -lm
python3 corpo2.py                                   # corpo de base, com osso, de prontos/corpo-dos-dois
cp corpo_ele.npz base_ele.npz; python3 corpo_ajusta.py medidas_ele.json corpo_ele.npz base_ele.npz
python3 jaqueta.py ele .0065 --so-corpo             # molde, costura e caimento
python3 fecha.py ele; python3 couro.py $T; python3 forro2.py; python3 ziper.py
python3 exporta.py ..
