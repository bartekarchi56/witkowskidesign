// Phone screens and card pictures for the trade fair reel, taken from the business card animation
// (marketing/animation/wizytowki.html, same voice and timing): every frame of the screen during the
// phone parts, flat (no 3D tilt), and the two real cards (abit. and Timbro) as PNGs.
//   node marketing/instagram/wizytowki-expo/screens.js   → wizytowki-expo/screens/NNNN.png, cards/*.png
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..', '..', '..');
const J = require('../../animation/wizytowki.json'), S = J.starts;
// the phone parts of compose.py (seconds)
const RANGES = [[4.5, 6.4], [8.9, 17.5], [20.6, 32.6], [54.0, 55.9]];
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2', '.png': 'image/png', '.jpg': 'image/jpeg', '.json': 'application/json' };
const server = http.createServer((req, res) => {
  const file = path.join(ROOT, decodeURIComponent(new URL(req.url, 'http://x').pathname));
  fs.readFile(file, (err, data) => { if (err) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': TYPES[path.extname(file)] || 'application/octet-stream' }); res.end(data); });
}).listen(0, async () => {
  const out = path.join(__dirname, 'screens'), cards = path.join(__dirname, 'cards');
  fs.mkdirSync(out, { recursive: true }); fs.mkdirSync(cards, { recursive: true });
  const browser = await chromium.launch();
  // a sample number on the cards, not the owner's real one
  const sample = async r => { const res = await r.fetch(); r.fulfill({ response: res, body: (await res.text()).replaceAll('+48 530 340 988', '+48 123 456 789') }); };
  const ctx = async o => { const c = await browser.newContext(o); await c.route('**/wizytowki.html*', sample); return c; };
  const page = await (await ctx({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2 })).newPage();
  page.on('pageerror', e => console.error('page error:', e.message));
  await page.goto(`http://localhost:${server.address().port}/marketing/animation/wizytowki.html?capture`);
  await page.waitForFunction(() => window.READY);
  // everything but the phone off; the phone flat at the top left
  await page.addStyleTag({ content: '#top,#paper,#drawer,#cab,#fan,#ups,#price,#endc,.grain,#lblA,#lblB,#rch{display:none!important} #phone{transform:none!important;margin:0!important;left:0!important;top:0!important}' });
  const screen = await page.$('#screen');
  for (const [a, b] of RANGES) for (let n = Math.round(a * 30); n < Math.round(b * 30); n++) {
    const p = path.join(out, `${String(n).padStart(4, '0')}.png`);
    if (fs.existsSync(p)) continue;
    await page.evaluate(t => window.renderAt(t), n / 30);
    await screen.screenshot({ path: p });
  }
  // the cards, as large pictures
  const big = await (await ctx({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 3 })).newPage();
  await big.goto(page.url()); await big.waitForFunction(() => window.READY);
  await big.evaluate(() => { window.renderAt(1); document.getElementById('phone').style.transform = 'none'; });
  await big.addStyleTag({ content: '#top,#paper,.grain{display:none!important} #phone{transform:none!important;margin:0!important;left:0!important;top:0!important}' });
  await (await big.$('#wab')).screenshot({ path: path.join(cards, 'abit.png') });
  await big.evaluate(() => window.renderAt(6));
  await (await big.$('#wtb')).screenshot({ path: path.join(cards, 'timbro.png') });
  await big.evaluate(() => { const el = document.getElementById('wtb'); el.querySelector('.role').textContent = 'Designer'; });
  await (await big.$('#wtb')).screenshot({ path: path.join(cards, 'timbro-designer.png') });
  await browser.close(); server.close(); console.log('✓ screens and cards');
});
