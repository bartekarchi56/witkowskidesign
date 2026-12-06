// Saves the textures drawn by comeback.html (signs, cards, nails, phone screens) as PNGs for blender/build.py.
//   node marketing/instagram/comeback/blender/export.js
const http = require('http'), fs = require('fs'), path = require('path'); const { chromium } = require('playwright');
const ROOT = path.join(__dirname, '..', '..', '..', '..'), OUT = path.join(__dirname, 'tex');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.woff2': 'font/woff2' };
const save = (file, url) => fs.writeFileSync(file, Buffer.from(url.split(',')[1], 'base64'));
const server = http.createServer((q, r) => { const f = decodeURIComponent(new URL(q.url, 'http://x').pathname); fs.readFile(path.join(ROOT, f), (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); });
server.listen(0, async () => {
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  for (const lang of ['en', 'it']) {
    const p = await b.newPage({ viewport: { width: 540, height: 960 } });
    await p.goto(`http://localhost:${server.address().port}/marketing/instagram/comeback/comeback.html?lang=${lang}`);
    await p.waitForFunction(() => window.READY, null, { timeout: 60000 });
    if (lang === 'en') { fs.mkdirSync(OUT, { recursive: true });
      const all = await p.evaluate(() => Object.fromEntries(Object.entries(TEX).filter(([k]) => k !== 'screen').map(([k, t]) => [k, t.image.toDataURL('image/png')])));
      for (const [k, u] of Object.entries(all)) save(path.join(OUT, k + '.png'), u); }
    const dir = path.join(OUT, 'screen-' + lang); fs.mkdirSync(dir, { recursive: true });
    for (let f = Math.round(17.6 * 30); f < Math.round(26.4 * 30); f++) save(path.join(dir, String(f).padStart(4, '0') + '.png'), await p.evaluate(t => screenAt(t), f / 30));
    await p.close();
  }
  await b.close(); server.close(); console.log('textures in', OUT);
});
