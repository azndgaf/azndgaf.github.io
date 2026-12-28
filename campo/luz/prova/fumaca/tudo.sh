# do gás ao arquivo do jogo: bash tudo.sh PASTA_DOS_RAW   (chama.raw, motor.raw, jato.raw)
D=$(cd "$(dirname "$0")" && pwd); O=$D/../../dados; S=$1; c=${2:-chama} m=${3:-motor} j=${4:-jato}
python3 $D/empacota.py chama $S/$c.raw $O/fumaca-chama.vol ${PC:-60} ${NC:-96} 1 && python3 $D/empacota.py motor $S/$m.raw $O/fumaca-motor.vol ${PM:-90} ${NM:-64} 2 && python3 $D/empacota.py jato $S/$j.raw $O/fumaca-jato.vol ${PJ:-50} ${NJ:-48} 2
python3 $D/folha.py motor $S/$m.raw $O/fumaca-motor ${PM:-90} ${NM:-64} 2 5.5 && python3 $D/folha.py jato $S/$j.raw $O/fumaca-jato ${PJ:-50} ${NJ:-48} 2 7 && python3 $D/folha.py chama $S/$c.raw $O/fumaca-chama ${PC:-60} 64 1 7
