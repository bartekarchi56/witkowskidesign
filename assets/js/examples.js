/*
 * Example cards for the start page (start/) and the homepage: Parzymy Tutaj, Bydgoszcz (a real
 * client, their card as it is: print/parzymy-logo-board.html, option 1) and made-up places drawn
 * with Timbro's own styles and stamps. No other real brand appears here: concept cards made for
 * businesses that are not clients stay out of public pages.
 *   EXAMPLES.client → the Parzymy card · EXAMPLES.list → made-up cards ({ on: stamps to show, k: caption key })
 */
(function () {
  const ROOT = new URL('../../', document.currentScript.src).href;
  // Their swirl: white wavy rings on green.
  function swirl(bg, line) {
    let d = '';
    for (let r = 30; r < 700; r += 34) {
      let q = '';
      for (let k = 0; k <= 360; k += 6) {
        const a = k * Math.PI / 180, rr = r + 9 * Math.sin(a * 5 + r / 40);
        q += `${k ? 'L' : 'M'}${(510 + rr * Math.cos(a)).toFixed(1)},${(225 + rr * Math.sin(a) * .8).toFixed(1)}`;
      }
      d += `<path d="${q}Z"/>`;
    }
    return 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1020 450"><rect width="1020" height="450" fill="${bg}"/><g fill="none" stroke="${line}" stroke-width="11">${d}</g></svg>`);
  }
  const PZ = ROOT + 'assets/demo/parzymy/real/';
  const client = { id: 'parzymy-real', business: 'Parzymy Tutaj', city: 'Bydgoszcz', title: 'Karta kawowa', reward: 'kawa gratis', stampsNeeded: 8, lang: 'pl',
    font: 'sans', hideReward: true, hideCount: true, noShift: true, color: '#FFFFFF', ink: '#1A1A1A', strip: '#528E36', stripImage: swirl('#528E36', '#FFFFFF'),
    logo: PZ + 'logo-parzymy-black-wide.png', stampImage: PZ + 'pieczatka-parzymy.png', emptyImage: PZ + 'pusta-pieczatka-parzymy.png' };
  const list = [
    { business: 'Caffè Aurora', city: 'Milano', title: 'Carta caffè', reward: 'un caffè gratis', stampsNeeded: 10, color: '#FFFFFF', ink: '#2B32FF', stamp: 'sole', font: 'sans', on: 6, k: 's.made1' },
    { business: 'Forno Mirto', city: 'Torino', tagline: 'pasticceria', title: 'Carta dolce', reward: 'una brioche gratis', stampsNeeded: 8, color: '#F3EEE4', ink: '#4A2E21', stamp: 'ramo', font: 'serif', on: 5, k: 's.made2' },
    { business: 'Notte Blu', city: 'Milano', title: 'Aperitivo card', reward: 'a free spritz', stampsNeeded: 8, color: '#0B0B0C', ink: '#C9A24A', stamp: 'stella', font: 'wide', on: 4, k: 's.made3' },
    { business: 'Gelato Lune', city: 'Bologna', title: 'Carta gelato', reward: 'una coppetta gratis', stampsNeeded: 8, color: '#FBE3E3', ink: '#C8323C', stamp: 'fiore', font: 'sans', on: 6, k: 's.made4' },
    { business: 'Pizzeria Brace', city: 'Napoli', title: 'Carta pizza', reward: 'una margherita gratis', stampsNeeded: 10, color: '#FFF4D6', ink: '#E07A12', stamp: 'sole', font: 'wide', on: 7, k: 's.made5' },
    { business: 'Brzytwa', city: 'Kraków', tagline: 'barber', title: 'Karta barbera', reward: 'darmowe strzyżenie', stampsNeeded: 6, color: '#1C2638', ink: '#F3EDE2', stamp: 'punto', font: 'wide', on: 3, k: 's.made6' },
    { business: 'Studio Mięta', city: 'Gdańsk', title: 'Karta salonu', reward: 'darmowy zabieg', stampsNeeded: 6, color: '#EEE5D8', ink: '#6B7262', stamp: 'albero', font: 'serif', on: 4, k: 's.made7' }
  ].map((c, i) => ({ id: 'ex' + i, icon: 'star', strip: '', ...c }));
  window.EXAMPLES = { client, list };
})();
