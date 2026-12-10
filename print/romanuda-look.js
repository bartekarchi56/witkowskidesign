// Roma Nuda Osteria Moderna (Santa Úrsula, Tenerife): the owner asked for the Colosseum as the
// stamp, like their logo. Their wine red with travertine cream. Used by sales/romanuda.html.
//   ROMANUDA_LOOK.wine, ROMANUDA_LOOK.stone: the two cards, for UI.renderPass
//   ROMANUDA_LOOK.mark(colour): the Colosseum alone, as an SVG data URL
(function () {
  const svgUrl = s => 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(s);
  // The Colosseum seen from the front: full height on the left, the broken outer ring on the
  // right, three rows of arches and the top storey with its small windows.
  const arches = (y0, y1, from, to) => {
    let d = '';
    for (let x = from; x <= to; x += 10) d += `M${x} ${y1} V${y0 + 3.2} A3.2 3.2 0 0 1 ${x + 6.4} ${y0 + 3.2} V${y1} `;
    return d;
  };
  const windows = (y, from, to) => { let d = ''; for (let x = from; x <= to; x += 10) d += `M${x + 1.8} ${y} h2.8 v3.4 h-2.8 Z `; return d; };
  const MARK = `<path d="M8 78 H92"/>`
    + `<path d="M12 78 V18 H54 L58 25 H66 L69 33 H78 L81 41 H88 V78"/>`
    + `<path d="M12 59 H88 M12 42 H81 M12 27 H58"/>`
    + `<path d="${arches(62, 78, 15.8, 82)}"/>`
    + `<path d="${arches(45, 59, 15.8, 72)}"/>`
    + `<path d="${arches(30, 42, 15.8, 62)}"/>`
    + `<path d="${windows(21, 14, 44)}"/>`;
  const mark = (ink, size = 100) => svgUrl(`<svg xmlns="http://www.w3.org/2000/svg" width="${size}" height="${size}" viewBox="0 0 100 100"><g fill="none" stroke="${ink}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">${MARK}</g></svg>`);
  // For the small round stamp: the same outline with fewer, wider arches, so it still reads at 30 px.
  const wide = (y0, y1, from, to) => { let d = ''; for (let x = from; x <= to; x += 15) d += `M${x} ${y1} V${y0 + 4.5} A4.5 4.5 0 0 1 ${x + 9} ${y0 + 4.5} V${y1} `; return d; };
  const SMALL = `<path d="M12 78 V18 H54 L58 25 H66 L69 33 H78 L81 41 H88 V78 Z"/><path d="M12 59 H88 M12 42 H81 M12 27 H58"/>`
    + `<path d="${wide(62, 78, 18, 75)}"/><path d="${wide(45, 59, 18, 65)}"/><path d="${wide(30, 42, 18, 48)}"/>`;
  // The Colosseum in a round stamp: a filled disc, the monument drawn on it.
  const stamp = (disc, ink) => svgUrl(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><circle cx="50" cy="50" r="44" fill="${disc}"/><g transform="translate(18 20) scale(.64)" fill="none" stroke="${ink}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">${SMALL}</g></svg>`);
  // Behind the stamps: plain colour with a faint row of arches along the bottom, like a frieze.
  const strip = (bg, line) => svgUrl(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1020 450"><rect width="1020" height="450" fill="${bg}"/><g fill="none" stroke="${line}" stroke-width="3" opacity=".12">${Array.from({ length: 15 }, (_, i) => `<path d="M${i * 70 + 12} 450 V402 A23 23 0 0 1 ${i * 70 + 58} 402 V450"/>`).join('')}<path d="M0 372 H1020"/></g></svg>`);
  // The seal (the style Riccardo picked: a round rubber stamp with the Colosseum and postmark
  // lines), drawn here from scratch: ROMA along the top, NUDA along the bottom, worn ink.
  // id makes the filter and text-path ids unique when several seals sit in one page.
  // Drawn in its own units: x 0 to 100 left to right, h = height above the ground, same scale.
  // Left: the tall outer wall, four storeys, rounded at the top left corner, its top worn and
  // jagged up to the peak, then the ragged break down to the low middle. Right: the lower inner
  // ring, two storeys, a gentle hump that rounds off at the far end.
  // The real ruin seen from the north west: the outer wall still stands four storeys high on the left,
  // breaks off in steps, and the lower inner ring carries on to the right before the oval turns away.
  const PROFILE = [[0.6, 0], [-0.4, 16], [-0.6, 30], [0, 40], [1.5, 44], [4, 46.5], [8, 49], [13, 53], [18, 56.5], [22, 58.6],
    [26, 60], [29, 59.4], [32, 60.6], [36, 60], [39, 60.8], [41, 59], [42, 55.5], [44, 54.5], [45.5, 50], [47, 49], [48.5, 44],
    [50.5, 43], [52, 38.5], [53.5, 37.5], [55, 34.6], [57, 33.8], [60, 34.6], [64, 33.6], [68, 34.8], [72, 33.8], [77, 34.6],
    [82, 33.8], [87, 33.6], [91, 32], [94.5, 28.5], [97.5, 23], [99.4, 16], [100, 0]];
  const topAt = x => { for (let k = 1; k < PROFILE.length; k++) { const [x1, h1] = PROFILE[k], [x0, h0] = PROFILE[k - 1]; if (x <= x1 && x1 > x0) return h0 + (h1 - h0) * (x - x0) / (x1 - x0); } return 0; };
  // The oval seen from a little above: every storey bends like a smile (lower in the middle), and
  // the arches crowd and narrow towards both ends, where the wall turns away.
  const COLOSSEUM = (ink, bg, X = x => 54 + x * .92, Y = h => 128 - h * .92, sag = 7) => {
    const f = n => +n.toFixed(2);
    const dip = x => sag * (1 - ((x - 50) / 50) ** 2);
    const pt = (x, h) => `${f(X(x))} ${f(Y(h - dip(x)))}`;
    const base = [];
    for (let x = 100; x >= 0; x -= 4) base.push(pt(x, 0));
    // A crumbling top: small fixed notches between the outline points, deeper along the break.
    let seed = 7; const rnd = () => (seed = (seed * 9301 + 49297) % 233280) / 233280;
    const top = [];
    PROFILE.slice(1, -1).forEach(([x, h], k, a) => {
      top.push(pt(x, h));
      const n = a[k + 1]; if (!n || h < 20 || n[1] < 20) return;
      const steps = Math.floor(Math.hypot(n[0] - x, n[1] - h) / 1.3), deep = x > 40 && x < 56 ? 2.2 : 1;
      for (let i = 1; i < steps; i++) { const t = i / steps; top.push(pt(x + (n[0] - x) * t + (rnd() - .5) * .5, h + (n[1] - h) * t - rnd() * deep)); }
    });
    const body = 'M' + top.join(' L') + ' L' + base.join(' L') + ' Z';
    let holes = '', rims = '';
    // One row of arches between two heights, spaced as on a turning cylinder.
    const arches = (h0, h1, n, fill = .62) => {
      for (let k = 0; k < n; k++) {
        const a0 = Math.PI * k / n, a1 = Math.PI * (k + 1) / n, c0 = 50 - 50 * Math.cos(a0), c1 = 50 - 50 * Math.cos(a1);
        const m = (c0 + c1) / 2, w = (c1 - c0) * fill, xa = m - w / 2, xb = m + w / 2;
        if (w < 1.3 || Math.min(topAt(xa - .8), topAt(xb + .8)) < h1 + 2.2) continue;
        const d = dip(m), r = w / 2;
        const ya = Y(h0 - d), ys = Y(h1 - r - d), rx = Math.abs(X(xb) - X(xa)) / 2;
        holes += `M${f(X(xa))} ${f(ya)} V${f(ys)} A${f(rx)} ${f(rx * 1.05)} 0 0 1 ${f(X(xb))} ${f(ys)} V${f(ya)} Z `;
        const o = .9; rims += `M${f(X(xa) - o)} ${f(ya)} V${f(ys)} A${f(rx + o)} ${f((rx + o) * 1.05)} 0 0 1 ${f(X(xb) + o)} ${f(ys)} V${f(ya)} `;
      }
    };
    arches(-1, 13.8, 16, .7); arches(18.6, 29.4, 16, .66); arches(34.4, 42.4, 16, .6);
    // The top storey: small square windows.
    for (let k = 1; k < 16; k += 2) {
      const m = 50 - 50 * Math.cos(Math.PI * (k + .5) / 16), w = 2.2 * Math.sin(Math.PI * (k + .5) / 16) + .6;
      if (Math.min(topAt(m - 1.6), topAt(m + 1.6)) > 51.5) holes += `M${pt(m - w / 2, 52.4)} L${pt(m + w / 2, 52.4)} L${pt(m + w / 2, 48.2)} L${pt(m - w / 2, 48.2)} Z `;
    }
    // A thin gap in the paper colour around the building, so the postmark lines stop short of it.
    // Cornices between the storeys, bending with the oval: thin lines in the paper colour.
    let bands = '';
    [[15.6, 100], [31, 100], [45.2, 47]].forEach(([h, to]) => { const p = []; for (let x = 0; x <= to; x += 2) if (topAt(x) > h + 1.4) p.push(pt(x, h)); if (p.length > 1) bands += 'M' + p.join(' L') + ' '; });
    return `<path fill="none" stroke="${bg}" stroke-width="5" stroke-linejoin="round" d="${body}"/><path fill="${ink}" d="${body}"/><path fill="${bg}" d="${holes}"/>`
      + `<path fill="none" stroke="${bg}" stroke-width=".9" d="${bands}"/><path fill="none" stroke="${bg}" stroke-width=".45" d="${rims}"/>`;
  };
  const f2 = n => +n.toFixed(2);
  // Letters for ROMA and NUDA as outlines (Roboto Slab ExtraBold, SIL Open Font License), so the
  // seal looks the same on every phone whatever fonts it has. Size 100, baseline at y 0.
  const GLYPHS = {"R":{"w":69.1,"d":"M33.0 0L2.3 0L2.3-9.2L9.9-10.7L9.9-60.3L2.3-61.8L2.3-71.1L36.7-71.1Q45.0-71.1 51.0-68.5Q57.0-65.9 60.3-61.1Q63.5-56.2 63.5-49.5L63.5-49.5Q63.5-43.3 60.3-38.1L60.3-38.1Q57.2-33.3 52.1-30.3L52.1-30.3L60.3-10.7L66.7-9.2L66.7 0L47.8 0L37.8-26.9L25.5-27.0L25.5-10.7L33.0-9.2L33.0 0ZM25.5-59.1L25.5-39.0L36.6-39.0Q42.2-39.0 45.1-41.5Q48.0-43.9 48.0-48.6L48.0-48.6Q48.0-53.4 45.1-56.3Q42.2-59.1 36.7-59.1L36.7-59.1L25.5-59.1Z"},"O":{"w":72,"d":"M36.0 1.0L36.0 1.0Q28.7 1.0 22.7-1.7Q16.7-4.3 12.3-9.2Q7.9-14.1 5.5-20.7Q3.1-27.2 3.1-35.0L3.1-35.0L3.1-36.1Q3.1-43.8 5.5-50.4Q7.9-56.9 12.2-61.8Q16.6-66.7 22.6-69.4Q28.7-72.1 35.9-72.1L35.9-72.1Q43.2-72.1 49.2-69.4Q55.3-66.7 59.8-61.8Q64.3-56.9 66.7-50.4Q69.1-43.8 69.1-36.1L69.1-36.1L69.1-35.0Q69.1-27.2 66.7-20.7Q64.3-14.1 59.8-9.2Q55.3-4.3 49.3-1.7Q43.2 1.0 36.0 1.0ZM36.0-10.9L36.0-10.9Q41.7-10.9 45.6-14.0Q49.6-17.0 51.6-22.4Q53.6-27.8 53.6-35.0L53.6-35.0L53.6-36.2Q53.6-43.3 51.5-48.7Q49.5-54.1 45.6-57.1Q41.7-60.1 35.9-60.1L35.9-60.1Q30.1-60.1 26.3-57.1Q22.5-54.1 20.6-48.8Q18.8-43.4 18.8-36.2L18.8-36.2L18.8-35.0Q18.8-27.8 20.6-22.4Q22.5-16.9 26.3-13.9Q30.2-10.9 36.0-10.9Z"},"M":{"w":102.1,"d":"M32.8 0L2.1 0L2.1-9.2L9.6-10.7L9.6-60.3L2.1-61.8L2.1-71.1L33.2-71.1L51.5-22.9L51.8-22.9L69.6-71.1L100.4-71.1L100.4-61.8L92.9-60.3L92.9-10.7L100.4-9.2L100.4 0L69.8 0L69.8-9.2L77.6-10.7L77.6-22.3L77.9-55.0L77.6-55.1L56.9-0.5L44.9-0.5L23.8-54.5L23.4-54.5L24.5-24.2L24.5-10.7L32.8-9.2L32.8 0Z"},"A":{"w":73.5,"d":"M27.0 0L1.6 0L1.6-9.2L6.6-10.0L28.6-71.1L45.0-71.1L66.9-10.0L71.9-9.2L71.9 0L46.6 0L46.6-9.2L51.4-10.1L48.7-18.9L24.8-18.9L22.2-10.1L27.0-9.2L27.0 0ZM35.8-53.0L28.3-30.1L45.2-30.1L37.6-53.2L36.9-55.5L36.6-55.5L35.8-53.0Z"},"N":{"w":78.5,"d":"M33.0 0L2.3 0L2.3-9.2L9.8-10.7L9.8-60.3L2.3-61.8L2.3-71.1L25.7-71.1L55.5-23.6L55.8-23.6L55.8-60.3L46.5-61.8L46.5-71.1L77.1-71.1L77.1-61.8L69.7-60.3L69.7 0L54.4 0L24.0-46.8L23.7-46.8L23.7-10.7L33.0-9.2L33.0 0Z"},"U":{"w":76.4,"d":"M38.2 1.0L38.2 1.0Q29.4 1.0 22.8-1.9Q16.2-4.8 12.5-10.5Q8.9-16.1 8.9-24.2L8.9-24.2L8.9-60.3L1.5-61.8L1.5-71.1L32.0-71.1L32.0-61.8L24.6-60.3L24.6-24.2Q24.6-19.7 26.2-16.7Q27.8-13.8 30.8-12.3Q33.9-10.8 38.1-10.8L38.1-10.8Q42.5-10.8 45.6-12.3Q48.7-13.8 50.3-16.7Q51.9-19.7 51.9-24.2L51.9-24.2L51.9-60.3L44.4-61.8L44.4-71.1L75-71.1L75-61.8L67.5-60.3L67.5-24.2Q67.5-16.2 63.8-10.5Q60.1-4.9 53.5-1.9Q47.0 1.0 38.2 1.0Z"},"D":{"w":70.7,"d":"M34.7 0L2.3 0L2.3-9.2L9.9-10.9L9.9-60.1L2.3-61.8L2.3-71.1L34.6-71.1Q44.1-71.1 51.5-66.6Q58.8-62.2 62.9-54.3Q67.1-46.4 67.1-36.1L67.1-36.1L67.1-34.9Q67.1-24.7 63.0-16.8Q58.9-8.9 51.6-4.5Q44.2 0 34.7 0L34.7 0ZM25.5-59.2L25.5-11.9L33.8-11.9Q39.6-11.9 43.4-14.8Q47.3-17.7 49.3-22.9Q51.4-28.1 51.4-34.9L51.4-34.9L51.4-36.2Q51.4-43.0 49.3-48.2Q47.3-53.4 43.4-56.3Q39.6-59.2 33.8-59.2L33.8-59.2L25.5-59.2Z"}};
  // A word along the circle. top: reads over the top, letters pointing out. Else along the bottom,
  // letters pointing in. Returns the paths and the half angle the word covers (for the ring gaps).
  const word = (text, ink, top, r, cap = 24, squeeze = .74, track = 16) => {
    const s = cap / 71, widths = [...text].map(ch => (GLYPHS[ch].w + track) * s * squeeze), total = widths.reduce((a, b) => a + b, 0) - track * s * squeeze;
    let pos = 0, out = '';
    [...text].forEach((ch, k) => {
      const mid = pos + (GLYPHS[ch].w * s * squeeze) / 2 - total / 2, a = top ? -Math.PI / 2 + mid / r : Math.PI / 2 - mid / r;
      const x = 100 + r * Math.cos(a), y = 100 + r * Math.sin(a), rot = (a * 180 / Math.PI) + (top ? 90 : -90);
      out += `<path fill="${ink}" transform="translate(${f2(x)} ${f2(y)}) rotate(${f2(rot)}) scale(${f2(s * squeeze)} ${f2(s)}) translate(${-GLYPHS[ch].w / 2} 0)" d="${GLYPHS[ch].d}"/>`;
      pos += widths[k];
    });
    return { svg: out, half: total / 2 / r };
  };
  const arc = (r, a0, a1) => `M${f2(100 + r * Math.cos(a0))} ${f2(100 + r * Math.sin(a0))} A${r} ${r} 0 0 1 ${f2(100 + r * Math.cos(a1))} ${f2(100 + r * Math.sin(a1))}`;
  // The seal: thick outer ring broken by ROMA (top) and NUDA (bottom), a thin ring inside, postmark
  // lines behind the Colosseum, and worn ink over all of it.
  const sealSvg = (ink, bg, id = 'a', size = 200) => {
    const s0 = id => `<defs><filter id="w${id}" x="0" y="0" width="200" height="200" filterUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency=".3 .8" numOctaves="2" seed="11"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -14 9.2"/><feComposite in="SourceGraphic" operator="in"/></filter>`;
    // Both rings break around the words; the words sit across them, as on a real postmark.
    const roma = word('ROMA', ink, true, 73.5, 25.5), nuda = word('NUDA', ink, false, 99, 25.5), P = Math.PI;
    const ring = (r, w) => { const g = 9 / r, t = roma.half + g, u = nuda.half * 1.1 + g;
      return `<path fill="none" stroke="${ink}" stroke-width="${w}" stroke-linecap="round" d="${arc(r, -P / 2 + t, P / 2 - u)} ${arc(r, P / 2 + u, 1.5 * P - t)}"/>`; };
    // Postmark lines: an easy S from upper left to lower right, behind the building, stopping short of the ring.
    const wave = d => `<path d="M20 ${f2(53 + d)} C78 ${f2(50 + d)} 112 ${f2(88 + d)} 182 ${f2(84 + d)}"/>`;
    return `<svg xmlns="http://www.w3.org/2000/svg" width="${size}" height="${size}" viewBox="0 0 200 200">`
    + s0(id)
    + `<filter id="b${id}" x="0" y="0" width="200" height="200" filterUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency=".11" numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -40 27.5"/><feComposite in="SourceGraphic" operator="in"/></filter>`
    + `<clipPath id="c${id}"><circle cx="100" cy="100" r="76"/></clipPath></defs>`
    + `<g filter="url(#w${id})">`
    + ring(95, 4.6) + ring(83, 2.2)
    + roma.svg + nuda.svg
    + `<g clip-path="url(#c${id})" fill="none" stroke="${ink}" stroke-width="1.5">${[0, 7, 14, 21, 28, 35].map(wave).join('')}</g>`
    + `<g filter="url(#b${id})">` + COLOSSEUM(ink, bg, x => 36 + x * 1.27, h => 142 - h * 1.23, 4) + `</g>`
    + `</g></svg>`;
  };
  const seal = (ink, bg, size) => svgUrl(sealSvg(ink, bg, 's', size));
  // The seal as the stamp in each box: on a filled disc.
  const sealStamp = (disc, ink) => svgUrl(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><circle cx="100" cy="100" r="98" fill="${disc}"/><g transform="translate(14 14) scale(.86)">${sealSvg(ink, disc, 'p').replace(/^<svg[^>]*>/, '').replace(/<\/svg>$/, '')}</g></svg>`);
  const BASE = { id: 'romanuda', business: 'Roma Nuda', tagline: 'OSTERIA MODERNA', title: 'Carta fedeltà', reward: 'un omaggio', titleEn: 'Loyalty card', rewardEn: 'a treat on us', stampsNeeded: 10, lang: 'it', font: 'serif' };
  window.ROMANUDA_LOOK = {
    mark, seal,
    wine: { ...BASE, color: '#6B1E2B', ink: '#F1E6D2', strip: '#5A1823', stripImage: strip('#5A1823', '#F1E6D2'), stampImage: sealStamp('#F1E6D2', '#6B1E2B') },
    stone: { ...BASE, color: '#F1E6D2', ink: '#6B1E2B', strip: '#E8DAC2', stripImage: strip('#E8DAC2', '#6B1E2B'), stampImage: sealStamp('#6B1E2B', '#F1E6D2') }
  };
})();
