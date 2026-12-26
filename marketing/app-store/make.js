// App Store screenshots (1320 x 2868, iPhone 6.9"), from the real owners' app with an invented place.
// Serve the repository first (python3 -m http.server 8123), then: node marketing/app-store/make.js [en it pl es ru]
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const SITE = process.env.SITE || 'http://localhost:8123/', OUT = __dirname;
const LANGS = process.argv.slice(2).length ? process.argv.slice(2) : ['en', 'it', 'pl', 'es', 'ru'];
const SHOTS = ['today', 'till', 'times', 'people', 'card', 'more'];
const T = {
  en: ['See who comes back', 'Stamp a card in seconds', 'Know your busiest hours', 'Every customer in one list', 'Your card, your reward', 'Messages that bring people back'],
  it: ['Scopri chi ritorna', 'Un timbro in pochi secondi', 'Le tue ore di punta', 'Tutti i clienti in una lista', 'La tua carta, il tuo premio', 'Messaggi che fanno tornare'],
  pl: ['Zobacz, kto wraca', 'Pieczątka w kilka sekund', 'Poznaj godziny szczytu', 'Wszyscy klienci na jednej liście', 'Twoja karta, Twoja nagroda', 'Wiadomości, po których wracają'],
  es: ['Descubre quién vuelve', 'Un sello en segundos', 'Conoce tus horas punta', 'Todos tus clientes en una lista', 'Tu tarjeta, tu premio', 'Mensajes que hacen volver'],
  ru: ['Узнайте, кто возвращается', 'Штамп за несколько секунд', 'Ваши часы пик', 'Все клиенты в одном списке', 'Ваша карта, ваша награда', 'Сообщения, которые возвращают']
};
const PLACE = 'Bar Mirtillo';   // invented: never a client's name or brand here
const BAR = `<div style="position:fixed;inset:0 0 auto;height:54px;z-index:99;display:flex;justify-content:space-between;align-items:center;padding:14px 34px 0 48px;font:600 17px system-ui;color:var(--ink);pointer-events:none"><span>9:41</span><svg width="70" height="14" viewBox="0 0 70 14" fill="currentColor"><rect x="0" y="9" width="3" height="4" rx="1"/><rect x="5" y="6.5" width="3" height="6.5" rx="1"/><rect x="10" y="3.5" width="3" height="9.5" rx="1"/><rect x="15" y="1" width="3" height="12" rx="1"/><rect x="42" y="1" width="23" height="12" rx="3.6" fill="none" stroke="currentColor" opacity=".45"/><rect x="44" y="3" width="19" height="8" rx="2"/><rect x="66.4" y="5" width="1.8" height="4" rx=".9" opacity=".5"/><path d="M29.5 3.2a9 9 0 0 1 6.3 2.6l-1.5 1.5a6.8 6.8 0 0 0-9.6 0l-1.5-1.5a9 9 0 0 1 6.3-2.6zm0 4a5 5 0 0 1 3.5 1.4L29.5 12.2 26 8.6a5 5 0 0 1 3.5-1.4z"/></svg></div>`;
(async () => {
  const b = await chromium.launch(), errs = [];
  async function lang(l) {
    const ctx = await b.newContext({ viewport: { width: 440, height: 956 }, deviceScaleFactor: 3, isMobile: true, hasTouch: true, colorScheme: 'light', locale: l });
    const p = await ctx.newPage(); p.setDefaultTimeout(8000); p.on('pageerror', e => errs.push(l + ' ' + e.message));
    await p.addInitScript(() => { try { localStorage.setItem('timbro:owner:tour', '1'); } catch (e) {} });
    const url = `${SITE}owner/index.html?demo&lang=${l}`;
    await p.goto(url); await p.waitForSelector('#ch-visits svg');
    await p.evaluate(([l, name]) => { const c = ONBOARD.cardFrom({ type: 'caffe', name, lang: l }); localStorage.setItem('timbro:owner:card', c.id); }, [l, PLACE]);
    await p.goto('about:blank'); await p.goto(url); await p.waitForSelector('#ch-visits svg');
    // the example customers came at different times
    await p.evaluate(() => { const k = 'timbro:v1', d = JSON.parse(localStorage.getItem(k)), id = localStorage.getItem('timbro:owner:card'); let n = 0;
      Object.values(d.customers).filter(c => (c.cardId || c.card) === id).forEach(c => { const h = [0.4, 2, 5, 26, 50, 74, 98, 140][n++ % 8] * 36e5; c.lastVisit = Date.now() - h; c.joinedAt = Date.now() - h - 40 * 864e5; }); localStorage.setItem(k, JSON.stringify(d)); });
    await p.goto('about:blank'); await p.goto(url); await p.waitForSelector('#ch-visits svg');
    const css = ':root{--safe-t:44px!important;--safe-b:22px!important}#demo-tag,#cardsel,#v-today .sample{display:none!important}*{caret-color:transparent!important}';
    await p.addStyleTag({ content: css }); await p.evaluate(h => document.body.insertAdjacentHTML('beforeend', h), BAR);
    const shots = {}, snap = async n => { shots[n] = (await p.screenshot()).toString('base64'); }, tab = async v => { await p.tap(`.tabs [data-v=${v}]`); await p.waitForTimeout(700); };
    await p.waitForTimeout(1300); await snap('today');
    await p.tap('[data-sub=times]'); await p.waitForTimeout(1500);
    // a finger on the busiest day
    const cdp = await ctx.newCDPSession(p), at = await p.$eval('#ch-days', e => { const r = e.getBoundingClientRect(); return { x: r.left + r.width * .66, y: r.top + r.height * .6 }; });
    await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [at] }); await p.waitForTimeout(450); await snap('times'); await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] });
    await tab('people'); await snap('people');
    const code = await p.evaluate(() => { const id = localStorage.getItem('timbro:owner:card'), c = Store.listCustomers(id).find(x => x.stamps === 7); return c.id; });
    await tab('till'); await p.fill('#code-form input', code); await p.tap('#code-form button'); await p.waitForTimeout(1200); await p.evaluate(() => document.activeElement && document.activeElement.blur()); await snap('till');
    await tab('card'); await p.evaluate(() => { const a = [...document.querySelectorAll('#v-card button')].find(b => /^Android$/.test(b.textContent.trim())); if (a) a.parentElement.style.display = 'none'; }); await p.waitForTimeout(500);   // no other phone systems in the store (rule 2.3.10)
    await snap('card');
    await tab('more'); await p.tap('[data-sub=auto]'); await p.waitForTimeout(700); await snap('more');
    // the picture: a line of text over the phone
    const dir = path.join(OUT, l); fs.mkdirSync(dir, { recursive: true });
    const f = await ctx.newPage(); await f.goto(SITE + 'legal/index.html'); await f.setContent(`<style>*{box-sizing:border-box}body{margin:0;width:440px;height:956px;overflow:hidden;background:#F2F2F7;font-family:-apple-system,"SF Pro Display","Inter","Google Sans Flex",system-ui,sans-serif;color:#000}
      h1{height:132px;margin:0;padding:30px 28px 0;display:grid;place-items:center;text-align:center;font-size:35px;line-height:1.1;font-weight:700;letter-spacing:-.025em;text-wrap:balance}
      .ph{width:366px;margin:22px auto 0;padding:9px;border-radius:58px;background:#0b0b0d;box-shadow:0 30px 60px -24px rgba(0,0,0,.35)}.ph img{display:block;width:100%;border-radius:49px}</style><h1></h1><div class="ph"><img></div>`);
    for (const [i, n] of SHOTS.entries()) {
      await f.evaluate(([h, src]) => { document.querySelector('h1').textContent = h; const im = document.querySelector('img'); im.src = 'data:image/png;base64,' + src; return im.decode(); }, [T[l][i], shots[n]]);
      await f.screenshot({ path: path.join(dir, `${i + 1}-${n}.png`) });
    }
    await ctx.close(); console.log(l, 'done');
  }
  for (let i = 0; i < LANGS.length; i += 3) await Promise.all(LANGS.slice(i, i + 3).map(lang));
  console.log('errors', errs); await b.close();
})();
