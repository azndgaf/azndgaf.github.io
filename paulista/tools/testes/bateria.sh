#!/bin/bash
# Roda os testes e só aprova quem TERMINOU com saída 0 e sem FALHOU nem erro de página. Uso: ./bateria.sh smoke tela dir ...   (tempo máximo por teste: T=280)
ruim=0
for t in "$@"; do a=""; case $t in gente) a="0,18,0 g low sol";; esac
  timeout ${T:-280} node $t.mjs ${a:+"0,18,0" g low sol} > /tmp/bat_$t.txt 2>&1; s=$?
  if [ $s -eq 0 ] && ! grep -q "FALHOU\|\[pageerror\]\|^\[error\]" /tmp/bat_$t.txt; then echo "APROVADO  $t"; else echo "REPROVADO $t (saída $s)"; grep "FALHOU\|pageerror\|\[error\]\|Error" /tmp/bat_$t.txt | head -4 | cut -c1-200; ruim=1; fi
done; exit $ruim
