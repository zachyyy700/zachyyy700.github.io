#!/bin/zsh
set -e
cd /Users/zachloo/Documents/Personal/1_coding/zachyyy700.github.io

POST=posts/2026-11-26-spotify-pt2
PATHS=("$POST" "docs/$POST" "_freeze/$POST" docs/index.html docs/search.json)

/opt/miniconda3/envs/main/bin/python "$POST/build_jukebox.py"
/usr/local/bin/quarto render "$POST/spotify.qmd"

git add "${PATHS[@]}"
git diff --cached --quiet -- "${PATHS[@]}" || git commit -m "Auto-update Spotify post" -- "${PATHS[@]}"
git push
