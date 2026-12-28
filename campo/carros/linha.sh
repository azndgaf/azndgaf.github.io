#!/bin/bash
# linha.sh id... : modela e fotografa dois carros por vez
cd /home/claude/atelie
um(){ python3 faz.py $1 >/tmp/log-$1.txt 2>&1 && python3 foto.py /tmp/$1.npz /tmp/$1 fq,tq 900 10 >>/tmp/log-$1.txt 2>&1; echo "$1 $(grep ' tri ' /tmp/log-$1.txt | cut -c1-80) $(grep -c RUIM /tmp/log-$1.txt) ruins"; tail -1 /tmp/log-$1.txt | grep -i error; }
export -f um; printf '%s\n' "$@" | xargs -P2 -I{} bash -c 'um {}'
