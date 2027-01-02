// The iPhone app serves its pages with its own rule (Capacitor's Router.swift): an address without a file ending
// always gives www/index.html, and a missing file gives a white screen. This test serves www/ the same way.
//   npm run sync (or node copy-web.js), then: node test-nav.js            the start page, and the folder address
//   EMAIL=... PASSWORD=... NODE_USE_ENV_PROXY=1 node test-nav.js          also logs in, opens More and logs out
const http = require('http'), fs = require('fs'), path = require('path'), assert = require('assert');
let pw; try { pw = require('playwright'); } catch (e) { pw = require('/opt/node22/lib/node_modules/playwright'); }
const WWW = path.join(__dirname, 'www'), MIME = { html: 'text/html', js: 'text/javascript', css: 'text/css', svg: 'image/svg+xml', png: 'image/png', json: 'application/json', woff2: 'font/woff2' };
const missing = [];
const server = http.createServer((q, r) => {
  const p = decodeURIComponent(new URL(q.url, 'http://x').pathname), f = path.extname(p) ? path.join(WWW, p) : path.join(WWW, 'index.html');
  if (!fs.existsSync(f)) { missing.push(p); r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': MIME[path.extname(f).slice(1)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
}).listen(0, async () => {
  const B = `http://localhost:${server.address().port}`, b = await pw.chromium.launch(); let bad = 0, page;
  try {
    const ctx = await b.newContext({ locale: 'en-GB', viewport: { width: 393, height: 852 }, isMobile: true, hasTouch: true });
    await ctx.addInitScript(() => { window.Capacitor = { isNativePlatform: () => true, Plugins: {} }; localStorage.setItem('timbro:owner:tour', '1'); });
    await ctx.route(u => u.hostname.endsWith('supabase.co'), async route => {   // the browser has no way out here: Node fetches for it
      const q = route.request(), h = { ...q.headers() }; delete h.host; delete h['content-length'];
      try { const r = await fetch(q.url(), { method: q.method(), headers: h, body: q.postData() || undefined }); await route.fulfill({ status: r.status, headers: { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'content-type': r.headers.get('content-type') || 'application/json' }, body: Buffer.from(await r.arrayBuffer()) }); } catch (e) { await route.abort(); }
    });
    const p = page = await ctx.newPage(); p.on('pageerror', e => console.log('  error on the page: ' + e.message));  p.setDefaultTimeout(15000); p.on('dialog', d => d.accept());
    for (const a of ['/', '/owner/', '/owner/index.html']) { await p.goto(B + a); await p.waitForSelector('.welcome'); assert.equal(new URL(p.url()).pathname, '/owner/index.html'); console.log('  ok  ' + a + ' opens the app'); }
    if (process.env.EMAIL) {
      await p.evaluate(([e, w]) => Remote.signIn(e, w), [process.env.EMAIL, process.env.PASSWORD]); await p.reload(); await p.waitForSelector('#v-today .hero2');
      await p.tap('.tabs [data-v=more]'); await p.getByText(process.env.EMAIL).first().tap(); await p.waitForSelector('#m-logout'); if (process.env.SLOW) await ctx.route(/auth\/v1\/logout/, () => {});   // SLOW=1: the server never answers
      const t = Date.now(); await p.evaluate(() => document.getElementById('m-logout').click()); await p.waitForSelector('.welcome'); console.log(`  ok  logging out shows the welcome page (${Date.now() - t} ms)`);
      await p.reload(); await p.waitForSelector('.welcome'); console.log('  ok  still logged out after opening again'); if (process.env.OUT) await p.screenshot({ path: process.env.OUT });
    }
    assert.deepEqual(missing.filter(x => /\.html$/.test(x)), []);
  } catch (e) { bad = 1; if (process.env.OUT && page) await page.screenshot({ path: process.env.OUT }).catch(() => {}); console.log('  FAILED  ' + e.message.split('\n').slice(0, 3).join(' '), '| missing pages:', missing.filter(x => /\.html$/.test(x)).join(', ') || 'none'); }
  await b.close(); server.close(); process.exit(bad);
});
