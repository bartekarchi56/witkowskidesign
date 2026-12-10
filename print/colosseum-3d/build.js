const col = require('./col.js');
function build(o = {}) {
  const c = col(o), { P, t0, t1, H } = c, f = n => +n.toFixed(2);
  let seed = 5; const rnd = () => (seed = (seed * 9301 + 49297) % 233280) / 233280;
  const U = th => (th - t0) / (t1 - t0), T = u => t0 + u * (t1 - t0);
  // ruined front wall height along u (fraction of H)
  const prof = [[0, .9], [.06, .97], [.14, 1], [.3, 1], [.4, 1], [.43, .9], [.46, .86], [.48, .74], [.51, .7], [.53, .58], [.56, .55], [1, .55]];
  const topU = u => { for (let k = 1; k < prof.length; k++) if (u <= prof[k][0]) { const [a, ha] = prof[k - 1], [b, hb] = prof[k]; return ha + (hb - ha) * (u - a) / (b - a); } return .55; };
  const S = 160, tops = [];
  for (let i = 0; i <= S; i++) { const u = i / S, r = u > .4 && u < .58 ? 1.6 : (u > .58 ? .8 : .45); tops.push([u, Math.max(.3, topU(u) - (i % 2 ? rnd() * .035 * r : 0))]); }
  const front = tops.map(([u, h]) => P(T(u), h * H)), base = []; for (let i = S; i >= 0; i--) base.push(P(T(i / S), 0));
  const body = [...front, ...base];
  // back wall: inside face of the far half, from right end round to left end, full height ragged
  const back = []; const bs = 120;
  for (let i = 0; i <= bs; i++) { const th = t1 + (2 * Math.PI - (t1 - t0)) * i / bs; const hb = .52 + .44 * (i / bs) ** 2.2; back.push(P(th, H * (hb - (i % 2 ? rnd() * .04 : 0)), 1)); }
  for (let i = bs; i >= 0; i--) { const th = t1 + (2 * Math.PI - (t1 - t0)) * i / bs; back.push(P(th, H * .2, 1)); }
  // arches
  const bays = o.bays ?? 36, dth = 2 * Math.PI / bays; let holes = [], rims = [], backHoles = [];
  const rows = [[0, .19], [.25, .43], [.49, .67]];
  const arch = (thc, y0, y1, w, list, r = 1) => { const pts = []; const half = w / 2, rise = Math.min((y1 - y0) * .45, half * 1.0);
    pts.push(P(thc - half / 1, y0, r)); const ys = y1 - rise;
    for (let s = 0; s <= 10; s++) { const a = Math.PI * s / 10; pts.push(P(thc - Math.cos(a) * half, ys + Math.sin(a) * rise, r)); }
    pts.push(P(thc + half, y0, r)); list.push(pts); };
  for (let k = 0; k < bays; k++) {
    const thc = (k + .5) * dth; let th = thc; while (th < t0) th += 2 * Math.PI; if (th > t1) continue;
    const u = U(th); const half = dth * .3;
    if (U(th - half) < .01 || U(th + half) > .99) continue;
    rows.forEach(([a, b]) => { if (topU(u) - .04 > b && Math.min(topU(U(th - half)), topU(U(th + half))) - .03 > b) { arch(th, a * H, b * H, dth * .6, holes); arch(th, a * H, b * H + .012, dth * .78, rims); } });
    if (topU(u) > .93) { const w = dth * .14; holes.push([P(th - w, .78 * H), P(th + w, .78 * H), P(th + w, .86 * H), P(th - w, .86 * H)]); }
  }
  // back wall arches (inside face), two rows near the top
  for (let k = 0; k < bays; k++) { const th = (k + .5) * dth; let t = th; while (t < t1) t += 2 * Math.PI; if (t > t0 + 2 * Math.PI) continue;
    const hb = .52 + .44 * ((t - t1) / (2 * Math.PI - (t1 - t0))) ** 2.2; [[.25, .42], [.49, .66], [.72, .86]].forEach(([a, b]) => { if (hb - .05 > b) arch(t, a * H, b * H, dth * .55, backHoles); }); }
  const cornices = [.23, .47, .71].map(h => { const p = []; for (let i = 0; i <= S; i++) { const u = i / S; if (tops[i][1] > h + .04) p.push(P(T(u), h * H)); else if (p.length) break; } return p; });
  // fit to box
  const all = [...body, ...back]; const xs = all.map(p => p[0]), ys = all.map(p => p[1]);
  const minx = Math.min(...xs), maxx = Math.max(...xs), maxy = Math.max(...ys), miny = Math.min(...ys);
  return { body, back, holes, rims, backHoles, cornices, bbox: [minx, miny, maxx, maxy] };
}
module.exports = build;
