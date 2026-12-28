/*
 * Writes the public pages people find on Google: node tools/site/build.js
 * content.js → /it/…, /en/…, /pl/… (plain HTML, one address per language), the links to them in index.html
 * (between the pages: comments), the Italian text inside index.html (so it can be read without scripts) and sitemap.xml.
 */
const fs = require('fs'), path = require('path'), vm = require('vm');
const ROOT = path.join(__dirname, '../..'), SITE = 'https://timbro.witkowskidesign.com', LANGS = ['it', 'en', 'pl'];
const pages = require('./content.js');
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
const url = (l, p) => `/${l}/${p[l].slug}/`;

const T = {
  it: { features: 'Funzioni', compare: 'Confronto', gift: 'Carte regalo', price: 'Prezzi', biz: 'Biglietti da visita', login: 'Accedi', try: 'Prova gratis', make: 'Crea la tua carta', how: 'Come funziona', stamp: 'Metti un timbro', again: 'Ricomincia', hint: 'Prova: è la carta che vede il cliente.',
    faq: 'Domande frequenti', end: 'Guarda la tua, prima di decidere.', endp: 'Crei la carta in pochi minuti. 30 giorni gratis, senza carta di credito.', more: 'Continua a leggere', product: 'Timbro', cmp: 'Confronti', biztypes: 'Per il tuo locale', about: 'Informazioni', terms: 'Termini e disdetta', privacy: 'Privacy', by: 'Un progetto Witkowski Design', cards: 'Carte fedeltà', home: 'Home',
    unit: ['sede', 'sedi'], month: 'al mese', per: 'cartoncini al mese', cost: 'costo di un cartoncino', year: 'l\'anno in stampa', start: 'Timbro Start, all\'anno', startNote: 'Pagando ogni mese, IVA esclusa.' },
  en: { features: 'Features', compare: 'Compare', gift: 'Gift cards', price: 'Pricing', biz: 'Business cards', login: 'Log in', try: 'Try free', make: 'Create your card', how: 'How it works', stamp: 'Add a stamp', again: 'Start over', hint: 'Try it: this is the card your customer sees.',
    faq: 'Questions', end: 'See yours before you decide.', endp: 'You make the card in a few minutes. 30 days free, no credit card.', more: 'Keep reading', product: 'Timbro', cmp: 'Comparisons', biztypes: 'For your business', about: 'About', terms: 'Terms and cancellation', privacy: 'Privacy', by: 'A Witkowski Design project', cards: 'Loyalty cards', home: 'Home',
    unit: ['location', 'locations'], month: 'a month', per: 'paper cards a month', cost: 'cost of one card', year: 'a year in printing', start: 'Timbro Start, per year', startNote: 'Paid monthly, without VAT.' },
  pl: { features: 'Funkcje', compare: 'Porównanie', gift: 'Karty podarunkowe', price: 'Cennik', biz: 'Wizytówki', login: 'Zaloguj się', try: 'Wypróbuj', make: 'Stwórz swoją kartę', how: 'Jak to działa', stamp: 'Dodaj pieczątkę', again: 'Od nowa', hint: 'Spróbuj: tę kartę widzi Twój klient.',
    faq: 'Częste pytania', end: 'Zobacz swoją, zanim zdecydujesz.', endp: 'Stworzysz kartę w kilka minut. 30 dni za darmo, bez karty płatniczej.', more: 'Czytaj dalej', product: 'Timbro', cmp: 'Porównania', biztypes: 'Dla Twojego lokalu', about: 'Informacje', terms: 'Regulamin i rezygnacja', privacy: 'Prywatność', by: 'Projekt Witkowski Design', cards: 'Karty lojalnościowe', home: 'Strona główna',
    unit: ['lokal', 'lokali'], month: 'miesięcznie', per: 'kartoników miesięcznie', cost: 'koszt jednego kartonika', year: 'rocznie za druk', start: 'Timbro Start, rocznie', startNote: 'Przy płatności co miesiąc, netto.' }
};

// ---------- the blocks of a page ----------
const cell = (c, i) => `<td${i === 1 ? ' class="us"' : ''}>${esc(c)}</td>`;
const table = (t, us) => `<div class="scroller"><table class="grid-table${us ? '' : ' plain'}" style="min-width:${t.head.length > 4 ? 900 : 480}px"><thead><tr>${t.head.map((h, i) => `<th${i === 1 && us ? ' class="us"' : ''} scope="col">${esc(h)}</th>`).join('')}</tr></thead><tbody>${t.rows.map(r => `<tr><th scope="row">${esc(r[0])}</th>${r.slice(1).map((c, i) => cell(c, us ? i + 1 : 0)).join('')}</tr>`).join('')}</tbody></table></div>${t.note ? `<p class="src">${t.note}</p>` : ''}`;
function widget(b, l) {
  const t = T[l];
  if (b.w === 'locations') return `<div class="wid" id="w-loc"><div class="w-top"><output id="w-n">1</output><input type="range" id="w-r" min="1" max="10" value="1" aria-label="${esc(b.h)}"></div><div class="bars" id="w-bars" aria-live="polite"></div></div><p class="src">${esc(b.note)}</p>`;
  return `<div class="wid two" id="w-paper"><div><label>${esc(t.per)}<output id="p-n"></output><input type="range" id="p-q" min="50" max="2000" step="50" value="400"></label><label>${esc(t.cost)}<output id="p-c"></output><input type="range" id="p-p" min="1" max="20" value="6"></label></div><div class="res"><b id="p-y"></b><span>${esc(t.year)}</span><b class="s" id="p-t"></b><span>${esc(t.start)}. ${esc(t.startNote)}</span></div></div>`;
}
function block(b, l, i, p) {
  let x = `<section class="band${i % 2 ? '' : ' grey'}"><div class="wrap${b.p && !b.w || b.list ? ' narrow' : ''}"><div class="bhead rise"><h2 class="t2">${esc(b.h)}</h2>${b.w && b.p ? `<p class="lede">${esc(b.p)}</p>` : ''}</div><div class="rise">`;
  if (b.w) x += widget(b, l);
  else if (b.p) x += b.p.map(t => `<p class="body">${esc(t)}</p>`).join('');
  if (b.list) x += `<ul class="checks">${b.list.map(t => `<li>${esc(t)}</li>`).join('')}</ul>`;
  if (b.tiles) x += `<div class="ptiles n${b.tiles.length}">${b.tiles.map(([h, t]) => `<article><h3 class="t3">${esc(h)}</h3><p>${esc(t)}</p></article>`).join('')}</div>`;
  if (b.table) x += table(b.table, p.kind === 'compare');
  return x + '</div></div></section>';
}

const foot = (l, r) => { const t = T[l], li = k => pages.filter(p => p.kind === k).map(p => `<a href="${r}${url(l, p).slice(1)}">${esc(p[l].nav)}</a>`).join('');
  return `<div class="cols"${r ? '' : ` data-only="${l}"`}><div><h4>${t.product}</h4><a href="${r}?lang=${l}#come">${t.how}</a><a href="${r}karty-podarunkowe/">${t.gift}</a><a href="${r}?lang=${l}#prezzi">${t.price}</a><a href="${r}wizytowki/">${t.biz}</a></div><div><h4>${t.biztypes}</h4>${li('for')}</div><div><h4>${t.cmp}</h4>${li('compare')}</div><div><h4>${t.about}</h4>${li('guide')}<a href="${r}app/dashboard.html">${t.login}</a><a href="${r}legal/">${t.privacy}</a></div></div>`; };

function page(p, l) {
  const c = p[l], t = T[l], R = '../../', abs = SITE + url(l, p);
  const rel = [...pages.filter(x => x !== p && x.kind === p.kind), ...pages.filter(x => x.kind !== p.kind)].slice(0, 3);
  const ld = { '@context': 'https://schema.org', '@graph': [
    { '@type': 'BreadcrumbList', itemListElement: [{ '@type': 'ListItem', position: 1, name: 'Timbro', item: SITE + '/' }, { '@type': 'ListItem', position: 2, name: c.nav, item: abs }] },
    { '@type': 'WebPage', name: c.title, description: c.desc, url: abs, inLanguage: l, isPartOf: { '@type': 'WebSite', name: 'Timbro', url: SITE + '/' } },
    { '@type': 'FAQPage', mainEntity: c.faq.map(([q, a]) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: a } })) }] };
  return `<!doctype html>
<html lang="${l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(c.title)} | Timbro</title>
<meta name="description" content="${esc(c.desc)}">
<link rel="canonical" href="${abs}">
${LANGS.map(x => `<link rel="alternate" hreflang="${x}" href="${SITE}${url(x, p)}">`).join('\n')}
<link rel="alternate" hreflang="x-default" href="${SITE}${url('en', p)}">
<meta property="og:type" content="article">
<meta property="og:title" content="${esc(c.title)}">
<meta property="og:description" content="${esc(c.desc)}">
<meta property="og:url" content="${abs}">
<meta property="og:image" content="${SITE}/assets/og/timbro.jpg">
<link rel="icon" href="${R}assets/icons/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="${R}assets/css/base.css">
<link rel="stylesheet" href="${R}assets/css/theme.css">
<link rel="stylesheet" href="${R}assets/css/site.css">
<script src="${R}assets/js/theme.js"></script>
<link rel="stylesheet" href="${R}assets/css/pages.css">
<script type="application/ld+json">${JSON.stringify(ld)}</script>
<script src="${R}assets/js/site.js"></script>
</head>
<body>
<header class="bar"><div class="wrap">
  <a class="brand" href="${R}?lang=${l}" aria-label="Timbro"><span class="brand-mark" aria-hidden="true"></span>Timbro</a>
  <nav aria-label="Menu"><a href="${R}?lang=${l}#tipi">${t.features}</a><a href="${R}karty-podarunkowe/">${t.gift}</a><a href="${R}?lang=${l}#prezzi">${t.price}</a><a href="${R}${url(l, pages[0]).slice(1)}">${t.compare}</a><a href="${R}wizytowki/">${t.biz}</a></nav>
  <div class="right"><div class="langs lang">${LANGS.map(x => `<a href="${R}${url(x, p).slice(1)}" hreflang="${x}" lang="${x}"${x === l ? ' aria-current="page"' : ''}>${x.toUpperCase()}</a>`).join('')}</div><a class="btn small" href="${R}start/?lang=${l}">${t.try}</a><button class="burger" type="button" aria-expanded="false" aria-label="Menu"></button></div>
</div></header>
<main>
<section class="phero"><div class="wrap">
  <div><p class="crumb"><a href="${R}?lang=${l}">Timbro</a> <span aria-hidden="true">›</span> ${esc(c.nav)}</p><h1 class="t1">${esc(c.h1)}</h1><p class="lede">${esc(c.lede)}</p><div class="ctas"><a class="btn" href="${R}start/?lang=${l}">${t.make}</a><a class="more" href="${R}?lang=${l}#come">${t.how}</a></div></div>
  <div class="try" style="--tint:${c.card.color === '#FFFFFF' ? '#2B32FF' : c.card.color}"><div id="try-card" class="holder"></div><button class="btn light" type="button" id="try-b">${t.stamp}</button><p>${t.hint}</p></div>
</div></section>
${c.blocks.map((b, i) => block(b, l, i, p)).join('\n')}
<section class="band${c.blocks.length % 2 ? '' : ' grey'}"><div class="wrap"><div class="bhead"><h2 class="t2">${t.faq}</h2></div><div class="faqs">${c.faq.map(([q, a], i) => `<details${i ? '' : ' open'}><summary>${esc(q)}</summary><p>${esc(a)}</p></details>`).join('')}</div></div></section>
<section class="band night last"><div class="wrap"><h2 class="t2">${t.end}</h2><p class="lede">${t.endp}</p><div class="ctas"><a class="btn" href="${R}start/?lang=${l}">${t.make}</a></div></div></section>
<section class="band"><div class="wrap"><h2 class="t3" style="margin-bottom:20px">${t.more}</h2><div class="rel">${rel.map(x => `<a href="${R}${url(l, x).slice(1)}"><b>${esc(x[l].nav)}</b><span>${esc(x[l].teaser)}</span></a>`).join('')}</div></div></section>
</main>
<footer class="foot"><div class="wrap">${foot(l, R)}<div class="end"><a class="brand" href="${R}?lang=${l}"><span class="brand-mark" aria-hidden="true"></span>Timbro</a><span><a href="${R}legal/#termini">${t.terms}</a> &nbsp;·&nbsp; <a href="${R}legal/#privacy">${t.privacy}</a> &nbsp;·&nbsp; <a href="https://witkowskidesign.com/">${t.by}</a></span></div></div></footer>
<script src="${R}assets/vendor/qrcode.js"></script>
<script src="${R}assets/js/config.js?v=20261226b"></script>
<script src="${R}assets/js/i18n.js"></script>
<script>I18N.lang = '${l}'; try { localStorage.setItem('timbro:lang', '${l}'); } catch (e) {} window.PAGE = ${JSON.stringify({ card: c.card, stamp: t.stamp, again: t.again, unit: t.unit, month: t.month }).replace(/</g, '\\u003c')};</script>
<script src="${R}assets/js/stamps.js"></script>
<script src="${R}assets/js/ui.js"></script>
<script src="${R}assets/js/pages.js"></script>
</body>
</html>
`;
}

let n = 0;
for (const p of pages) for (const l of LANGS) { const d = path.join(ROOT, l, p[l].slug); fs.mkdirSync(d, { recursive: true }); fs.writeFileSync(path.join(d, 'index.html'), page(p, l)); n++; }

// ---------- index.html: links to the pages, and the Italian text ----------
const home = path.join(ROOT, 'index.html'); let h = fs.readFileSync(home, 'utf8');
const put = (k, v) => { h = h.replace(new RegExp(`<!--pages:${k}-->[\\s\\S]*?<!--/pages:${k}-->`), () => `<!--pages:${k}-->${v}<!--/pages:${k}-->`); };
put('cards', LANGS.map(l => `<div class="links" data-only="${l}">${pages.filter(p => ['compare', 'tappi', 'loopy', 'cafe', 'restaurant', 'wallet'].includes(p.id)).map(p => `<a href="${url(l, p).slice(1)}"><b>${esc(p[l].nav)}</b><span>${esc(p[l].teaser)}</span></a>`).join('')}</div>`).join(''));
put('foot', LANGS.map(l => foot(l, '')).join(''));
const dict = {}, I18N = { add(d) { Object.assign(dict, d.it); return I18N; }, plural: () => '' };
for (const m of h.matchAll(/^I18N\.add\(\{[\s\S]*?^\}\);/gm)) vm.runInNewContext(m[0], { I18N });
let miss = [];
h = h.replace(/(<([a-z0-9]+)\b[^>]*\bdata-i18n="([^"]+)"[^>]*>)([^<]*)(<\/\2>)/g, (all, open, tag, k, old, close) => { if (typeof dict[k] !== 'string') { miss.push(k); return all; } return open + dict[k].replace(/&/g, '&amp;').replace(/</g, '&lt;') + close; });
fs.writeFileSync(home, h);

// ---------- sitemap ----------
const alt = o => LANGS.map(l => `<xhtml:link rel="alternate" hreflang="${l}" href="${SITE}${o[l]}"/>`).join('');
const fixed = ['/', '/pricing/', '/karty-podarunkowe/', '/wizytowki/'].map(u => `  <url><loc>${SITE}${u}</loc></url>`);
const made = pages.flatMap(p => { const o = Object.fromEntries(LANGS.map(l => [l, url(l, p)])); return LANGS.map(l => `  <url><loc>${SITE}${o[l]}</loc>${alt(o)}</url>`); });
fs.writeFileSync(path.join(ROOT, 'sitemap.xml'), `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n${[...fixed, ...made].join('\n')}\n</urlset>\n`);
console.log(`${n} pages, sitemap ${fixed.length + made.length} addresses`, miss.length ? `no Italian: ${miss}` : '');
