#!/bin/bash
# tres.sh prova.py prefixo [args]: as três luzes
for l in rasante frente reflexo; do python3 -W ignore $1 $l $2_$l.jpg ${@:3} > /tmp/le_$l 2>&1; grep -i "error\|line " /tmp/le_$l | grep -v "ReferenceError\|__init__\|engine.py"; done
