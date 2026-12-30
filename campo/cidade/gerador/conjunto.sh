#!/bin/sh
# refaz a base do conjunto inteira a partir da planta. sh conjunto.sh
cd "$(dirname "$0")"; B=../../unreal/prontos/base
python3 conjunto_tex.py $B/conjunto-comum && python3 bloco_tex.py $B/conjunto-comum && python3 placa_tex.py $B/conjunto-comum && python3 mata_tex.py $B/conjunto-comum && python3 conjunto_chao.py /tmp/conj && python3 conjunto_monta.py /tmp/conj $B && python3 conjunto_leia.py $B && python3 conjunto_prova.py /tmp/conj | tee ../dados/conjunto-prova.txt
