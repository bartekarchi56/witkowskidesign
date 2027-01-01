// node render.js --at 1,2.5 -> out/at-*.jpg    node render.js --cover -> out/cover.png
// node render.js -> out/silent.mp4: every picture is the average of SUB moments (real motion blur)
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const FPS = 30, SUB = 9, i = process.argv.indexOf('--at'), at = i > 0 && process.argv[i + 1].split(',').map(Number), cover = process.argv.includes('--cover'), ROOT = path.join(__dirname, '../..'), F = path.join(__dirname, 'frames');
(async () => {
  const srv = http.createServer((q, r) => fs.readFile(path.join(ROOT, decodeURI(q.url.split('?')[0])), (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': /js$/.test(q.url) ? 'text/javascript' : /html$/.test(q.url) ? 'text/html' : 'application/octet-stream' }); r.end(d); })).listen(0);
  const url = `http://127.0.0.1:${srv.address().port}/marketing/regulars/index.html`, N = at || cover ? 1 : 4, B = await Promise.all([...Array(N)].map(() => chromium.launch()));
  const P = await Promise.all(B.map(async b => { const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => { console.log('ERR', e.message, e.stack); process.exit(1); }); await p.goto(url); await p.waitForFunction('window.ready', null, { timeout: 20000 }); return [p, await p.context().newCDPSession(p)]; }));
  const shot = async ([p, c], f, t) => { await p.evaluate(t => draw(t), t); fs.writeFileSync(f, Buffer.from((await c.send('Page.captureScreenshot', { format: 'jpeg', quality: 94, optimizeForSpeed: true })).data, 'base64')); };
  const T0 = Date.now();
  if (cover) { await P[0][0].evaluate('cover()'); await P[0][0].evaluate(() => document.fonts.ready); await P[0][0].waitForTimeout(300); await P[0][0].screenshot({ path: path.join(__dirname, 'out/cover.png') }); }
  else if (at) for (const t of at) await shot(P[0], path.join(__dirname, `out/at-${t.toFixed(2)}.jpg`), t);
  else { const M = Math.round(await P[0][0].evaluate('END') * FPS); fs.mkdirSync(F, { recursive: true }); let n = 0; await Promise.all(P.map(async p => { while (n < M) { const k = n++; for (let s = 0; s < SUB; s++) await shot(p, path.join(F, String(k * SUB + s).padStart(5, '0') + '.jpg'), k / FPS + s / SUB / FPS * .55); } })); console.log(M, 'pictures', (Date.now() - T0) / 1000, 's');
    await Promise.all(B.map(b => b.close()));
    execFileSync('ffmpeg', ['-y', '-v', 'error', '-framerate', String(FPS * SUB), '-i', path.join(F, '%05d.jpg'), '-frames:v', String(M), '-vf', `tmix=frames=${SUB},select='eq(mod(n\\,${SUB})\\,${SUB - 1})',setpts=N/${FPS}/TB,scale=out_range=tv`, '-r', String(FPS), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p', path.join(__dirname, 'out/silent.mp4')]); }
  console.log((Date.now() - T0) / 1000, 's'); await Promise.all(B.map(b => b.close().catch(() => 0))); srv.close();
})();
