// Renders linkedin-cover.html into linkedin-cover-<lang>.png (1080 x 1920) for EN, IT and PL.
//   node marketing/instagram/wizytowki/make-cover.js
const http = require('http'), fs = require('fs'), path = require('path');
let chromium;
try { ({ chromium } = require('playwright')); } catch (e) { ({ chromium } = require('/opt/node22/lib/node_modules/playwright')); }
const ROOT = path.join(__dirname, '..', '..', '..');
const TYPES = { '.jpg': 'image/jpeg', '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2', '.png': 'image/png', '.svg': 'image/svg+xml' };
const server = http.createServer((req, res) => {
  const file = path.join(ROOT, decodeURIComponent(new URL(req.url, 'http://x').pathname));
  fs.readFile(file, (err, data) => { if (err || !file.startsWith(ROOT)) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'content-type': TYPES[path.extname(file)] || 'application/octet-stream' }); res.end(data); });
});
server.listen(0, async () => {
  const b = await chromium.launch();
  for (const lang of ['en', 'it', 'pl']) {
    const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
    p.on('pageerror', e => console.error('page error:', e.message));
    await p.goto(`http://localhost:${server.address().port}/marketing/instagram/wizytowki/linkedin-cover.html?lang=${lang}`);
    await p.waitForFunction(() => window.READY === true, null, { timeout: 20000 });
    const out = path.join(__dirname, `linkedin-cover-${lang}.png`);
    await p.locator('#post').screenshot({ path: out });
    console.log('✓ ' + path.relative(ROOT, out)); await p.close();
  }
  await b.close(); server.close();
});
