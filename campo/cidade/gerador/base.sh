#!/bin/bash
# refaz os blocos da base: bash base.sh [bloco ...]
cd "$(dirname "$0")"; python3 base_rua.py || exit 1
for b in ${@:-cruzamento paulista-464 paulista-404 paulista-344 paulista-284 paulista-224 paulista-200}; do rm -rf /tmp/base_$b; mkdir -p ../../unreal/prontos/base/$b; node base_despeja.mjs $b /tmp/base_$b && python3 base_monta.py /tmp/base_$b ../../unreal/prontos/base/$b | tail -1; rm -rf /tmp/base_$b; done
