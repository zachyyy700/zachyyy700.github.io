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
