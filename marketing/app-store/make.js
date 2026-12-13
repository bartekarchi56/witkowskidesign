const { chromium } = require('playwright');
(async () => {
  const [,, dir, lang] = process.argv; const b = await chromium.launch(); const errs = [];
  async function page(theme) {
    const ctx = await b.newContext({ viewport: { width: 440, height: 956 }, deviceScaleFactor: 3, isMobile: true, hasTouch: true });
    const p = await ctx.newPage(); p.on('pageerror', e => errs.push(e.message));
    await p.addInitScript(([t, l]) => { localStorage.setItem('timbro:lang', l); localStorage.setItem('timbro:theme', t); }, [theme, lang]);
    await p.goto('http://localhost:8765/owner/?demo#today'); await p.addStyleTag({ content: '#demo-tag,#v-today .sample{display:none!important}' }); await p.waitForTimeout(2500); return p;
  }
  const shot = async (p, n) => { await p.waitForTimeout(1800); await p.screenshot({ path: `${dir}/${lang}-${n}.png` }); };
  let p = await page('light'); await shot(p, '1-today-light');
  await p.click('.tabs [data-v=people]'); await shot(p, '3-customers');
  p = await page('light');
  await p.click('.tabs [data-v=card]'); await shot(p, '5-card');
  p = await page('dark'); await shot(p, '2-today-dark');
  await p.evaluate(() => { const e = document.querySelector('.wk'); e && e.scrollIntoView({ block: 'center' }); }); await shot(p, '6-weeks-dark');
  await p.click('.tabs [data-v=till]'); await shot(p, '7-till-dark');
  console.log('errors', errs); await b.close();
})();
