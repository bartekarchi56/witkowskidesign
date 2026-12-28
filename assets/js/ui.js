/* Shared UI helpers: icons, the pass (loyalty card), QR codes, toasts. */
(function () {
  const ROOT = new URL('../../', document.currentScript.src);
  const t = (k, v) => window.I18N ? I18N.t(k, v) : k;

  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  // Line icons, 24×24, drawn in the current text colour.
  const PATHS = {
    cup: 'M4 9h12v4.5A5.5 5.5 0 0 1 10.5 19h-1A5.5 5.5 0 0 1 4 13.5zM16 10.5h1.5a2.5 2.5 0 0 1 0 5H16M8 3.5c-.8 1 .8 2 0 3M12 3.5c-.8 1 .8 2 0 3',
    cake: 'M4 20h16M5 20v-7h14v7M5 16c2.3 0 2.3-1.6 4.7-1.6S12 16 14.3 16s2.4-1.6 4.7-1.6M12 13V9.5M12 7.2v-.4',
    glass: 'M5 4h14l-7 8.5zM12 12.5V20M8 20h8M7.5 7h9',
    cone: 'M7 10a5 5 0 0 1 10 0M6.5 10h11L12 21z',
    pizza: 'M12 21 3.5 6.5c5.5-3 11.5-3 17 0zM5.6 9.8c4.2-1.8 8.6-1.8 12.8 0M9 12.5v.01M14 13v.01M11.5 16.5v.01',
    scissors: 'M8.5 8.5 20 19M8.5 15.5 20 5M6 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM6 21a3 3 0 1 0 0-6 3 3 0 0 0 0 6z',
    leaf: 'M5 19C5 10.5 10.5 5 19.5 4.5 19.5 13.5 14 19 5 19zM5 19l7.5-7.5',
    heart: 'M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.2a4.3 4.3 0 0 1 7.5 2.6C19.5 15.4 12 20 12 20z',
    star: 'M12 3.5l2.6 5.6 6.1.6-4.6 4.1 1.3 6-5.4-3.1-5.4 3.1 1.3-6-4.6-4.1 6.1-.6z',
    spark: 'M12 3.5Q13.3 10.7 20.5 12Q13.3 13.3 12 20.5Q10.7 13.3 3.5 12Q10.7 10.7 12 3.5z'
  };
  const icon = (name, extra = '') => PATHS[name]
    ? `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" ${extra}><path d="${PATHS[name]}"/></svg>`
    : `<span aria-hidden="true">${esc(name)}</span>`;

  // Black or white text, whichever reads better on the card colour.
  function textOn(hex) {
    const n = parseInt(String(hex).slice(1), 16);
    const [r, g, b] = [n >> 16, (n >> 8) & 255, n & 255].map(v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; });
    return 0.2126 * r + 0.7152 * g + 0.0722 * b > 0.4 ? '#0B0B0C' : '#FFFFFF';
  }

  function qr(text) { const q = qrcode(0, 'M'); q.addData(text); q.make(); return q; }
  const qrMade = new Map();   // drawing a code is slow: each one is drawn once
  const qrSvg = text => { if (!qrMade.has(text)) qrMade.set(text, qr(text).createSvgTag({ cellSize: 4, margin: 0, scalable: true })); return qrMade.get(text); };

  function qrCanvas(text, px, margin = 4) {
    const q = qr(text);
    const n = q.getModuleCount(), cell = Math.max(1, Math.floor(px / (n + margin * 2)));
    const size = cell * (n + margin * 2);
    const cv = document.createElement('canvas');
    cv.width = cv.height = size;
    const ctx = cv.getContext('2d');
    ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, size, size);
    ctx.fillStyle = '#000';
    for (let r = 0; r < n; r++) for (let c = 0; c < n; c++)
      if (q.isDark(r, c)) ctx.fillRect((c + margin) * cell, (r + margin) * cell, cell, cell);
    return cv;
  }

  // Each stamp lands at a slightly different angle, like a real rubber stamp.
  const ANGLES = [-8, 5, -3, 9, -6, 3, -10, 7, -2, 6, -7, 4, -4, 8, -9, 2, -5, 10, -1, 5];
  // Where a stamp lands in its box (% of the box), for cards with their own empty box: like a hand stamp.
  const JITTER = [[-9, -6], [7, 5], [-4, 9], [10, -7], [-8, 4], [5, -9], [-6, -8], [9, 7], [3, -5], [-10, 6], [8, 2], [-3, -10], [6, 9], [-7, -3], [4, 8], [-5, 5], [9, -4], [-9, -9], [2, 10], [7, -8]];

  // A card's look, with defaults for cards made before styles existed.
  function lookOf(card) {
    return {
      shape: card.shape || 'dot',
      mark: card.mark || (card.icon === 'dot' ? 'none' : 'icon'),
      markText: (card.markText || (card.business || '?').trim()[0] || '?').slice(0, 2),
      empty: card.empty || 'soft',
      font: card.font || 'sans',
      strip: card.strip || '',
      stamp: window.STAMPS ? STAMPS.stampOf(card) : ''
    };
  }
  // The picture a stamp prints: the café's own artwork, else one of the standard stamps in its ink.
  const stampArt = (card, look = lookOf(card)) => card.stampImage || (look.stamp ? STAMPS.dataUrl(look.stamp, card.ink || '#2B32FF') : '');
  // An empty box: the stamp's own empty drawing (the dot's circle), else a faint print of the stamp.
  // noTurn: stamps stay straight (no tilt).
  // noShift: stamps only turn a little and stay centred on their box; the 5th stamp moves a little left.
  const SHIFT = (card, i) => !card.noShift ? JITTER[i] : (i === 4 ? [-3, 0] : [0, 0]);
  // A card can bring its own picture for empty boxes (emptyImage), e.g. plain white circles on a photo.
  const stampEmpty = (card, look = lookOf(card)) => card.emptyImage ? { src: card.emptyImage, cls: 'st-own' } : !card.stampImage && look.stamp && STAMPS.hasEmpty(look.stamp)
    ? { src: STAMPS.dataUrl(look.stamp, card.ink || '#2B32FF', true), cls: 'st-empty' }
    : { src: stampArt(card, look), cls: 'st-ghost' };

  // Which Wallet to draw: the phone's own, unless a page switch says otherwise.
  let platform = /android/i.test(navigator.userAgent) ? 'google' : 'apple';
  const SAMPLE_CODE = 'K7M2QX';

  /**
   * Draws the card the way Apple Wallet (opts.platform 'apple') or Google
   * Wallet ('google') shows it.
   * card: {business,title,reward,stampsNeeded,color,ink,icon,logo}; hideCount: no "3/10" field (the dots say it);
   *   hideFields: no reward or card name on the front (only the logo, the count and the stamps)
   *   hideReward: no reward on the front, only the customer's name (the reward is on the back)
   * customer (optional): {id,name,stamps}
   * opts.stamps: stamps to show when there is no customer
   * opts.pop: index of a stamp to animate in
   * opts.compact: no QR code (used on the stamper, where staff already scanned it)
   * opts.steady: the card keeps its height when it fills up ("reward ready" takes the place of the code's text); see livePass
   */
  // Two colour versions (design.alt, e.g. wine red or travertine). versions(card): [] or the two
  // looks with their names; withLook(card, 1): the card in its second version.
  // canChoose(card): customers pick their colour (Pro and above; on Start the owner picks one).
  const versions = card => card && card.alt && typeof card.alt === 'object' ? [withLook(card, 0), withLook(card, 1)] : [];
  function withLook(card, look) {
    if (!card || !card.alt || typeof card.alt !== 'object') return card;
    const { alt, ...rest } = card;
    if (look !== 1) return { ...rest, look: 0 };
    const out = { ...rest, look: 1 };
    for (const k of Object.keys(alt)) { if (alt[k] === null) delete out[k]; else out[k] = alt[k]; }
    return out;
  }
  const canChoose = card => versions(card).length === 2 && card.plan && card.plan !== 'start';

  function renderPass(card, customer, opts = {}) {
    const kind = opts.platform || platform;
    const need = Math.max(1, Math.min(20, +card.stampsNeeded || 10));
    const have = Math.min(need, customer ? customer.stamps : (opts.stamps || 0));
    const full = have >= need;
    const cols = Math.ceil(need / Math.ceil(need / 5));
    const look = lookOf(card);
    const art = stampArt(card, look), off = art ? stampEmpty(card, look) : null;
    const markHtml = look.mark === 'icon' ? icon(card.icon) : look.mark === 'text' ? `<b>${esc(look.markText)}</b>` : '';
    let dots = '';
    for (let i = 0; i < need; i++) {
      const on = i < have;
      // Empty boxes show a faint print of the same stamp, waiting to be inked.
      dots += art && card.emptyImage
        ? `<span class="wp-dot s-art s-box${on ? ' on' : ''}${opts.pop === i ? ' pop' : ''}"><img src="${esc(card.emptyImage)}" alt="" class="st-own">${on ? `<img src="${esc(art)}" alt="" class="st-in" style="transform:translate(${SHIFT(card, i)[0]}%,${SHIFT(card, i)[1]}%) rotate(${card.noTurn ? 0 : ANGLES[i] * 3}deg)">` : ''}</span>`
        : art
        ? `<span class="wp-dot s-art${on ? ' on' : ''}${opts.pop === i ? ' pop' : ''}" style="--r:${ANGLES[i]}deg"><img src="${esc(on ? art : off.src)}" alt=""${on ? '' : ` class="${off.cls}"`}></span>`
        : `<span class="wp-dot s-${look.shape} e-${look.empty}${on ? ' on' : ''}${opts.pop === i ? ' pop' : ''}" style="--r:${ANGLES[i]}deg">${on ? markHtml : ''}</span>`;
    }
    const bg = card.color || '#FFFFFF';
    // Tourists browsing in English see the English text when the café wrote one.
    const en = window.I18N && I18N.lang === 'en';
    const title = (en && card.titleEn) || card.title;
    const reward = (en && card.rewardEn) || card.reward;
    const code = customer ? customer.id : SAMPLE_CODE;
    const steady = opts.steady && !opts.compact;
    const ready = steady ? `<div class="wp-ready${full ? '' : ' off'}" style="background:${esc(look.strip || card.ink || '#2B32FF')};color:${textOn(look.strip || card.ink || '#2B32FF')}">${t('pass.ready')}</div>` : full ? `<div class="wp-ready">${t('pass.ready')}</div>` : '';
    const codeBox = opts.compact ? '' : `<div class="wp-code"><div class="qr" aria-hidden="true">${qrSvg(code)}</div><small>${esc(code)}</small>${steady && kind === 'google' ? ready : ''}</div>`;
    const field = (label, value, cls = '') => `<div class="${cls}"><span class="wp-label">${esc(label)}</span><span class="wp-val">${esc(value)}</span></div>`;
    const strip = `<div class="wp-strip" style="--cols:${cols}${card.stripImage ? `;background-image:url('${esc(card.stripImage)}')` : ''}" aria-hidden="true">${dots}</div>`;
    const style = `--c:${esc(bg)};--t:${textOn(bg)};--s:${esc(card.ink || '#2B32FF')};--sb:${esc(look.strip || bg)}`;
    const fontCls = ` f-${look.font}${steady ? ' steady' : ''}${steady && full ? ' full' : ''}`;
    const aria = esc(t('pass.aria', { title, have, need }));

    if (kind === 'google') {
      // Google shows the logo in a small circle: a wide wordmark gets lost there, so a card can give a round mark (iconLogo).
      const mark = card.iconLogo || card.logo;
      const logo = mark ? `<img src="${esc(mark)}" alt=""${card.iconLogo ? ' class="wp-gmark"' : ''}>` : art ? `<img class="wp-gstamp" src="${esc(art)}" alt="">` : icon('star');
      return `
      <div class="pass google${fontCls}" style="${style}" role="group" aria-label="${aria}">
        <div class="wp-head"><span class="wp-glogo"${steady && look.strip && !mark ? ` style="background:${esc(look.strip)}"` : ''}>${logo}</span><span class="wp-name">${esc(card.business)}</span></div>
        ${card.hideFields ? '' : `<div class="wp-title">${esc(title)}</div>`}
        <div class="wp-fields">${card.hideCount ? '' : field(t('pass.stamps'), `${have}/${need}`)}${card.hideFields || card.hideReward ? '' : field(t('pass.reward'), reward)}</div>
        ${steady ? '' : ready}
        ${codeBox}
        ${strip}
      </div>`;
    }
    const logo = card.logo
      ? `<img src="${esc(card.logo)}" alt="${esc(card.business)}">`
      : `<span class="wp-word"><span class="wp-name">${esc(card.business)}</span>${card.tagline ? `<small>${esc(card.tagline)}</small>` : ''}</span>`;
    return `
      <div class="pass apple${fontCls}${opts.compact ? ' compact' : ''}" style="${style}" role="group" aria-label="${aria}">
        <div class="wp-head"><div class="wp-logo">${logo}</div>${card.hideCount ? '' : field(t('pass.stamps'), `${have}/${need}`, 'wp-hf')}</div>
        ${strip}
        ${card.hideFields ? '' : `<div class="wp-fields">${card.hideReward ? '' : field(t('pass.reward'), reward)}${field(customer ? t('pass.member') : t('pass.card'), customer ? customer.name : title)}</div>`}
        ${ready}
        ${codeBox}
        ${opts.compact ? '' : `<div class="wp-tap">${t('pass.tap')}</div>`}
      </div>`;
  }

  // A card people tap: draws it once, then changes only what is different (the new stamp, the count, "reward ready").
  // Nothing else is redrawn, so quick taps stay smooth and every stamp finishes its own animation.
  function livePass(el, card, opts = {}) {
    const box = document.createElement('template');
    box.innerHTML = renderPass(card, null, { ...opts, steady: true }).trim();
    const next = box.content.firstElementChild, now = el.firstElementChild;
    if (!now || el.children.length !== 1) el.replaceChildren(next); else sync(now, next);
  }
  function sync(a, b) {
    if (a.isEqualNode(b)) return;
    const dot = a.classList.contains('wp-dot') && b.classList.contains('wp-dot');
    if (dot && a.innerHTML === b.innerHTML && a.classList.contains('on') === b.classList.contains('on')) return;
    if (dot || a.tagName !== b.tagName || a.children.length !== b.children.length || a.tagName === 'svg') { a.replaceWith(b); return; }
    for (const n of new Set([...a.getAttributeNames(), ...b.getAttributeNames()])) if (a.getAttribute(n) !== b.getAttribute(n)) b.hasAttribute(n) ? a.setAttribute(n, b.getAttribute(n)) : a.removeAttribute(n);
    if (!a.children.length) { if (a.textContent !== b.textContent) a.textContent = b.textContent; return; }
    const kids = [...b.children]; [...a.children].forEach((x, i) => sync(x, kids[i]));
  }

  // Renders an iPhone / Android switch into `el`; calls onChange after a switch.
  function platformSwitch(el, onChange) {
    const draw = () => {
      el.className = 'platform';
      el.setAttribute('role', 'group');
      el.setAttribute('aria-label', 'Wallet');
      el.innerHTML = [['apple', 'iPhone'], ['google', 'Android']].map(([k, l]) =>
        `<button type="button" data-p="${k}" aria-pressed="${k === platform}">${l}</button>`).join('');
    };
    el.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      platform = b.dataset.p;
      document.querySelectorAll('.platform').forEach(x => x.querySelectorAll('button').forEach(y => y.setAttribute('aria-pressed', String(y.dataset.p === platform))));
      onChange && onChange(platform);
    });
    draw();
  }

  let toastEl, toastTimer;
  function toast(msg) {
    if (!toastEl) {
      toastEl = document.createElement('div');
      toastEl.className = 'toast';
      toastEl.setAttribute('role', 'status');
      document.body.appendChild(toastEl);
    }
    toastEl.textContent = msg;
    toastEl.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.remove('show'), 2400);
  }

  async function copy(text) {
    // The fallback runs first, inside the tap: the iPhone app's web view drops the clipboard
    // permission once the click handler has returned, and it needs a real selection range.
    const ta = document.createElement('textarea');
    ta.value = text; ta.setAttribute('readonly', '');
    ta.style.cssText = 'position:fixed;top:0;left:0;opacity:0;font-size:16px';
    document.body.appendChild(ta); ta.focus(); ta.select(); ta.setSelectionRange(0, text.length);
    let ok = false;
    try { ok = document.execCommand('copy'); } catch (e) {}
    ta.remove();
    if (!ok) { try { await navigator.clipboard.writeText(text); } catch (e) { prompt('', text); return; } }
    toast(t('copied'));
  }

  // Links that work where the page is open (for testing)…
  const joinUrl = cardId => new URL('app/card.html?card=' + encodeURIComponent(cardId), ROOT).href;
  // …and links for anything printed or sent, which must point at the live site.
  const publicUrl = path => new URL(path, (window.CONFIG && CONFIG.siteUrl) || ROOT).href;
  const publicJoinUrl = cardId => publicUrl('app/card.html?card=' + encodeURIComponent(cardId));

  function timeAgo(ts) {
    if (!ts) return t('ago.never');
    const s = (Date.now() - ts) / 1000;
    if (s < 60) return t('ago.now');
    if (s < 3600) return t('ago.min', { n: Math.floor(s / 60) });
    if (s < 86400) return t('ago.h', { n: Math.floor(s / 3600) });
    return t('ago.d', { n: Math.floor(s / 86400) });
  }

  // The brand's rubber-stamp mark. `ring` is the text around the edge.
  let stampN = 0;
  function inkStamp(ring = 'TIMBRO · MILANO · TIMBRO · MILANO ·', iconName = 'spark') {
    const id = 'stamp' + (++stampN);
    return `<svg viewBox="0 0 100 100" aria-hidden="true">
      <defs>
        <filter id="${id}f"><feTurbulence type="fractalNoise" baseFrequency="1.2" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="2.4"/></filter>
        <path id="${id}p" d="M50 50m-37 0a37 37 0 1 1 74 0a37 37 0 1 1-74 0"/>
      </defs>
      <g filter="url(#${id}f)" fill="none" stroke="currentColor">
        <circle cx="50" cy="50" r="47" stroke-width="4"/>
        <circle cx="50" cy="50" r="29" stroke-width="2"/>
        <text font-family="Spline Sans Mono, monospace" font-size="9.5" font-weight="500" fill="currentColor" stroke="none"><textPath textLength="226" lengthAdjust="spacing" href="#${id}p">${esc(ring)}</textPath></text>
        <path transform="translate(35 35) scale(1.25)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="${PATHS[iconName] || PATHS.cup}"/>
      </g>
    </svg>`;
  }

  /**
   * Wallet apps draw text in their own system font, so the café's chosen
   * font and the stamp's letter/symbol are turned into images here and sent
   * to the wallet server with the card.
   */
  async function walletAssets(card) {
    const look = lookOf(card);
    const FONTS = {
      sans: ['600 64px "Archivo"', 'normal', false, 0],
      wide: ['400 54px "Archivo"', 'expanded', true, 14],
      serif: ['italic 500 74px "EB Garamond"', 'normal', false, 0],
      mono: ['500 58px "Spline Sans Mono"', 'normal', true, 4]
    };
    const [font, stretch, upper, track] = FONTS[look.font] || FONTS.sans;
    try { await Promise.all([document.fonts.load(font), document.fonts.load('300 30px "Noto Sans JP"', card.tagline || 'ザ'), document.fonts.load('700 90px "Noto Serif JP"', look.markText)]); } catch (e) {}
    const fg = textOn(card.color || '#FFFFFF');
    const out = {};
    if (!card.logo) {
      const cv = document.createElement('canvas'); cv.width = 480; cv.height = 150;
      const c = cv.getContext('2d');
      const setFont = (f, st, tr) => { c.font = f; if ('fontStretch' in c) c.fontStretch = st; if ('letterSpacing' in c) c.letterSpacing = tr + 'px'; };
      setFont(font, stretch, track);
      const name = upper ? card.business.toUpperCase() : card.business;
      // Long names get a smaller font instead of being cut.
      const k = Math.min(1, 470 / c.measureText(name).width);
      if (k < 1) setFont(font.replace(/(\d+)px/, (_, n) => Math.floor(n * k) + 'px'), stretch, track * k);
      c.fillStyle = fg; c.textBaseline = 'alphabetic';
      c.fillText(name, 0, card.tagline ? 78 : 98);
      if (card.tagline) { setFont('300 30px "Noto Sans JP", sans-serif', 'normal', 9); c.globalAlpha = .7; c.fillText(card.tagline, 2, 128); }
      out.logoAuto = cv.toDataURL('image/png');
    }
    if (look.mark === 'text') {
      const cv = document.createElement('canvas'); cv.width = cv.height = 128;
      const c = cv.getContext('2d');
      c.font = '700 84px "Noto Serif JP", "EB Garamond", serif'; c.textAlign = 'center'; c.textBaseline = 'middle';
      c.fillStyle = ['ring', 'hanko'].includes(look.shape) ? (card.ink || '#2B32FF') : '#FFFFFF';
      c.fillText(look.markText, 64, 70);
      out.markImage = cv.toDataURL('image/png');
    }
    return out;
  }

  // The café's notification texts merged over the defaults in config.js.
  function messagesOf(card) {
    const mine = (card && card.messages) || {}, out = {};
    for (const k of Object.keys(CONFIG.messages)) {
      out[k] = { ...CONFIG.messages[k], ...(mine[k] || {}) };
      ['it', 'en', 'pl', 'es', 'ru'].forEach(l => { if (!out[k][l]) out[k][l] = CONFIG.messages[k][l]; });
    }
    return out;
  }
  // The café's message to all customers while it is fresh (CONFIG.newsHours), else ''.
  const newsOf = (card, now = Date.now()) => card && card.news && card.newsAt && now - card.newsAt < (CONFIG.newsHours || 72) * 3600000 ? card.news : '';
  // The language a card speaks to a customer: English to visitors browsing in
  // English, otherwise the café's own (card.lang: it, pl, en, es or ru).
  const CARD_LANGS = ['it', 'en', 'pl', 'es', 'ru'];
  const cardLang = card => CARD_LANGS.includes(card && card.lang) ? card.lang : 'it';
  const msgLang = (card, viewer = window.I18N ? I18N.lang : 'it') => viewer === 'en' ? 'en' : cardLang(card);
  // "1 timbro / 3 timbri", "1 stamp / 3 stamps", "1 pieczątka / 3 pieczątki / 5 pieczątek".
  function stampsWord(n, lang) {
    if (lang === 'en') return n === 1 ? 'stamp' : 'stamps';
    if (lang === 'es') return n === 1 ? 'sello' : 'sellos';
    if (lang === 'ru') return I18N.pluralRu(n, ['штамп', 'штампа', 'штампов']);
    if (lang === 'pl') { const d = n % 10, h = n % 100; return n === 1 ? 'pieczątka' : d >= 2 && d <= 4 && !(h >= 12 && h <= 14) ? 'pieczątki' : 'pieczątek'; }
    return n === 1 ? 'timbro' : 'timbri';
  }
  // Fills {name} {left} {reward} {business}; {left} carries its noun ("1 timbro", "3 stamps").
  function fillMessage(text, card, { name = '', left = 1, lang = 'it' } = {}) {
    const en = lang === 'en';
    const reward = (en && card.rewardEn) || card.reward || '';
    return String(text || '').replace(/\{(name|left|reward|business)\}/g, (_, k) =>
      k === 'name' ? (String(name).trim().split(/\s+/)[0] || (en ? 'there' : '')) : k === 'left' ? `${left} ${stampsWord(left, lang)}` : k === 'reward' ? reward : card.business || '')
      .replace(/^\s*[,!]\s*/, '').replace(/\s+([!?,.])/g, '$1').replace(/\s{2,}/g, ' ').trim().replace(/^./, c => c.toUpperCase());
  }

  // Print material (poster, Instagram post) in the card's own colours: the card's colour as the
  // paper, text that reads on it, and the card's ink, unless that ink would barely show on the
  // paper (white ink on a white card): then the text colour. { bg, fg, muted, line, ink }
  function paperOf(card) {
    const hex = v => /^#[0-9a-f]{6}$/i.test(v || '');
    const look = card || {};
    const bg = hex(look.color) ? look.color : '#FFFFFF', fg = textOn(bg), dark = fg === '#FFFFFF';
    const ink = hex(look.ink) ? look.ink : '#2B32FF';
    const lum = h => { const n = parseInt(h.slice(1), 16); return [n >> 16, (n >> 8) & 255, n & 255].map(v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }).reduce((a, v, i) => a + v * [.2126, .7152, .0722][i], 0); };
    const contrast = (Math.max(lum(ink), lum(bg)) + .05) / (Math.min(lum(ink), lum(bg)) + .05);
    return { bg, fg, muted: dark ? 'rgba(255,255,255,.68)' : '#55555A', line: dark ? 'rgba(255,255,255,.35)' : '#B5B5B8', ink: contrast < 1.8 ? fg : ink };
  }

  // ---- extras (CONFIG.messages friend, double, birthday, review; supabase/updates/14a-c) ----
  // The café's time zone, as in the database's _double_now.
  // Spanish: the only Spanish café so far (Roma Nuda) is in Tenerife. Keep in step with schema.sql (_cafe_now).
  const cafeZone = card => ({ pl: 'Europe/Warsaw', es: 'Atlantic/Canary' })[card && card.lang] || 'Europe/Rome';
  // Double-stamp hours are on right now (weekday 1 = Monday, hours [from, to), café time).
  function doubleNow(card, now = new Date()) {
    const d = messagesOf(card).double;
    if (!d.on) return false;
    const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: cafeZone(card), weekday: 'short', hour: 'numeric', hourCycle: 'h23' }).formatToParts(now).map(x => [x.type, x.value]));
    const day = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'].indexOf(p.weekday) + 1, hour = +p.hour;
    return (d.week || []).includes(day) && hour >= d.from && hour < d.to;
  }
  // When the double-stamp hours are, in the page's language: "mar, mer · 15:00-17:00".
  function doubleWhen(card, lang = window.I18N ? I18N.lang : 'it') {
    const d = messagesOf(card).double, loc = window.I18N ? I18N.locale(lang) : 'it-IT';
    const days = (d.week || []).map(n => new Date(Date.UTC(2024, 0, n)).toLocaleDateString(loc, { weekday: 'short', timeZone: 'UTC' }));   // 1 Jan 2024 was a Monday
    const h = x => String(x).padStart(2, '0') + ':00';
    return days.length ? `${days.join(', ')} · ${h(d.from)}-${h(d.to)}` : '';
  }
  // The extras' message for a customer right now, if any: the birthday gift (their birthday week),
  // a friend's bonus (3 days), or the review link (3 days after a reward). { k, rule, url }.
  const EXTRA_MS = 72 * 3600000;
  function extraOf(card, customer, now = Date.now()) {
    if (!customer) return null;
    const m = messagesOf(card), recent = t => t && now - t < EXTRA_MS;
    if (m.birthday.on && customer.birthday) return { k: 'birthday', rule: m.birthday };
    if (m.friend.on && recent(customer.lastFriend)) return { k: 'friend', rule: m.friend };
    if (m.review.on && /^https:\/\//.test(m.review.url || '') && recent(customer.lastRedeem)) return { k: 'review', rule: m.review, url: m.review.url };
    return null;
  }
  // The link a customer shares to invite a friend (Bring a friend).
  const inviteUrl = (card, customer) => publicJoinUrl(card.id) + '&ref=' + encodeURIComponent(customer.id);

  window.UI = { versions, withLook, canChoose, messagesOf, newsOf, fillMessage, paperOf, doubleNow, doubleWhen, extraOf, inviteUrl, cardLang, msgLang, stampsWord, walletAssets, lookOf, stampArt, stampEmpty, platformSwitch, getPlatform: () => platform, inkStamp, esc, icon, ICONS: Object.keys(PATHS), textOn, qrSvg, qrCanvas, renderPass, livePass, toast, copy, joinUrl, publicUrl, publicJoinUrl, timeAgo };
})();
