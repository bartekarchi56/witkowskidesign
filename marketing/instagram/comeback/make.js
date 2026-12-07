// Renders comeback.html to comeback-en.mp4 and comeback-it.mp4 (1080x1920, 30 fps, with music).
//   node marketing/instagram/comeback/make.js [en|it]
const http = require('http'), fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const { chromium } = require('playwright'); const { addMusic } = require('../music.js');
const ROOT = path.join(__dirname, '..', '..', '..'), FPS = 30;
const server = http.createServer((q, r) => { const f = decodeURIComponent(new URL(q.url, 'http://x').pathname); fs.readFile(path.join(ROOT, f), (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': f.endsWith('.html') ? 'text/html' : f.endsWith('.woff2') ? 'font/woff2' : 'text/javascript' }); r.end(d); }); });
// Lays the ElevenLabs voice over the music, each line at its caption time, music ducked under it.
function voice(file, lang) {
  // voice-<lang>-sync.wav: each script line placed at its caption time (python3 align.py <lang>)
  const { spawnSync } = require('child_process');
  const mp3 = path.join(__dirname, `voice-${lang}.mp3`), v = path.join(__dirname, `voice-${lang}-sync.wav`);
  if (!fs.existsSync(mp3)) return;
  if (!fs.existsSync(v) || fs.statSync(v).mtimeMs < fs.statSync(mp3).mtimeMs) spawnSync('python3', [path.join(__dirname, 'align.py'), lang], { cwd: __dirname, stdio: 'inherit' });
  const tmp = file + '.vo.mp4';
  const r = spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', file, '-i', v, '-filter_complex', `[1:a]volume=1.6[v];[0:a]volume=0.28[m];[m][v]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]`,
    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', tmp], { encoding: 'utf8' });
  if (r.status) throw new Error(r.stderr); fs.renameSync(tmp, file); console.log('voice', lang);
}
server.listen(0, async () => {
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  for (const lang of (process.argv[2] ? [process.argv[2]] : ['en', 'it'])) {
    const p = await b.newPage({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2 });
    p.on('pageerror', e => console.error(e.message));
    await p.goto(`http://localhost:${server.address().port}/marketing/instagram/comeback/comeback.html?lang=${lang}${process.env.BG ? '&bg=1' : ''}`);
    await p.waitForFunction(() => window.READY);
    const out = path.join(__dirname, `comeback-${lang}.mp4`), dur = await p.evaluate(() => window.DUR);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', FPS, '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out]);
    const done = new Promise(ok => ff.on('close', ok));
    for (let f = 0; f < dur * FPS; f++) {
      await p.evaluate(t => window.seek(t), f / FPS);
      const buf = await p.locator('#stage').screenshot({ type: 'jpeg', quality: 92 });
      if (!ff.stdin.write(buf)) await new Promise(ok => ff.stdin.once('drain', ok));
    }
    ff.stdin.end(); await done; addMusic(out); voice(out, lang, dur); console.log('done', out); await p.close();
  }
  await b.close(); server.close();
});
