// The owners' phone app (owner/) logged in, against the local database: link the phone, scan by code, stamp,
// give the reward, the inner screens of More, save the card, a message, the staff phone.
// Same setup as e2e.js (site on SITE, fake-supabase.js on SUPABASE). OUT=folder saves screenshots.
import { createRequire } from 'node:module';
import assert from 'node:assert/strict';
import { pool } from './db.js';
const require = createRequire(import.meta.url);
let chromium;
try { ({ chromium } = require('playwright')); } catch (e) { ({ chromium } = require('/opt/node22/lib/node_modules/playwright')); }
const SITE = process.env.SITE || 'http://localhost:8123/', SUPABASE = process.env.SUPABASE || 'http://localhost:54321';
const email = `app-${Date.now().toString(36)}@test.local`, password = 'password123';
let step = 0; const ok = m => console.log(`  ✓ ${++step}. ${m}`);
const shot = async (p, n) => { if (process.env.OUT) await p.screenshot({ path: `${process.env.OUT}/app-${n}.png` }); };

const browser = await chromium.launch();
async function phone() {
  const ctx = await browser.newContext({ locale: 'en-GB', viewport: { width: 393, height: 852 }, isMobile: true, hasTouch: true });
  await ctx.route('**/assets/js/config.js*', async route => {
    const res = await route.fetch();
    route.fulfill({ response: res, body: (await res.text()) + `\nCONFIG.supabase = { url: '${SUPABASE}', anonKey: 'test-anon-key' }; CONFIG.walletApi = '';` });
  });
  await ctx.addInitScript(() => localStorage.setItem('timbro:owner:tour', '1'));   // the first tour has its own test (tour.js)
  const p = await ctx.newPage(); p.setDefaultTimeout(6000); p.errors = [];
  p.on('pageerror', e => p.errors.push(e.message)); p.on('dialog', d => d.accept());
  return p;
}
const p = await phone();
try {
  // an account with a card and two customers, one of them one stamp short
  await p.goto(SITE + 'owner/index.html?lang=en');
  await p.waitForSelector('.welcome'); await shot(p, 'welcome');
  await p.evaluate(async ([e, w]) => { await Remote.signUp(e, w, { name: 'Test Owner', business: 'Bar Prova' }); }, [email, password]);
  await p.evaluate(async () => { const d = await Remote.ownerData(); Store.attachRemote(d); await Remote.saveCard({ id: 'app-' + Date.now().toString(36), business: 'Bar Prova', title: 'Coffee card', reward: 'a free coffee', stampsNeeded: 5, lang: 'en', type: 'cafe' }); });
  const cardId = (await pool.query('select c.id from timbro.cards c join timbro.businesses b on b.id = c.business_id join auth.users u on u.id = b.owner_id where u.email = $1', [email])).rows[0].id;
  // cards work once a plan is chosen: put the café on its free trial, as Stripe's webhook would
  await pool.query("update timbro.businesses b set billing_status = 'trialing', billing_plan = 'start', billing_period_end = now() + interval '30 days' from auth.users u where u.id = b.owner_id and u.email = $1", [email]);
  await p.reload(); await p.waitForSelector('#v-today .hero2'); await shot(p, 'today');
  assert.equal(await p.textContent('#hd-name'), 'Today'); assert.equal(await p.textContent('#hd-sub'), 'Bar Prova');
  assert.equal(await p.isHidden('#demo-tag'), true);
  ok('logs in and opens on Today');

  await p.tap('.tabs [data-v=people]'); await p.waitForSelector('#v-people .empty'); ok('no customers yet: says how to get the first ones');
  const join = await phone();
  await join.goto(SITE + 'app/card.html?card=' + cardId + '&lang=en');
  const code = await join.evaluate(async id => { const r = await Remote.joinCard(id, { name: 'Giulia Rossi', email: 'giulia@example.com', phone: '+39 333 123 4567', birthDate: '1995-04-12' }); return (r.customer || r).id; }, cardId);
  assert.match(code, /^[A-Z0-9]{5,}$/);

  await p.tap('.tabs [data-v=till]'); await p.waitForSelector('#link-form'); await shot(p, 'link'); await p.tap('#link-form button');
  await p.waitForSelector('#code-form'); ok('this phone is linked to the till');
  await p.fill('#code-form input', 'ZZZZZZ'); await p.tap('#code-form button'); await p.waitForFunction(() => /ZZZZZZ/.test(document.getElementById('till-err').textContent)); ok('a wrong code says so');
  await p.fill('#code-form input', code.toLowerCase()); await p.tap('#code-form button');
  for (let i = 0; i < 5; i++) {
    await p.waitForSelector('#till-main:not([disabled])'); await p.tap('#till-main');
    await p.waitForFunction(n => new RegExp(n < 5 ? `${n}/5` : 'full', 'i').test((document.querySelector('.toast') || {}).textContent), i + 1);
  }
  await p.waitForFunction(() => /reward/i.test(document.getElementById('till-main').textContent)); await shot(p, 'reward');
  await p.waitForSelector('#till-main:not([disabled])'); await p.tap('#till-main'); await p.waitForFunction(() => /given/i.test((document.querySelector('.toast') || {}).textContent));
  const c = (await pool.query('select stamps, redeemed from timbro.customers where id = $1', [code])).rows[0];
  assert.deepEqual({ ...c }, { stamps: 0, redeemed: 1 }); ok('five stamps, the reward is given, the database agrees');
  await p.tap('.tabs [data-v=today]'); await p.tap('.tabs [data-v=till]'); await p.waitForSelector('#code-form'); ok('coming back to the Till: ready for the next customer');

  await p.tap('.tabs [data-v=people]'); await p.waitForSelector('#p-list [data-person]'); await p.tap('#p-list [data-person]'); await p.waitForSelector('.sheet.on .hist'); await shot(p, 'person');
  // drag the sheet down by its handle: it closes
  await p.waitForTimeout(500);
  await p.evaluate(() => { const g = document.querySelector('.sheet .grab'), r = g.getBoundingClientRect(), ev = (t, y) => g.dispatchEvent(new PointerEvent(t, { bubbles: true, pointerId: 1, pointerType: 'touch', clientX: 190, clientY: y })); g.setPointerCapture = () => {}; ev('pointerdown', r.top + 8); ev('pointermove', r.top + 200); ev('pointerup', r.top + 200); });
  await p.waitForFunction(() => !document.getElementById('sheet').classList.contains('on')); ok('a customer opens in a sheet; dragging it down closes it');

  await p.tap('.tabs [data-v=card]'); await p.fill('#c-form [name=reward]', 'a free cake'); await p.tap('#c-save');
  await p.waitForFunction(() => document.getElementById('c-save').disabled); await p.waitForTimeout(500);
  assert.equal((await pool.query("select to_jsonb(c)->>'reward' r from timbro.cards c where id = $1", [cardId])).rows[0].r, 'a free cake'); ok('the card is saved');

  await p.tap('.tabs [data-v=more]');
  assert.deepEqual(await p.$$eval('#v-more [data-page]', x => x.filter(e => !e.hidden).map(e => e.dataset.page)), ['']); await shot(p, 'more');
  await p.tap('[data-sub=auto]'); assert.equal(await p.textContent('#hd-name'), 'Automatic messages');
  await p.tap('[data-msg=friend]'); await p.waitForTimeout(400); await p.tap('[data-edit=close]'); await p.waitForSelector('#me-form'); await p.waitForTimeout(450);
  await p.tap('#me-form button[type=submit]'); await p.waitForTimeout(500);
  assert.equal(await p.textContent('#hd-name'), 'Automatic messages'); assert.equal(await p.isChecked('[data-msg=friend]'), true); ok('automatic messages: switch and edit, and stay on that screen');
  // swipe from the left edge: back to More
  await p.evaluate(() => { const g = document.getElementById('edge'); g.setPointerCapture = () => {}; const ev = (t, x) => g.dispatchEvent(new PointerEvent(t, { bubbles: true, pointerId: 1, pointerType: 'touch', clientX: x, clientY: 400 })); ev('pointerdown', 4); ev('pointermove', 150); ev('pointermove', 300); ev('pointerup', 300); });
  await p.waitForFunction(() => document.getElementById('hd-name').textContent === 'More'); assert.match(await p.textContent('[data-sub=auto]'), /4 on/); ok('a swipe from the edge goes back');
  await p.tap('[data-sub=news]'); await p.fill('#m-news textarea', 'Fresh croissants from 8'); await p.tap('#m-news button'); await p.waitForFunction(() => /On the cards now/.test(document.getElementById('m-news').textContent)); ok('a message goes to the customers');
  await p.tap('#hd-back'); await p.tap('[data-sub=plan]'); await p.waitForFunction(() => /trial/i.test(document.querySelector('[data-page=plan]').textContent)); await shot(p, 'plan'); ok('the plan shows the free trial');
  await p.tap('#hd-back'); await p.tap('[data-sub=phones]'); await p.tap('#m-addphone'); await p.waitForSelector('#m-link .code'); await shot(p, 'phones');
  const link = (await p.textContent('#m-link .code')).trim();
  const staff = await phone(); await staff.goto(SITE + 'owner/index.html?lang=en');
  await staff.evaluate(k => Remote.linkDevice(k, 'Marta'), link); await staff.reload(); await staff.waitForSelector('.staff-foot'); await shot(staff, 'staff');
  assert.equal(await staff.textContent('#hd-name'), 'Bar Prova'); assert.equal(await staff.isVisible('.tabs'), false); ok('a staff phone sees only the till');
  // the first look around, on a real account (the rest of it: tour.js)
  await p.tap('.tabs [data-v=more]'); await p.tap('#m-tour'); await p.waitForSelector('.tour-b.on'); for (let i = 0; i < 5; i++) { await p.waitForTimeout(450); await p.tap('.tour-b .go'); }
  await p.waitForTimeout(400); assert.equal(await p.$('.tour'), null); assert.equal(await p.textContent('#hd-name'), 'Today'); ok('the tour runs on a real account');
  // Profile: the account's details, log out and delete account (only there)
  await p.tap('.tabs [data-v=more]'); assert.match(await p.textContent('.me-row'), /Test Owner/); assert.equal(await p.isVisible('#m-delete'), false);
  await p.tap('[data-sub=profile]'); await p.waitForTimeout(450); assert.equal(await p.textContent('#hd-name'), 'Profile'); assert.ok((await p.textContent('[data-page=profile]')).includes(email)); await shot(p, 'profile'); ok('the profile shows who is logged in');
  await p.tap('#m-delete'); await p.waitForSelector('#del-go'); await p.waitForTimeout(450); await shot(p, 'delete'); await p.tap('#sheet [data-close2]'); await p.waitForTimeout(400);
  assert.equal((await pool.query('select 1 from timbro.cards where id = $1', [cardId])).rowCount, 1); ok('closing the question deletes nothing');
  await p.tap('#m-delete'); await p.waitForSelector('#del-go'); await p.waitForTimeout(450); await p.tap('#del-go'); await p.waitForSelector('.welcome');
  assert.equal((await pool.query('select 1 from timbro.cards where id = $1', [cardId])).rowCount, 0); ok('delete account removes the business and goes back to the start');
  for (const x of [p, join, staff]) assert.deepEqual(x.errors, [], 'no page errors');
  ok('no page errors');
} catch (e) { console.error('  ✗', e.message.split('\n').slice(0, 6).join('\n')); console.error(p.errors); await shot(p, 'fail'); process.exitCode = 1; }
finally { await browser.close(); await pool.end(); }
