// Touching the charts with a real finger (browser touch events): tap, slide, scroll. Owners' app in demo and the
// dashboard's results. Only needs the site on SITE (no database). OUT=folder saves screenshots.
import { createRequire } from 'node:module';
import assert from 'node:assert/strict';
const require = createRequire(import.meta.url);
let chromium;
try { ({ chromium } = require('playwright')); } catch (e) { ({ chromium } = require('/opt/node22/lib/node_modules/playwright')); }
const SITE = process.env.SITE || 'http://localhost:8123/';
let step = 0; const ok = m => console.log(`  ✓ ${++step}. ${m}`);
const browser = await chromium.launch();
async function open(url) {
  const ctx = await browser.newContext({ locale: 'en-GB', viewport: { width: 393, height: 852 }, isMobile: true, hasTouch: true, deviceScaleFactor: process.env.OUT ? 2 : 1 });
  await ctx.addInitScript(() => localStorage.setItem('timbro:owner:tour', '1'));   // the first tour has its own test (tour.js)
  const p = await ctx.newPage(); p.setDefaultTimeout(6000); p.errors = []; p.on('pageerror', e => p.errors.push(e.message));
  await p.goto(SITE + url); const cdp = await ctx.newCDPSession(p);
  const send = (type, x, y) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints: type === 'touchEnd' ? [] : [{ x, y }] });
  p.down = (x, y) => send('touchStart', x, y); p.up = () => send('touchEnd');
  // moves in small steps, like a finger; each(x, y) runs after every step
  p.move = async (x0, y0, x1, y1, n = 12, each) => { for (let i = 1; i <= n; i++) { await send('touchMove', x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n); await p.waitForTimeout(16); if (each) await each(); } };
  p.box = async sel => { await p.$eval(sel, e => e.scrollIntoView({ block: 'center', behavior: 'instant' })); await p.waitForTimeout(250); return p.$eval(sel, e => { const r = e.getBoundingClientRect(); return { l: r.left, r: r.right, t: r.top, b: r.bottom, w: r.width, h: r.height, cy: r.top + r.height / 2 }; }); };
  p.tip = sel => p.$eval(sel + ' .chart-tip', e => { if (e.hidden) return null; const r = e.getBoundingClientRect(); for (let q = e.parentElement; q; q = q.parentElement) if (q !== document.body && getComputedStyle(q).overflowY === 'hidden' && q.getBoundingClientRect().top > r.top) throw new Error('the bubble is cut off'); return { text: e.textContent, l: r.left, r: r.right, b: r.bottom, first: e.firstChild.textContent }; });
  p.shot = async n => { if (process.env.OUT) await p.screenshot({ path: `${process.env.OUT}/${n}.png` }); };
  return p;
}
async function bars(p, sel, name) {
  const b = await p.box(sel), n = await p.$$eval(sel + ' .col', x => x.length), seen = new Set();
  // from one edge of the card to the other, near the bottom of the bars
  const y = b.b - 45; await p.down(b.l + 4, y);
  await p.move(b.l + 4, y, b.r + 8, y, 60, async () => { const t = await p.tip(sel); if (t) { seen.add(t.text); assert.ok(t.b < y - 30, 'the bubble is above the finger'); assert.ok(t.l >= 0 && t.r <= 393, 'the bubble is on the screen'); } });
  assert.equal(seen.size, n); ok(`${name}: one slide reaches all ${n} bars`);
  const top = await p.evaluate(() => scrollY); await p.move(b.r + 8, y, b.l + b.w / 2, y - 160, 14);
  assert.ok(await p.tip(sel)); assert.equal(await p.evaluate(() => scrollY), top); await p.shot(name.replace(/\W/g, '')); await p.up(); ok(`${name}: the finger can leave the chart, the page stays still`);
}
try {
  const p = await open('owner/index.html?demo&lang=en'); await p.waitForSelector('#ch-visits svg');
  // the haptic ticks are counted
  await p.evaluate(() => { window.ticks = []; const f = ANALYTICS.onScrub; ANALYTICS.onScrub = ph => { ticks.push(ph); f(ph); }; });
  let b = await p.box('#ch-visits'), seen = new Set(), y = b.cy;
  await p.down(b.l + 2, y); await p.move(b.l + 2, y, b.r + 6, y, 90, async () => { const t = await p.tip('#ch-visits'); if (t) { seen.add(t.first); assert.ok(t.b < b.t + 10, 'the bubble stays above the chart'); assert.ok(t.l >= 0 && t.r <= 393); } });
  await p.waitForTimeout(150); await p.shot('visits'); await p.up();
  assert.ok(seen.size >= 29, 'days reached: ' + seen.size); ok(`visits: one slide reaches ${seen.size} days, first to last`);
  const ticks = await p.evaluate(() => ticks); assert.equal(ticks[0], 'start'); assert.equal(ticks.at(-1), 'end'); assert.ok(ticks.length - 2 >= seen.size && ticks.length - 2 <= seen.size + 1); ok('one tick for each new day');
  await p.waitForTimeout(2700); assert.equal(await p.tip('#ch-visits'), null); ok('the bubble goes away by itself');

  b = await p.box('#ch-visits'); let from = await p.evaluate(() => scrollY), any = false; await p.evaluate(() => { ticks = []; });
  await p.down(200, b.cy); await p.move(200, b.cy, 206, b.cy - 220, 14, async () => { any = any || !!await p.tip('#ch-visits'); }); await p.up(); await p.waitForTimeout(300);
  assert.ok(await p.evaluate(() => scrollY) > from + 100); assert.equal(any, false); assert.equal((await p.evaluate(() => ticks)).length, 0); ok('scrolling the page over a chart picks nothing');
  b = await p.box('#ch-visits'); await p.down(200, b.cy); await p.up(); await p.waitForTimeout(80); assert.ok(await p.tip('#ch-visits')); ok('a quick tap still works');
  await p.touchscreen.tap(60, b.t - 60).catch(() => {}); await p.waitForTimeout(60); assert.equal(await p.tip('#ch-visits'), null); ok('a tap elsewhere closes it');

  // the period control: slide from 30 days to 90 and let go
  await p.evaluate(() => scrollTo(0, 0)); await p.waitForTimeout(200);
  const on = () => p.$eval('.range [aria-pressed=true]', e => e.dataset.days), at = d => p.$eval(`[data-days="${d}"]`, e => { const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
  assert.equal(await on(), '30'); const a = await at(30), z = await at(90);
  await p.down(...a); await p.move(...a, ...z, 10); assert.equal(await on(), '90'); await p.up(); await p.waitForTimeout(400); assert.equal(await on(), '90');
  await p.touchscreen.tap(...(await at(7))); await p.waitForTimeout(300); assert.equal(await on(), '7'); await p.touchscreen.tap(...(await at(30))); await p.waitForTimeout(300); ok('the period: slide or tap');

  await p.tap('[data-sub=times]'); await p.waitForSelector('#ch-hours svg'); await p.waitForTimeout(1200);
  await bars(p, '#ch-hours', 'hours'); await bars(p, '#ch-days', 'days');
  b = await p.box('.wk-plot'); await p.waitForTimeout(1200); const weeks = new Set(), n = await p.$$eval('.wk-b', x => x.length);
  await p.down(b.l, b.b + 15); await p.move(b.l, b.b + 15, b.r + 4, b.b + 15, 90, async () => weeks.add(await p.textContent('.wk-lab'))); await p.shot('weeks'); await p.up();
  assert.equal(weeks.size, n); ok(`weeks: one slide reaches all ${n}, also with the finger just under the bars`);
  assert.deepEqual(p.errors, []);

  const d = await open('app/dashboard.html?demo&card=the-coffee&lang=en#results'); await d.waitForSelector('#ch-days svg'); await d.waitForTimeout(1500);
  await bars(d, '#ch-days', 'dashboard days'); assert.deepEqual(d.errors, []); ok('no page errors');
} catch (e) { console.error('  ✗', e.stack.split('\n').slice(0, 8).join('\n')); process.exitCode = 1; }
finally { await browser.close(); }
