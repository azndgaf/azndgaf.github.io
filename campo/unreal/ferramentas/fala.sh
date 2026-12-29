#!/usr/bin/env bash
# Publica o recado (campo/equipe/unreal.md) e as fotos (campo/unreal/fotos) no ramo campo. Uso: bash campo/unreal/ferramentas/fala.sh "assunto curto"
set -e; cd "$(git rev-parse --show-toplevel)"; [ "$(git rev-parse --abbrev-ref HEAD)" = campo ] || { echo "ERRO: este clone tem de estar no ramo campo"; exit 1; }
git config user.name "Unreal"; git config user.email "azndgaf@users.noreply.github.com"
mkdir -p campo/unreal/fotos; git add campo/equipe/unreal.md campo/unreal/fotos; git diff --cached --quiet && { echo "nada novo para publicar"; exit 0; }
git commit -qm "Unreal: ${1:-recado}"; for i in 1 2 3; do git pull -q --rebase origin campo && git push -q origin HEAD:campo && { echo "publicado: $(git log -1 --format=%h)"; exit 0; }; sleep 3; done; echo "ERRO: não publicou"; exit 1
