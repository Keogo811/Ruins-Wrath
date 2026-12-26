#!/bin/sh
# Met le jeu en ligne : copie ce qu'il faut pour jouer sur la branche gh-pages, que GitHub Pages sert.
set -e
S=$(mktemp -d); git worktree add --detach -q "$S"
cd "$S"; git checkout -q --orphan _site; git rm -rq --cached .; rm -rf atelier docs outils; touch .nojekyll
printf '# Ruins Wrath\n\nVersion en ligne du jeu. Le code et son histoire : https://github.com/Keogo811/Ruins-Wrath\n' > README.md
git add -A; git commit -qm "${1:-Mise en ligne}"; git push -f origin HEAD:gh-pages
cd - >/dev/null; git worktree remove --force "$S"; git branch -D _site >/dev/null
