// The floating "Choose a design" button never covers a control, a link, a court or a focused element (design.b
// rounds 2 and 3). When anything would sit under the full button, it shrinks to a slim "5" tab on the right edge,
// and the tab itself moves up the edge to the nearest clear place. It is never hidden. No cookies, no storage.
(() => {
  const fab = document.querySelector('details.fab');
  if (!fab) return;
  const btn = fab.querySelector('summary');
  const busy = 'a,button,input,select,textarea,label,summary,canvas,video,iframe,[data-padel-play],[tabindex]:not([tabindex="-1"])';
  const GAP = 4; // keep this much clear around the picker
  const hits = (r, els) => els.some((el) => [...el.getClientRects()].some((e) => e.width && e.height
    && e.left < r.right + GAP && e.right > r.left - GAP && e.top < r.bottom + GAP && e.bottom > r.top - GAP));
  let queued = false;
  const check = () => {
    queued = false;
    fab.classList.remove('fab-away'); fab.style.removeProperty('--fab-b');
    if (fab.open) return;
    const els = [...document.querySelectorAll(busy)].filter((el) => !fab.contains(el));
    if (!hits(btn.getBoundingClientRect(), els)) return; // the full button covers nothing
    fab.classList.add('fab-away');
    const base = 16, top = 72; // the tab's lowest place, and how high it may climb
    for (let b = base; b <= innerHeight - top - 52; b += 28) {
      fab.style.setProperty('--fab-b', b + 'px');
      if (!hits(btn.getBoundingClientRect(), els)) return;
    }
    fab.style.setProperty('--fab-b', base + 'px'); // nowhere clear on this screen: the lowest place
  };
  const ask = () => { if (!queued) { queued = true; requestAnimationFrame(check); } };
  addEventListener('scroll', ask, { passive: true });
  addEventListener('resize', ask);
  fab.addEventListener('toggle', ask);
  // a keyboard user's focus must never sit under the picker (WCAG 2.4.11)
  document.addEventListener('focusin', (e) => { if (!fab.contains(e.target)) ask(); });
  // the Studio embed and the vault videos arrive late: look again when the page changes size
  if ('ResizeObserver' in window) new ResizeObserver(ask).observe(document.body);
  setTimeout(ask, 300);
})();
