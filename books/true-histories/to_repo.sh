#!/bin/bash
# Put Series II (Book IX + sealed letter 9) into the app repo's web-src on branch series-2-true-histories.
# The book stays hidden in the app build (preview: true); seals.js stays the app's own list (seal-09 is added at release).
set -e
S=/tmp/claude-0/-home-claude/b0e414c5-367e-576a-9063-c9c82e5957e1/scratchpad
R=/home/claude/wayward-app
cd $R
git checkout -q main && git pull -q origin main
git checkout -q -B series-2-true-histories
python3 $S/book9/patch_app.py web-src
python3 $S/book9/build.py web-src
git checkout -q -- web-src/seals.js
for n in pump attic brewery nightcry sewersoffice pestfield emptystreet stlukes registry workhouse capfactory coffeeshop hampstead hospital vestry nohandle excavation s09cover s09deck s09harbour; do
  cp $S/proto/img/$n.webp $S/proto/img/$n-sm.webp web-src/img/
done
mkdir -p books/true-histories
cp $S/book9/{build.py,patch_app.py,factfix.py,en_sections.py,en_trim.py,nl_sections.py,extras.py,seal09.py,positions.json,RESEARCH.md,to_repo.sh} books/true-histories/
cp $S/research/concepts.md books/true-histories/CANDIDATES.md
git status --short | head -60
