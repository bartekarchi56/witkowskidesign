// Renders the Italian app screenshots used by print/guida-avvio-it.html:   node print/guida/shots.js
// Needs a local server on :8765 (python3 -m http.server 8765 from the repo root).
const { chromium } = require('playwright'); const dir = __dirname;
(async () => {
  const b = await chromium.launch();
  async function page(q) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 780 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
    const p = await ctx.newPage();
    await p.addInitScript(() => { localStorage.setItem('timbro:lang', 'it'); localStorage.setItem('timbro:theme', 'light'); });
    await p.goto('http://localhost:8765/owner/' + q);
    await p.addStyleTag({ content: '#demo-tag,#v-today .sample{display:none!important}' });
    await p.waitForTimeout(2200); return p;
  }
  let p = await page(''); await p.screenshot({ path: dir + '/01-benvenuto.png' });
  p = await page('?demo#today'); await p.click('.tabs [data-v=till]'); await p.waitForTimeout(1500); await p.screenshot({ path: dir + '/02-cassa.png' });
  p = await page('?demo#today'); await p.click('.tabs [data-v=people]'); await p.waitForTimeout(800);
  await p.locator('#v-people [data-person]').nth(1).click(); await p.waitForTimeout(900); await p.click('#sh-till'); await p.waitForTimeout(1500); await p.screenshot({ path: dir + '/03-timbro.png' });
  p = await page('?demo#today'); await p.click('.tabs [data-v=people]'); await p.waitForTimeout(800);
  await p.locator('#v-people [data-person]').nth(4).click(); await p.waitForTimeout(900); await p.click('#sh-till'); await p.waitForTimeout(1500); await p.screenshot({ path: dir + '/04-premio.png' });
  p = await page('?demo#today'); await p.click('.tabs [data-v=card]'); await p.waitForTimeout(1500); await p.screenshot({ path: dir + '/05-carta.png' });
  await b.close();
})();
