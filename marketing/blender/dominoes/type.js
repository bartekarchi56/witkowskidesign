// Words and end card as transparent layers, in the site's own Archivo.   node type.js   -> out/type/LANG-NAME.png
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const font = fs.readFileSync(path.join(__dirname, '../../../assets/fonts/archivo-latin.woff2')).toString('base64');
const T = {
  en: { a1: 'One coffee', a2: 'leads to the next.', b1: 'Eight visits.', b2: 'One free coffee.', line: 'Loyalty cards in Apple<br>and Google Wallet', pill: '30 days free' },
  it: { a1: 'Un caffè', a2: 'tira l’altro.', b1: 'Otto visite.', b2: 'Un caffè gratis.', line: 'Carte fedeltà in Apple<br>e Google Wallet', pill: '30 giorni gratis' },
};
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); fs.mkdirSync(path.join(__dirname, 'out/type'), { recursive: true });
  for (const [lang, t] of Object.entries(T)) {
    await p.setContent(`<style>@font-face{font-family:A;src:url(data:font/woff2;base64,${font});font-weight:100 900;font-stretch:62% 125%}
    body{margin:0;background:transparent;font-family:A}span{display:inline-block;padding:16px;white-space:nowrap}
    .h{font-weight:800;font-stretch:125%;letter-spacing:-.04em;font-size:94px;line-height:1.1;color:#0a0a0a}.w{color:#fff;font-size:150px}
    .l{font-weight:450;font-size:46px;line-height:1.35;color:#c9c9cf;text-align:center}.p i{display:block;font-style:normal;background:#2b2fff;color:#fff;border-radius:99px;padding:22px 46px;font-weight:700;font-size:42px}
    .u{color:#9a9aa2;font-size:36px;font-weight:500}</style>
    ${['a1', 'a2', 'b1', 'b2'].map(k => `<div><span class=h id=${k}>${t[k]}</span></div>`).join('')}<div><span class="h w" id=name>Timbro</span></div><div><span class=l id=line>${t.line}</span></div>
    <div><span class=p id=pill><i>${t.pill}</i></span></div><div><span class=u id=url>timbro.witkowskidesign.com</span></div>`);
    await p.evaluate(() => document.fonts.ready);
    for (const k of ['a1', 'a2', 'b1', 'b2', 'name', 'line', 'pill', 'url']) await p.locator('#' + k).screenshot({ path: path.join(__dirname, `out/type/${lang}-${k}.png`), omitBackground: true });
  }
  await b.close();
})();
