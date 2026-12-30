#!/bin/sh
# monta, assa todos os conjuntos, exporta e confere; uns 30 minutos em 2 núcleos
set -e; cd "$(dirname "$0")"; python3 farmacia.py monta; for c in porta fora calcada parede movel balcao armario rua coisas miudas chao; do python3 assa.py $c; done; rm -f ../../../unreal/prontos/farmacia/*.gltf ../../../unreal/prontos/farmacia/*.bin ../../../unreal/prontos/farmacia/T_fa_*; python3 exporta.py; python3 confere.py
