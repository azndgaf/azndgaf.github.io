#!/usr/bin/env bash
# Espera a Direção mudar campo/unreal/ORDENS.md. Não gasta limite enquanto espera. Uso: bash campo/unreal/ferramentas/espera.sh [minutos, padrão 720]
cd "$(git rev-parse --show-toplevel)" || exit 1; F=campo/unreal/ORDENS.md; antes=$(git rev-parse "HEAD:$F"); fim=$(( $(date +%s) + ${1:-720} * 60 ))
while [ "$(date +%s)" -lt "$fim" ]; do if git fetch -q origin campo 2>/dev/null; then agora=$(git rev-parse "FETCH_HEAD:$F"); if [ "$agora" != "$antes" ]; then git pull -q --rebase origin campo; echo "ORDEM NOVA: leia $F"; exit 0; fi; fi; sleep "${PAUSA:-60}"; done
echo "sem ordem nova no prazo: rode este mesmo comando de novo"
