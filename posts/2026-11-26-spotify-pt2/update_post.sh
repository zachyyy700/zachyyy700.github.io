#!/bin/zsh
set -e
cd /Users/zachloo/Documents/Personal/1_coding/zachyyy700.github.io

/opt/miniconda3/envs/main/bin/python posts/2026-11-26-spotify-pt2/build_jukebox.py
quarto render posts/2026-11-26-spotify-pt2/spotify.qmd

git add -A
git diff --cached --quiet || git commit -m "Auto-update Spotify post"
git push
