/*
 * The first look around the owners' app: the screen goes dark and one thing at a time stays bright, to tap.
 * TOUR.start({ steps, onEnd }): steps = [{ sel, title, text, tap, before }]
 *   sel    what stays bright (a CSS selector, looked up again whenever the screen redraws)
 *   tap    true: tapping the bright thing does its normal job and goes to the next step
 *   before runs before the step (for example, opens the right screen)
 * Tapping the dark part does nothing. Skip and Esc end it. Texts come translated.
 */
(function () {
  const CSS = `
.tour{position:fixed;inset:0;z-index:60;pointer-events:none}
.tour-stop{position:absolute;inset:0;pointer-events:auto;touch-action:none}
.tour-hole{position:absolute;left:0;top:0;border-radius:var(--r,16px);box-shadow:0 0 0 200vmax rgba(0,0,0,.72);opacity:0;transition:transform .38s var(--ease-drawer),width .38s var(--ease-drawer),height .38s var(--ease-drawer),border-radius .38s ease,opacity .25s ease}
.tour.on .tour-hole{opacity:1}
.tour-hole::after{content:"";position:absolute;inset:-4px;border:3px solid #fff;border-radius:calc(var(--r,16px) + 4px);animation:tourPulse 1.6s var(--ease-out) infinite}
@keyframes tourPulse{0%{transform:scale(1);opacity:.95}70%,100%{transform:scale(var(--grow,1.18));opacity:0}}
.tour-b{position:absolute;left:16px;right:16px;max-width:400px;margin:0 auto;pointer-events:auto;background:var(--an-card,#fff);color:var(--ink);border-radius:20px;padding:18px 18px 12px;box-shadow:0 18px 50px -12px rgba(0,0,0,.5);opacity:0;transform:translateY(8px);transition:opacity .2s ease,transform .3s var(--ease-out)}
.tour-b:focus{outline:none}
.tour-b.on{opacity:1;transform:none}
.tour-b::after{content:"";position:absolute;left:var(--ax,50%);width:16px;height:16px;margin-left:-8px;background:inherit;border-radius:3px;transform:rotate(45deg)}
.tour-b.up::after{bottom:-6px}.tour-b.down::after{top:-6px}.tour-b.in::after{display:none}
.tour-b h3{margin:0;font-size:20px;font-weight:700;line-height:1.2;letter-spacing:-.01em}
.tour-b p{margin:6px 0 0;font-size:16px;line-height:1.4;color:var(--muted)}
.tour-f{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:12px}
.tour-f button{min-height:44px;padding:0 6px;border:0;background:none;font:inherit;font-size:17px;color:var(--muted);cursor:pointer}
.tour-f .go{min-width:88px;padding:0 18px;border-radius:99px;background:var(--pop);color:#fff;font-weight:600}
.tour-f button:active{opacity:.7}
.tour-d{display:flex;gap:6px}.tour-d i{width:7px;height:7px;border-radius:50%;background:var(--line)}.tour-d i.on{background:var(--pop)}
@media (max-width:359px){.tour-f{gap:6px}.tour-f button{font-size:16px;padding:0 2px}.tour-f .go{min-width:76px;padding:0 14px}.tour-d{gap:4px}.tour-d i{width:6px;height:6px}}
@media (prefers-reduced-motion:reduce){.tour-hole,.tour-b{transition:none}.tour-hole::after{animation:none}}`;
  const t = k => I18N.t(k);
  let live = null;

  function start({ steps, onEnd }) {
    if (live) return;
    if (!document.getElementById('tour-css')) { const s = document.createElement('style'); s.id = 'tour-css'; s.textContent = CSS; document.head.appendChild(s); }
    const root = document.createElement('div'); root.className = 'tour';
    root.innerHTML = '<div class="tour-stop"></div><div class="tour-hole"></div><div class="tour-b" role="dialog" aria-modal="true" tabindex="-1" aria-labelledby="tour-t" aria-describedby="tour-p"></div>';
    document.body.appendChild(root);
    const [stop, hole, box] = root.children, back = document.activeElement;
    let i = -1, raf = 0, was = '';
    const target = () => { const e = steps[i] && document.querySelector(steps[i].sel); return e && e.getClientRects().length ? e : null; };

    // Follows the bright thing on every frame: it may move with a scroll, a redraw or the end of a transition.
    const place = () => {
      raf = requestAnimationFrame(place);
      const e = target(); if (!e) return;
      const pad = steps[i].pad == null ? 4 : steps[i].pad, r = e.getBoundingClientRect(), W = innerWidth, H = innerHeight;
      const x = Math.max(4, r.left - pad), y = Math.max(4, r.top - pad), w = Math.min(W - 4, r.right + pad) - x, h = Math.min(H, r.bottom + pad) - y;
      const key = [x, y, w, h, W, H, box.offsetHeight].map(Math.round).join(); if (key === was) return; was = key;
      hole.style.transform = `translate(${x}px,${y}px)`; hole.style.width = w + 'px'; hole.style.height = h + 'px';
      hole.style.setProperty('--grow', Math.min(1.18, 1 + 16 / Math.max(w, h)));
      // Touches go through the bright part only.
      stop.style.clipPath = `path(evenodd,"M0 0H${W}V${H}H0ZM${x} ${y}V${y + h}H${x + w}V${y}Z")`;
      const bh = box.offsetHeight, over = y - bh - 18, under = y + h + 18;
      const up = over >= 12, down = !up && under + bh <= H - 12;
      box.classList.toggle('up', up); box.classList.toggle('down', down); box.classList.toggle('in', !up && !down);
      box.style.top = (up ? over : down ? under : Math.max(12, H - bh - 24)) + 'px';
      const b = box.offsetLeft; box.style.setProperty('--ax', Math.min(box.offsetWidth - 26, Math.max(26, x + w / 2 - b)) + 'px');
    };

    function go(n) {
      while (n < steps.length) { i = n; if (steps[n].before) steps[n].before(); if (target()) break; n++; }
      if (n >= steps.length) { end(true); return; }
      const s = steps[n], last = n === steps.length - 1;
      hole.style.setProperty('--r', (s.r || 16) + 'px');
      box.classList.remove('on');
      box.innerHTML = `<h3 id="tour-t"></h3><p id="tour-p"></p><div class="tour-f"><button type="button" class="skip"></button><span class="tour-d" aria-hidden="true">${steps.map((_, k) => `<i${k === n ? ' class="on"' : ''}></i>`).join('')}</span><button type="button" class="go"></button></div>`;
      box.querySelector('h3').textContent = s.title; box.querySelector('p').textContent = s.text;
      const skip = box.querySelector('.skip'), next = box.querySelector('.go');
      skip.textContent = t('g.skip'); next.textContent = t(last ? 'g.done' : 'g.next');
      if (last) skip.style.visibility = 'hidden';
      skip.addEventListener('click', () => end(false));
      // Next does the same as tapping the bright button, so the tour looks the same both ways.
      next.addEventListener('click', () => { const e = s.tap && target(); if (e) e.click(); else go(i + 1); });
      was = ''; requestAnimationFrame(() => { root.classList.add('on'); box.classList.add('on'); box.focus({ preventScroll: true }); });
    }
    const click = e => {
      const s = steps[i]; if (!s || !s.tap || !e.target.closest || !e.target.closest(s.sel)) return;
      const n = i; setTimeout(() => { if (live && i === n) go(n + 1); }, 60);        // after the button's own work
    };
    const key = e => {
      if (e.key === 'Escape') { e.stopPropagation(); end(false); return; }
      if (e.key !== 'Tab') return;                                                   // the focus stays in the bubble
      const bs = [...box.querySelectorAll('button')].filter(b => b.style.visibility !== 'hidden'), k = bs.indexOf(document.activeElement);
      e.preventDefault(); bs[(k + (e.shiftKey ? -1 : 1) + bs.length) % bs.length].focus();
    };
    function end(done) {
      if (!live) return; live = null; cancelAnimationFrame(raf);
      document.removeEventListener('click', click, true); document.removeEventListener('keydown', key, true);
      root.classList.remove('on'); box.classList.remove('on'); stop.remove(); setTimeout(() => root.remove(), 260);
      if (back && back.isConnected && back.focus) back.focus({ preventScroll: true });
      if (onEnd) onEnd(done);
    }
    live = { end }; document.addEventListener('click', click, true); document.addEventListener('keydown', key, true);
    go(0); place();
  }
  window.TOUR = { start, stop: () => live && live.end(false), on: () => !!live };
})();
