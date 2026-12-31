// node render.js            -> frames/ (3 browsers at once), then: python3 finish.py
// node render.js --at 1,2.5 -> out/at-*.jpg
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const FPS = 30, at = process.argv.includes('--at') && process.argv[process.argv.indexOf('--at') + 1].split(',').map(Number), N = +(process.env.N || 3);
(async () => {
  const srv = http.createServer((q, r) => { const f = path.join(__dirname, decodeURI(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': f.endsWith('.js') ? 'text/javascript' : f.endsWith('.html') ? 'text/html' : 'application/octet-stream' }); r.end(d); }); }).listen(0); const url = `http://127.0.0.1:${srv.address().port}/index.html`;
  fs.mkdirSync(path.join(__dirname, 'frames'), { recursive: true }); fs.mkdirSync(path.join(__dirname, 'out'), { recursive: true });
  const b = await Promise.all([...Array(at ? Math.min(N, at.length) : N)].map(() => chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] })));
  const P = await Promise.all(b.map(async x => { const p = await x.newPage(); p.on('pageerror', e => { console.log('ERR', e.message, e.stack); process.exit(1); }); p.on('console', m => m.type() === 'error' && console.log(m.text())); await p.goto(url); await p.waitForFunction('window.ready', null, { timeout: 25000 }); return p; }));
  const END = await P[0].evaluate('END'), S = await P[0].evaluate('SHOTS'); const jobs = at ? at.map(t => [[t, `out/at-${t.toFixed(2)}.jpg`]]) : S.map(([n, a, e]) => { const l = []; for (let i = 0; i < Math.round(END * FPS); i++) if (i / FPS >= a - 1e-6 && i / FPS < e - 1e-6) l.push([i / FPS, `frames/${String(i).padStart(4, '0')}.jpg`]); return l; });
  if (process.argv.includes('--cover')) { const d = await P[0].evaluate(() => { cover(); return document.getElementById('c').toDataURL('image/png'); }); fs.writeFileSync(path.join(__dirname, 'out/cover.png'), Buffer.from(d.split(',')[1], 'base64')); await Promise.all(b.map(x => x.close())); return srv.close(); }
  if (!at) for (const x of fs.readdirSync(path.join(__dirname, 'frames'))) if (+x.slice(0, 4) >= Math.round(END * FPS)) fs.renameSync(path.join(__dirname, 'frames', x), path.join(__dirname, 'out/old', x));   // left over from a longer cut
  const t0 = Date.now(); let n = 0; await Promise.all(P.map(async p => { let j; while ((j = jobs.shift())) for (const [t, f] of j) { const d = await p.evaluate(t => { draw(t); return document.getElementById('c').toDataURL('image/jpeg', .95); }, t); fs.writeFileSync(path.join(__dirname, f), Buffer.from(d.split(',')[1], 'base64')); n++; } }));
  console.log(n, 'frames', ((Date.now() - t0) / 1000).toFixed(1), 's'); await Promise.all(b.map(x => x.close())); srv.close();
})();
