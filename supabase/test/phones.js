// Till phones: link five, stamp with each, the same phone again, unlink on the phone, remove from the owner's list.
// Same setup as e2e.js (site on SITE, fake-supabase.js on SUPABASE). OUT=folder saves screenshots.
import { createRequire } from 'node:module';
import assert from 'node:assert/strict';
import { pool } from './db.js';
const require = createRequire(import.meta.url);
let chromium;
try { ({ chromium } = require('playwright')); } catch (e) { ({ chromium } = require('/opt/node22/lib/node_modules/playwright')); }
const SITE = process.env.SITE || 'http://localhost:8123/', SUPABASE = process.env.SUPABASE || 'http://localhost:54321';
const email = `phones-${Date.now().toString(36)}@test.local`; let step = 0, bad = 0;
const check = async (m, f) => { try { await f(); console.log(`  ✓ ${++step}. ${m}`); } catch (e) { bad++; console.log(`  ✗ ${++step}. ${m}\n      ${e.message.split('\n').slice(0, 6).join(' ')}`); } };
const browser = await chromium.launch();
async function phone(locale = 'pl-PL', size = { width: 390, height: 844 }) {
  const ctx = await browser.newContext({ locale, viewport: size, deviceScaleFactor: 2 });
  await ctx.route('**/assets/js/config.js*', async r => { const res = await r.fetch(); r.fulfill({ response: res, body: (await res.text()) + `\nCONFIG.supabase = { url: '${SUPABASE}', anonKey: 'test-anon-key' }; CONFIG.walletApi = '';` }); });
  await ctx.addInitScript(() => localStorage.setItem('timbro:owner:tour', '1'));
  const p = await ctx.newPage(); p.setDefaultTimeout(5000); p.on('dialog', d => d.accept()); return p;
}
const shot = async (p, n) => { if (process.env.OUT) await p.screenshot({ path: `${process.env.OUT}/phones-${n}.png` }); };
const o = await phone('pl-PL', { width: 1280, height: 900 });
await o.goto(SITE + 'app/login.html');
await o.evaluate(async e => { await Remote.signUp(e, 'password123', { name: 'Test', business: 'Kawa Test' }); }, email);
await o.goto(SITE + 'app/dashboard.html'); await o.waitForFunction(() => window.Store && Store.remote);
await o.waitForTimeout(600);
const cardId = (await o.evaluate(() => Remote.ownerData())).cards[0].id;
const cust = (await o.evaluate(id => Remote.joinCard(id, { name: 'Anna Test', email: 'a@test.local', phone: '+48 600 100 200', birthDate: '1990-01-01' }), cardId)).id;
const list = async () => (await pool.query('select d.id, d.name, d.last_used from timbro.devices d join timbro.cards c on c.business_id = d.business_id where c.id = $1 order by d.created_at', [cardId])).rows;
const code = () => o.evaluate(async () => (await Remote.linkCode()).code);
const link = async (p, name) => { await p.goto(SITE + 'app/stamper.html?link=' + await code()); await p.waitForSelector('#link:not([hidden])'); await p.fill('#link-form [name=name]', name); await p.click('#link-form [type=submit]'); await p.waitForSelector('#find:not([hidden])'); };
const P = [];
await check('five phones can be linked', async () => { for (const n of ['POS', 'Wiktor', 'Daria', 'Ola', 'Jan']) { const p = await phone(); await link(p, n); P.push(p); } assert.equal((await list()).length, 5); });
await check('every one of them can stamp', async () => { for (const p of P) await p.evaluate(c => Remote.stamp(c, 1), cust); assert.equal((await pool.query('select stamps from timbro.customers where id=$1', [cust])).rows[0].stamps, 5); });
await check('a linked phone stays linked after a reload', async () => { await P[0].reload(); await P[0].waitForSelector('#find:not([hidden])'); });
await check('scanning a new code with a linked phone does not add it twice', async () => { await link(P[2], 'Daria'); await link(P[2], 'Daria'); assert.equal((await list()).length, 5); });
await shot(P[2], 'linked');
await check('"Unlink" on the phone also takes it off the owner\'s list', async () => { await P[3].click('#unlink'); await P[3].waitForSelector('#link:not([hidden])'); await P[3].waitForTimeout(500); assert.equal((await list()).filter(d => d.name === 'Ola').length, 0); });
await check('a used code says so in Polish', async () => { const p = await phone(), c = await code(); await p.goto(SITE + 'app/stamper.html?link=' + c); await p.evaluate(c => Remote.linkDevice(c, 'x').then(() => Remote.unlinkDevice()), c); await p.click('#link-form [type=submit]'); await p.waitForFunction(() => document.querySelector('#link-err').textContent); const m = await p.textContent('#link-err'); await shot(p, 'usedcode'); assert.doesNotMatch(m, /expired|already/); });
await check('the owner removes a phone in the dashboard', async () => {
  await o.goto(SITE + 'app/dashboard.html'); await o.waitForSelector('[data-dev]', { state: 'attached' }); const before = (await list()).length;
  const id = (await list()).find(d => d.name === 'Jan').id; await o.evaluate(id => document.querySelector(`[data-dev="${id}"]`).click(), id); await o.waitForSelector(`[data-dev="${id}"]`, { state: 'detached' }); assert.equal((await list()).length, before - 1); });
await check('the removed phone cannot stamp and asks for a new code', async () => { await P[4].reload(); await P[4].fill('#code-form [name=code]', cust); await P[4].press('#code-form [name=code]', 'Enter'); await P[4].waitForSelector('#link:not([hidden])'); await shot(P[4], 'removed'); assert.doesNotMatch(await P[4].textContent('#link-err'), /is not linked/); });
await check('the stamps it gave stay', async () => assert.equal((await pool.query('select stamps from timbro.customers where id=$1', [cust])).rows[0].stamps, 5));
await browser.close(); await pool.end(); console.log(bad ? `${bad} FAILED` : 'All good.'); process.exit(bad ? 1 : 0);
