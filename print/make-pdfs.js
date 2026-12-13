// Regenerates every PDF in print/ from the live pages, e.g. after changing
// siteUrl or contact in assets/js/config.js:   node print/make-pdfs.js
// Only the pages whose path contains a word:   node print/make-pdfs.js sarpi
// Needs Playwright with Chromium (npm i -g playwright).
const http = require('http'), fs = require('fs'), path = require('path');
let chromium;
try { ({ chromium } = require('playwright')); } catch (e) { ({ chromium } = require('/opt/node22/lib/node_modules/playwright')); }

const ROOT = path.join(__dirname, '..');
const OUT = __dirname;
const FILES = [
  ['sales/brochure.html?cafe=The%20Coffee&lang=it&format=a5&plan=pro', 'brochure-the-coffee-it.pdf'],
  ['sales/brochure.html?cafe=The%20Coffee&lang=en&format=a5&plan=pro', 'brochure-the-coffee-en.pdf'],
  ['sales/brochure.html?cafe=The%20Coffee&lang=it&format=fold&plan=pro', 'brochure-the-coffee-it-a4-da-piegare.pdf'],
  ['sales/brochure.html?cafe=&lang=it&format=a5', 'brochure-generale-it.pdf'],
  ['sales/brochure.html?cafe=&lang=en&format=a5', 'brochure-general-en.pdf'],
  ['sales/brochure.html?cafe=Orsonero%20Coffee&lang=en&format=a5', 'brochure-orsonero-en.pdf'],
  ['sales/brochure.html?cafe=Orsonero%20Coffee&lang=it&format=a5', 'brochure-orsonero-it.pdf'],
  ['sales/brochure.html?cafe=&lang=pl&format=a5', 'brochure-ogolna-pl.pdf'],
  ['sales/brochure.html?cafe=Cukiernia%20Sowa&lang=pl&format=a5', 'brochure-sowa-pl.pdf'],
  ['sales/brochure.html?cafe=Kofeina&lang=pl&format=a5&plan=start', 'brochure-kofeina-pl.pdf'],
  ['app/poster.html?card=the-coffee&lang=it&size=A5', 'poster-the-coffee-a5.pdf'],
  ['app/poster.html?card=orsonero&lang=en&size=A5', 'poster-orsonero-a5.pdf'],
  ['sales/sowa.html', 'kit-sowa/prezentacja-sowa.pdf'],
  ['sales/korzysci.html', 'korzysci-dla-wlasciciela-pl.pdf'],
  ['sales/qr.html', 'qr-timbro.pdf'],
  ['sales/sisu.html', 'kit-sisu/proposta-sisu.pdf'],
  ['sales/qr.html?card=sisu', 'kit-sisu/qr-sisu.pdf'],
  ['sales/parzymy.html', 'kit-parzymy/propozycja-parzymy.pdf'],
  ['sales/lagacca.html', 'kit-lagacca/propozycja-lagacca.pdf'],
  ['sales/romanuda.html', 'kit-romanuda/proposta-romanuda.pdf'],
  ['sales/romanuda-es.html', 'kit-romanuda/propuesta-romanuda.pdf'],
  ['print/instrukcja-parzymy.html', 'kit-parzymy/instrukcja-dla-obslugi.pdf'],
  ['print/guida-avvio-it.html', 'guida-avvio-timbro-it.pdf'],
  ['sales/bromberg.html', 'kit-bromberg/propozycja-bromberg.pdf'],
  ['sales/coffeedesk.html', 'kit-coffeedesk/propozycja-coffeedesk.pdf'],
  ['sales/younique.html', 'kit-younique/proposta-younique.pdf'],
  ['sales/panfuwa.html', 'kit-panfuwa/proposta-panfuwa.pdf'],
  ['sales/matchamo.html', 'kit-matchamo/proposta-matchamo.pdf'],
  ['sales/nowhere.html', 'kit-nowhere/proposta-nowhere.pdf'],
  ['sales/pan.html', 'kit-pan/proposta-pan.pdf'],
  ['sales/labruma.html', 'kit-labruma/proposta-labruma.pdf'],
  ['sales/luceferma.html', 'kit-luceferma/proposta-luceferma.pdf'],
  ['sales/cafezal.html', 'kit-cafezal/proposta-cafezal.pdf'],
  ['sales/velvet.html', 'kit-velvet/propozycja-velvet.pdf'],
  ['sales/theseed.html', 'kit-theseed/proposta-theseed.pdf'],
  ['sales/sarpi.html?p=qqtea', 'kit-qqtea/proposta-qqtea.pdf'],
  ['sales/sarpi.html?p=slab', 'kit-slab/proposta-slab.pdf'],
  ['sales/sarpi.html?p=coracao', 'kit-coracao/proposta-coracao.pdf'],
  ['sales/sarpi.html?p=oops', 'kit-oops/proposta-oops.pdf'],
  ['sales/sarpi.html?p=otto', 'kit-otto/proposta-otto.pdf'],
  ['sales/sarpi.html?p=matchatelier', 'kit-matchatelier/proposta-matchatelier.pdf'],
  ['sales/giro-sarpi.html', 'giro-sarpi-en.pdf'],
  ['sales/flyer.html?lang=it', 'stampa/volantino-timbro-it-a5.pdf'],
  ['sales/flyer.html?lang=it&format=a4', 'stampa/volantino-timbro-it-a4-casa.pdf'],
  ['sales/flyer.html?lang=en', 'stampa/flyer-timbro-en-a5.pdf'],
  ['sales/flyer.html?lang=en&format=a4', 'stampa/flyer-timbro-en-a4-home.pdf'],
  ['sales/flyer.html?format=a4&mix=1', 'stampa/volantino-timbro-it-en-a4-casa.pdf'],
  ['sales/flyer.html?lang=bi', 'stampa/flyer-timbro-en-it-a5.pdf'],
  ['sales/flyer.html?lang=bi&format=a4', 'stampa/flyer-timbro-en-it-a4-home.pdf'],
  ['sales/bizcard.html?lang=it', 'stampa/biglietto-timbro-it.pdf'],
  ['sales/bizcard.html?lang=it&format=a4', 'stampa/biglietti-timbro-it-a4-casa.pdf'],
  ['sales/bizcard.html?lang=en', 'stampa/business-card-timbro-en.pdf'],
  ['sales/bizcard.html?lang=en&format=a4', 'stampa/business-cards-timbro-en-a4-home.pdf']
];
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.json': 'application/json' };

// A tiny static server for the repository.
const server = http.createServer((req, res) => {
  let file = path.join(ROOT, decodeURIComponent(new URL(req.url, 'http://x').pathname));
  if (!file.startsWith(ROOT)) { res.writeHead(403); return res.end(); }
  if (fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, 'index.html');
  fs.readFile(file, (err, data) => {
    if (err) { res.writeHead(404); return res.end(); }
    res.writeHead(200, { 'content-type': TYPES[path.extname(file)] || 'application/octet-stream' }); res.end(data);
  });
});

server.listen(0, async () => {
  const base = `http://localhost:${server.address().port}/`;
  const browser = await chromium.launch();
  let failed = false;
  for (const [page, name] of FILES.filter(([page]) => !process.argv[2] || page.includes(process.argv[2]))) {
    const ctx = await browser.newContext({ locale: 'it-IT', viewport: { width: 1400, height: 1000 } });
    const p = await ctx.newPage();
    const errors = []; p.on('pageerror', e => errors.push(e.message));
    await p.goto(base + page); await p.waitForTimeout(800);
    await p.waitForFunction(() => !window.WAIT_READY || window.READY, null, { timeout: 30000 });   // pages that draw cards and load pictures first
    await p.evaluate(() => document.fonts.ready);
    await p.emulateMedia({ media: 'print' });
    await p.pdf({ path: path.join(OUT, name), preferCSSPageSize: true, printBackground: true });
    console.log(errors.length ? '✗' : '✓', name, errors.join(' | '));
    failed = failed || errors.length > 0;
    await ctx.close();
  }
  await browser.close(); server.close();
  process.exit(failed ? 1 : 0);
});
