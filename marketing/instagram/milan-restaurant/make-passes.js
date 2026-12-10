// Screenshots the restaurant pass with 0..10 stamps into passes/ (2x, transparent background).
//   node make-passes.js [it]   (Italian: into passes-it/)
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const lang = process.argv[2] || 'en'; const out = path.join(__dirname, lang === 'en' ? 'passes' : `passes-${lang}`); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ deviceScaleFactor: 2 });
  p.on('pageerror', e => console.log('ERR', e.message));
  await p.goto('file://' + path.join(__dirname, 'passes.html') + '?lang=' + lang); await p.waitForTimeout(500);
  for (let n = 0; n <= 10; n++) {
    await p.evaluate(n => show(n), n); await p.waitForTimeout(150);
    await (await p.$('#p .pass')).screenshot({ path: path.join(out, `pass-${n}.png`), omitBackground: true });
  }
  await b.close(); console.log('ok');
})();
