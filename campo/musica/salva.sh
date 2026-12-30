#!/usr/bin/env bash
git config user.name azndgaf; git config user.email azndgaf@users.noreply.github.com
git add campo/musica/nossas; git diff --cached --quiet && exit 0
git commit -qm "$1"
for i in 1 2 3 4 5 6; do git pull -q --rebase origin campo && git push -q origin HEAD:campo && exit 0; sleep $((i * 5)); done
exit 1
