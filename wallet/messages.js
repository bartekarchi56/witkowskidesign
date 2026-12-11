// The café's notification texts on Wallet passes (dashboard → Notifications).
// Defaults and fill rules match assets/js/config.js (messages) and UI.fillMessage
// on the website; keep them in step.
export const DEFAULTS = {
  close: { on: true, left: 1, it: 'Ancora {left} per {reward}! Ti aspettiamo da {business}.', en: 'Just {left} to go for {reward}! See you at {business}.' },
  ready: { on: true, it: '{name}, il tuo premio è pronto: {reward}. Mostra la carta alla cassa.', en: '{name}, your reward is ready: {reward}. Show your card at the till.' },
  remind: { on: true, days: 21, it: 'Ciao {name}! Ancora {left} per {reward}. Passa a trovarci da {business}.', en: 'Hi {name}! Just {left} to go for {reward}. Come and see us at {business}.' },
  near: { on: false, it: 'Sei vicino a {business}: ancora {left} per {reward}.', en: 'You are near {business}: {left} to go for {reward}.' },
  // Extras (supabase/updates/14a-c), off until the café switches them on.
  friend: { on: false, it: 'Grazie {name}! Un amico si è unito con il tuo invito: un timbro in regalo per te.', en: 'Thanks {name}! A friend joined with your invite: a free stamp for you.' },
  double: { on: false, week: [2, 3], from: 15, to: 17, it: '', en: '' },
  birthday: { on: false, it: 'Buon compleanno {name}! Questa settimana {reward} te lo offriamo noi 🎂', en: 'Happy birthday {name}! This week {reward} is on us 🎂' },
  review: { on: false, url: '', it: 'Ti è piaciuto? Lasciaci una recensione su Google: ci aiuta tantissimo.', en: 'Enjoyed it? Leave us a Google review: it helps us a lot.' }
};
const PL = {
  close: 'Jeszcze {left} i odbierasz nagrodę: {reward}. {business} czeka na Ciebie!',
  ready: '{name}, Twoja nagroda czeka: {reward}. Pokaż kartę przy kasie.',
  remind: 'Cześć {name}! Jeszcze {left} i odbierasz nagrodę: {reward}. Wpadnij, {business} czeka na Ciebie.',
  near: '{business} jest tuż obok! Jeszcze {left} i odbierasz nagrodę: {reward}.',
  friend: 'Dziękujemy, {name}! Znajomy dołączył z Twojego zaproszenia: pieczątka w prezencie dla Ciebie.',
  double: '',
  birthday: 'Wszystkiego najlepszego, {name}! W tym tygodniu {reward} na nasz koszt 🎂',
  review: 'Smakowało? Zostaw nam opinię w Google: bardzo nam to pomoże.'
};
for (const k of Object.keys(PL)) DEFAULTS[k].pl = PL[k];
const ES = {
  close: '¡Solo {left} más para {reward}! Te esperamos en {business}.',
  ready: '{name}, tu premio está listo: {reward}. Enseña la tarjeta en caja.',
  remind: '¡Hola {name}! Solo {left} más para {reward}. Pásate por {business}.',
  near: 'Estás cerca de {business}: {left} más para {reward}.',
  friend: '¡Gracias {name}! Un amigo se ha unido con tu invitación: un sello de regalo para ti.',
  double: '',
  birthday: '¡Feliz cumpleaños {name}! Esta semana {reward} corre de nuestra cuenta 🎂',
  review: '¿Te ha gustado? Déjanos una reseña en Google: nos ayuda muchísimo.'
};
for (const k of Object.keys(ES)) DEFAULTS[k].es = ES[k];
const RU = {
  close: 'Ещё {left} до награды: {reward}. Ждём вас в {business}!',
  ready: '{name}, ваша награда готова: {reward}. Покажите карту на кассе.',
  remind: 'Привет, {name}! Ещё {left} до награды: {reward}. Заходите в {business}.',
  near: 'Вы рядом с {business}: ещё {left} до награды: {reward}.',
  friend: 'Спасибо, {name}! Друг присоединился по вашему приглашению: дарим вам штамп.',
  double: '',
  birthday: 'С днём рождения, {name}! На этой неделе {reward} за наш счёт 🎂',
  review: 'Понравилось? Оставьте нам отзыв в Google: это очень помогает.'
};
for (const k of Object.keys(RU)) DEFAULTS[k].ru = RU[k];
// The card languages (card.lang). Spanish: Roma Nuda (Tenerife), update 38. Russian: update 39.
export const CARD_LANGS = ['it', 'en', 'pl', 'es', 'ru'];

// The language a card speaks to a customer: English to visitors browsing in
// English, otherwise the café's own (card.lang).
export const msgLang = (card, lang) => lang === 'en' ? 'en' : CARD_LANGS.includes(card.lang) ? card.lang : 'it';
// "1 sello / 3 sellos", "1 timbro / 3 timbri", "1 stamp / 3 stamps", "1 pieczątka / 3 pieczątki / 5 pieczątek".
function stampsWord(n, lang) {
  if (lang === 'en') return n === 1 ? 'stamp' : 'stamps';
  if (lang === 'es') return n === 1 ? 'sello' : 'sellos';
  if (lang === 'ru') { const d = n % 10, h = n % 100; return d === 1 && h !== 11 ? 'штамп' : d >= 2 && d <= 4 && !(h >= 12 && h <= 14) ? 'штампа' : 'штампов'; }
  if (lang === 'pl') { const d = n % 10, h = n % 100; return n === 1 ? 'pieczątka' : d >= 2 && d <= 4 && !(h >= 12 && h <= 14) ? 'pieczątki' : 'pieczątek'; }
  return n === 1 ? 'timbro' : 'timbri';
}

const str = (v, max) => String(v ?? '').replace(/[\u0000-\u001f]/g, ' ').trim().slice(0, max);
const int = (v, lo, hi, d) => Math.max(lo, Math.min(hi, parseInt(v, 10) || d));

// Tidies what a card says about its messages, merged over the defaults.
export function readMessages(raw) {
  const mine = raw && typeof raw === 'object' ? raw : {}, out = {};
  for (const k of Object.keys(DEFAULTS)) {
    const m = mine[k] && typeof mine[k] === 'object' ? mine[k] : {};
    out[k] = {
      on: 'on' in m ? m.on === true || m.on === 'true' : DEFAULTS[k].on,
      it: str(m.it, 140) || DEFAULTS[k].it,
      en: str(m.en, 140) || DEFAULTS[k].en,
      pl: str(m.pl, 140) || DEFAULTS[k].pl,
      es: str(m.es, 140) || DEFAULTS[k].es,
      ru: str(m.ru, 140) || DEFAULTS[k].ru
    };
    if (k === 'close') out[k].left = int(m.left, 1, 3, DEFAULTS.close.left);
    if (k === 'remind') out[k].days = int(m.days, 7, 90, DEFAULTS.remind.days);
    if (k === 'double') {
      out[k].week = [...new Set((Array.isArray(m.week) ? m.week : DEFAULTS.double.week).map(Number).filter(n => n >= 1 && n <= 7))].sort();
      const hour = (v, lo, hi, d) => { const n = parseInt(v, 10); return Number.isFinite(n) ? Math.max(lo, Math.min(hi, n)) : d; };   // 0 is midnight, not "unset"
      out[k].from = hour(m.from, 0, 23, DEFAULTS.double.from); out[k].to = hour(m.to, 1, 24, DEFAULTS.double.to);
    }
    if (k === 'review') out[k].url = /^https:\/\/\S{4,}$/.test(m.url || '') ? str(m.url, 300) : '';
    if (k === 'near') {
      const lat = Number(m.lat), lng = Number(m.lng);
      if (Number.isFinite(lat) && Number.isFinite(lng) && Math.abs(lat) <= 90 && Math.abs(lng) <= 180 && m.lat !== '' && m.lng !== '') Object.assign(out[k], { lat, lng });
      if (m.address) out[k].address = str(String(m.address).replace(/[<>]/g, ''), 120);
    }
  }
  return out;
}

// Fills {name} {left} {reward} {business}; {left} carries its noun ("1 timbro", "3 stamps").
export function fill(text, card, { name = '', left = 1, lang = 'it' } = {}) {
  const en = lang === 'en';
  const reward = (en && card.rewardEn) || card.reward || '';
  return String(text || '').replace(/\{(name|left|reward|business)\}/g, (_, k) =>
    k === 'name' ? (String(name).trim().split(/\s+/)[0] || (en ? 'there' : '')) : k === 'left' ? `${left} ${stampsWord(left, lang)}` : k === 'reward' ? reward : card.business || '')
    .replace(/^\s*[,!]\s*/, '').replace(/\s+([!?,.])/g, '$1').replace(/\s{2,}/g, ' ').trim().replace(/^./, c => c.toUpperCase());
}

// The customer was sent the daily reminder since their last visit (reminders_due in schema.sql).
export const reminded = customer => Boolean(customer.remindedAt) && customer.remindedAt >= (customer.lastVisit || customer.joinedAt || 0);

// A message to all customers stays on the cards this long (CONFIG.newsHours on the website).
export const NEWS_HOURS = 72;
export const freshNews = (card, now = Date.now()) => card.news && card.newsAt && now - card.newsAt < NEWS_HOURS * 3600000 ? str(card.news, 140) : '';

// The extras' message for a customer now (UI.extraOf on the website): the birthday gift in their
// birthday week, a friend's bonus (3 days), or the review request (3 days after a reward).
const EXTRA_MS = 72 * 3600000;
export function extraOf(card, customer, now = Date.now()) {
  const m = card.messages || readMessages({}), recent = t => t && now - t < EXTRA_MS;
  if (m.birthday.on && customer.birthday) return { k: 'birthday', rule: m.birthday };
  if (m.friend.on && recent(customer.lastFriend)) return { k: 'friend', rule: m.friend };
  if (m.review.on && m.review.url && recent(customer.lastRedeem)) return { k: 'review', rule: m.review, url: m.review.url };
  return null;
}

// The message a pass shows right now: an explicit notice from the server, else the café's
// message to all customers (for 3 days), else an extra (birthday, a friend's bonus, a review
// request), else the café's reminder until the next visit, else "reward ready" or "almost there".
export function currentMessage(card, customer, lang, notice) {
  if (notice) return str(notice, 140);
  const news = freshNews(card);
  if (news) return news;
  const extra = extraOf(card, customer);
  if (extra) { const ml = msgLang(card, lang); return fill(extra.rule[ml], card, { name: customer.name, left: card.stampsNeeded - customer.stamps, lang: ml }); }
  const m = card.messages || readMessages({}), left = card.stampsNeeded - customer.stamps;
  const rule = left > 0 && m.remind.on && reminded(customer) ? m.remind
    : left <= 0 ? (m.ready.on && m.ready) : left <= m.close.left ? (m.close.on && m.close) : null;
  const ml = msgLang(card, lang);
  return rule ? fill(rule[ml], card, { name: customer.name, left, lang: ml }) : '';
}

// The double-stamp hours for the back of the pass ("mar, mer · 15:00-17:00"), or '' when off.
export function doubleWhen(card, lang) {
  const d = card.messages && card.messages.double;
  if (!d || !d.on || !d.week.length) return '';
  const loc = { it: 'it-IT', en: 'en-GB', pl: 'pl-PL', es: 'es-ES', ru: 'ru-RU' }[lang] || 'it-IT', h = x => String(x).padStart(2, '0') + ':00';
  return `${d.week.map(n => new Date(Date.UTC(2024, 0, n)).toLocaleDateString(loc, { weekday: 'short', timeZone: 'UTC' })).join(', ')} · ${h(d.from)}-${h(d.to)}`;
}
// The Google review link, when the café switched it on.
// "Get directions": the café's address (or its saved location) as a map link. Shown even when the
// lock-screen message is off.
export function placeLink(card) {
  const n = card.messages && card.messages.near;
  if (!n) return null;
  // url: Google Maps (Google Wallet); appleUrl: Apple Maps (iPhone).
  const q = n.address ? encodeURIComponent(`${card.business}, ${n.address}`) : n.lat != null && n.lng != null ? `${n.lat},${n.lng}` : '';
  if (!q) return null;
  return { address: n.address || '', url: `https://www.google.com/maps/search/?api=1&query=${q}`, appleUrl: `https://maps.apple.com/?q=${q}` };
  return null;
}
export const reviewUrl = card => card.messages && card.messages.review && card.messages.review.on ? card.messages.review.url : '';

// iPhone lock screen near the café ("near" switched on and a location saved).
export function nearLocation(card, customer, lang) {
  const n = card.messages && card.messages.near;
  if (!n || !n.on || n.lat == null) return null;
  const left = Math.max(1, card.stampsNeeded - customer.stamps);
  const ml = msgLang(card, lang);
  return { latitude: n.lat, longitude: n.lng, relevantText: fill(n[ml], card, { name: customer.name, left, lang: ml }) };
}
