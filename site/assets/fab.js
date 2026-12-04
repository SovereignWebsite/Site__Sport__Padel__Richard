// The floating "Choose a design" button shrinks to a small "5" tab on the right edge while a control,
// link or court sits under it (design.b round 2: never cover a control; round 3: always reachable). No cookies, no storage.
(() => {
  const fab = document.querySelector('details.fab');
  if (!fab) return;
  const btn = fab.querySelector('summary');
  const busy = ':focus,a,button,input,select,textarea,label,summary,canvas,video,[data-padel-play],[tabindex]';
  let queued = false;
  const check = () => {
    queued = false;
    if (fab.open) { fab.classList.remove('fab-away'); return; }
    fab.classList.remove('fab-away'); // probe where the full button would sit
    const r = btn.getBoundingClientRect();
    fab.classList.add('fab-probe'); // let the probe see through the button
    let covered = false;
    for (const [x, y] of [[r.left + 4, r.top + 4], [r.right - 4, r.top + 4], [r.left + 4, r.bottom - 4], [r.right - 4, r.bottom - 4], [(r.left + r.right) / 2, (r.top + r.bottom) / 2]]) {
      const el = document.elementFromPoint(x, y);
      if (el && !fab.contains(el) && el.closest(busy)) { covered = true; break; }
    }
    fab.classList.remove('fab-probe');
    fab.classList.toggle('fab-away', covered);
  };
  const ask = () => { if (!queued) { queued = true; requestAnimationFrame(check); } };
  addEventListener('scroll', ask, { passive: true });
  addEventListener('resize', ask);
  fab.addEventListener('toggle', ask);
  // a keyboard user's focus must never sit under the button (WCAG 2.4.11): step aside for it too
  document.addEventListener('focusin', (e) => { if (!fab.contains(e.target)) ask(); });
  setTimeout(ask, 300);
})();
