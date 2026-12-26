/*
 * Timbro icons: two-tone line icons. Ink lines in the text colour, one accent part
 * in Timbro blue, with a small gap where the two meet. 24 × 24, 1.8 stroke, butt ends.
 *   TICON(name)        → the <svg>
 *   TICON.tile(name)   → the icon on a soft raised tile (lists, empty states)
 * Accent colour: CSS variable --ac on any parent (default var(--pop)).
 */
(function () {
  const A = d => `<path class="ac" d="${d}"/>`;          // accent path
  const AC = (cx, cy, r, fill) => `<circle class="ac${fill ? ' fill' : ''}" cx="${cx}" cy="${cy}" r="${r}"/>`;
  const P = d => `<path d="${d}"/>`;
  const I = {
    // tabs
    today: P('M6 20.5v-5M11 20.5v-3M16 20.5v-6.5M21 20.5V12') + A('M3 11.5 8 7l3.5 3L18 4') + A('M14.5 3.5H18.5V7.5'),
    people: '<circle cx="9" cy="8" r="3.6"/>' + P('M2.8 20.5c.7-3.7 3.1-5.8 6.2-5.8s5.5 2.1 6.2 5.8') + A('M15.6 4.6a3.6 3.6 0 0 1 0 6.8') + A('M18.2 14.8c1.8.8 2.8 2.6 3.1 5.7'),
    till: A('M3.5 8.5V3.5h5M15.5 3.5h5v5M20.5 15.5v5h-5M8.5 20.5h-5v-5') + '<rect x="8" y="8" width="8" height="8" rx="1.6"/>' + P('M12 11v2'),
    card: '<rect x="2.8" y="5" width="18.4" height="14" rx="3"/>' + AC(8, 12, 1.5, 1) + AC(12, 12, 1.5, 1) + '<circle cx="16" cy="12" r="1.4"/>',
    more: P('M4 7h10M4 12h16M4 17h16') + AC(19, 7, 1.8),
    // rows
    news: P('M20 12.5V5.5a1.5 1.5 0 0 0-1.5-1.5h-13A1.5 1.5 0 0 0 4 5.5v9A1.5 1.5 0 0 0 5.5 16H8v4l4.5-4H15') + AC(8.5, 10, 1, 1) + AC(12, 10, 1, 1) + AC(15.5, 10, 1, 1) + A('M18 15.5v5M15.5 18h5'),
    auto: P('M6.5 16.5v-5a5.5 5.5 0 0 1 11 0v5l1.5 2H5z') + A('M10 21.5h4') + A('M3.2 8.2A9.5 9.5 0 0 1 5.6 4M20.8 8.2A9.5 9.5 0 0 0 18.4 4'),
    close: P('M12 3.5a8.5 8.5 0 1 1-8.5 8.5') + A('M3.8 9.4A8.5 8.5 0 0 1 9.4 3.8') + A('M8.5 12.2l2.4 2.3 4.6-4.8'),
    ready: A('M12 2.8l2.3 1.4 2.6.2.7 2.5 1.6 2.1-1.6 2.1-.7 2.5-2.6.2L12 15.2l-2.3-1.4-2.6-.2-.7-2.5L4.8 9l1.6-2.1.7-2.5 2.6-.2z') + P('M12 6.6l.9 2 2 .9-2 .9-.9 2-.9-2-2-.9 2-.9z') + P('M8.6 15l-1.6 6.3 2.6-1.3 1.6 2.2M15.4 15l1.6 6.3-2.6-1.3-1.6 2.2'),
    remind: P('M12 7.6A4.4 4.4 0 0 0 4.3 10.4c0 5.3 7.7 10.1 7.7 10.1') + A('M12 7.6a4.4 4.4 0 0 1 7.7 2.8c0 5.3-7.7 10.1-7.7 10.1'),
    birthday: P('M3.5 20.5h17M5.5 20.5v-7.5h13v7.5') + P('M5.5 16.4c1.5 1 2.8 1 4.3 0s2.8-1 4.4 0 2.8 1 4.3 0') + A('M9 13V9.5M15 13V9.5') + AC(9, 6.6, 1, 1) + AC(15, 6.6, 1, 1),
    friend: '<circle cx="9" cy="8" r="3.6"/>' + P('M2.8 20.5c.7-3.7 3.1-5.8 6.2-5.8s5.5 2.1 6.2 5.8') + A('M19 7.5v6M16 10.5h6'),
    sliders: P('M3.5 7h9M18.5 7h2M3.5 17h2M11.5 17h9') + AC(15.5, 7, 2.3) + AC(8.5, 17, 2.3),
    plan: '<rect x="2.8" y="5" width="18.4" height="14" rx="2.6"/>' + A('M2.8 10h18.4') + P('M6.5 15h4.5'),
    phones: '<rect x="4.5" y="3" width="10.5" height="18" rx="2.6"/>' + P('M8.6 17.8h2.3') + A('M18.3 9a4.2 4.2 0 0 1 0 6M20.8 6.6a7.6 7.6 0 0 1 0 10.8'),
    gift: '<rect x="4.2" y="11" width="15.6" height="9.5" rx="1.2"/>' + P('M3 7.8h18V11H3z') + A('M12 7.8v12.7') + A('M12 7.8C10.6 4.9 7.2 4.4 7.2 6.3c0 1.3 2.2 1.5 4.8 1.5s4.8-.2 4.8-1.5c0-1.9-3.4-1.4-4.8 1.5'),
    theme: P('M19.5 14.6A8 8 0 1 1 9.4 4.5a6.4 6.4 0 0 0 10.1 10.1z') + A('M16.5 3.5v3M15 5h3'),
    lang: '<circle cx="12" cy="12" r="8.7"/>' + A('M3.6 12h16.8') + A('M12 3.3c2.4 2.5 3.6 5.4 3.6 8.7s-1.2 6.2-3.6 8.7') + P('M12 3.3C9.6 5.8 8.4 8.7 8.4 12s1.2 6.2 3.6 8.7'),
    install: P('M4 14.5v4.5A1.5 1.5 0 0 0 5.5 20.5h13A1.5 1.5 0 0 0 20 19v-4.5') + A('M12 3.5v11M7.6 10.4 12 14.8l4.4-4.4'),
    dash: '<rect x="2.8" y="4" width="18.4" height="12.5" rx="2"/>' + P('M8.5 20.5h7M12 16.5v4') + A('M6.5 12.8l3.4-3.3 2.6 2.1 4.6-4.6'),
    tour: '<circle cx="12" cy="12" r="8.7"/>' + A('M15.6 8.4l-2 5.2-5.2 2 2-5.2z'),
    help: P('M12 3.5a8.5 8.5 0 0 0-7.4 12.7l-1.1 4.3 4.3-1.1A8.5 8.5 0 1 0 12 3.5z') + A('M9.6 9.7a2.4 2.4 0 1 1 3.3 2.2c-.6.3-.9.8-.9 1.4v.5') + AC(12, 16.3, 1, 1),
    logout: P('M13.5 3.5H6A1.5 1.5 0 0 0 4.5 5v14A1.5 1.5 0 0 0 6 20.5h7.5') + A('M10 12h10.5M16.8 8.3l3.7 3.7-3.7 3.7'),
    design: P('M12 3.5a8.5 8.5 0 1 0 0 17c1.1 0 1.8-.8 1.8-1.7 0-1.4-1.2-1.6-1.2-2.8 0-1 .8-1.7 1.9-1.7h2.4a3.8 3.8 0 0 0 3.8-3.8c0-4-3.9-7-8.7-7z') + AC(7.8, 11, 1.2, 1) + AC(10.6, 7.4, 1.2, 1) + AC(15, 7.6, 1.2, 1),
    qr: A('M3.5 8V3.5H8M16 3.5h4.5V8M20.5 16v4.5H16M8 20.5H3.5V16') + '<rect x="7.5" y="7.5" width="3.5" height="3.5" rx=".6"/><rect x="13" y="7.5" width="3.5" height="3.5" rx=".6"/><rect x="7.5" y="13" width="3.5" height="3.5" rx=".6"/>' + P('M13 13h1.5v1.5M16.5 13v3.5H15'),
    poster: '<rect x="5" y="2.8" width="14" height="18.4" rx="1.6"/>' + P('M8.5 7h7') + A('M9.5 11h5v5h-5z'),
    link: A('M10.2 13.8a4 4 0 0 0 5.7 0l3.3-3.3a4 4 0 0 0-5.7-5.7l-1.3 1.3') + P('M13.8 10.2a4 4 0 0 0-5.7 0l-3.3 3.3a4 4 0 0 0 5.7 5.7l1.3-1.3'),
    trash: P('M4 6.5h16M9.5 6.5V4h5v2.5M6.2 6.5l1 13.5h9.6l1-13.5') + A('M10.2 10.5v6M13.8 10.5v6'),
    near: P('M12 21s-6.5-6.1-6.5-11a6.5 6.5 0 0 1 13 0c0 4.9-6.5 11-6.5 11z') + AC(12, 10, 2.3, true),
    double: '<circle cx="8.5" cy="12" r="5"/>' + A('M15.5 7a5 5 0 1 1 0 10'),
    review: A('M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8-4.3-4.1 5.9-.9z'),
    eye: P('M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z') + AC(12, 12, 3)
  };
  const svg = (name, extra = '') => `<svg class="ti${extra ? ' ' + extra : ''}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="butt" stroke-linejoin="round" aria-hidden="true">${I[name] || ''}</svg>`;
  svg.tile = (name, cls = '') => `<span class="tile${cls ? ' ' + cls : ''}" aria-hidden="true">${svg(name)}</span>`;
  svg.names = Object.keys(I);
  window.TICON = svg;
})();
