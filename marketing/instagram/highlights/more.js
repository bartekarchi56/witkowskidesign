// The other seven highlights (stories.html draws "How it works" itself).
// Each story: the shared frame (tag, headline, sub, bullets, CTA, footer) plus a scene drawn in a
// 450x300 box that starts under the sub and is scaled down if a long headline leaves less room.
document.head.insertAdjacentHTML('beforeend', `<style>
.scene{position:absolute}
.scene .abs{position:absolute}
.shop{position:absolute;width:132px;height:128px}
.shop .aw{height:26px;border-radius:8px 8px 4px 4px}
.shop .fr{height:94px;margin:0 6px;background:#F4F1EA;border-radius:0 0 6px 6px;position:relative}
.shop .sg{position:absolute;left:8px;right:8px;top:7px;font:800 10px/1 var(--font);letter-spacing:.06em;text-align:center;color:#1B1B1F}
.shop .wn{position:absolute;left:8px;top:24px;width:64px;height:58px;border-radius:4px;background:linear-gradient(160deg,#BFD3FF,#7E95E6)}
.shop .dr{position:absolute;right:8px;bottom:0;width:36px;height:62px;border-radius:4px 4px 0 0}
.lbl2{font:700 11px/1 var(--font);letter-spacing:.12em;text-transform:uppercase;color:rgba(255,255,255,.7)}
.tile2{background:#fff;color:#0B0B0C;border-radius:18px;box-shadow:0 30px 60px -26px rgba(0,0,0,.6)}
.gc{border-radius:16px;padding:16px 18px;color:#fff;box-shadow:0 30px 60px -24px rgba(0,0,0,.6);position:relative;overflow:hidden}
.gc::after{content:"";position:absolute;right:-40px;top:-40px;width:150px;height:150px;border-radius:50%;background:rgba(255,255,255,.08)}
.gc .t{display:flex;justify-content:space-between;font:700 13px/1 var(--font)}
.gc .t span{font-size:10px;letter-spacing:.14em;opacity:.8}
.gc .a{font:800 44px/1 var(--font);font-stretch:118%;letter-spacing:-.03em;margin-top:18px}
.gc .b{font:600 10px/1 var(--font);letter-spacing:.14em;opacity:.75;margin-top:6px}
.bub{max-width:300px;padding:13px 16px;border-radius:20px;font:600 15px/1.35 var(--font)}
.bub.in{background:#fff;color:#0B0B0C;border-bottom-left-radius:6px}
.bub.out{background:#2B32FF;color:#fff;border-bottom-right-radius:6px;margin-left:auto;box-shadow:0 16px 30px -16px rgba(0,0,0,.6)}
.light .bub.out{background:#0B1066}
.kpi{padding:12px 14px;border-radius:14px;background:#F3F4F8}
.kpi small{display:block;font:600 11px/1 var(--font);color:#777}
.kpi b{display:block;font:800 24px/1 var(--font);font-stretch:112%;letter-spacing:-.02em;margin-top:6px}
.tier{border-radius:20px;padding:18px;box-sizing:border-box}
.tier h5{margin:0;font:800 20px/1 var(--font);font-stretch:118%;letter-spacing:-.02em}
.tier .pp{font:800 42px/1 var(--font);font-stretch:118%;letter-spacing:-.03em;margin-top:14px}
.tier .pp small{font:700 14px/1 var(--font);letter-spacing:0}
.tier p{margin:8px 0 0;font:600 13px/1.35 var(--font)}
.chipx{display:inline-flex;align-items:center;height:34px;padding:0 14px;border-radius:999px;font:800 14px/1 var(--font)}
.x-out{position:absolute;inset:-6px;}
.x-out::before,.x-out::after{content:"";position:absolute;left:50%;top:50%;width:118%;height:6px;border-radius:3px;background:#FF4D5E;transform:translate(-50%,-50%) rotate(28deg);box-shadow:0 4px 10px rgba(0,0,0,.35)}
.x-out::after{transform:translate(-50%,-50%) rotate(-28deg)}
.tick{width:34px;height:34px;border-radius:50%;background:#22C55E;display:grid;place-items:center}
.tick::after{content:"";width:13px;height:7px;border-left:3px solid #fff;border-bottom:3px solid #fff;transform:translateY(-2px) rotate(-45deg)}
.lock{border-radius:31px;height:100%;background:linear-gradient(165deg,#4A51FF 0%,#1B1F8A 50%,#07082A 100%);color:#fff;position:relative}
.lock .tm{position:absolute;left:0;right:0;top:64px;text-align:center;font:300 64px/1 -apple-system,var(--font);letter-spacing:-.02em}
.lock .dt{position:absolute;left:0;right:0;top:44px;text-align:center;font:600 13px/1 var(--font);opacity:.85}
</style>`);

const C = {
  cafe: CAFE,
  cafe8: { ...CAFE, stampsNeeded: 8, stamp: 'ziarno' },
  salon: { business: 'Studio Lina', title: 'Salon card', reward: 'a free blow dry', stampsNeeded: 8, color: '#F7D9E1', ink: '#8A2347', stamp: 'loto', font: 'serif', strip: '' },
  barber: { business: 'Barberia 21', title: 'Barber card', reward: 'a free shave', stampsNeeded: 8, color: '#151515', ink: '#D9B26A', stamp: 'forbici', font: 'wide', strip: '' },
  resto: { business: 'Trattoria Rossa', title: 'Lunch card', reward: 'a free dish or drink', stampsNeeded: 10, color: '#9C1E22', ink: '#FBE9D8', stamp: 'pizza', font: 'serif', strip: '' },
  bakery: { business: 'Forno Dorato', title: 'Bakery card', reward: 'a free croissant', stampsNeeded: 8, color: '#D6A23A', ink: '#2E1F05', stamp: 'cornetto', font: 'sans', strip: '' },
  gelato: { business: 'Gelateria Neve', title: 'Gelato card', reward: 'a free cone', stampsNeeded: 8, color: '#FFE6EE', ink: '#D93A70', stamp: 'cono', font: 'sans', strip: '' }
};
const card = (c, n, w, css = '', full = false) => `<div class="abs" style="width:${w}px;${css}">${pass(c, n, { compact: !full })}</div>`;
const cardS = (c, n, w, k, css = '') => `<div class="abs" style="${css}"><div style="width:${w}px;transform:scale(${k});transform-origin:left top">${pass(c, n, { compact: true })}</div></div>`;
const giftCard = (amount, w, css = '', o = {}) => `<div class="gc abs" style="width:${w}px;box-sizing:border-box;background:${o.bg || 'linear-gradient(140deg,#D7263D,#8E1022)'};${css}">
  <div class="t">${esc(o.biz || 'Caffè Aurora')}<span>GIFT CARD</span></div><div class="a">${amount}</div><div class="b">${esc(o.label || 'BALANCE')}</div>
  ${o.qr ? `<div style="position:absolute;right:16px;bottom:16px;width:58px;background:#fff;border-radius:8px;padding:5px">${UI.qrSvg('G-58RK2')}</div>` : ''}</div>`;
const phone = (css, inner, r = 31) => `<div class="ph" style="${css}"><div class="scr" style="border-radius:${r}px">${inner}</div></div>`;
const svgPin = (x, y, c = '#E8B04A', label = '') => `<div class="abs" style="left:${x - 13}px;top:${y - 34}px;width:26px;text-align:center"><svg width="26" height="34" viewBox="0 0 26 34"><path d="M13 33C13 33 2 20 2 12.5A11 11 0 0 1 24 12.5C24 20 13 33 13 33Z" fill="${c}" stroke="#fff" stroke-width="2"/><circle cx="13" cy="12.5" r="4" fill="#fff"/></svg>${label ? `<div style="position:absolute;left:50%;top:36px;transform:translateX(-50%);white-space:nowrap;font:700 11px/1 var(--font);padding:5px 8px;border-radius:999px;background:rgba(6,10,44,.75)">${label}</div>` : ''}</div>`;

// Frame + scene box under the header; returns nothing (drawn into #stage).
async function story(o, scene) {
  frame({ ...o, by: o.by || 624 });
  await document.fonts.ready;   // measure with the real font, not the fallback
  const head = stage.querySelector('.col h1').parentElement;
  const top = Math.ceil(head.getBoundingClientRect().bottom) + (o.gap || 22);
  const room = (o.by || 624) - 20 - top, h = o.sh || 300, k = Math.min(1, room / h);
  el(`<div class="scene" style="left:45px;top:${top}px;width:450px;height:${h}px;transform:scale(${k.toFixed(3)});transform-origin:left top">${scene}</div>`);
}

Object.assign(SETS, {
  clients: [
    () => story({ tone: 'dark', tag: 'CLIENTS', h: 'Who it’s for.', sub: 'Cafés, salons, barbers, restaurants, bakeries, gelato.', bullets: ['Independent businesses', 'One location or many', 'Ready from day one'] },
      [['CAFÉ', '#4A2E21', '#C98B4B'], ['SALON', '#E58AA6', '#F7D9E1'], ['BARBER', '#151515', '#D9B26A'], ['TRATTORIA', '#9C1E22', '#F2C9A5'], ['BAKERY', '#C68A1E', '#F3D9A0'], ['GELATO', '#5BC0BE', '#FFE6EE']]
        .map(([n, a, b], i) => `<div class="shop" style="left:${(i % 3) * 159}px;top:${Math.floor(i / 3) * 150}px">
          <div class="aw" style="background:repeating-linear-gradient(90deg,${a} 0 14px,${b} 14px 28px)"></div>
          <div class="fr"><div class="sg">${n}</div><div class="wn"></div><div class="dr" style="background:${a}"></div></div></div>`).join('')),
    () => story({ tone: 'light', tag: 'CLIENTS', h: 'Real examples.', sub: 'Every card in the business’s own colours.', bullets: ['Your logo and colours', 'Your stamp and reward', 'Free preview before you start'], sh: 430 },
      card(C.bakery, 5, 330, 'left:60px;top:0') + card(C.resto, 7, 330, 'left:60px;top:54px')
      + card(C.salon, 4, 330, 'left:60px;top:108px') + card(C.cafe, 7, 330, 'left:60px;top:162px')),
    () => story({ tone: 'dark', tag: 'CLIENTS', h: 'Join in minutes.', sub: 'Three steps, and the first customer can scan.', bullets: ['Create your card online', 'Print your QR poster', 'Customers scan and save'] },
      [['1', 'Create', `<div class="abs" style="left:14px;right:14px;top:58px;height:74px;border-radius:8px;background:#EDEEF3;padding:8px;box-sizing:border-box"><div style="height:46px;border-radius:6px;background:#4A2E21"></div><div style="height:6px;width:60%;border-radius:3px;background:#C9CBD6;margin-top:7px"></div></div>`],
       ['2', 'Print', `<div class="abs" style="left:30px;right:30px;top:52px;height:86px;border-radius:6px;background:#fff;border:1.5px solid #E1E2EA;padding:8px;box-sizing:border-box">${UI.qrSvg(CONFIG.siteUrl)}</div>`],
       ['3', 'Scan', `<div class="abs" style="left:40px;width:62px;top:46px;height:98px;border-radius:14px;background:#0B0B0C;padding:4px;box-sizing:border-box"><div style="height:100%;border-radius:11px;background:#F2F2F7;display:grid;place-items:center"><div style="width:44px;height:28px;border-radius:5px;background:#4A2E21"></div></div></div>`]]
        .map(([n, t, art], i) => `<div class="tile2 abs" style="left:${i * 155}px;top:${i * 34}px;width:140px;height:196px">
          <div class="abs" style="left:14px;top:14px;font:800 30px/1 var(--font);font-stretch:118%;color:#2B32FF">${n}</div>
          <div class="abs" style="left:46px;top:22px;font:800 15px/1 var(--font)">${t}</div>${art}</div>`).join('')),
    () => story({ tone: 'light', tag: 'CLIENTS', h: 'Start today.', sub: 'The poster goes on your counter tomorrow.', bullets: ['30 days free', 'No charge at first', 'Cancel anytime'] },
      `<div class="abs" style="left:-45px;right:-45px;top:230px;height:70px;background:linear-gradient(180deg,#8A5A36,#5C3A22);box-shadow:0 -6px 0 #A9744A inset"></div>
       <div class="poster abs" style="left:150px;top:6px;width:150px;padding:14px;transform:perspective(600px) rotateX(4deg)"><h4 style="font-size:18px">Collect 10 stamps.</h4><p>Caffè Aurora</p><div class="q">${UI.qrSvg(CONFIG.siteUrl)}</div><small>Scan with your camera</small></div>
       <div class="abs" style="left:304px;top:196px;width:46px;height:38px;border-radius:0 0 14px 14px;background:#fff;box-shadow:inset 0 -6px 0 #E9E5DE"></div>
       <div class="abs" style="left:346px;top:204px;width:14px;height:18px;border:4px solid #fff;border-left:0;border-radius:0 10px 10px 0"></div>
       <div class="abs" style="left:296px;top:230px;width:62px;height:6px;border-radius:3px;background:#fff"></div>
       <div class="abs" style="left:40px;top:176px;width:70px;height:58px;border-radius:10px 10px 4px 4px;background:#2B2B33"><div style="margin:8px;height:22px;border-radius:4px;background:#5DFFB0;opacity:.85"></div></div>`)
  ],

  gift: [
    () => story({ tone: 'dark', tag: 'GIFT CARDS', h: 'Gift card in Wallet.', sub: 'Customers buy it, the person they give it to saves it. No app.', bullets: ['Apple and Google Wallet', 'Balance updates on the card', 'Show the QR in store'] },
      phone('left:250px;top:-6px;width:150px;height:306px;border-radius:30px;padding:7px', `<div style="padding:40px 9px 0"><div class="wl" style="font-size:15px;margin:0 2px 10px">Wallet</div>${giftCard('€50', 132, 'position:relative', { qr: false })}
        <div style="margin:10px auto 0;width:60px;background:#fff;border-radius:8px;padding:6px;box-shadow:0 2px 6px rgba(0,0,0,.1)">${UI.qrSvg('G-58RK2')}</div><div style="text-align:center;font:600 9px/1 var(--font);color:#777;margin-top:6px">Show at the till</div></div>`, 24)
      + `<div class="abs" style="left:0;top:40px;width:200px"><div class="lbl2">Balance</div><div style="font:800 58px/1 var(--font);font-stretch:118%;letter-spacing:-.03em;margin-top:8px">€50</div><div style="font:600 14px/1.4 var(--font);color:rgba(255,255,255,.75);margin-top:10px">From Marco, for Giulia.<br>Happy birthday!</div></div>`),
    () => story({ tone: 'light', tag: 'GIFT CARDS', h: 'For every occasion.', sub: 'One gift card, three different reasons to give it.', bullets: ['Birthdays', 'Thank you gifts', 'Company gifts for staff'] },
      `<svg class="abs" style="left:0;top:40px" width="130" height="150" viewBox="0 0 130 150"><rect x="14" y="70" width="102" height="70" rx="10" fill="#FFF3F6"/><rect x="14" y="96" width="102" height="10" fill="#F28AA8"/><rect x="26" y="40" width="78" height="34" rx="8" fill="#FFE2EA"/><path d="M26 56q13 10 26 0t26 0t26 0" fill="none" stroke="#F28AA8" stroke-width="5"/>${[42, 65, 88].map(x => `<rect x="${x - 3}" y="18" width="6" height="24" rx="2" fill="#fff"/><ellipse cx="${x}" cy="12" rx="4" ry="7" fill="#E8B04A"/>`).join('')}</svg>
       <svg class="abs" style="left:158px;top:66px" width="136" height="100" viewBox="0 0 136 100"><rect x="2" y="2" width="132" height="94" rx="10" fill="#FFF8EC"/><path d="M4 8l64 46 64-46" fill="none" stroke="#E3CFA8" stroke-width="4"/><circle cx="68" cy="56" r="15" fill="#C8102E"/><path d="M61 55q7 9 14 0" stroke="#fff" stroke-width="3" fill="none"/></svg>
       <svg class="abs" style="left:322px;top:22px" width="120" height="168" viewBox="0 0 120 168"><rect x="14" y="20" width="92" height="146" rx="6" fill="#E9ECF7"/><rect x="40" y="4" width="40" height="18" rx="3" fill="#C9CEE6"/>${[0, 1, 2, 3, 4].map(r => [0, 1, 2].map(c => `<rect x="${26 + c * 26}" y="${34 + r * 24}" width="16" height="14" rx="2" fill="${(r + c) % 3 ? '#8FA0E8' : '#E8B04A'}"/>`).join('')).join('')}<rect x="48" y="140" width="24" height="26" rx="2" fill="#2B32FF"/></svg>
       ${['Birthday', 'Thank you', 'Company'].map((t, i) => `<div class="abs lbl2" style="left:${[16, 178, 336][i]}px;top:214px;color:#fff">${t}</div>`).join('')}`),
    () => story({ tone: 'dark', tag: 'GIFT CARDS', h: 'You see everything.', sub: 'Every gift card sold, spent and still open, in your dashboard.', bullets: ['Sold this month', 'Balance still open', 'Redeemed in store'] },
      `<div class="tile2 abs" style="left:0;top:0;width:450px;height:286px;padding:18px;box-sizing:border-box">
        <div style="display:flex;justify-content:space-between;align-items:baseline"><b style="font:800 18px/1 var(--font)">Gift cards · December</b><span style="font:600 11px/1 var(--font);color:#999">Example</span></div>
        <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:14px">
          <div class="kpi"><small>Sold</small><b>€1,250</b></div><div class="kpi"><small>Still open</small><b style="color:#2B32FF">€480</b></div><div class="kpi"><small>Redeemed</small><b style="color:#16A34A">€770</b></div></div>
        <div style="display:flex;height:16px;border-radius:8px;overflow:hidden;margin-top:18px"><i style="width:61.6%;background:#16A34A"></i><i style="flex:1;background:#2B32FF"></i></div>
        <div style="display:flex;gap:16px;margin-top:10px;font:600 12px/1 var(--font);color:#555"><span>● Redeemed 62%</span><span style="color:#2B32FF">● Open 38%</span></div>
        ${[['Giulia R.', '€50', '€12 left'], ['Studio Lina team', '€200', 'Open']].map(([n, a, st]) => `<div style="display:flex;justify-content:space-between;font:600 13px/1 var(--font);padding:11px 0 0;margin-top:10px;border-top:1px solid #EEE"><span>${n}</span><span>${a} · <span style="color:#777">${st}</span></span></div>`).join('')}</div>`),
    () => story({ tone: 'light', tag: 'GIFT CARDS', h: 'Christmas ready.', sub: 'The easiest present to send this December.', bullets: ['Sell online and in store', 'Send a gift in one minute', 'Never lost like paper'] },
      `<svg class="abs" style="left:0;top:0" width="190" height="300" viewBox="0 0 190 300"><polygon points="95,16 150,96 40,96" fill="#0F7A4A"/><polygon points="95,60 166,166 24,166" fill="#0C6B40"/><polygon points="95,120 182,246 8,246" fill="#0A5C37"/><rect x="82" y="246" width="26" height="40" fill="#6B3E1E"/><polygon points="95,2 100,14 113,14 103,22 107,34 95,27 83,34 87,22 77,14 90,14" fill="#E8B04A"/>${[[70, 130], [122, 186], [60, 210], [130, 90]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="7" fill="#E8B04A"/>`).join('')}</svg>
       <div class="abs" style="left:96px;top:150px;width:2px;height:30px;background:#E8B04A"></div>
       ${giftCard('€50', 140, 'left:28px;top:178px;transform:rotate(-6deg);padding:12px 14px', { label: 'GIFT CARD' })}
       ${[['€25', 30], ['€50', 108], ['€100', 186]].map(([a, y]) => `<div class="chipx abs" style="left:236px;top:${y}px;width:190px;height:62px;border-radius:16px;background:#fff;color:#0B1066;font-size:28px;font-stretch:118%;justify-content:space-between;box-sizing:border-box;padding:0 20px">${a}<span style="font:700 11px/1 var(--font);letter-spacing:.12em;color:#999">GIFT</span></div>`).join('')}`)
  ],

  business: [
    () => story({ tone: 'dark', tag: 'FOR BUSINESSES', h: 'Why Timbro.', sub: 'Regulars come back more often when the card is on their phone.', bullets: ['More repeat visits', 'Fill quiet days and hours', 'Know who your regulars are'] },
      `<div class="tile2 abs" style="left:0;top:0;width:450px;height:280px;padding:18px;box-sizing:border-box">
        <div style="display:flex;justify-content:space-between"><b style="font:800 17px/1 var(--font)">Returning customers</b><span style="font:600 11px/1 var(--font);color:#999">Example</span></div>
        <svg style="margin-top:12px" width="414" height="200" viewBox="0 0 414 200">${[40, 90, 140].map(y => `<line x1="0" x2="414" y1="${y}" y2="${y}" stroke="#EEE"/>`).join('')}
          <path d="M0 170 C60 166 90 150 140 138 S230 100 280 76 S370 30 414 18 L414 190 L0 190Z" fill="rgba(43,50,255,.12)"/>
          <path d="M0 170 C60 166 90 150 140 138 S230 100 280 76 S370 30 414 18" fill="none" stroke="#2B32FF" stroke-width="5" stroke-linecap="round"/>
          <circle cx="414" cy="18" r="0"/><line x1="140" x2="140" y1="10" y2="190" stroke="#E8B04A" stroke-dasharray="5 5" stroke-width="2"/>
          <text x="148" y="24" font-family="Archivo, sans-serif" font-weight="700" font-size="12" fill="#B07A12">Timbro starts</text></svg></div>`),
    () => story({ tone: 'light', tag: 'FOR BUSINESSES', h: 'Your dashboard.', sub: 'See what the card does for you, every week.', bullets: ['Visits and stamps', 'Rewards given', 'Customers who stopped coming'] },
      `<div class="abs" style="left:0;top:0;width:450px;height:268px;border-radius:14px;background:#0B0B0C;padding:10px;box-sizing:border-box;box-shadow:0 30px 60px -24px rgba(0,0,0,.6)">
        <div style="height:100%;border-radius:8px;background:#fff;color:#0B0B0C;padding:14px;box-sizing:border-box">
          <div style="display:flex;justify-content:space-between"><b style="font:800 15px/1 var(--font)">Caffè Aurora · this month</b><span style="font:600 10px/1 var(--font);color:#999">Example</span></div>
          <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:12px"><div class="kpi"><small>Visits</small><b>1,284</b></div><div class="kpi"><small>Rewards given</small><b>96</b></div><div class="kpi"><small>Not back in 3 weeks</small><b style="color:#D7263D">31</b></div></div>
          <div style="display:flex;align-items:flex-end;gap:9px;height:100px;margin-top:14px">${[46, 52, 40, 61, 58, 72, 66, 80, 74, 88, 84, 96].map((v, i) => `<i style="flex:1;height:${v}%;border-radius:4px 4px 0 0;background:${i > 8 ? '#2B32FF' : '#C9CDF8'}"></i>`).join('')}</div></div></div>
       <div class="abs" style="left:175px;top:268px;width:100px;height:14px;background:linear-gradient(#2A2A30,#141418);clip-path:polygon(10% 0,90% 0,100% 100%,0 100%)"></div>`),
    () => story({ tone: 'dark', tag: 'FOR BUSINESSES', h: 'Simple pricing.', sub: 'Prices per location, without VAT. First 30 days free.', bullets: ['No setup fee', 'No contract', 'Cancel anytime'] },
      `<div class="tier tile2 abs" style="left:0;top:0;width:212px;height:262px"><h5>Start</h5><div class="pp">€19<small> /month</small></div><p style="color:#555">or €190 a year<br>1 location</p><div class="chipx" style="position:absolute;left:18px;bottom:18px;background:#EEF0FF;color:#2B32FF">Loyalty card</div></div>
       <div class="tier abs" style="left:238px;top:0;width:212px;height:262px;background:#2B32FF;box-shadow:0 30px 60px -24px rgba(0,0,0,.6)"><h5>Pro</h5><div class="pp">€39<small> /month</small></div><p style="color:rgba(255,255,255,.85)">or €390 a year<br>1 location, extra ones cost less</p><div class="chipx" style="position:absolute;left:18px;bottom:18px;background:var(--gold);color:#2A1C00">Most features</div></div>`),
    () => story({ tone: 'light', tag: 'FOR BUSINESSES', h: 'Milan pilot.', sub: 'I’m signing up the first Milan businesses in person.', bullets: ['I visit you in person in Milan', 'Free preview with your logo', 'Start before Christmas'] },
      `<div class="abs" style="left:0;top:0;width:450px;height:286px;border-radius:20px;background:#0A0F55;overflow:hidden;box-shadow:0 30px 60px -24px rgba(0,0,0,.6)">
        <svg width="450" height="286" viewBox="0 0 450 286"><circle cx="225" cy="150" r="200" fill="none" stroke="rgba(255,255,255,.14)" stroke-width="10"/><circle cx="225" cy="150" r="118" fill="none" stroke="rgba(255,255,255,.18)" stroke-width="8"/><circle cx="225" cy="150" r="56" fill="none" stroke="rgba(255,255,255,.22)" stroke-width="6"/>
          ${[[0, 40, 450, 260], [60, 0, 380, 286], [0, 220, 450, 70], [300, 0, 150, 286]].map(([a, b, c, d]) => `<line x1="${a}" y1="${b}" x2="${c}" y2="${d}" stroke="rgba(255,255,255,.1)" stroke-width="5"/>`).join('')}
          <path d="M0 270 L150 196 L196 180" stroke="#4FA3FF" stroke-width="7" fill="none" opacity=".7"/><text x="30" y="262" font-family="Archivo,sans-serif" font-size="11" font-weight="700" fill="#8FC2FF">Navigli</text>
          <text x="242" y="170" font-family="Archivo,sans-serif" font-size="11" font-weight="700" fill="rgba(255,255,255,.75)">Duomo</text></svg>
        ${svgPin(225, 156, '#E8B04A')}${svgPin(150, 92, '#fff')}${svgPin(318, 110, '#fff')}${svgPin(290, 216, '#fff')}${svgPin(120, 200, '#fff')}${svgPin(360, 60, '#fff')}</div>`)
  ],

  notif: [
    () => story({ tone: 'dark', tag: 'NOTIFICATIONS', h: 'On their lock screen.', sub: 'Your message lands where they look 100 times a day.', bullets: ['A message on the screen they check', 'Quiet day offers', 'No app needed'] },
      phone('left:0;top:-10px;width:150px;height:310px;border-radius:30px;padding:7px', `<div class="lock"><div class="dt">Tuesday 14 January</div><div class="tm" style="font-size:52px;top:62px">9:41</div></div>`, 24)
      + `<div class="notif abs" style="left:96px;top:150px;width:330px;box-sizing:border-box;padding:14px 16px"><div class="ic">A</div><div><b>Caffè Aurora</b><span>Double stamps today ☕ Come by before 12.</span></div><small>now</small></div>`),
    () => story({ tone: 'light', tag: 'NOTIFICATIONS', h: 'Walk past reminder.', sub: 'Near your shop, their card shows up on the lock screen.', bullets: ['Near your shop', 'A gentle reminder', 'They remember you'] },
      `<div class="abs" style="left:0;top:0;width:450px;height:286px;border-radius:20px;background:#E9ECF5;overflow:hidden">
        <svg width="450" height="286" viewBox="0 0 450 286">${[50, 140, 230].map(y => `<rect x="0" y="${y}" width="450" height="22" fill="#fff"/>`).join('')}${[70, 210, 350].map(x => `<rect x="${x}" y="0" width="22" height="286" fill="#fff"/>`).join('')}
          <circle cx="160" cy="150" r="74" fill="rgba(43,50,255,.12)" stroke="#2B32FF" stroke-width="2" stroke-dasharray="6 6"/>
          <path d="M440 151 L290 151 L232 151" stroke="#2B32FF" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round"/></svg>
        ${svgPin(160, 150, '#4A2E21')}<div class="abs" style="left:216px;top:139px;width:24px;height:24px;border-radius:50%;background:#2B32FF;border:4px solid #fff;box-shadow:0 4px 10px rgba(0,0,0,.3)"></div>
        <div class="notif abs" style="left:196px;top:18px;width:238px;box-sizing:border-box"><div class="ic">A</div><div><b>Caffè Aurora</b><span>You’re close: 2 stamps to a free coffee.</span></div></div></div>`),
    () => story({ tone: 'dark', tag: 'NOTIFICATIONS', h: 'Win them back.', sub: 'Three weeks without a visit? The card writes to them.', bullets: ['Away 3 weeks', 'Automatic reminder', 'Brings them back'] },
      `<div class="abs" style="left:0;top:0;width:450px"><div class="lbl2" style="margin-bottom:14px">Last visit · 21 days ago</div>
        <div class="bub in">We miss you, Giulia. A free coffee is waiting at Caffè Aurora ☕</div>
        <div class="lbl2" style="margin-top:26px">Next morning</div>
        <div style="display:flex;align-items:center;gap:12px;margin-top:12px"><div class="tick"></div><b style="font:700 17px/1.2 var(--font)">Giulia is back. Stamp added.</b></div></div>`),
    () => story({ tone: 'light', tag: 'NOTIFICATIONS', h: 'Quiet hours.', sub: 'Tuesday afternoon empty? Double stamps fill it.', bullets: ['Double stamps in slow hours', 'Fill empty tables', 'You choose the day and time'] },
      `<svg class="abs" style="left:0;top:0" width="250" height="250" viewBox="0 0 250 250"><circle cx="125" cy="125" r="118" fill="#fff"/>
        <path d="M125 125 L${125 + 104 * Math.sin(Math.PI * 2 * 2 / 12)} ${125 - 104 * Math.cos(Math.PI * 2 * 2 / 12)} A104 104 0 0 1 ${125 + 104 * Math.sin(Math.PI * 2 * 5 / 12)} ${125 - 104 * Math.cos(Math.PI * 2 * 5 / 12)} Z" fill="rgba(232,176,74,.45)"/>
        ${Array.from({ length: 12 }, (_, i) => { const a = Math.PI * 2 * i / 12; return `<line x1="${125 + 98 * Math.sin(a)}" y1="${125 - 98 * Math.cos(a)}" x2="${125 + 110 * Math.sin(a)}" y2="${125 - 110 * Math.cos(a)}" stroke="#0B1066" stroke-width="${i % 3 ? 3 : 5}"/>`; }).join('')}
        <line x1="125" y1="125" x2="${125 + 62 * Math.sin(Math.PI * 2 * 3 / 12)}" y2="${125 - 62 * Math.cos(Math.PI * 2 * 3 / 12)}" stroke="#0B1066" stroke-width="8" stroke-linecap="round"/>
        <line x1="125" y1="125" x2="125" y2="38" stroke="#0B1066" stroke-width="5" stroke-linecap="round"/><circle cx="125" cy="125" r="8" fill="#2B32FF"/></svg>
       <div class="abs" style="left:276px;top:30px"><div class="lbl2" style="color:#fff">Tuesday</div><div style="font:800 34px/1 var(--font);font-stretch:118%;letter-spacing:-.02em;margin-top:8px">14:00-17:00</div>
        <div class="chipx" style="margin-top:18px;background:var(--gold);color:#2A1C00;height:44px;font-size:22px">2× stamps</div></div>`)
  ],

  about: [
    () => story({ tone: 'dark', tag: 'ABOUT ME', h: 'Hi, I’m Bartek.', sub: 'I build Timbro in Milan, for local businesses.', bullets: ['Designer, Witkowski Design', 'Loyalty and gift cards in Wallet', 'For cafés, salons, restaurants'] },
      `<svg class="abs" style="left:0;top:0" width="450" height="290" viewBox="0 0 450 290"><circle cx="150" cy="70" r="46" fill="#E8EBFF"/><path d="M62 252 C62 170 100 132 150 132 S238 170 238 252 Z" fill="#2B32FF"/><path d="M128 140 L150 172 L172 140" fill="#E8EBFF"/>
        <rect x="200" y="196" width="210" height="10" rx="5" fill="#8C6A4E"/><rect x="232" y="128" width="150" height="70" rx="8" fill="#0B0B0C"/><rect x="240" y="136" width="134" height="54" rx="4" fill="#fff"/><rect x="250" y="146" width="60" height="34" rx="4" fill="#4A2E21"/><rect x="318" y="148" width="46" height="6" rx="3" fill="#D5D7E2"/><rect x="318" y="160" width="34" height="6" rx="3" fill="#D5D7E2"/>
        <rect x="380" y="166" width="22" height="30" rx="4" fill="#fff"/><path d="M402 172 q10 0 10 9 t-10 9" stroke="#fff" stroke-width="4" fill="none"/></svg>`),
    () => story({ tone: 'light', tag: 'ABOUT ME', h: 'Why Timbro?', sub: 'Paper cards get lost. Apps get deleted. Wallet stays.', bullets: ['Next to their bank cards', 'No app, no plastic, no form', 'Your regulars are never invisible'] },
      `<div class="abs" style="left:0;top:40px;width:150px;height:96px;border-radius:6px;background:linear-gradient(135deg,#F7F2E8,#EADFCB);transform:rotate(-8deg);box-shadow:0 20px 40px -20px rgba(0,0,0,.6)"><div style="padding:12px;font:italic 600 15px/1 'EB Garamond',serif;color:#4A2E21">Café</div><div style="display:grid;grid-template-columns:repeat(5,1fr);gap:6px;padding:0 12px">${'<i style="aspect-ratio:1;border-radius:50%;border:1.5px dashed rgba(58,42,32,.4)"></i>'.repeat(10)}</div><div class="x-out"></div></div>
       <div class="abs" style="left:28px;top:176px;width:80px;height:80px;border-radius:20px;background:linear-gradient(150deg,#fff,#D9DCEB);display:grid;place-items:center;font:800 13px/1 var(--font);color:#0B1066;box-shadow:0 20px 40px -20px rgba(0,0,0,.6)">APP<div class="x-out" style="inset:4px"></div></div>
       <div class="abs" style="left:132px;top:198px;font:700 12px/1.3 var(--font);color:rgba(255,255,255,.75)">Deleted<br>after a week</div>`
      + phone('left:236px;top:-14px;width:280px;height:576px;transform:scale(.54);transform-origin:left top', `<div style="padding:50px 12px 0"><div class="wl" style="margin:0 2px 12px">Wallet</div><div class="bank" style="background:#1F2937">Bank<span>•••• 4821</span></div><div style="margin-top:-12px">${pass(CAFE, 6)}</div></div>`)
      + `<div class="tick abs" style="left:398px;top:120px"></div>`),
    () => story({ tone: 'dark', tag: 'ABOUT ME', h: 'Talk to me.', sub: 'Want to see your card? I make a free preview.', bullets: ['Message us on Instagram', 'Or start on the website', '30 days free, no charge first'] },
      `<div class="abs" style="left:0;top:0;width:450px">
        <div class="bub out">Hi Timbro! Can I see a card for my café?</div>
        <div class="bub in" style="margin-top:12px">Sure! Send me your logo and colours, I build it for free.</div>
        </div>${cardS(C.salon, 3, 260, .62, 'left:0;top:160px')}<div class="bub out abs" style="right:0;top:178px;width:160px;box-sizing:border-box">Here it is: your salon card</div>`),
    () => story({ tone: 'light', tag: 'ABOUT ME', h: 'Based in Milan.', sub: 'A Polish designer, building for Milan’s local businesses.', bullets: ['I visit cafés and salons in person', 'English, Italian and Polish', 'Message me, I reply'] },
      `<svg class="abs" style="left:0;top:40px" width="450" height="190" viewBox="0 0 450 190"><g fill="rgba(255,255,255,.9)">
        <rect x="120" y="96" width="210" height="94"/><polygon points="120,96 225,40 330,96"/>${[130, 160, 190, 225, 260, 290, 320].map((x, i) => `<rect x="${x - 4}" y="${i === 3 ? 0 : 30 + (i % 2) * 18}" width="8" height="${i === 3 ? 100 : 70}"/><polygon points="${x - 6},${i === 3 ? 4 : 34 + (i % 2) * 18} ${x},${i === 3 ? -10 : 20 + (i % 2) * 18} ${x + 6},${i === 3 ? 4 : 34 + (i % 2) * 18}"/>`).join('')}</g>
        <g fill="#2B32FF">${[150, 185, 265, 300].map(x => `<rect x="${x}" y="120" width="14" height="40" rx="7"/>`).join('')}<rect x="211" y="128" width="28" height="62" rx="14"/></g>
        <circle cx="225" cy="-4" r="0"/></svg>
       ${['IT', 'EN', 'PL'].map((t, i) => `<div class="chipx abs" style="left:${i * 64}px;top:250px;background:${i === 2 ? 'var(--gold)' : '#fff'};color:${i === 2 ? '#2A1C00' : '#0B1066'}">${t}</div>`).join('')}`)
  ],

  made: [
    () => story({ tone: 'dark', tag: 'MADE BY TIMBRO', h: 'Café card.', sub: '8 stamps, 1 free coffee.', bullets: ['Specialty coffee', 'Brunch and bakery', 'Regulars every morning'] },
      card(C.cafe8, 5, 250, 'left:0;top:0')
      + `<svg class="abs" style="left:262px;top:10px" width="188" height="280" viewBox="0 0 188 280"><path d="M20 20 C120 20 160 60 90 100 S20 170 110 190 S170 250 120 266" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="3" stroke-dasharray="3 9" stroke-linecap="round"/>
        ${[[20, 20], [88, 26], [138, 60], [96, 98], [46, 140], [92, 186], [150, 214]].map(([x, y], i) => `<circle cx="${x}" cy="${y}" r="12" fill="${i < 5 ? '#E8B04A' : 'rgba(255,255,255,.18)'}" stroke="#fff" stroke-width="2"/>`).join('')}</svg>
       <div class="abs" style="left:356px;top:250px;font-size:34px">☕</div>`),
    () => story({ tone: 'light', tag: 'MADE BY TIMBRO', h: 'Salon and barber.', sub: '8 visits, 1 free blow dry or shave.', bullets: ['Blow dry reward', 'Hot towel shave', 'Birthday treat'] },
      cardS(C.salon, 6, 260, .84, 'left:0;top:0;transform:rotate(-3deg)') + cardS(C.barber, 3, 260, .84, 'left:232px;top:70px;transform:rotate(3deg)')),
    () => story({ tone: 'dark', tag: 'MADE BY TIMBRO', h: 'Restaurant card.', sub: '10 stamps, 1 free dish or drink.', bullets: ['Lunch regulars', 'Aperitivo evenings', 'Gift cards too'] },
      card(C.resto, 7, 280, 'left:0;top:0')
      + `<svg class="abs" style="left:300px;top:40px" width="150" height="230" viewBox="0 0 150 230"><circle cx="70" cy="150" r="66" fill="#fff"/><circle cx="70" cy="150" r="46" fill="none" stroke="#EDE6DC" stroke-width="3"/><circle cx="64" cy="146" r="22" fill="#E2A24A"/><circle cx="58" cy="140" r="5" fill="#9C1E22"/><circle cx="72" cy="152" r="5" fill="#9C1E22"/>
        <path d="M118 10 h26 q0 34 -13 38 q-13 -4 -13 -38z" fill="rgba(255,255,255,.85)"/><rect x="129" y="46" width="4" height="40" fill="rgba(255,255,255,.85)"/><rect x="120" y="84" width="22" height="4" rx="2" fill="rgba(255,255,255,.85)"/><path d="M121 20 h20 q0 20 -10 26 q-10 -6 -10 -26z" fill="#C8102E"/></svg>`),
    () => story({ tone: 'light', tag: 'MADE BY TIMBRO', h: 'Bakery and gelato.', sub: 'Croissants all year, cones all summer.', bullets: ['Morning croissant', 'Gelato in summer', 'Kids collect stamps'] },
      cardS(C.bakery, 4, 260, .84, 'left:0;top:0') + cardS(C.gelato, 6, 260, .84, 'left:232px;top:70px'))
  ],

  types: [
    () => story({ tone: 'dark', tag: 'CARD TYPES', h: 'Loyalty card.', sub: 'Stamps in their Wallet, a reward at the end.', bullets: ['8 or 10 stamps', 'A free reward', 'Notifications included'] },
      card(CAFE, 7, 300, 'left:0;top:0') + `<div class="abs" style="left:318px;top:30px"><div style="font:800 46px/1 var(--font);font-stretch:112%;letter-spacing:-.03em">7<span style="color:rgba(255,255,255,.45)">/10</span></div><div class="lbl2" style="margin-top:10px">Stamps</div>
        <div class="chipx" style="margin-top:24px;background:var(--gold);color:#2A1C00">3 to go</div></div>`),
    () => story({ tone: 'light', tag: 'CARD TYPES', h: 'Gift card.', sub: 'A balance in their Wallet, spent a bit at a time.', bullets: ['Any amount', 'The balance updates itself', 'For Christmas and birthdays'] },
      `${giftCard('€50', 160, 'left:0;top:20px', { label: 'START' })}
       <div class="tile2 abs" style="left:186px;top:0;width:264px;padding:16px 18px;box-sizing:border-box">
        ${[['Gift card loaded', '€50.00', '#0B0B0C'], ['Cappuccino + brioche', '−€6.50', '#D7263D'], ['Lunch for two', '−€5.50', '#D7263D']].map(([a, b, c]) => `<div style="display:flex;justify-content:space-between;font:600 13px/1 var(--font);padding:9px 0;border-bottom:1px solid #EEE"><span>${a}</span><b style="color:${c}">${b}</b></div>`).join('')}
        <div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:12px"><span style="font:700 13px/1 var(--font)">Paid today</span><b style="font:800 16px/1 var(--font)">€12</b></div>
        <div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:12px"><span style="font:700 13px/1 var(--font)">Left on the card</span><b style="font:800 30px/1 var(--font);font-stretch:118%;color:#16A34A">€38</b></div></div>
       ${giftCard('€38', 160, 'left:0;top:166px;opacity:.95', { label: 'BALANCE, UPDATED' })}`),
    () => story({ tone: 'dark', tag: 'CARD TYPES', h: 'Business card.', sub: 'Scan or tap the QR, the contact page opens.', bullets: ['Save the contact in one tap', 'Website link', 'One-time purchase, unlimited use'] },
      `<div class="tile2 abs" style="left:0;top:40px;width:230px;height:136px;padding:16px;box-sizing:border-box;transform:rotate(-5deg)"><b style="font:800 17px/1.1 var(--font)">Marta Rossi</b><div style="font:600 11px/1.3 var(--font);color:#777;margin-top:4px">Owner · Studio Lina</div>
        <div style="position:absolute;right:14px;bottom:14px;width:70px">${UI.qrSvg(CONFIG.siteUrl)}</div><div style="position:absolute;left:16px;bottom:16px;width:30px;height:30px;border-radius:8px;background:#8A2347"></div></div>
       <div class="arrow" style="left:240px;top:120px;width:40px"></div>`
      + phone('left:296px;top:-10px;width:150px;height:310px;border-radius:30px;padding:7px', `<div style="padding:46px 12px 0;text-align:center"><div style="width:54px;height:54px;border-radius:50%;background:#8A2347;margin:0 auto"></div><b style="display:block;font:800 14px/1.1 var(--font);margin-top:10px">Marta Rossi</b><div style="font:600 10px/1.3 var(--font);color:#777">Studio Lina</div>
        <div style="margin-top:14px;height:30px;border-radius:10px;background:#2B32FF;color:#fff;display:grid;place-items:center;font:700 11px/1 var(--font)">Save contact</div>
        ${['Call', 'Website', 'Instagram'].map(t => `<div style="margin-top:7px;height:26px;border-radius:9px;background:#fff;display:grid;place-items:center;font:600 10px/1 var(--font)">${t}</div>`).join('')}</div>`, 24)),
    () => story({ tone: 'light', tag: 'CARD TYPES', h: 'Which card for you?', sub: 'Start with one, add the others when you want.', bullets: ['Start with loyalty', 'Add gift cards', 'Business cards for your team'] },
      `${cardS(CAFE, 7, 260, .54, 'left:0;top:48px;transform:rotate(-5deg)')}
       ${giftCard('€50', 140, 'left:152px;top:40px;padding:14px', {})}
       <div class="tile2 abs" style="left:306px;top:52px;width:144px;height:96px;padding:12px;box-sizing:border-box;transform:rotate(5deg)"><b style="font:800 13px/1.1 var(--font)">Marta Rossi</b><div style="font:600 9px/1.3 var(--font);color:#777">Studio Lina</div><div style="position:absolute;right:10px;bottom:10px;width:46px">${UI.qrSvg(CONFIG.siteUrl)}</div></div>
       ${['Loyalty', 'Gift', 'Business'].map((t, i) => `<div class="chipx abs" style="left:${[0, 152, 306][i]}px;top:236px;background:#fff;color:#0B1066">${t}</div>`).join('')}`)
  ]
,

  // Reel covers (1080x1920; the 3:4 middle, y 142 to 818 here, is what the profile grid shows).
  reelCover: [
    async () => {
      stage.className = 'dark';
      el(`<div class="abs" style="left:-120px;top:420px;width:780px;height:520px;border-radius:50%;background:radial-gradient(closest-side,rgba(43,50,255,.6),rgba(43,50,255,0))"></div>`);
      el(`<div class="col" style="top:150px"><span class="tag">THE INVISIBLE REGULAR</span>
        <h1 style="margin-top:20px;font-size:54px;white-space:nowrap">Giulia came<br><em>47 times.</em></h1>
        <p class="sub" style="margin-top:16px;font-size:23px;color:#fff">You never knew her name.</p></div>`);
      const card = { business: 'Bar Aurora', title: 'Coffee card', reward: 'a free coffee', stampsNeeded: 10, color: '#2B32FF', ink: '#FFFFFF', stamp: 'sole', font: 'sans', strip: '' };
      el(`<div class="abs" style="left:96px;top:452px;width:348px;transform:rotate(-4deg);filter:drop-shadow(0 40px 50px rgba(0,0,0,.55))">${pass(card, 9, { compact: true })}</div>`);
      el(`<div class="abs" style="left:160px;top:410px;width:300px;padding:12px 14px;border-radius:18px;background:#F4F4F8;color:#0B0B0C;box-shadow:0 24px 40px -18px rgba(0,0,0,.7);transform:rotate(2deg);display:flex;gap:10px;align-items:center;font-family:-apple-system,var(--font)">
        <div style="width:34px;height:34px;border-radius:8px;background:#2B32FF;flex:none;display:grid;place-items:center;color:#fff;font:800 13px/1 var(--font)">BA</div>
        <div style="flex:1;min-width:0"><div style="display:flex;justify-content:space-between;font:600 11px/1 -apple-system,var(--font);color:#666"><span>BAR AURORA</span><span>now</span></div>
        <div style="font:700 14px/1.25 -apple-system,var(--font);margin-top:4px">Double stamps today, Giulia ☕</div></div></div>`);
      el(`<div class="foot">@timbro.loyalty</div>`);
    },
    async () => {
      // Empty Thursday reel (IT): the Caffè Aurora card from the reel and the double-stamps message.
      stage.className = 'dark';
      el(`<div class="abs" style="left:-120px;top:420px;width:780px;height:520px;border-radius:50%;background:radial-gradient(closest-side,rgba(43,50,255,.6),rgba(43,50,255,0))"></div>`);
      el(`<div class="col" style="top:150px"><span class="tag">GIOVEDÌ POMERIGGIO</span>
        <h1 style="margin-top:20px;font-size:54px;white-space:nowrap">Il tuo bar<br>è <em>vuoto?</em></h1>
        <p class="sub" style="margin-top:16px;font-size:23px;color:#fff">Non fare sconti. Fai così.</p></div>`);
      const card = { business: 'Caffè Aurora', title: 'Carta caffè', reward: 'un caffè gratis', stampsNeeded: 10, color: '#FFFFFF', ink: '#2B32FF', stamp: 'sole', font: 'sans', strip: '' };
      const was = I18N.lang; I18N.lang = 'it';   // Italian labels on the pass
      el(`<div class="abs" style="left:96px;top:470px;width:348px;transform:rotate(-4deg);filter:drop-shadow(0 40px 50px rgba(0,0,0,.55))">${pass(card, 8, { compact: true })}</div>`);
      I18N.lang = was;
      el(`<div class="abs" style="left:150px;top:418px;width:320px;padding:12px 14px;border-radius:18px;background:#F4F4F8;color:#0B0B0C;box-shadow:0 24px 40px -18px rgba(0,0,0,.7);transform:rotate(2deg);display:flex;gap:10px;align-items:center;font-family:-apple-system,var(--font)">
        <div style="width:34px;height:34px;border-radius:8px;background:#2B32FF;flex:none;display:grid;place-items:center;color:#fff;font:800 13px/1 var(--font)">CA</div>
        <div style="flex:1;min-width:0"><div style="display:flex;justify-content:space-between;font:600 11px/1 -apple-system,var(--font);color:#666"><span>CAFFÈ AURORA</span><span>ora</span></div>
        <div style="font:700 14px/1.25 -apple-system,var(--font);margin-top:4px">Oggi timbri doppi, dalle 15 alle 18 ☕</div></div></div>`);
      el(`<div class="abs" style="left:404px;top:282px;width:92px;height:92px;border-radius:50%;background:#FFD23F;color:#0B0B0C;display:grid;place-items:center;font:900 38px/1 var(--font);transform:rotate(8deg);box-shadow:0 18px 30px -12px rgba(0,0,0,.6)">×2</div>`);
      el(`<div class="foot">@timbro.loyalty</div>`);
    }
  ],

  // Client stories: a real Timbro client, their own card over a blurred photo of their bar.
  clientStory: [
    () => {
      el(`<div class="abs" style="inset:-30px;background:url(photos/parzymy-bar.jpg) center 35%/cover;filter:blur(5px) saturate(1.15);transform:scale(1.03)"></div>`);
      el(`<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(4,6,31,.88) 0%,rgba(4,6,31,.6) 26%,rgba(4,6,31,.08) 46%,rgba(4,6,31,.1) 64%,rgba(4,6,31,.75) 84%,rgba(4,6,31,.95) 100%)"></div>`);
      el(`<div class="abs" style="left:0;top:0;bottom:0;width:340px;background:linear-gradient(90deg,rgba(4,6,31,.55),rgba(4,6,31,0))"></div>`);
      frame({ tone: 'dark', tag: 'CLIENTS', h: '<span style="color:#9BD27A">Parzymy Tutaj</span><br>uses Timbro.', sub: 'A specialty coffee bar in Poland.', bullets: ['8 stamps, free coffee', 'Own logo and stamp', 'Scanned at the till'], by: 560, bw: 240, glass: true, noCta: true });
      el(`<div class="abs" style="left:45px;top:356px;width:150px;padding:10px 12px;border-radius:14px;background:rgba(255,255,255,.92);box-shadow:0 14px 30px -14px rgba(0,0,0,.6)"><img src="../../../assets/demo/parzymy/real/logo-parzymy-black-wide.png" style="display:block;width:100%"></div>`);
      el(`<div class="abs" style="left:45px;top:508px;display:flex;gap:8px"><span class="chipx" style="background:rgba(4,6,31,.55);color:#fff;height:30px;font-size:13px;border:1px solid rgba(255,255,255,.35)">Bydgoszcz</span><span class="chipx" style="background:rgba(4,6,31,.55);color:#fff;height:30px;font-size:13px;border:1px solid rgba(255,255,255,.35)">Poland</span></div>`);
      el(phone('left:300px;top:318px;width:290px;height:612px;transform:rotate(4deg) scale(.74);transform-origin:left top;box-shadow:0 60px 90px -30px rgba(0,0,0,.85),inset 0 0 0 1.5px #2A2A30',
        `<div style="display:flex;justify-content:space-between;padding:16px 26px 0;font:700 14px/1 -apple-system,var(--font)"><span>9:41</span><span>●●● ▮</span></div>
         <div style="padding:22px 12px 0"><div class="wl" style="margin:0 2px 12px">Wallet</div>
          <div class="bank" style="background:#1F2937">Bank<span>•••• 4821</span></div>
          <div style="margin-top:-12px">${UI.renderPass(EXAMPLES.client, null, { stamps: 5, platform: 'apple' })}</div></div>`));
    },
    () => {
      // La Mare Houseboats: the team's business cards in Wallet (wallet/bizcard.js, Apple eventTicket layout).
      const B = '../../../wallet/bizcard/lamare/', O = '#FFAE3A';
      const lab = t => `<div style="font:600 8.5px/1.2 -apple-system,var(--font);letter-spacing:.05em;color:${O};text-transform:uppercase">${t}</div>`;
      const head = (role, z) => `<div style="position:relative;z-index:${z};background:#021422;border-radius:12px 12px 0 0;height:56px;margin-bottom:-14px;box-shadow:0 -1px 0 rgba(255,255,255,.08),0 -8px 16px -8px rgba(0,0,0,.6);display:flex;justify-content:space-between;align-items:flex-start;padding:11px 13px 0;box-sizing:border-box"><img src="${B}logo@3x.png" style="height:22px">${lab(role)}</div>`;
      const q = qrcode(0, 'M'); q.addData('https://lamare.pl/'); q.make();
      el(`<div class="abs" style="inset:-30px;background:url(photos/lamare-boats.jpg) 80% 50%/cover;filter:blur(5px) saturate(1.15) brightness(1.2);transform:scale(1.03)"></div>`);
      el(`<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(2,10,24,.9) 0%,rgba(2,10,24,.62) 26%,rgba(2,10,24,.1) 46%,rgba(2,10,24,.12) 64%,rgba(2,10,24,.78) 84%,rgba(2,10,24,.96) 100%)"></div>`);
      el(`<div class="abs" style="left:0;top:0;bottom:0;width:340px;background:linear-gradient(90deg,rgba(2,10,24,.6),rgba(2,10,24,0))"></div>`);
      frame({ tone: 'dark', tag: 'CLIENTS', h: `<span style="color:${O}">La Mare</span><br>uses Timbro.`, sub: 'Houseboat makers, with business cards in Wallet.', bullets: ['A card per person', 'Scan the QR, saved', 'Tap to call or email'], by: 560, bw: 240, glass: true, noCta: true });
      el(`<div class="abs" style="left:45px;top:362px;padding:12px 14px;border-radius:14px;background:rgba(2,20,34,.85);border:1px solid rgba(255,255,255,.18);box-shadow:0 14px 30px -14px rgba(0,0,0,.6)"><img src="${B}logo@3x.png" style="display:block;height:40px"></div>`);
      el(`<div class="abs" style="left:45px;top:508px;display:flex;gap:8px">${['Houseboats', 'Poland'].map(t => `<span class="chipx" style="background:rgba(2,10,24,.55);color:#fff;height:30px;font-size:13px;border:1px solid rgba(255,255,255,.35)">${t}</span>`).join('')}</div>`);
      el(phone('left:300px;top:318px;width:290px;height:612px;transform:rotate(4deg) scale(.74);transform-origin:left top;box-shadow:0 60px 90px -30px rgba(0,0,0,.85),inset 0 0 0 1.5px #2A2A30',
        `<div style="display:flex;justify-content:space-between;padding:16px 26px 0;font:700 14px/1 -apple-system,var(--font)"><span>9:41</span><span>●●● ▮</span></div>
         <div style="padding:22px 12px 0"><div class="wl" style="margin:0 2px 12px">Wallet</div>
          ${head('CEO', 1)}${head('Designer', 2)}
          <div style="position:relative;z-index:3;background:#021422;border-radius:12px;overflow:hidden;color:#FAFAF8;font-family:-apple-system,var(--font);box-shadow:0 -8px 16px -8px rgba(0,0,0,.6)">
            <div style="display:flex;justify-content:space-between;align-items:flex-start;padding:11px 13px 0"><img src="${B}logo@3x.png" style="height:22px">${lab('Sales')}</div>
            <div style="height:70px;margin-top:10px;background:url(${B}strip-witold-witkowski@2x.png) center/cover"></div>
            <div style="padding:10px 13px 0">${lab('La Mare Sp. z o.o.')}<div style="width:118px;height:13px;border-radius:4px;background:rgba(250,250,248,.22);margin-top:5px"></div></div>
            <div style="display:flex;justify-content:space-between;padding:10px 13px 0"><div>${lab('Phone')}<div style="width:86px;height:9px;border-radius:4px;background:rgba(250,250,248,.22);margin-top:5px"></div></div><div style="text-align:right">${lab('E-mail')}<div style="width:92px;height:9px;border-radius:4px;background:rgba(250,250,248,.22);margin-top:5px;margin-left:auto"></div></div></div>
            <div style="width:104px;height:104px;margin:16px auto 16px;background:#fff;border-radius:4px;padding:7px;box-sizing:border-box">${q.createSvgTag({ cellSize: 4, margin: 0, scalable: true })}</div>
          </div></div>`));
    }
  ]
});
