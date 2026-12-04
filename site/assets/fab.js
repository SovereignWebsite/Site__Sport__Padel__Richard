// The floating "Choose a design" button steps aside while a control, link or court sits under it
// (design.b round 2: it must never cover a control). No cookies, no storage.
(() => {
  const fab = document.querySelector('details.fab');
  if (!fab) return;
  const btn = fab.querySelector('summary');
  const busy = 'a,button,input,select,textarea,label,summary,canvas,video,[data-padel-play],[tabindex]';
  let queued = false;
  const check = () => {
    queued = false;
    if (fab.open || btn.matches(':focus-visible')) { fab.classList.remove('fab-away'); return; }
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
  btn.addEventListener('focus', () => fab.classList.remove('fab-away'));
  setTimeout(ask, 300);
})();
