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
  const BASE = { id: 'romanuda', business: 'Roma Nuda', tagline: 'OSTERIA MODERNA', title: 'Carta fedeltà', reward: 'un omaggio', titleEn: 'Loyalty card', rewardEn: 'a treat on us', stampsNeeded: 10, lang: 'it', font: 'serif' };
  window.ROMANUDA_LOOK = {
    mark,
    wine: { ...BASE, color: '#6B1E2B', ink: '#F1E6D2', strip: '#5A1823', stripImage: strip('#5A1823', '#F1E6D2'), stampImage: stamp('#F1E6D2', '#6B1E2B') },
    stone: { ...BASE, color: '#F1E6D2', ink: '#6B1E2B', strip: '#E8DAC2', stripImage: strip('#E8DAC2', '#6B1E2B'), stampImage: stamp('#6B1E2B', '#F1E6D2') }
  };
})();
