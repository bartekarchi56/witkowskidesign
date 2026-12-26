// The first look around the owners' app (owner/tour.js), in demo: only needs the site on SITE. OUT=folder saves screenshots.
import { createRequire } from 'node:module';
import assert from 'node:assert/strict';
const require = createRequire(import.meta.url);
let chromium;
try { ({ chromium } = require('playwright')); } catch (e) { ({ chromium } = require('/opt/node22/lib/node_modules/playwright')); }
const SITE = process.env.SITE || 'http://localhost:8123/', OUT = process.env.OUT;
const browser = await chromium.launch(); let step = 0; const ok = m => console.log(`  ✓ ${++step}. ${m}`);
async function open(lang = 'en', w = 393, h = 852, scheme = 'light') {
  const ctx = await browser.newContext({ locale: 'en-GB', viewport: { width: w, height: h }, isMobile: true, hasTouch: true, colorScheme: scheme, deviceScaleFactor: OUT ? 2 : 1 });
  const p = await ctx.newPage(); p.setDefaultTimeout(5000); p.errors = []; p.on('pageerror', e => p.errors.push(e.message));
  await p.goto(`${SITE}owner/index.html?demo&lang=${lang}`); return p;
}
const settled = p => p.waitForTimeout(520);
const title = p => p.textContent('.tour-b h3'), view = p => p.$eval('.tabs [aria-selected=true]', e => e.dataset.v);
const centre = (p, sel) => p.$eval(sel, e => { const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
// the bubble is on the screen, doesn't cover the bright part, and the bright part is where the button is
const fits = p => p.evaluate(() => { const q = s => document.querySelector(s).getBoundingClientRect(), b = q('.tour-b'), h = q('.tour-hole'); const g = q('.tour-b .go'), k = q('.tour-b .skip'); return { inside: g.right <= b.right - 8 && k.left >= b.left + 8, screen: b.left >= 0 && b.right <= innerWidth && b.top >= 0 && b.bottom <= innerHeight, clear: b.bottom <= h.top + 1 || b.top >= h.bottom - 1, wide: document.documentElement.scrollWidth <= innerWidth }; });
const good = { inside: true, screen: true, clear: true, wide: true };
async function walk() {
  const p = await open(); await p.waitForSelector('.tour-b.on'); await settled(p);
  assert.equal(await title(p), 'Your results'); assert.deepEqual(await fits(p), good); if (OUT) await p.screenshot({ path: `${OUT}/tour-1.png` }); ok('it starts by itself the first time');
  // the chart under the light can be touched; the dark part can't
  await p.touchscreen.tap(...(await centre(p, '#ch-visits'))); await p.waitForTimeout(120); assert.equal(await p.$eval('#ch-visits .chart-tip', e => e.hidden), false); ok('the bright chart answers the finger');
  await p.touchscreen.tap(...(await centre(p, '#t-more'))); await p.waitForTimeout(150); assert.equal(await view(p), 'today'); assert.equal(await title(p), 'Your results'); ok('the dark part does nothing');
  await p.tap('.tour-b .go'); await settled(p); assert.equal(await title(p), 'Your customers');
  let n = 2; for (const [v, next] of [['people', 'Give a stamp'], ['till', 'Your card'], ['card', 'Messages and settings']]) {
    assert.deepEqual(await fits(p), good); if (OUT) await p.screenshot({ path: `${OUT}/tour-${n++}.png` });
    await p.touchscreen.tap(...(await centre(p, '#t-' + v))); await settled(p); assert.equal(await view(p), v); assert.equal(await title(p), next);
  }
  if (OUT) await p.screenshot({ path: `${OUT}/tour-5.png` }); ok('tapping each bright button opens its screen and goes on');
  await p.touchscreen.tap(...(await centre(p, '#t-more'))); await settled(p); assert.equal(await p.$('.tour'), null); assert.equal(await view(p), 'today'); ok('it ends on Today');
  await p.reload(); await p.waitForTimeout(1500); assert.equal(await p.$('.tour'), null); ok('it does not come back');
  await p.tap('.tabs [data-v=more]'); await p.tap('#m-tour'); await p.waitForSelector('.tour-b.on'); await settled(p);
  for (let i = 0; i < 5; i++) { await p.tap('.tour-b .go'); await settled(p); } assert.equal(await p.$('.tour'), null); assert.deepEqual(p.errors, []); ok('More shows it again, and Next is enough to finish');
}
async function skip() {
  const p = await open(); await p.waitForSelector('.tour-b.on'); await settled(p); await p.tap('.tour-b .skip'); await settled(p); assert.equal(await p.$('.tour'), null);
  await p.tap('.tabs [data-v=people]'); assert.equal(await view(p), 'people'); await p.reload(); await p.waitForTimeout(1500); assert.equal(await p.$('.tour'), null); ok('Skip ends it for good');
}
async function sizes() {
  await Promise.all([['ru', 320, 568], ['it', 375, 667], ['pl', 393, 852], ['es', 430, 932, 'dark']].map(async a => {
    const p = await open(...a); await p.waitForSelector('.tour-b.on');
    for (let i = 0; i < 5; i++) { await settled(p); const f = await fits(p); if (OUT) await p.screenshot({ path: `${OUT}/tour-${a[0]}-${i + 1}.png` }); assert.deepEqual(f, good, `${a} step ${i + 1} ${JSON.stringify(f)}`); await p.tap('.tour-b .go'); }
    assert.deepEqual(p.errors, []);
  })); ok('fits from the smallest iPhone to the largest, in every language');
}
try { await Promise.all([walk(), skip(), sizes()]); } catch (e) { console.error('  ✗', e.stack.split('\n').slice(0, 8).join('\n')); process.exitCode = 1; }
finally { await browser.close(); }
