/* The live parts of the pages tools/site/build.js writes: the card you can stamp and the two calculators. */
(() => {
  const $ = id => document.getElementById(id), P = window.PAGE, c = { ...P.card, id: 'x' };
  let on = c.on;
  const draw = pop => { $('try-card').innerHTML = UI.renderPass(c, null, { stamps: on, pop, platform: 'apple' }); $('try-b').textContent = on >= c.stampsNeeded ? P.again : P.stamp; };
  $('try-b').addEventListener('click', () => { if (on >= c.stampsNeeded) { on = 0; draw(); } else { on++; draw(on - 1); } });
  draw();

  // The cheapest published plan for n locations, a month without VAT (checked 26 December 2026).
  const pl = I18N.lang === 'pl', timbro = n => CONFIG.planPrice ? CONFIG.planPrice(CONFIG.plans.find(p => p.id === (n > 1 ? 'pro' : 'start')), n) : 0;
  const rows = pl ? [['Timbro', timbro], ['TAPPI', n => n === 1 ? 89 : 189 + 49 * (n - 1)]]
    : [['Timbro', timbro], ['TAPPI', n => n === 1 ? 19 : 39 + 10 * (n - 1)], ['MIMO', n => n === 1 ? 25 : n <= 3 ? 45 : 75], ['Stampioo', n => n === 1 ? 29 : n <= 5 ? 49 : 99]];
  if ($('w-loc')) {
    const max = Math.max(...rows.map(r => r[1](10)));
    $('w-bars').innerHTML = rows.map((r, i) => `<div${i ? '' : ' class="us"'}><span>${r[0]}</span><i></i><b></b></div>`).join('');
    const go = () => { const n = +$('w-r').value; $('w-n').textContent = `${n} ${pl ? I18N.plural(n, ['lokal', 'lokale', 'lokali']) : P.unit[n > 1 ? 1 : 0]}`;
      [...$('w-bars').children].forEach((d, i) => { const v = rows[i][1](n); d.children[1].style.transform = `scaleX(${v / max})`; d.children[2].textContent = CONFIG.money(v); }); };
    $('w-r').addEventListener('input', go); go();
  }
  if ($('w-paper')) {
    const go = () => { const q = +$('p-q').value, each = $('p-p').value * (pl ? 5 : 1) / 100; $('p-n').textContent = new Intl.NumberFormat(I18N.locale()).format(q); $('p-c').textContent = CONFIG.money(each, 2); $('p-y').textContent = CONFIG.money(q * each * 12); $('p-t').textContent = CONFIG.money(timbro(1) * 12); };
    $('p-q').addEventListener('input', go); $('p-p').addEventListener('input', go); go();
  }
})();
