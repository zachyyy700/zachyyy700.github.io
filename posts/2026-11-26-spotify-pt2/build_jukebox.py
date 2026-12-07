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

SCRIPT = """
<script src="https://open.spotify.com/embed/iframe-api/v1" async></script>
<script>
const jukebox = document.querySelector('.jukebox');
const cards = [...jukebox.querySelectorAll('.card')];
const prevBtn = document.getElementById('prev');
const nextBtn = document.getElementById('next');
const PEEK = 56;  // how much of the neighboring card stays in view when the strip scrolls
let index = 0, controller, current, timer;

function show(i) {
  index = Math.max(0, Math.min(cards.length - 1, i));
  cards.forEach((c, n) => c.classList.toggle('active', n === index));
  prevBtn.disabled = index === 0;
  nextBtn.disabled = index === cards.length - 1;

  // scroll only if the active card (plus a peek of its neighbor) isn't fully visible
  const c = cards[index];
  const left = c.offsetLeft - PEEK;
  const right = c.offsetLeft + c.offsetWidth + PEEK;
  if (left < jukebox.scrollLeft) {
    jukebox.scrollTo({ left, behavior: 'smooth' });
  } else if (right > jukebox.scrollLeft + jukebox.clientWidth) {
    jukebox.scrollTo({ left: right - jukebox.clientWidth, behavior: 'smooth' });
  }

  clearTimeout(timer);
  timer = setTimeout(loadTrack, 250);  // wait out rapid clicking before reloading the player
}

function loadTrack() {
  const uri = cards[index].dataset.uri;
  if (controller && uri !== current) { current = uri; controller.loadUri(uri); }
}

window.onSpotifyIframeApiReady = (IFrameAPI) => {
  current = cards[index].dataset.uri;
  IFrameAPI.createController(
    document.getElementById('player'),
    { uri: current, width: '100%', height: 80 },
    (c) => { controller = c; loadTrack(); }
  );
};

prevBtn.onclick = () => show(index - 1);
nextBtn.onclick = () => show(index + 1);
cards.forEach((c, n) => c.addEventListener('click', () => show(n)));
show(0);
</script>
"""

with open("jukebox.css") as f:
    css = f.read()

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
{SCRIPT}
</body>
</html>"""

HERE = Path(__file__).parent
(HERE / "jukebox.html").write_text(page, encoding="utf-8")
