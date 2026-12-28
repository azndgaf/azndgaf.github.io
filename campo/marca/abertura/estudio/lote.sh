# lote.sh "id,t,versao,n" ... : abre, carro cheio, Augusta firme, fotos
bash /tmp/pp/roda.sh "$(cat /tmp/pp/cheio.js)" | grep -v "^- \|Allowed\|Failed"; cd /tmp/pp; ./e.sh @firme.js; for a in "$@"; do IFS=, read i b c d <<< "$a"; timeout 200 ./e.sh "return FOTO(\"$i\",$b,\"$c\",$d)"; done; echo FIM
