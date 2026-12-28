/*
 * Results for a café, computed from its customers' visit history (the join,
 * stamp and reward events the till records), in demo and connected mode.
 * Charts are plain inline SVG: one series each, in the site's accent colour,
 * with a hover/focus tooltip and a table of the same numbers.
 *
 *   ANALYTICS.compute(card, customers, { days, location })  → numbers and series (one shop, or all)
 *   ANALYTICS.locations(customers)                 → the shops visits were stamped in (chains)
 *   ANALYTICS.byLocation(card, customers, { days }) → visits, customers and rewards per shop
 *   ANALYTICS.sample(card, now, places)            → example customers for demos (spread over places)
 *   ANALYTICS.line(el, points, opts) / .columns(el, bars, opts) / .countUp(el, n, fmt) / .roll(el, n, fmt)
 */
(function () {
  const DAY = 864e5;
  let gid = 0;
  const startOfDay = t => { const d = new Date(t); d.setHours(0, 0, 0, 0); return d.getTime(); };
  const dayIndex = (t, from) => Math.round((startOfDay(t) - from) / DAY);

  // Shops with at least one stamp, busiest first ("at" on history events: the till phone's location).
  function locations(customers) {
    const n = {};
    for (const c of customers) for (const h of c.history || []) if (h.at && h.type === 'stamp') n[h.at] = (n[h.at] || 0) + 1;
    return Object.keys(n).sort((a, b) => n[b] - n[a]);
  }
  // One shop's view: its stamps and rewards only; a customer counts from their first visit there.
  function atLocation(customers, place) {
    const out = [];
    for (const c of customers) {
      const history = (c.history || []).filter(h => h.at === place && (h.type === 'stamp' || h.type === 'redeem'));
      const visits = history.filter(h => h.type === 'stamp');
      if (!visits.length) continue;
      out.push({ ...c, history, joinedAt: visits[0].t, lastVisit: visits[visits.length - 1].t });
    }
    return out;
  }
  function byLocation(card, customers, opts = {}) {
    return locations(customers).map(place => {
      const r = compute(card, atLocation(customers, place), opts);
      return { place, visits: r.visits, visitors: r.visitors, rewards: r.rewards, newMembers: r.newMembers };
    }).sort((a, b) => b.visits - a.visits);
  }

  // A visit is one stamp event (two stamps given at once are still one visit).
  function compute(card, customers, opts = {}) {
    if (opts.location) return compute(card, atLocation(customers, opts.location), { ...opts, location: '' });
    const now = opts.now || Date.now();
    const today = startOfDay(now), end = today + DAY;
    const first = customers.reduce((m, c) => Math.min(m, c.joinedAt || now), now);
    const from = opts.days ? today - (opts.days - 1) * DAY : startOfDay(first);
    const span = Math.max(1, dayIndex(today, from) + 1);
    const prevFrom = from - span * DAY;
    const within = (t, a, b) => t >= a && t < b;
    const need = card.stampsNeeded || 10;

    const r = {
      from, span, members: customers.length, newMembers: 0, prevNewMembers: 0,
      visits: 0, prevVisits: 0, rewards: 0, prevRewards: 0, visitors: 0, returning: 0, everVisited: 0,
      weekday: Array(7).fill(0), hours: Array(24).fill(0), close: [], lapsed: []
    };
    const visitsPerDay = Array(span).fill(0), joinsPerDay = Array(span).fill(0), prevPerDay = Array(span).fill(0), rewardsPerDay = Array(span).fill(0);
    // The heatmap: every day of the last 26 weeks (Monday to Sunday), whatever period is picked.
    const heatFrom = (() => { const d = new Date(today); d.setDate(d.getDate() - ((d.getDay() + 6) % 7) - 25 * 7); return startOfDay(d.getTime()); })();
    const heat = Array(26 * 7).fill(0);
    r.funnel = [customers.length, 0, 0, 0];
    let before = 0;
    for (const c of customers) {
      const joined = c.joinedAt || now;
      if (joined < from) before++;
      if (within(joined, from, end)) { r.newMembers++; joinsPerDay[dayIndex(joined, from)]++; }
      else if (within(joined, prevFrom, from)) r.prevNewMembers++;
      let total = 0, inPeriod = 0, redeems = 0;
      for (const h of c.history || []) {
        if (h.type === 'stamp') {
          total++;
          if (within(h.t, from, end)) {
            inPeriod++; r.visits++; visitsPerDay[dayIndex(h.t, from)]++;
            const d = new Date(h.t); r.weekday[(d.getDay() + 6) % 7]++; r.hours[d.getHours()]++;
          } else if (within(h.t, prevFrom, from)) { r.prevVisits++; prevPerDay[Math.min(span - 1, dayIndex(h.t, prevFrom))]++; }
          if (within(h.t, heatFrom, end)) heat[dayIndex(h.t, heatFrom)]++;
        } else if (h.type === 'redeem') {
          if (within(h.t, from, end)) { r.rewards++; rewardsPerDay[dayIndex(h.t, from)]++; } else if (within(h.t, prevFrom, from)) r.prevRewards++;
          redeems++;
        }
      }
      if (inPeriod) r.visitors++;
      if (total) r.everVisited++;
      if (total >= 2) { r.returning++; r.funnel[1]++; }
      if (total >= Math.ceil(need / 2)) r.funnel[2]++;
      if (redeems || total >= need) r.funnel[3]++;
      if (c.stamps > 0 && c.stamps < need && c.stamps >= need - 2) r.close.push(c);
      if (now - (c.lastVisit || joined) > 30 * DAY) r.lapsed.push(c);
    }
    r.close.sort((a, b) => b.stamps - a.stamps);
    r.lapsed.sort((a, b) => (b.lastVisit || b.joinedAt) - (a.lastVisit || a.joinedAt));
    r.returningRate = r.everVisited ? r.returning / r.everVisited : 0;
    r.perVisitor = r.visitors ? r.visits / r.visitors : 0;
    let acc = before;
    r.growth = joinsPerDay.map((n, i) => ({ t: from + i * DAY, v: acc += n }));
    // Visits by day for a month or less, by week up to half a year, then by month.
    const size = span <= 35 ? 1 : span <= 190 ? 7 : 30;
    r.bucket = size === 1 ? 'day' : size === 7 ? 'week' : 'month';
    const sum = (a, i) => a.slice(i, i + size).reduce((x, y) => x + y, 0);
    r.visitSeries = []; r.prevSeries = [];
    for (let i = 0; i < span; i += size) {
      r.visitSeries.push({ t: from + i * DAY, v: sum(visitsPerDay, i) });
      r.prevSeries.push({ t: prevFrom + i * DAY, v: sum(prevPerDay, i) });
    }
    // Small trend lines for the numbers at the top (about 12 points whatever the period).
    const pts = (a, cumul) => { const n = Math.max(1, Math.ceil(a.length / 12)), out = []; let acc = cumul || 0; for (let i = 0; i < a.length; i += n) { const v = a.slice(i, i + n).reduce((x, y) => x + y, 0); out.push(cumul != null ? (acc += v) : v); } return out; };
    r.spark = { members: pts(joinsPerDay, before), visits: pts(visitsPerDay), rewards: pts(rewardsPerDay) };
    r.heat = heat.map((v, i) => ({ t: heatFrom + i * DAY, v: heatFrom + i * DAY > today ? null : v }));
    const lit = r.heat.filter(d => d.v != null);
    r.busiest = lit.reduce((m, d) => (d.v > m.v ? d : m), { v: 0, t: 0 });
    let run = 0; r.streak = 0;
    for (const d of lit) { run = d.v ? run + 1 : 0; r.streak = Math.max(r.streak, run); }
    r.streakNow = 0; for (let i = lit.length - 1; i >= 0 && lit[i].v; i--) r.streakNow++;
    r.heatTotal = lit.reduce((a, d) => a + d.v, 0);
    return r;
  }

  // ---------- example data, for demos and for cafés that have just started ----------
  function rng(seed) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  const NAMES = ['Giulia', 'Marco', 'Sara', 'Luca', 'Chiara', 'Matteo', 'Francesca', 'Andrea', 'Elena', 'Davide', 'Anna', 'Paolo', 'Marta', 'Simone', 'Laura', 'Tom', 'Emma', 'Lucas', 'Sofia', 'Leo'];
  const NAMES_PL = ['Kasia', 'Michał', 'Ola', 'Tomek', 'Magda', 'Piotr', 'Agnieszka', 'Kuba', 'Natalia', 'Paweł', 'Anna', 'Marcin', 'Marta', 'Bartek', 'Ewa', 'Tom', 'Emma', 'Lucas', 'Zosia', 'Adam'];
  const WEEKDAY = [0.8, 0.9, 0.95, 1, 1.1, 1.5, 1.2];   // Monday … Sunday
  const HOURS = [[7, 2.2], [8, 3], [9, 2.6], [10, 1.6], [11, 1.1], [12, 1.4], [13, 1.8], [14, 1.2], [15, 0.9], [16, 1.2], [17, 1.3], [18, 0.8]];
  function sample(card, now = Date.now(), places = []) {
    const rand = rng(7), need = card.stampsNeeded || 10, days = 120, out = [], names = card.lang === 'pl' ? NAMES_PL : NAMES;
    // Chains: each customer has a usual shop and now and then visits another.
    const placeOf = home => !places.length ? null : rand() < 0.85 ? places[home] : places[Math.floor(rand() * places.length)];
    const pickHour = () => { const total = HOURS.reduce((a, h) => a + h[1], 0); let x = rand() * total; for (const [h, w] of HOURS) { if ((x -= w) <= 0) return h; } return 9; };
    for (let i = 0; i < 190; i++) {
      // More people join as word spreads: join dates lean towards recent weeks.
      const joined = now - Math.pow(rand(), 0.75) * days * DAY;
      const perWeek = 0.25 + Math.pow(rand(), 2) * 3;   // most come now and then, a few every day
      const home = places.length ? Math.min(places.length - 1, Math.floor(Math.pow(rand(), 1.4) * places.length)) : 0;
      const history = [{ t: joined, type: 'joined' }];
      let t = joined, stamps = 0, redeemed = 0;
      while (true) {
        if (history.length > 1) t += (-Math.log(1 - rand()) * 7 / perWeek) * DAY;
        if (t > now) break;
        const d = new Date(t);
        if (rand() > WEEKDAY[(d.getDay() + 6) % 7] / 1.5) continue;
        d.setHours(pickHour(), Math.floor(rand() * 60));
        if (d.getTime() < joined) d.setTime(joined);
        if (d.getTime() > now) break;
        const at = placeOf(home), where = at ? { at } : {};
        history.push({ t: d.getTime(), type: 'stamp', n: 1, ...where });
        if (++stamps >= need) { history.push({ t: d.getTime() + 60000, type: 'redeem', ...where }); stamps = 0; redeemed++; }
      }
      const visits = history.filter(h => h.type === 'stamp');
      out.push({ id: 'EX' + i, cardId: card.id, name: names[i % names.length] + (i >= names.length ? ' ' + String.fromCharCode(65 + (i % 26)) + '.' : ''),
        stamps, redeemed, joinedAt: joined, lastVisit: visits.length ? visits[visits.length - 1].t : null, history });
    }
    return out;
  }

  // ---------- charts ----------
  const NS = 'http://www.w3.org/2000/svg';
  const css = name => getComputedStyle(document.documentElement).getPropertyValue(name).trim();
  function niceStep(max, ticks = 4) {
    const raw = Math.max(1, max) / ticks, p = Math.pow(10, Math.floor(Math.log10(raw))), n = raw / p;
    return Math.max(1, (n <= 1 ? 1 : n <= 2 ? 2 : n <= 5 ? 5 : 10) * p);
  }
  const el = (tag, attrs = {}, parent) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (parent) parent.appendChild(e); return e; };
  const txt = (parent, x, y, s, attrs = {}) => { const t = el('text', { x, y, 'font-size': 12, ...(attrs.fill || attrs.style ? {} : { style: 'fill:var(--an-mu)' }), ...attrs }, parent); t.textContent = s; return t; };

  // ---------- the look: light by default, dark under .an-dark (the owner app in iPhone dark mode) ----------
  // Every colour the charts use is a CSS variable, so one class switches the whole page.
  if (!document.getElementById('an-css')) {
    const st = document.createElement('style'); st.id = 'an-css';
    st.textContent = `:root{--an-card:#fff;--an-fg:#0B0B0C;--an-mu:rgba(11,11,12,.55);--an-grid:rgba(11,11,12,.06);--an-axis:rgba(11,11,12,.14);--an-dot:rgba(11,11,12,.07);--an-hi:#A3A8FF;--an-lo:#2B32FF;--an-dim-hi:rgba(150,156,255,.5);--an-dim-lo:rgba(43,50,255,.26);--an-glow:rgba(43,50,255,.42);--an-w1a:rgba(43,50,255,.16);--an-w1b:rgba(140,147,255,.34);--an-w2a:rgba(120,90,255,.12);--an-w2b:rgba(169,174,255,.3);--an-base:rgba(120,128,255,.22);--an-shadow:0 1px 2px rgba(16,24,40,.04),0 18px 40px -22px rgba(30,36,120,.3);--an-tip:#fff;--an-up:#14804A;--an-down:#C0322B}
.an-dark{--an-card:#11121A;--an-fg:#F4F4F8;--an-mu:rgba(255,255,255,.55);--an-grid:rgba(255,255,255,.07);--an-axis:rgba(255,255,255,.16);--an-dot:rgba(255,255,255,.12);--an-hi:#C3C7FF;--an-lo:#4A52FF;--an-dim-hi:rgba(169,174,255,.55);--an-dim-lo:rgba(61,69,255,.4);--an-glow:rgba(120,128,255,.85);--an-w1a:rgba(76,84,255,.75);--an-w1b:rgba(140,147,255,.9);--an-w2a:rgba(120,90,255,.6);--an-w2b:rgba(169,174,255,.8);--an-base:rgba(150,156,255,.36);--an-shadow:0 30px 60px -30px rgba(0,0,0,.75),inset 0 1px 0 rgba(255,255,255,.06);--an-tip:#1C1D27;--an-up:#4ADE80;--an-down:#FF8A80}
.an-wave{position:absolute;left:0;right:0;bottom:0;height:var(--an-wh,60%);z-index:-1;pointer-events:none;opacity:var(--an-wo,1)}
.an-wave:after{content:'';position:absolute;inset:0;background:linear-gradient(0deg,var(--an-base) 0%,transparent 70%)}
.an-w{position:absolute;left:0;bottom:0;width:200%;height:100%;filter:blur(16px);will-change:transform;animation:an-drift 16s linear infinite;animation-play-state:paused}
.an-w.b{animation-duration:23s;animation-direction:reverse;opacity:.75}
.an-live .an-w{animation-play-state:running}
.an-w svg{display:block;width:100%;height:100%}
@keyframes an-drift{to{transform:translateX(-50%)}}
.an-reveal{transition:opacity .6s ease,filter .6s ease,transform .6s cubic-bezier(.23,1,.32,1)}
.an-reveal:not(.in){opacity:0;filter:blur(8px);transform:translateY(8px)}
@media (prefers-reduced-motion:reduce){.an-w{animation:none}.an-reveal{transition:none}.an-reveal:not(.in){opacity:1;filter:none;transform:none}}`;
    document.head.appendChild(st);
  }
  // The glowing wave at the bottom of a card: two soft layers drifting sideways (each path repeats,
  // so the loop has no seam). It only moves while the card is on screen. opts: height ('60%'), opacity.
  function wave(host, opts = {}) {
    const mk = (amp, y, a, b) => {
      let d = `M0,${y}`; for (let k = 0; k < 4; k++) { const x = k * 100; d += ` C${x + 25},${y - amp} ${x + 25},${y - amp} ${x + 50},${y} S${x + 75},${y + amp * .7} ${x + 100},${y}`; }
      const id = 'anw' + (++gid);
      return `<svg viewBox="0 0 400 100" preserveAspectRatio="none"><defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(${a})"/><stop offset="1" style="stop-color:var(${b})"/></linearGradient></defs><path d="${d} V100 H0Z" fill="url(#${id})"/></svg>`;
    };
    host.querySelectorAll(':scope > .an-wave').forEach(n => n.remove());
    const w = document.createElement('div'); w.className = 'an-wave'; w.setAttribute('aria-hidden', 'true');
    if (opts.height) w.style.setProperty('--an-wh', opts.height);
    if (opts.opacity != null) w.style.setProperty('--an-wo', opts.opacity);
    w.innerHTML = `<div class="an-w">${mk(26, 52, '--an-w1a', '--an-w1b')}</div><div class="an-w b">${mk(18, 64, '--an-w2a', '--an-w2b')}</div>`;
    host.style.position = host.style.position || 'relative'; host.style.isolation = 'isolate'; host.style.overflow = 'hidden';
    host.prepend(w);
    if ('IntersectionObserver' in window) new IntersectionObserver(es => es.forEach(e => w.classList.toggle('an-live', e.isIntersecting))).observe(host);
    else w.classList.add('an-live');
    return w;
  }
  // Text that comes out of a blur when it scrolls into view, a little after the one before it.
  // now: show at once (a refresh, not a first look).
  function reveal(nodes, now) {
    nodes = [...nodes]; nodes.forEach(n => n.classList.add('an-reveal'));
    if (now || matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) { nodes.forEach(n => n.classList.add('in')); return; }
    let q = 0, timer = 0;
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return; io.unobserve(e.target);
      const n = e.target; setTimeout(() => n.classList.add('in'), 70 * q++); clearTimeout(timer); timer = setTimeout(() => { q = 0; }, 120);
    }), { threshold: .2 });
    nodes.forEach(n => io.observe(n));
  }

  // ---------- touch ----------
  // One way to touch every chart. Mouse: hover. Finger: tap, or slide sideways; the nearest value follows the finger,
  // also when it leaves the chart. A finger that moves up or down scrolls the page and picks nothing.
  // pick(clientX, clientY, touch) returns the index it chose; hide() puts the chart back (optional).
  // ANALYTICS.onScrub(phase) hears 'start', 'change' and 'end' of a touch (the app's haptics).
  const open = new Set(); let scrubbing = 0;
  document.addEventListener('pointerdown', e => open.forEach(o => { if (!o.host.isConnected) open.delete(o); else if (!o.host.contains(e.target)) { open.delete(o); o.hide(); } }), { passive: true });
  function scrub(host, zone, pick, hide) {
    zone.style.touchAction = 'pan-y';
    const me = { host, hide: () => { clearTimeout(linger); at = -1; if (hide) hide(); } };
    let id = null, x0 = 0, y0 = 0, x = 0, y = 0, shown = false, lock = false, at = -1, soon = 0, hold = 0, linger = 0;
    const tell = ph => { if (window.ANALYTICS.onScrub) window.ANALYTICS.onScrub(ph); };
    const go = touch => { const i = pick(x, y, touch); if (hide) open.add(me); if (i === at || i == null) return; at = i; if (touch) tell('change'); };
    const reveal = () => { clearTimeout(soon); clearTimeout(linger); if (!shown) { shown = true; scrubbing++; tell('start'); } go(true); };
    const end = keep => {
      if (id === null) return; id = null; clearTimeout(soon); clearTimeout(hold);
      if (shown) { scrubbing--; tell('end'); }
      if (shown && hide) { if (keep) linger = setTimeout(me.hide, 2500); else me.hide(); }
      shown = lock = false;
    };
    zone.addEventListener('pointerdown', e => {
      if (e.pointerType === 'mouse') { x = e.clientX; y = e.clientY; go(false); return; }
      if (id !== null) return;                    // a second finger changes nothing
      id = e.pointerId; x = x0 = e.clientX; y = y0 = e.clientY;
      soon = setTimeout(reveal, 90);              // resting on the chart is enough
      hold = setTimeout(() => { lock = true; }, 350);
    });
    zone.addEventListener('pointermove', e => {
      if (e.pointerType === 'mouse') { x = e.clientX; y = e.clientY; go(false); return; }
      if (e.pointerId !== id) return;
      x = e.clientX; y = e.clientY;
      const dx = Math.abs(x - x0), dy = Math.abs(y - y0);
      if (!lock) { if (dx > 5 && dx > dy) lock = true; else if (dy > 7) { clearTimeout(soon); clearTimeout(hold); return; } }
      if (lock || shown) reveal();
    });
    zone.addEventListener('pointerup', e => { if (e.pointerId !== id) return; if (Math.abs(e.clientX - x0) < 8 && Math.abs(e.clientY - y0) < 8) reveal(); end(true); });
    zone.addEventListener('pointercancel', e => { if (e.pointerId === id) end(false); });
    // Once the slide has begun the page stays still, whatever the finger does.
    zone.addEventListener('touchmove', e => { if (lock && e.cancelable) e.preventDefault(); }, { passive: false });
    if (hide) zone.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') { open.delete(me); me.hide(); } });
  }

  // Shared frame: SVG, y grid with clean ticks, and one tooltip element.
  function frame(host, max, opts) {
    host.innerHTML = ''; host.classList.add('chart');
    const W = Math.max(280, host.clientWidth || 600), H = opts.height || 220, m = { l: 34, r: opts.right || 16, t: 18, b: 26 };
    const step = niceStep(max), top = Math.max(step, Math.ceil(max / step) * step);
    const svg = el('svg', { viewBox: `0 0 ${W} ${H}`, width: '100%', height: H, role: 'img', 'aria-label': opts.label || '' }, host);
    const y = v => m.t + (H - m.t - m.b) * (1 - v / top);
    for (let v = 0; v <= top; v += step) {
      el('line', { x1: m.l, x2: W - m.r, y1: y(v), y2: y(v), style: `stroke:var(${v ? '--an-grid' : '--an-axis'})`, 'stroke-width': 1 }, svg);
      txt(svg, m.l - 8, y(v) + 4, (opts.fmt || String)(v), { 'text-anchor': 'end' });
    }
    const tip = document.createElement('div'); tip.className = 'chart-tip'; tip.hidden = true; host.appendChild(tip);
    // The touch zone is larger than the drawing: up to the card's edges, so the first and last values are easy to reach.
    const zone = document.createElement('div'); zone.className = 'chart-zone'; host.appendChild(zone);
    // Under a finger the bubble sits above the chart, where the hand doesn't cover it; with a mouse, next to the value.
    const place = (x, yPx, touch) => {
      const was = tip.hidden; tip.hidden = false;
      const w = tip.offsetWidth / 2, h = tip.offsetHeight, cw = host.clientWidth;
      const left = Math.min(Math.max(x / W * cw, w - 8), cw - w + 8);
      if (was) tip.style.transition = 'none';
      tip.style.left = tip.style.top = '0';
      tip.style.transform = `translate(${(left - w).toFixed(1)}px,${(touch ? 6 - h : Math.max(0, yPx - h - 10)).toFixed(1)}px)`;
      if (was) { void tip.offsetWidth; tip.style.transition = ''; }
    };
    const show = (x, yPx, value, label, touch) => {
      tip.replaceChildren(); const b = document.createElement('b'); b.textContent = value; const s = document.createElement('span'); s.textContent = label;
      tip.append(b, s); place(x, yPx, touch);
    };
    const toX = cx => { const rc = svg.getBoundingClientRect(); return (cx - rc.left) / rc.width * W; };
    return { svg, W, H, m, y, top, tip, zone, place, show, toX, hide: () => { tip.hidden = true; } };
  }

  // A line that grows over time (one series), with a crosshair that snaps to the nearest day.
  function line(host, points, opts = {}) {
    if (!points.length) return;
    const max = Math.max(...points.map(p => p.v));
    const f = frame(host, max, { ...opts, right: 44 });
    const { svg, W, H, m, y } = f, accent = css('--pop-fill') || css('--pop') || '#2B32FF';
    const x = i => m.l + (W - m.l - m.r) * (points.length === 1 ? 0.5 : i / (points.length - 1));
    const d = points.map((p, i) => `${i ? 'L' : 'M'}${x(i).toFixed(1)},${y(p.v).toFixed(1)}`).join('');
    el('path', { d: `${d}L${x(points.length - 1)},${y(0)}L${x(0)},${y(0)}Z`, fill: accent, 'fill-opacity': 0.1 }, svg);
    el('path', { d, fill: 'none', stroke: accent, 'stroke-width': 2, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' }, svg);
    const last = points.length - 1;
    el('circle', { cx: x(last), cy: y(points[last].v), r: 4, fill: accent, stroke: '#fff', 'stroke-width': 2 }, svg);
    txt(svg, x(last) + 8, y(points[last].v) + 4, (opts.fmt || String)(points[last].v), { style: 'fill:var(--an-fg)', 'font-weight': 700 });
    [0, Math.floor(last / 2), last].filter((v, i, a) => a.indexOf(v) === i).forEach((i, k, arr) =>
      txt(svg, x(i), H - 6, opts.date(points[i].t), { 'text-anchor': k === 0 ? 'start' : k === arr.length - 1 ? 'end' : 'middle' }));
    const cross = el('line', { y1: m.t, y2: y(0), stroke: '#B5B5B8', 'stroke-width': 1, visibility: 'hidden' }, svg);
    const dot = el('circle', { r: 4, fill: accent, stroke: '#fff', 'stroke-width': 2, visibility: 'hidden' }, svg);
    let at = last;
    const pointAt = (i, touch) => {
      at = Math.max(0, Math.min(last, i));
      cross.setAttribute('x1', x(at)); cross.setAttribute('x2', x(at)); dot.setAttribute('cx', x(at)); dot.setAttribute('cy', y(points[at].v));
      cross.setAttribute('visibility', 'visible'); dot.setAttribute('visibility', 'visible');
      f.show(x(at), y(points[at].v), (opts.fmt || String)(points[at].v), opts.date(points[at].t, true), touch);
      return at;
    };
    const off = () => { cross.setAttribute('visibility', 'hidden'); dot.setAttribute('visibility', 'hidden'); f.hide(); };
    scrub(host, f.zone, (cx, cy, touch) => pointAt(Math.round((f.toX(cx) - m.l) / (W - m.l - m.r) * last), touch), off);
    host.tabIndex = 0;
    host.onkeydown = e => { if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') { e.preventDefault(); pointAt(at + (e.key === 'ArrowRight' ? 1 : -1)); } };
    host.onfocus = () => pointAt(at); host.onblur = off;
  }

  // Columns from one baseline, at most 24px wide, rounded at the top; each column is its own hover target.
  // opts.soft: thinner bars in a light tint, with only the peak in full colour.
  function columns(host, bars, opts = {}) {
    const max = Math.max(1, ...bars.map(b => b.v));
    const f = frame(host, max, opts);
    const { svg, W, H, m, y } = f;
    host.classList.add('cols');
    const band = (W - m.l - m.r) / bars.length, bw = Math.max(4, Math.min(opts.soft ? 14 : opts.hi ? 18 : 16, band - (opts.hi ? 8 : 4)));
    const peak = bars.reduce((a, b, i) => (b.v > bars[a].v ? i : a), 0);
    const every = Math.ceil(bars.length / Math.max(1, Math.floor((W - m.l - m.r) / (opts.hi ? 30 : 64))));
    // Pill bars: a soft gradient, and the busiest one bright with a glow (also the one under the finger).
    const id = 'cg' + (++gid), defs = el('defs', {}, svg);
    const grad = (n, a, b) => { const g = el('linearGradient', { id: n, x1: 0, y1: 0, x2: 0, y2: 1 }, defs); el('stop', { offset: 0, style: `stop-color:var(${a})` }, g); el('stop', { offset: 1, style: `stop-color:var(${b})` }, g); };
    grad(id + 'd', '--an-dim-hi', '--an-dim-lo'); grad(id + 'p', '--an-hi', '--an-lo');
    const fl = el('filter', { id: id + 'g', x: '-80%', y: '-30%', width: '260%', height: '160%' }, defs);
    el('feGaussianBlur', { in: 'SourceGraphic', stdDeviation: 5, result: 'b' }, fl);
    el('feFlood', { style: 'flood-color:var(--an-glow)' }, fl); el('feComposite', { in2: 'b', operator: 'in', result: 'c' }, fl);
    const mg = el('feMerge', {}, fl); el('feMergeNode', { in: 'c' }, mg); el('feMergeNode', { in: 'SourceGraphic' }, mg);
    const lit = (g, on) => { const c = g.querySelector('.col'); if (!c) return; c.setAttribute('fill', `url(#${id}${on ? 'p' : 'd'})`); if (on) c.setAttribute('filter', `url(#${id}g)`); else c.removeAttribute('filter'); };
    const gs = [], tops = [];
    // The chosen bar takes the light from the busiest one; -1 gives it back.
    let bright = peak;
    const choose = (i, touch) => {
      const n = i < 0 ? peak : i;
      if (n !== bright) { if (bars[bright].v) lit(gs[bright], false); gs[bright].classList.remove('on'); if (bars[n].v) lit(gs[n], true); bright = n; }
      gs[n].classList.toggle('on', i >= 0);
      if (i < 0) f.hide(); else f.show(tops[i][0], tops[i][1], (opts.fmt || String)(bars[i].v), bars[i].title || bars[i].label, touch);
      return i;
    };
    bars.forEach((b, i) => {
      const cx = m.l + band * i + band / 2, x0 = cx - bw / 2, y0 = y(0), y1 = Math.min(y(b.v), y0 - bw);
      const g = el('g', { tabindex: 0, role: 'img', 'aria-label': `${b.title || b.label}: ${(opts.fmt || String)(b.v)}` }, svg); gs.push(g);
      el('rect', { x: x0, y: y1, width: bw, height: y0 - y1, rx: bw / 2, class: 'col' + (b.v ? '' : ' zero'), ...(b.v ? {} : { style: 'fill:var(--an-dot)' }) }, g);
      if (b.v) lit(g, i === peak);
      tops.push([cx, y1]); g.addEventListener('focus', () => choose(i)); g.addEventListener('blur', () => choose(-1));
      if (i % every === 0 || i === bars.length - 1 && bars.length <= 12) txt(svg, cx, H - 6, b.label, { 'text-anchor': 'middle' });
      if (i === peak && b.v > 0) txt(svg, cx, y1 - 8, (opts.fmt || String)(b.v), { 'text-anchor': 'middle', style: 'fill:var(--an-fg)', 'font-weight': 700, class: 'peak' });
    });
    scrub(host, f.zone, (cx, cy, touch) => choose(Math.max(0, Math.min(bars.length - 1, Math.floor((f.toX(cx) - m.l) / band))), touch), () => choose(-1));
    // opts.avg: a dashed line at the average, with its value in a small dark tag.
    if (opts.avg) {
      const vals = bars.map(b => b.v), avg = vals.reduce((a, b) => a + b, 0) / Math.max(1, vals.length), ya = y(avg);
      el('line', { x1: m.l, x2: W - m.r, y1: ya, y2: ya, style: 'stroke:var(--an-fg)', 'stroke-width': 1.2, 'stroke-dasharray': '3 4', 'stroke-opacity': .45, 'pointer-events': 'none' }, svg);
      const lab = `${opts.avg} ${(opts.fmt || String)(Math.round(avg))}`, w = lab.length * 6.6 + 14;
      el('rect', { x: m.l + 2, y: ya - 10, width: w, height: 20, rx: 10, style: 'fill:var(--an-fg)', 'pointer-events': 'none' }, svg);
      txt(svg, m.l + 2 + w / 2, ya + 4, lab, { 'text-anchor': 'middle', style: 'fill:var(--an-card)', 'font-size': 11, 'font-weight': 700, 'pointer-events': 'none' });
    }
    if (opts.grow) grow(host);
  }

  // opts.grow: the bars rise from the baseline one after another the first time the chart is seen,
  // then the peak value fades in. Off with reduced motion.
  function grow(host) {
    if (matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window) || !Element.prototype.animate) return;
    const cols = [...host.querySelectorAll('.col')], peak = host.querySelector('.peak');
    cols.forEach(c => { c.style.transformBox = 'fill-box'; c.style.transformOrigin = '50% 100%'; c.style.transform = `scaleY(${Math.min(1, (+c.getAttribute('width') || 1) / (+c.getAttribute('height') || 1))})`; });
    if (peak) peak.style.opacity = 0;
    const step = Math.min(28, 420 / Math.max(1, cols.length));
    const run = () => {
      // Each bar starts as a dot (its own width tall) and grows, like the weekly widget.
      cols.forEach((c, i) => { c.style.transform = ''; const h = +c.getAttribute('height') || 1, w = +c.getAttribute('width') || 1, k = Math.min(1, w / h); c.animate([{ transform: `scaleY(${k})` }, { transform: 'scaleY(1)' }], { duration: 700, delay: i * step, easing: 'cubic-bezier(.23,1,.32,1)', fill: 'backwards' }); });
      if (peak) { peak.style.opacity = ''; peak.animate([{ opacity: 0, transform: 'translateY(4px)' }, { opacity: 1, transform: 'none' }], { duration: 260, delay: cols.length * step + 200, easing: 'ease-out', fill: 'backwards' }); }
    };
    const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { io.disconnect(); run(); } }, { threshold: 0.35 });
    io.observe(host);
  }

  // Numbers that count up once, when they come into view (instant with reduced motion).
  function countUp(node, to, fmt = n => Math.round(n).toLocaleString()) {
    if (matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) { node.textContent = fmt(to); return; }
    const from = Number(node.dataset.n || 0); node.dataset.n = to;
    if (!node.dataset.seen) node.textContent = fmt(from);
    const run = () => {
      const t0 = performance.now(), dur = 900;
      const tick = now => { const k = Math.min(1, (now - t0) / dur), e = 1 - Math.pow(1 - k, 3); node.textContent = fmt(from + (to - from) * e); if (k < 1) requestAnimationFrame(tick); };
      requestAnimationFrame(tick);
    };
    if (node.dataset.seen) return run();
    const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { io.disconnect(); node.dataset.seen = 1; run(); } }, { threshold: 0.3 });
    io.observe(node);
  }

  // Odometer: every digit is a strip 0-9 that rolls to its place, starting when the number
  // scrolls into view and again on each change. Screen readers get the whole number.
  // Needs the .odo CSS (index.html).
  function roll(node, to, fmt = n => Math.round(n).toLocaleString()) {
    const text = fmt(to), digits = text.replace(/\D/g, '');
    if (matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) { node.textContent = text; return; }
    node.setAttribute('aria-label', text);
    const shape = text.replace(/\d/g, '0');
    if (node.dataset.shape !== shape) {
      node.dataset.shape = shape;
      const strip = '<span class="odo-s">' + [...'0123456789'].map(d => `<span>${d}</span>`).join('') + '</span>';
      node.innerHTML = [...text].map(ch => /\d/.test(ch) ? `<span class="odo" aria-hidden="true">${strip}</span>` : `<span aria-hidden="true">${ch}</span>`).join('');
    }
    const strips = [...node.querySelectorAll('.odo-s')];
    const go = () => requestAnimationFrame(() => requestAnimationFrame(() => strips.forEach((st, i) => {
      st.style.transitionDelay = `${(strips.length - 1 - i) * 60}ms`;
      st.style.transform = `translateY(-${digits[i] * 10}%)`;
    })));
    if (node.dataset.seen) return go();
    const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { io.disconnect(); node.dataset.seen = 1; go(); } }, { threshold: 0.3 });
    io.observe(node);
  }


  // ---------- the results page charts (soft cards, Timbro blue) ----------
  // A smooth line through points (Catmull-Rom as cubic Béziers), clamped so it never overshoots below zero.
  function smooth(P, floor) {
    if (P.length < 3) return P.map((p, i) => `${i ? 'L' : 'M'}${p[0].toFixed(1)},${p[1].toFixed(1)}`).join('');
    let d = `M${P[0][0].toFixed(1)},${P[0][1].toFixed(1)}`;
    for (let i = 0; i < P.length - 1; i++) {
      const p0 = P[i - 1] || P[i], p1 = P[i], p2 = P[i + 1], p3 = P[i + 2] || p2;
      const c1 = [p1[0] + (p2[0] - p0[0]) / 6, Math.min(floor, p1[1] + (p2[1] - p0[1]) / 6)];
      const c2 = [p2[0] - (p3[0] - p1[0]) / 6, Math.min(floor, p2[1] - (p3[1] - p1[1]) / 6)];
      d += `C${c1[0].toFixed(1)},${c1[1].toFixed(1)} ${c2[0].toFixed(1)},${c2[1].toFixed(1)} ${p2[0].toFixed(1)},${p2[1].toFixed(1)}`;
    }
    return d;
  }

  // A small trend line for a number tile: returns SVG markup (decorative, hidden from screen readers).
  function spark(values, opts = {}) {
    const W = opts.w || 92, H = opts.h || 34, v = values.length > 1 ? values : [values[0] || 0, values[0] || 0];
    const lo = Math.min(...v), hi = Math.max(...v), span = hi - lo || 1;
    const P = v.map((x, i) => [2 + (W - 4) * i / (v.length - 1), 3 + (H - 6) * (1 - (x - lo) / span)]);
    const id = 'sp' + (++gid), c = opts.color || css('--pop-fill') || css('--pop') || '#2B32FF';
    const line = smooth(P, H - 3), last = P[P.length - 1];
    return `<svg class="spark" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" aria-hidden="true"><defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${c}" stop-opacity=".22"/><stop offset="1" stop-color="${c}" stop-opacity="0"/></linearGradient></defs>`
      + `<path d="${line}L${last[0].toFixed(1)},${H}L${P[0][0].toFixed(1)},${H}Z" fill="url(#${id})"/><path d="${line}" fill="none" stroke="${c}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><circle cx="${last[0].toFixed(1)}" cy="${last[1].toFixed(1)}" r="2.6" fill="${c}"/></svg>`;
  }

  // This period against the one before: a filled blue line and a dashed grey one, a crosshair and a tooltip card.
  // opts: fmt, date(t, long), label, labels: { now, before }, height
  function area(host, cur, prev, opts = {}) {
    if (!cur.length) return;
    const max = Math.max(1, ...cur.map(p => p.v), ...(prev || []).map(p => p.v));
    const f = frame(host, max, { ...opts, right: 12, height: opts.height || 240 });
    const { svg, W, H, m, y } = f, accent = css('--pop-fill') || css('--pop') || '#2B32FF', fmt = opts.fmt || String, last = cur.length - 1;
    host.classList.add('area');
    const x = i => m.l + (W - m.l - m.r) * (last ? i / last : 0.5);
    const id = 'ar' + (++gid);
    const defs = el('defs', {}, svg), g = el('linearGradient', { id, x1: 0, y1: 0, x2: 0, y2: 1 }, defs);
    el('stop', { offset: 0, style: 'stop-color:var(--an-lo);stop-opacity:.3' }, g); el('stop', { offset: 1, style: 'stop-color:var(--an-lo);stop-opacity:0' }, g);
    // The line glows: a blurred copy under it.
    const gl = el('filter', { id: id + 'b', x: '-10%', y: '-40%', width: '120%', height: '180%' }, defs); el('feGaussianBlur', { stdDeviation: 4 }, gl);
    const lg = el('linearGradient', { id: id + 'l', x1: 0, y1: 0, x2: 1, y2: 0 }, defs); el('stop', { offset: 0, style: 'stop-color:var(--an-hi)' }, lg); el('stop', { offset: 1, style: 'stop-color:var(--an-lo)' }, lg);
    if (prev && prev.length) el('path', { d: smooth(prev.slice(0, cur.length).map((p, i) => [x(i), y(p.v)]), y(0)), fill: 'none', style: 'stroke:var(--an-axis)', 'stroke-width': 1.6, 'stroke-dasharray': '4 4', 'stroke-linecap': 'round' }, svg);
    const P = cur.map((p, i) => [x(i), y(p.v)]), line = smooth(P, y(0));
    el('path', { d: `${line}L${x(last)},${y(0)}L${x(0)},${y(0)}Z`, fill: `url(#${id})` }, svg);
    el('path', { d: line, fill: 'none', style: 'stroke:var(--an-glow)', 'stroke-width': 6, filter: `url(#${id}b)`, 'stroke-linecap': 'round' }, svg);
    el('path', { d: line, fill: 'none', stroke: `url(#${id}l)`, 'stroke-width': 2.6, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' }, svg);
    const every = Math.ceil(cur.length / Math.max(1, Math.floor((W - m.l - m.r) / 78)));
    cur.forEach((p, i) => { if (i % every === 0) txt(svg, x(i), f.H - 6, opts.date(p.t), { 'text-anchor': i === 0 ? 'start' : 'middle' }); });
    const cross = el('line', { y1: m.t, y2: y(0), style: 'stroke:var(--an-axis)', 'stroke-width': 1, 'stroke-dasharray': '3 3', visibility: 'hidden' }, svg);
    const ghost = el('circle', { r: 4, style: 'fill:var(--an-card);stroke:var(--an-mu)', 'stroke-width': 1.6, visibility: 'hidden' }, svg);
    const dot = el('circle', { r: 5.5, style: 'fill:var(--an-card);stroke:var(--an-lo)', 'stroke-width': 2.6, filter: `url(#${id}g)`, visibility: 'hidden' }, svg);
    { const fl = el('filter', { id: id + 'g', x: '-100%', y: '-100%', width: '300%', height: '300%' }, defs); el('feGaussianBlur', { in: 'SourceGraphic', stdDeviation: 3, result: 'b' }, fl); el('feFlood', { style: 'flood-color:var(--an-glow)' }, fl); el('feComposite', { in2: 'b', operator: 'in', result: 'c' }, fl); const mg = el('feMerge', {}, fl); el('feMergeNode', { in: 'c' }, mg); el('feMergeNode', { in: 'SourceGraphic' }, mg); }
    let at = last;
    [cross, dot, ghost].forEach(n => n.classList.add('an-mark'));
    const pointAt = (i, touch) => {
      at = Math.max(0, Math.min(last, i));
      const now = cur[at].v, was = prev && prev[at] ? prev[at].v : null;
      cross.style.transform = `translate(${x(at)}px,0)`; dot.style.transform = `translate(${x(at)}px,${y(now)}px)`;
      cross.setAttribute('visibility', 'visible'); dot.setAttribute('visibility', 'visible');
      if (was != null) { ghost.style.transform = `translate(${x(at)}px,${y(was)}px)`; ghost.setAttribute('visibility', 'visible'); }
      const tip = f.tip; tip.replaceChildren(); tip.classList.add('card');
      const head = document.createElement('span'); head.className = 'tt-h'; head.textContent = opts.date(cur[at].t, true); tip.append(head);
      const row = (cls, label, v) => { const r = document.createElement('span'); r.className = 'tt-r ' + cls; const l = document.createElement('i'); l.textContent = label; const b = document.createElement('b'); b.textContent = fmt(v); r.append(l, b); tip.append(r); };
      row('now', (opts.labels || {}).now || '', now);
      if (was != null) {
        row('was', (opts.labels || {}).before || '', was);
        if (was) { const c = document.createElement('span'); const d = Math.round((now - was) / was * 100); c.className = 'tt-c ' + (d >= 0 ? 'up' : 'down'); c.textContent = (d >= 0 ? '+' : '') + d + '%'; head.append(c); }
      }
      f.place(x(at), y(Math.max(now, was || 0)), touch);
      return at;
    };
    const off = () => { [cross, dot, ghost].forEach(n => n.setAttribute('visibility', 'hidden')); f.hide(); };
    scrub(host, f.zone, (cx, cy, touch) => pointAt(Math.round((f.toX(cx) - m.l) / (W - m.l - m.r) * last), touch), off);
    host.tabIndex = 0;
    host.onkeydown = e => { if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') { e.preventDefault(); pointAt(at + (e.key === 'ArrowRight' ? 1 : -1)); } };
    host.onfocus = () => pointAt(at); host.onblur = off;
  }

  // Every day of the last 26 weeks as a dot, darker blue on busier days (days: [{ t, v | null }], Monday first).
  // opts: date(t, long), fmt, days (weekday letters Mon..Sun), months(t), less, more
  // Touching a chart must not select its text or open the iPhone's Copy / Look Up menu.
  if (!document.getElementById('chart-touch-css')) {
    const st = document.createElement('style'); st.id = 'chart-touch-css';
    st.textContent = '.chart,.chart *{-webkit-user-select:none;user-select:none;-webkit-touch-callout:none;-webkit-tap-highlight-color:transparent}'
      + '.chart-zone{position:absolute;inset:-10px -16px -12px;z-index:1;touch-action:pan-y}'
      + '.chart-tip,.an-mark{transition:transform .12s cubic-bezier(.23,1,.32,1)}@media (prefers-reduced-motion:reduce){.chart-tip,.an-mark{transition:none}}';
    document.head.appendChild(st);
  }

  function heat(host, days, opts = {}) {
    host.innerHTML = ''; host.classList.add('chart', 'heat');
    const weeks = Math.ceil(days.length / 7), left = 22, top = 16;
    const W = Math.max(260, host.clientWidth || 560);
    // On a phone, 26 weeks in one row make dots too small to touch: split them into rows of 13 weeks.
    const fit = Math.max(1, Math.floor((W - left) / (opts.minCol || 21)));
    const bands = Math.ceil(weeks / Math.min(weeks, fit)), per = Math.ceil(weeks / bands);
    const colW = (W - left) / per, cell = Math.min(colW, Math.max(opts.row || 20, bands > 1 ? colW : 0)), r = Math.max(2.5, Math.min(colW, cell) * 0.38);
    const bandH = top + cell * 7 + 4, gap = 14, H = bandH * bands + gap * (bands - 1);
    const svg = el('svg', { viewBox: `0 0 ${W} ${H}`, width: '100%', height: H, role: 'img', 'aria-label': opts.label || '' }, host);
    svg.style.touchAction = 'pan-y';
    const vals = days.filter(d => d.v).map(d => d.v).sort((a, b) => a - b);
    const q = k => vals.length ? vals[Math.min(vals.length - 1, Math.floor(vals.length * k))] : 1;
    const cuts = [q(.25), q(.5), q(.75)], zero = css('--an-zero') || '#E6E8F1', accent = css('--pop-fill') || css('--pop') || '#2B32FF';
    const level = v => !v ? 0 : v <= cuts[0] ? 1 : v <= cuts[1] ? 2 : v <= cuts[2] ? 3 : 4;
    const op = [0, .22, .45, .72, 1];
    const tip = document.createElement('div'); tip.className = 'chart-tip'; tip.hidden = true; host.appendChild(tip);
    const pos = i => { const w = Math.floor(i / 7), b = Math.floor(w / per), wd = i % 7; return { b, cx: left + colW * (w - b * per) + colW / 2, cy: bandH * b + gap * b + top + cell * wd + cell / 2 }; };
    for (let b = 0; b < bands; b++) [0, 2, 4].forEach(i => txt(svg, 0, (bandH + gap) * b + top + cell * i + cell / 2 + 4, (opts.days || 'MTWTFSS')[i], { 'font-size': 10 }));
    let lastMonth = -1, lastBand = -1;
    const dots = days.map((d, i) => {
      const { b, cx, cy } = pos(i), wd = i % 7, mo = new Date(d.t).getMonth(), w = Math.floor(i / 7) - b * per;
      if (wd === 0 && (mo !== lastMonth || b !== lastBand)) {
        if (lastMonth !== -1 && b === lastBand || w < per - 2) txt(svg, Math.min(cx - r, W - 24), (bandH + gap) * b + 10, opts.months ? opts.months(d.t) : '', { 'font-size': 10 });
        lastMonth = mo; lastBand = b;
      }
      if (d.v == null) return null;
      const lv = level(d.v);
      return el('circle', { cx, cy, r, fill: lv ? accent : zero, 'fill-opacity': lv ? op[lv] : 1 }, svg);
    });
    // One touch area for the whole map: the nearest day under the finger, so the dot doesn't have to be hit exactly.
    let on = -1;
    const off = () => { tip.hidden = true; if (on >= 0 && dots[on]) dots[on].removeAttribute('stroke'); on = -1; };
    const at = (px, py) => {
      const rc = svg.getBoundingClientRect(), x = (px - rc.left) / rc.width * W, y = (py - rc.top) / rc.height * H;
      const b = Math.max(0, Math.min(bands - 1, Math.floor(y / (bandH + gap)))), w = Math.max(0, Math.min(per - 1, Math.floor((x - left) / colW)));
      const wd = Math.max(0, Math.min(6, Math.floor((y - (bandH + gap) * b - top) / cell))), i = (b * per + w) * 7 + wd;
      if (i >= days.length || days[i].v == null) return null;
      if (i === on) return i;
      off(); on = i; const d = days[i], { cx, cy } = pos(i);
      tip.replaceChildren(); const bb = document.createElement('b'); bb.textContent = (opts.fmt || String)(d.v); const sp = document.createElement('span'); sp.textContent = opts.date ? opts.date(d.t, true) : ''; tip.append(bb, sp); tip.hidden = false;
      tip.style.left = Math.min(Math.max(cx / W * host.clientWidth, 60), host.clientWidth - 60) + 'px'; tip.style.top = (cy / H * rc.height - 58) + 'px';
      dots[i].setAttribute('stroke', 'var(--ink, #0B0B0C)'); dots[i].setAttribute('stroke-width', 1.5);
      return i;
    };
    scrub(host, svg, at, off);
    if (opts.less) {
      const k = document.createElement('div'); k.className = 'heat-key';
      k.innerHTML = `<span></span>${op.map((o, i) => `<i style="background:${i ? accent : zero};opacity:${i ? o : 1}"></i>`).join('')}<span></span>`;
      k.firstChild.textContent = opts.less; k.lastChild.textContent = opts.more; host.appendChild(k);
    }
  }

  // Week by week, as a widget (light, or dark under .an-dark): 26 pill bars (one per week) that you tap or slide across, over a
  // slow glowing wave. The chosen week opens below into its 7 days, with its total against the
  // average week and three small stats. Bars start as dots and grow when the widget first comes into view.
  // days: [{ t, v }] Monday first (null = still to come). opts: fmt, date(t), week(t), thisWeek,
  // vsAvg(n), vs, best(day), perDay, days (7 short weekday names), months(t), label.
  function weeks(host, days, opts = {}) {
    if (!document.getElementById('wk-css')) {
      const st = document.createElement('style'); st.id = 'wk-css';
      st.textContent = `.wk{position:relative;isolation:isolate;overflow:hidden;border-radius:28px;padding:20px 18px 18px;background:var(--an-card);color:var(--an-fg);box-shadow:var(--an-shadow);-webkit-user-select:none;user-select:none;-webkit-tap-highlight-color:transparent}
.wk-reveal{transition:opacity .6s ease,filter .6s ease,transform .6s cubic-bezier(.23,1,.32,1)}
.wk.pre .wk-reveal{opacity:0;filter:blur(8px);transform:translateY(6px)}
.wk-when{font-size:13px;color:var(--an-mu);display:flex;justify-content:space-between;gap:8px}
.wk-big{display:flex;align-items:baseline;gap:8px;margin-top:6px}
.wk-n{font-size:40px;font-weight:700;letter-spacing:-.03em;font-variant-numeric:tabular-nums;line-height:1}
.wk-of{font-size:13px;color:var(--an-mu)}
.wk-plot{position:relative;height:96px;margin-top:18px;touch-action:pan-y;cursor:pointer}
.wk-plot::after{content:"";position:absolute;inset:-14px -18px -26px}
.wk-bars{position:absolute;inset:0;display:flex;align-items:flex-end;gap:3px}
.wk-b{flex:1;height:100%;display:flex;align-items:flex-end;justify-content:center;border:0;padding:0;background:none;outline:none;cursor:pointer;min-width:0}
.wk-b i{display:block;width:100%;max-width:16px;height:max(var(--w,6px),calc(var(--h) * 100%));border-radius:99px;background:linear-gradient(180deg,var(--an-dim-hi),var(--an-dim-lo));transition:height .7s cubic-bezier(.23,1,.32,1),background .2s ease,box-shadow .2s ease}
.wk-b.z i{background:var(--an-dot)}
.wk-b.on i,.wk-d.wk-top i{background:linear-gradient(180deg,var(--an-hi),var(--an-lo));box-shadow:0 0 14px 2px var(--an-glow)}
.wk-b:focus-visible i{outline:2px solid var(--an-fg);outline-offset:2px}
.wk.pre .wk-b i,.wk.pre .wk-d i{height:var(--w,6px)!important;background:var(--an-dot)!important;box-shadow:none!important}
.wk-mo{pointer-events:none;position:relative;height:14px;margin-top:8px;font-size:11px;color:var(--an-mu)}
.wk-mo span{position:absolute;top:0;white-space:nowrap}
.wk-days{display:flex;gap:8px;height:112px;margin-top:22px}
.wk-d{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;min-width:0}
.wk-d em{font-style:normal;font-size:12px;font-weight:700;font-variant-numeric:tabular-nums;margin-bottom:6px;transition:opacity .3s ease}
.wk-d i{display:block;width:16px;height:max(16px,calc(var(--h) * 74px));border-radius:99px;background:linear-gradient(180deg,var(--an-dim-hi),var(--an-dim-lo));transition:height .55s cubic-bezier(.23,1,.32,1),background .25s ease,box-shadow .25s ease}
.wk-d.wk-na i{background:var(--an-dot);height:16px}.wk-d.wk-na em,.wk.pre .wk-d em{opacity:0}
.wk-d span{font-size:11px;color:var(--an-mu);margin-top:6px}
.wk-stats{display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:10px;margin-top:20px}
.wk-stats div{min-width:0}
.wk-stats b{display:flex;align-items:center;gap:5px;font-size:20px;font-weight:700;font-variant-numeric:tabular-nums;line-height:1.1}
.wk-stats b svg{width:14px;height:14px;flex:none;color:var(--an-lo)}
.an-dark .wk-stats b svg{color:var(--an-hi)}
.wk-stats span{display:block;font-size:11px;line-height:1.3;color:var(--an-mu);margin-top:3px;padding-left:19px}
.wk-stats .dn svg{transform:scaleY(-1)}
@media (prefers-reduced-motion:reduce){.wk-b i,.wk-d i,.wk-reveal{transition:none}}`;
      document.head.appendChild(st);
    }
    host.innerHTML = ''; host.className = 'wk pre';
    const fmt = opts.fmt || String;
    const W = [];
    for (let i = 0; i < days.length; i += 7) {
      const ds = days.slice(i, i + 7);
      if (ds.some(d => d.v != null)) W.push({ t: ds[0].t, days: ds, v: ds.reduce((a, d) => a + (d.v || 0), 0), part: ds.some(d => d.v == null) });
    }
    // Weeks before the first visit (a new card) are left out, keeping at least 8 weeks.
    while (W.length > 8 && !W[0].v) W.shift();
    if (!W.length) return;
    const max = Math.max(1, ...W.map(w => w.v));
    const full = W.filter(w => !w.part), base = full.length ? full : W, avg = Math.round(base.reduce((a, w) => a + w.v, 0) / base.length);
    host.innerHTML = `<div class="wk-reveal"><div class="wk-when"><span class="wk-lab"></span></div><div class="wk-big"><b class="wk-n">0</b><span class="wk-of"></span></div></div>
      <div class="wk-plot"><div class="wk-bars" role="group"></div></div><div class="wk-mo wk-reveal"></div>
      <div class="wk-days"></div><div class="wk-stats wk-reveal"></div>`;
    wave(host, { height: '62%' });
    const $q = s => host.querySelector(s);
    const lab = $q('.wk-lab'), num = $q('.wk-n'), of = $q('.wk-of'), bars = $q('.wk-bars'), plot = $q('.wk-plot'), row = $q('.wk-days'), stats = $q('.wk-stats'), mo = $q('.wk-mo');
    bars.setAttribute('aria-label', opts.label || '');
    of.textContent = opts.vsAvg ? opts.vsAvg(fmt(avg)) : `/ ${fmt(avg)}`;
    const btns = W.map((w, i) => {
      const b = document.createElement('button'); b.type = 'button'; b.className = 'wk-b' + (w.v ? '' : ' z'); b.tabIndex = -1;
      b.setAttribute('aria-label', `${opts.week ? opts.week(w.t) : ''}: ${fmt(w.v)}`);
      b.innerHTML = '<i></i>'; b.firstChild.style.setProperty('--h', w.v / max); b.firstChild.style.transitionDelay = (i * 24) + 'ms';
      bars.appendChild(b); return b;
    });
    // Pills keep a round end: the smallest bar is a dot as wide as the bar.
    const sizeDots = () => { const bw = btns[0].getBoundingClientRect().width; if (bw) bars.style.setProperty('--w', Math.min(16, bw) + 'px'); };
    let lastM = -1, lastI = -9;
    W.forEach((w, i) => {
      const m = new Date(w.t + 3 * DAY).getMonth();
      if (m !== lastM && i - lastI >= 3 && i <= W.length - 2 && opts.months) { const s = document.createElement('span'); s.style.left = (i / W.length * 100) + '%'; s.textContent = opts.months(w.t + 3 * DAY); mo.appendChild(s); lastI = i; }
      lastM = m;
    });
    const cols = Array.from({ length: 7 }, (_, k) => {
      const d = document.createElement('div'); d.className = 'wk-d'; d.innerHTML = '<em></em><i></i><span></span>';
      d.lastChild.textContent = (opts.days || 'MTWTFSS')[k]; d.querySelector('i').style.transitionDelay = (k * 30) + 'ms'; row.appendChild(d); return d;
    });
    const icon = p => `<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${p}</svg>`;
    const IC = { up: '<path d="M2 12l4-4 3 3 5-6"/><path d="M10 5h4v4"/>', star: '<path d="M8 2l1.8 3.8 4.2.5-3.1 2.9.8 4.1L8 11.3 4.3 13.3l.8-4.1L2 6.3l4.2-.5z"/>', day: '<circle cx="8" cy="8" r="5.5"/><path d="M8 5v3l2 1.5"/>' };
    const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    let cur = -1, shown = 0, raf = 0;
    const tween = to => {
      cancelAnimationFrame(raf);
      if (still) { num.textContent = fmt(to); shown = to; return; }
      const from = shown, t0 = performance.now();
      const tick = now => { const k = Math.min(1, (now - t0) / 520), e = 1 - Math.pow(1 - k, 3); shown = from + (to - from) * e; num.textContent = fmt(Math.round(shown)); if (k < 1) raf = requestAnimationFrame(tick); };
      raf = requestAnimationFrame(tick);
    };
    const pick = (i, quiet) => {
      i = Math.max(0, Math.min(W.length - 1, i)); if (i === cur) return;
      if (cur >= 0) { btns[cur].classList.remove('on'); btns[cur].tabIndex = -1; }
      cur = i; btns[i].classList.add('on'); btns[i].tabIndex = 0;
      const w = W[i], prev = W[i - 1];
      lab.textContent = w.part && i === W.length - 1 && opts.thisWeek ? opts.thisWeek : (opts.week ? opts.week(w.t) : '');
      if (!quiet) tween(w.v);
      const top = Math.max(...w.days.map(d => d.v || 0)), open = w.days.filter(d => d.v != null);
      cols.forEach((c, k) => {
        const d = w.days[k], na = d.v == null;
        c.classList.toggle('wk-na', na); c.classList.toggle('wk-top', !na && d.v === top && top > 0);
        c.querySelector('em').textContent = na ? '' : fmt(d.v);
        c.style.setProperty('--h', na ? 0 : d.v / Math.max(1, top));
        c.title = opts.date ? opts.date(d.t) : '';
      });
      // Three stats: the change against the same days a week before (fair for a week in progress),
      // the best day, and the average per day.
      const before = prev ? prev.days.reduce((a, d, k) => a + (w.days[k].v != null ? d.v || 0 : 0), 0) : 0;
      const p = prev && before > 0 ? Math.round((w.v - before) / before * 100) : null;
      const bk = w.days.findIndex(d => d.v === top);
      const st = [
        p == null ? null : [IC.up, `${p >= 0 ? '+' : '−'}${Math.abs(p)}%`, opts.vs || '', p < 0 ? 'dn' : ''],
        top > 0 ? [IC.star, fmt(top), opts.best ? opts.best((opts.days || 'MTWTFSS')[bk]) : '', ''] : null,
        [IC.day, fmt(Math.round(w.v / Math.max(1, open.length))), opts.perDay || '', '']
      ].filter(Boolean);
      stats.replaceChildren(...st.map(([ic, v, cap, cls]) => {
        const d = document.createElement('div'); if (cls) d.className = cls;
        const b = document.createElement('b'); b.innerHTML = icon(ic); b.append(v);
        const s = document.createElement('span'); s.textContent = cap; d.append(b, s); return d;
      }));
    };
    // Slide a finger (or the mouse) across the bars: the nearest week opens. Vertical moves still scroll the page.
    scrub(host, plot, cx => { const rc = bars.getBoundingClientRect(), i = Math.max(0, Math.min(W.length - 1, Math.floor((cx - rc.left) / rc.width * W.length))); pick(i); return i; });
    bars.addEventListener('keydown', e => {
      const k = { ArrowLeft: -1, ArrowRight: 1 }[e.key]; if (!k) return;
      e.preventDefault(); pick(cur + k); btns[cur].focus();
    });
    pick(W.length - 1, true);
    // First time in view: the text comes out of a blur, the dots grow into bars one after another
    // and the total counts up.
    const go = () => {
      sizeDots(); host.classList.remove('pre'); tween(W[cur].v);
      setTimeout(() => btns.forEach(b => { b.firstChild.style.transitionDelay = ''; }), 1400);
    };
    sizeDots();
    if (still || !('IntersectionObserver' in window)) return go();
    const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { io.disconnect(); setTimeout(go, 180); } }, { threshold: .35 });
    io.observe(host);
    addEventListener('resize', sizeDots, { passive: true });
  }
  // From joining to a reward: bands that narrow from step to step, with the number on each step.
  // steps: [{ label, v }]
  function funnel(host, steps, opts = {}) {
    host.innerHTML = ''; host.classList.add('chart', 'funnel');
    const W = Math.max(260, host.clientWidth || 360), H = opts.height || 190, top = 10, bot = 44, n = steps.length;
    const svg = el('svg', { viewBox: `0 0 ${W} ${H}`, width: '100%', height: H, role: 'img', 'aria-label': opts.label || '' }, host);
    const max = Math.max(1, steps[0].v), mid = top + (H - top - bot) / 2, full = H - top - bot, colW = W / n, accent = css('--pop-fill') || css('--pop') || '#2B32FF';
    const half = v => Math.max(6, full * v / max / 2);
    for (let i = 0; i < n; i++) el('line', { x1: colW * i, x2: colW * i, y1: top, y2: H - bot + 6, stroke: css('--an-line') || '#ECEDF3', 'stroke-width': 1 }, svg);
    const xs = steps.map((_, i) => colW * i + colW / 2);
    let d = `M0,${mid - half(steps[0].v)}`;
    steps.forEach((s, i) => { const x0 = i ? (xs[i - 1] + xs[i]) / 2 : 0; d += i ? `C${x0},${mid - half(steps[i - 1].v)} ${x0},${mid - half(s.v)} ${xs[i]},${mid - half(s.v)}` : `L${xs[0]},${mid - half(s.v)}`; });
    d += `L${W},${mid - half(steps[n - 1].v)}L${W},${mid + half(steps[n - 1].v)}`;
    for (let i = n - 1; i >= 0; i--) { const s = steps[i]; d += `L${xs[i]},${mid + half(s.v)}`; if (i) { const x0 = (xs[i - 1] + xs[i]) / 2; d += `C${x0},${mid + half(s.v)} ${x0},${mid + half(steps[i - 1].v)} ${xs[i - 1]},${mid + half(steps[i - 1].v)}`; } }
    d += `L0,${mid + half(steps[0].v)}Z`;
    const id = 'fn' + (++gid), g = el('linearGradient', { id, x1: 0, y1: 0, x2: 1, y2: 0 }, el('defs', {}, svg));
    el('stop', { offset: 0, 'stop-color': accent, 'stop-opacity': .18 }, g); el('stop', { offset: 1, 'stop-color': accent, 'stop-opacity': .55 }, g);
    el('path', { d, fill: `url(#${id})` }, svg);
    // a narrower core band in full colour
    const core = s => half(s.v) * .45;
    let c = '';
    steps.forEach((s, i) => { c += i ? `L${xs[i]},${mid - core(s)}` : `M0,${mid - core(s)}L${xs[0]},${mid - core(s)}`; });
    c += `L${W},${mid - core(steps[n - 1])}L${W},${mid + core(steps[n - 1])}`;
    for (let i = n - 1; i >= 0; i--) c += `L${xs[i]},${mid + core(steps[i])}`;
    el('path', { d: c + `L0,${mid + core(steps[0])}Z`, fill: accent, 'fill-opacity': .85 }, svg);
    steps.forEach((s, i) => {
      const lab = (opts.fmt || String)(s.v), w = Math.max(40, lab.length * 8 + 18);
      el('rect', { x: xs[i] - w / 2, y: mid - 12, width: w, height: 24, rx: 12, fill: css('--an-pill') || '#fff' }, svg);
      txt(svg, xs[i], mid + 4.5, lab, { 'text-anchor': 'middle', style: 'fill:var(--an-fg)', 'font-weight': 700 });
      txt(svg, xs[i], H - bot + 24, s.label, { 'text-anchor': 'middle', style: `fill:var(--an-fg);font-size:${Math.min(12, colW / Math.max(...steps.map(x => x.label.length)) * 1.75).toFixed(1)}px`, 'font-weight': 600 });
      txt(svg, xs[i], H - bot + 40, Math.round(s.v / max * 100) + '%', { 'text-anchor': 'middle' });
    });
  }

  window.ANALYTICS = { compute, locations, byLocation, sample, line, columns, area, heat, weeks, wave, reveal, funnel, spark, countUp, roll, DAY, busy: () => scrubbing > 0 };
})();
