import html
import sqlite3
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv

load_dotenv("spotify_keys.env")

def get_conn(path="/Users/zachloo/Documents/Personal/1_coding/spotify_auto/spotify.db"):
    conn = sqlite3.connect(path)
    return conn

conn = get_conn()
display_df = conn.execute("""
    SELECT id, name, artist, image_url FROM top_tracks
    WHERE date_logged = (SELECT MAX(date_logged) from top_tracks)
    ORDER BY rank LIMIT 20
    """).fetchall()

def shorten(text, limit=32):
    return text if len(text) <= limit else text[: limit - 1] + "..."

cards = "\n".join(
    f'<div class="card" data-uri="spotify:track:{tid}">'
    f'<img src="{html.escape(img)}" alt="" loading="lazy">'
    f'<div class="info" title="{html.escape(artists)}"><b>{html.escape(shorten(name, 30))}</b><br>{html.escape(shorten(artists, 15))}</div></div>'
    for tid, name, artists, img in display_df if img
)

HERE = Path(__file__).parent
css = (HERE / "jukebox.css").read_text(encoding="utf-8")
js = (HERE / "jukebox.js").read_text(encoding="utf-8")

page = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>{css}</style>
<style>html, body {{ margin: 0; overflow: hidden; }}</style>
</head>
<body>
<div class="layout">
  <div class="stage">
    <button class="arrow" id="prev" aria-label="Previous">‹</button>
    <div class="jukebox">{cards}</div>
    <button class="arrow" id="next" aria-label="Next">›</button>
  </div>
  <div class="player-col"><div id="player"></div></div>
</div>
<script src="https://open.spotify.com/embed/iframe-api/v1" async></script>
<script>{js}</script>
</body>
</html>"""

(HERE / "jukebox.html").write_text(page, encoding="utf-8")
