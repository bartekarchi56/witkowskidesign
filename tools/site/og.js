// The pictures WhatsApp, Instagram and Facebook show with a shared link: assets/og/*.jpg, 1200 x 630.
// node tools/site/og.js   (run again after a price change)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '../..'), OUT = path.join(ROOT, 'assets/og');
const photo = 'data:image/jpeg;base64,' + fs.readFileSync(path.join(ROOT, 'wizytowki/img/scan.jpg')).toString('base64');
const plan = (n, who, p, pop) => `<div class="plan ${pop}"><b>${n}</b><span>${who}</span><strong>€${p}</strong><span>a month</span></div>`;
const PAGES = {
  'pricing': ['Loyalty cards from €15 a month.', 'The first 30 days are free', `<div class="plans">${plan('Start', '1 location', 15, '')}${plan('Pro', 'Up to 3 locations', 29, 'pop')}</div>`],
  'gift-cards': ['Gift cards your café sells online.', 'In Apple Wallet and Google Wallet', '<div class="gift back"></div><div class="gift"><p><span>Caffè Aurora</span><span>Gift card</span></p><strong>€50</strong><small>In the Wallet, ready to spend</small></div>'],
  'business-cards': ['Wizytówka w&nbsp;telefonie.', 'Apple Wallet i Google Wallet', `<div class="photo" style="background-image:url(${photo})"></div>`]
};
const html = ([h, s, art]) => `<!doctype html><meta charset="utf-8"><style>
*{box-sizing:border-box;margin:0}body{width:1200px;height:630px;background:#F2F2F7;font-family:"Inter Display","Inter",sans-serif;color:#000;position:relative;overflow:hidden}
.brand{position:absolute;left:72px;top:64px;display:flex;align-items:center;gap:14px;font-weight:700;font-size:34px;letter-spacing:-.03em}.brand i{width:38px;height:38px;border-radius:50%;background:#2B32FF;position:relative}.brand i:after{content:"";position:absolute;inset:6px;border-radius:50%;border:2.4px solid rgba(255,255,255,.75)}
.t{position:absolute;left:72px;bottom:68px;width:520px}h1{font-size:74px;line-height:1.02;letter-spacing:-.045em;font-weight:700;text-wrap:balance}.t p{margin-top:24px;font-size:29px;color:#3C3C43;letter-spacing:-.01em}
.art{position:absolute;right:0;top:0;width:560px;height:630px;display:grid;place-items:center}
.plans{display:flex;gap:18px;margin-right:36px}.plan{width:236px;height:330px;background:#fff;border-radius:30px;padding:30px 28px;display:flex;flex-direction:column}.plan b{font-size:34px;letter-spacing:-.03em}.plan span{font-size:21px;color:#6A6A70;margin-top:5px}.plan strong{font-size:92px;line-height:1;letter-spacing:-.055em;margin-top:auto}.plan.pop{background:#2B32FF;color:#fff}.plan.pop span{color:rgba(255,255,255,.82)}
.gift{position:absolute;left:10px;top:170px;width:470px;height:290px;border-radius:32px;background:#2B32FF;color:#fff;padding:32px 36px;transform:rotate(-4deg);display:flex;flex-direction:column;box-shadow:0 40px 60px -34px rgba(20,24,120,.55)}.gift.back{background:#C9CEFF;transform:rotate(5deg) translate(22px,-10px);box-shadow:none}.gift p{display:flex;justify-content:space-between;font-size:23px;font-weight:600}.gift strong{font-size:112px;letter-spacing:-.055em;line-height:1;margin:auto 0 10px}.gift small{font-size:21px;opacity:.85}
.photo{position:absolute;inset:0;background-size:1180px;background-position:-318px 50%}
</style><div class="art">${art}</div><div class="brand"><i></i>Timbro</div><div class="t"><h1>${h}</h1><p>${s}</p></div>`;
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  for (const [n, d] of Object.entries(PAGES)) { await p.setContent(html(d)); await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: path.join(OUT, n + '.jpg'), type: 'jpeg', quality: 88 }); }
  await b.close();
})();
