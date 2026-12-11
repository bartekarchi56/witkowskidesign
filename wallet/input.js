// Checks and tidies the card + customer sent by the customer's card page.
//
// PROTOTYPE NOTE: the website keeps data in the browser, so the page sends the
// card to us. Once there is a database, look the card and customer up by ID
// here instead of trusting what the browser sends.
import { readMessages, CARD_LANGS } from './messages.js';

// A card can have a second colour version (design.alt). On Pro cards the customer picks one when
// joining; the database only gives a customer look 1 when that is allowed (see update 36).
export function withLook(card, look) {
  if (look !== 1 || !card?.alt || typeof card.alt !== 'object') return card;
  const { alt, ...rest } = card;
  return { ...rest, ...alt, look: 1 };
}

const str = (v, max) => String(v ?? '').replace(/[\u0000-\u001f]/g, ' ').trim().slice(0, max);

export function readPassRequest(raw) {
  const { customer = {}, lang } = raw || {};
  const card = withLook(raw?.card || {}, customer.look === 1 ? 1 : 0);
  const c = {
    id: str(card.id, 40).toLowerCase(),
    business: str(card.business, 40),
    title: str(card.title, 40), titleEn: str(card.titleEn, 40),
    lang: CARD_LANGS.includes(card.lang) ? card.lang : 'it',
    reward: str(card.reward, 60), rewardEn: str(card.rewardEn, 60),
    stampsNeeded: Math.max(1, Math.min(20, parseInt(card.stampsNeeded, 10) || 10)),
    color: str(card.color, 7), ink: str(card.ink, 7), icon: str(card.icon, 12),
    stamp: str(card.stamp, 12), style: str(card.style, 12), type: str(card.type, 16),
    logo: typeof card.logo === 'string' && card.logo.length < 800000 ? card.logo : '',
    logoAuto: typeof card.logoAuto === 'string' && card.logoAuto.length < 400000 ? card.logoAuto : '',
    stampImage: typeof card.stampImage === 'string' && card.stampImage.length < 400000 ? card.stampImage : '',
    stripImage: typeof card.stripImage === 'string' && card.stripImage.length < 900000 ? card.stripImage : '',
    markImage: typeof card.markImage === 'string' && card.markImage.length < 200000 ? card.markImage : '',
    shape: str(card.shape, 10), mark: str(card.mark, 10), markText: str(card.markText, 2),
    empty: str(card.empty, 10), strip: str(card.strip, 7), tagline: str(card.tagline, 30),
    // No reward or card name on the front: the reward moves to the back.
    hideFields: card.hideFields === true,
    // hideCount: no "3/8" (the stamps say it); hideReward: only the customer's name on the front.
    emptyImage: typeof card.emptyImage === 'string' && card.emptyImage.length < 200000 ? card.emptyImage : '',
    hideCount: card.hideCount === true, hideReward: card.hideReward === true,
    // noShift: stamps only turn a little and stay centred on their box.
    noShift: card.noShift === true,
    // noTurn: stamps stay straight.
    noTurn: card.noTurn === true,
    messages: readMessages(card.messages),
    // A message the café sent to all its customers, and when (ms): shown for NEWS_HOURS.
    news: str(card.news, 140), newsAt: Math.max(0, parseInt(card.newsAt, 10) || 0),
    updatedAt: Math.max(0, parseInt(card.updatedAt, 10) || 0),
    look: card.look === 1 ? 1 : 0
  };
  const m = {
    id: str(customer.id, 6).toUpperCase(),
    name: str(customer.name, 60) || 'Guest',
    stamps: Math.max(0, parseInt(customer.stamps, 10) || 0),
    // Times (ms) for the reminder: shown from remindedAt until the next visit.
    joinedAt: Math.max(0, +customer.joinedAt || 0), lastVisit: Math.max(0, +customer.lastVisit || 0), remindedAt: Math.max(0, +customer.remindedAt || 0),
    // Extras (database cards): birthday gift due now, and when a friend's bonus and the last reward came (ms).
    birthday: customer.birthday === true, lastFriend: Math.max(0, +customer.lastFriend || 0), lastRedeem: Math.max(0, +customer.lastRedeem || 0),
    // The customer's own secret (database cards): it becomes the pass's token for live updates.
    secret: /^[a-f0-9]{48}$/.test(customer.secret || '') ? customer.secret : ''
  };
  if (!/^[a-z0-9-]{1,40}$/.test(c.id)) throw new Error('Invalid card id');
  if (!/^[A-Z0-9]{6}$/.test(m.id)) throw new Error('Invalid customer code');
  if (!c.business || !c.title) throw new Error('Missing card name');
  m.stamps = Math.min(m.stamps, c.stampsNeeded);
  return { card: c, customer: m, lang: CARD_LANGS.includes(lang) ? lang : 'it' };
}

export const LABELS = {
  it: { stamps: 'TIMBRI', reward: 'PREMIO', member: 'CLIENTE', how: 'Come funziona', howText: n => `Mostra il codice alla cassa a ogni visita: ricevi un timbro. Dopo ${n} timbri ricevi il premio.`, by: 'Carta fedeltà con', change: 'Timbri: %@', points: 'Timbri', news: 'Novità', quiet: 'Un timbro a ogni visita.', double: 'Doppio timbro', review: 'Lascia una recensione', where: 'Dove siamo', directions: 'Indicazioni stradali' },
  pl: { stamps: 'PIECZĄTKI', reward: 'NAGRODA', member: 'KLIENT', how: 'Jak to działa', howText: n => `Przy każdej wizycie pokaż kod przy kasie i odbierz pieczątkę. Po ${n} pieczątkach nagroda jest Twoja.`, by: 'Karta lojalnościowa od', change: 'Pieczątki: %@', points: 'Pieczątki', news: 'Nowości', quiet: 'Pieczątka przy każdej wizycie.', double: 'Podwójne pieczątki', review: 'Wystaw opinię', where: 'Gdzie jesteśmy', directions: 'Wyznacz trasę' },
  es: { stamps: 'SELLOS', reward: 'PREMIO', member: 'CLIENTE', how: 'Cómo funciona', howText: n => `Enseña el código en caja en cada visita y recibe un sello. Con ${n} sellos, el premio es tuyo.`, by: 'Tarjeta de fidelidad de', change: 'Sellos: %@', points: 'Sellos', news: 'Novedades', quiet: 'Un sello en cada visita.', double: 'Sellos dobles', review: 'Deja una reseña', where: 'Dónde estamos', directions: 'Cómo llegar' },
  ru: { stamps: 'ШТАМПЫ', reward: 'НАГРАДА', member: 'КЛИЕНТ', how: 'Как это работает', howText: n => `Показывайте код на кассе при каждом визите и получайте штамп. Соберите ${n} и получите награду.`, by: 'Карта лояльности от', change: 'Штампы: %@', points: 'Штампы', news: 'Новости', quiet: 'Штамп за каждый визит.', double: 'Двойные штампы', review: 'Оставить отзыв', where: 'Где мы', directions: 'Проложить маршрут' },
  en: { stamps: 'STAMPS', reward: 'REWARD', member: 'MEMBER', how: 'How it works', howText: n => `Show the code at the till every visit to get a stamp. After ${n} stamps you get the reward.`, by: 'Loyalty card by', change: 'Stamps: %@', points: 'Stamps', news: 'News', quiet: 'One stamp every visit.', double: 'Double stamps', review: 'Leave a review', where: 'Find us', directions: 'Get directions' }
};
