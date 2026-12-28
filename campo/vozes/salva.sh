#!/bin/bash
# Manda para a branch campo so o que e das vozes. Tenta de novo se outro colega subiu no meio.
cd "$(git rev-parse --show-toplevel)" || exit 1
git config user.name "github-actions[bot]"; git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
git add campo/vozes; git diff --cached --quiet && { echo "nada novo"; exit 0; }
git commit -qm "$1"
for n in 1 2 3 4 5 6 7 8; do git pull -q --rebase --autostash origin campo && git push -q origin HEAD:campo && echo salvo && exit 0; git rebase --abort 2>/dev/null; sleep $((n * 3)); done
exit 1
