#!/bin/sh
# roda tudo: sh campo/sistemas/testes/roda.sh   (as 24 horas corridas: node testes/cidade.mjs --inteiro)
cd "$(dirname "$0")" && r=0; for t in transito denuncia policia armas rotina reacoes parados espaco desvia ritmo ligar ciclo roubo dinheiro bagagem interior balcao escuta cidade entrega guidao augusta tiro sobe viva contato porta comercio relogio palmeiral; do echo "== $t"; node $t.mjs || r=1; done; exit $r
