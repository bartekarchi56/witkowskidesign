/*
 * Everything you are likely to change lives here: name, contact details,
 * prices and the starter templates. The website, dashboard, brochure and
 * outreach kit all read from this file.
 */
window.CONFIG = {
  brand: 'Timbro',

  // Where the site is published. Printed QR codes point here, so set it
  // before printing anything (e.g. https://timbro.it/).
  siteUrl: 'https://timbro.witkowskidesign.com/',

  // Your Supabase project (Settings → API). Leave empty to run the
  // browser-only demo, where data stays on one device.
  // Example cards that always run as a browser demo (printed brochures point to them).
  demoCards: ['the-coffee', 'orsonero', 'sisu', 'parzymy', 'younique', 'cafezal', 'velvet', 'casadiale'],

  supabase: {
    url: 'https://xchpnvadjxonhnknywis.supabase.co',
    anonKey: 'sb_publishable_7zczBoBp11UwHVLlIz8XuA_XnrAigOn'  // publishable/anon key (safe to publish: the database checks every call)
  },

  // Address of the wallet server (wallet/server.js) once it is deployed,
  // e.g. 'https://wallet.timbro.it'. Empty = "Add to Wallet" stays switched off.
  walletApi: 'https://timbro-wallet.onrender.com',
  // Which Wallets the server is set up for (its /health says so). Add 'google' once Google Wallet is ready.
  walletPlatforms: ['apple', 'google'],

  contact: {
    name: 'Bartek Witkowski',
    phone: '+48 530 340 988',  // also used for WhatsApp
    email: '',            // e.g. 'ciao@timbro.it'
    city: 'Milano'
  },

  // Who provides the service, shown on the legal pages (legal/). Fill in the
  // empty fields once the business is registered; until then the pages show
  // a highlighted "to be completed".
  legal: {
    company: 'Witkowski Design',
    owner: 'Bartosz Witkowski',  // legal name (brochures use 'Bartek' from contact.name)
    address: '',          // registered address, e.g. 'ul. ..., 00-000 Warszawa, Polska'
    vat: '',              // VAT / NIP / partita IVA
    email: 'bartek.archi56@gmail.com', // contact for privacy and legal requests
    country: 'Polska',    // country of registration, e.g. 'Polska' / 'Italia'; sets the applicable law
    updated: '2026-12-26' // date shown as "last updated"
  },

  // Default notification texts; each café can change them (dashboard → Notifications).
  // {name} first name · {left} stamps to go ("1 timbro", "3 stamps", "2 pieczątki") · {reward} · {business}
  // A card shows them in its own language (card.lang) and in English to visitors browsing in English.
  messages: {
    close:  { on: true, left: 1, it: 'Ancora {left} per {reward}! Ti aspettiamo da {business}.', en: 'Just {left} to go for {reward}! See you at {business}.',
              pl: 'Jeszcze {left} i odbierasz nagrodę: {reward}. {business} czeka na Ciebie!',
              es: '¡Solo {left} más para {reward}! Te esperamos en {business}.',
              ru: 'Ещё {left} до награды: {reward}. Ждём вас в {business}!' },
    ready:  { on: true, it: '{name}, il tuo premio è pronto: {reward}. Mostra la carta alla cassa.', en: '{name}, your reward is ready: {reward}. Show your card at the till.',
              pl: '{name}, Twoja nagroda czeka: {reward}. Pokaż kartę przy kasie.',
              es: '{name}, tu premio está listo: {reward}. Enseña la tarjeta en caja.',
              ru: '{name}, ваша награда готова: {reward}. Покажите карту на кассе.' },
    remind: { on: true, days: 21, it: 'Ciao {name}! Ancora {left} per {reward}. Passa a trovarci da {business}.', en: 'Hi {name}! Just {left} to go for {reward}. Come and see us at {business}.',
              pl: 'Cześć {name}! Jeszcze {left} i odbierasz nagrodę: {reward}. Wpadnij, {business} czeka na Ciebie.',
              es: '¡Hola {name}! Solo {left} más para {reward}. Pásate por {business}.',
              ru: 'Привет, {name}! Ещё {left} до награды: {reward}. Заходите в {business}.' },
    near:   { on: false, it: 'Sei vicino a {business}: ancora {left} per {reward}.', en: 'You are near {business}: {left} to go for {reward}.',
              pl: '{business} jest tuż obok! Jeszcze {left} i odbierasz nagrodę: {reward}.',
              es: 'Estás cerca de {business}: {left} más para {reward}.',
              ru: 'Вы рядом с {business}: ещё {left} до награды: {reward}.' },
    // Extras, off until the café switches them on. friend: Bring a friend (the friend's first stamp gives
    // them and whoever invited them one more; this text goes to the inviter). double: double-stamp hours
    // (week: 1 = Monday … 7 = Sunday; from, to: hours, café time). birthday: a gift in the week from the
    // customer's birthday, given at the till. review: a Google review link for 3 days after each reward.
    friend: { on: false, it: 'Grazie {name}! Un amico si è unito con il tuo invito: un timbro in regalo per te.', en: 'Thanks {name}! A friend joined with your invite: a free stamp for you.',
              pl: 'Dziękujemy, {name}! Znajomy dołączył z Twojego zaproszenia: pieczątka w prezencie dla Ciebie.',
              es: '¡Gracias {name}! Un amigo se ha unido con tu invitación: un sello de regalo para ti.',
              ru: 'Спасибо, {name}! Друг присоединился по вашему приглашению: дарим вам штамп.' },
    double: { on: false, week: [2, 3], from: 15, to: 17 },
    birthday: { on: false, it: 'Buon compleanno {name}! Questa settimana {reward} te lo offriamo noi 🎂', en: 'Happy birthday {name}! This week {reward} is on us 🎂',
              pl: 'Wszystkiego najlepszego, {name}! W tym tygodniu {reward} na nasz koszt 🎂',
              es: '¡Feliz cumpleaños {name}! Esta semana {reward} corre de nuestra cuenta 🎂',
              ru: 'С днём рождения, {name}! На этой неделе {reward} за наш счёт 🎂' },
    review: { on: false, url: '', it: 'Ti è piaciuto? Lasciaci una recensione su Google: ci aiuta tantissimo.', en: 'Enjoyed it? Leave us a Google review: it helps us a lot.',
              pl: 'Smakowało? Zostaw nam opinię w Google: bardzo nam to pomoże.',
              es: '¿Te ha gustado? Déjanos una reseña en Google: nos ayuda muchísimo.',
              ru: 'Понравилось? Оставьте нам отзыв в Google: это очень помогает.' }
  },

  // A message to all customers (dashboard → Notifications): one a day, on the cards for 3 days.
  newsHours: 72,

  currency: '€',
  trialDays: 30,
  yearlyMonths: 10,       // pay 10 months, get 12

  // design: 'self'   = the café customises logo, colours, background and stamp;
  //                    every change is approved by Witkowski Design first.
  //         'custom' = Witkowski Design designs the card; the café asks for changes.
  // cards: how many card designs the café can run (0 = unlimited, shown as ∞). Customers are
  //        unlimited on every plan. Start's 1 is checked in owner_save_card (update 35).
  // contact: true = not sold online: the price is "from", per location, and the
  //                 button opens WhatsApp. Witkowski Design sets the plan in Studio.
  // A plan's monthly price for n locations (Pro: tiers of [up to, each, flat]: a flat price for the first locations, then a price each).
  // In Polish the prices are the plan's own złoty amounts (`pln`), not a conversion; the checkout charges the same.
  currency: lang => (lang || I18N.lang) === 'pl' ? 'PLN' : 'EUR',
  money(n, dec = 0, lang = I18N.lang) { return new Intl.NumberFormat(lang === 'en' ? 'en-IE' : I18N.locale(lang), { style: 'currency', currency: this.currency(lang), minimumFractionDigits: dec, maximumFractionDigits: dec }).format(n); },
  planPrice(p, n = 1, lang) { if (this.currency(lang) === 'PLN' && p.pln) p = p.pln; if (!p.tiers) return p.month; let sum = 0, prev = 0; for (const [upTo, each, flat = 0] of p.tiers) { const k = Math.max(0, Math.min(n, upTo) - prev); if (k) sum += k * each + flat; prev = upTo; if (n <= upTo) break; } return sum; },
  plans: [
    // Start: one location. Pro: €29 for up to 3 locations, then €9 for each extra one
    // (Stripe: one graduated price, quantity = locations). Chains (11+): agreed in a conversation, no price shown.
    { id: 'start', design: 'self', month: 15, pln: { month: 65 }, locations: 1, cards: 1, staff: 3,
      it: { name: 'Start', for: 'Una sede', extras: ['1 sede, 1 modello di carta', 'Apple Wallet e Google Wallet', 'Carte regalo', 'Messaggi ai clienti, anche automatici', 'Regalo di compleanno', 'Promemoria quando passano vicino (iPhone)', 'Statistiche di base', 'Personalizzi tu logo, colori e timbro', 'Poster e QR da stampare', 'Assistenza via email'] },
      en: { name: 'Start', for: 'One location', extras: ['1 location, 1 card design', 'Apple Wallet and Google Wallet', 'Gift cards', 'Messages to your customers, automatic ones too', 'Birthday gift', 'Reminders when they walk past (iPhone)', 'Basic stats', 'You set the logo, colours and stamp', 'Printable poster and QR code', 'Email support'] },
      pl: { name: 'Start', for: 'Jeden lokal', extras: ['1 lokal, 1 wzór karty', 'Apple Wallet i Google Wallet', 'Karty podarunkowe', 'Wiadomości do klientów, także automatyczne', 'Prezent na urodziny', 'Przypomnienia, gdy przechodzą obok (iPhone)', 'Podstawowe statystyki', 'Sam ustawiasz logo, kolory i pieczątkę', 'Plakat i kod QR do wydruku', 'Wsparcie mailowe'] } },
    // Plus: no longer sold; kept so cafés already on it still see their plan's name.
    { id: 'plus', hidden: true, design: 'custom', month: 39, locations: 3, cards: 0, staff: 10,
      it: { name: 'Plus', for: 'Ci pensiamo noi', extras: [] }, en: { name: 'Plus', for: 'We handle it', extras: [] }, pl: { name: 'Plus', for: 'Zajmujemy się wszystkim', extras: [] } },
    { id: 'pro', design: 'custom', month: 29, included: 3, tiers: [[3, 0, 29], [Infinity, 9]], pln: { month: 125, tiers: [[3, 0, 125], [Infinity, 39]] }, locations: 10, cards: 0, staff: 10, popular: true,   // staff: per location
      it: { name: 'Pro', for: 'Fino a 3 sedi', extras: ['Tutto di Start, più:', '3 sedi incluse, poi €9 per ogni sede in più', 'Modelli di carta e clienti illimitati', 'Carta disegnata da noi', 'Kit stampato a casa tua (piano annuale)', 'Statistiche per sede', 'Esporta i clienti in Excel', 'Più telefoni per lo staff', 'Assistenza prioritaria su WhatsApp'] },
      en: { name: 'Pro', for: 'Up to 3 locations', extras: ['Everything in Start, plus:', '3 locations included, then €9 for each extra one', 'Unlimited card designs and customers', 'Card designed by us', 'Printed kit sent to you (yearly plan)', 'Stats per location', 'Export customers to Excel', 'More staff phones', 'Priority WhatsApp support'] },
      pl: { name: 'Pro', for: 'Do 3 lokali', extras: ['Wszystko z Start, plus:', '3 lokale w cenie, potem 39 zł za każdy kolejny', 'Bez limitu wzorów kart i klientów', 'Karta zaprojektowana przez nas', 'Wydrukowane materiały z wysyłką (plan roczny)', 'Statystyki dla każdego lokalu', 'Eksport klientów do Excela', 'Więcej telefonów obsługi', 'Priorytetowe wsparcie na WhatsAppie'] } },
    { id: 'chain', design: 'custom', month: 8, pln: { month: 35 }, contact: true, locations: 0, cards: 0, staff: 0,
      it: { name: 'Catene', for: 'Da 11 sedi in su', extras: ['Tutto di Pro, più:', 'Un prezzo per tutta l\'organizzazione', 'Prova in alcune sedi prima di partire', 'Avvio, formazione e kit per ogni sede', 'Contratto, fattura e accordo GDPR'] },
      en: { name: 'Chains', for: '11 locations or more', extras: ['Everything in Pro, plus:', 'One price for the whole organisation', 'Pilot in a few locations first', 'Setup, training and a kit for every location', 'Contract, invoice and GDPR agreement'] },
      pl: { name: 'Sieci', for: 'Od 11 lokali', extras: ['Wszystko z Pro, plus:', 'Jedna cena dla całej organizacji', 'Najpierw pilotaż w kilku lokalach', 'Wdrożenie, szkolenie i zestaw dla każdego lokalu', 'Umowa, faktura i umowa powierzenia danych'] } }
  ],

  // Card styles. A style sets the whole look; every part can still be changed.
  //   stamp: one of the standard stamps in assets/js/stamps.js
  //          (punto, sole, ramo, fiore, stella, onda, albero, ziarno), printed in `ink`;
  //          a card's own artwork (stampImage) replaces it
  //   font:  sans | wide | serif | mono
  //   strip: background colour behind the stamps ('' = same as the card)
  styles: [
    { id: 'timbro', it: 'Timbro', en: 'Timbro', pl: 'Timbro',
      look: { color: '#FFFFFF', ink: '#2B32FF', stamp: 'sole', font: 'sans', strip: '' } },
    { id: 'minimal', it: 'Minimal', en: 'Minimal', pl: 'Minimal',
      look: { color: '#FFFFFF', ink: '#0B0B0C', stamp: 'fiore', font: 'serif', strip: '' } },
    { id: 'giappone', it: 'Giapponese', en: 'Japanese', pl: 'Japoński',
      look: { color: '#FFFFFF', ink: '#B5442E', stamp: 'onda', font: 'wide', strip: '#EEE9E1' } },
    { id: 'milano', it: 'Milano sera', en: 'Milan night', pl: 'Mediolan nocą',
      look: { color: '#0B0B0C', ink: '#C9A24A', stamp: 'stella', font: 'wide', strip: '' } },
    { id: 'bottega', it: 'Bottega', en: 'Bottega', pl: 'Bottega',
      look: { color: '#F3EEE4', ink: '#4A2E21', stamp: 'ramo', font: 'serif', strip: '' } }
  ],

  // Starter templates by type of business. Picking one fills in a sensible card.
  // look: each kind of place starts with its own stamp, lettering and colours (the owner can change them).
  templates: [
    { id: 'caffe', icon: 'cup', stamps: 10, color: '#FFFFFF', look: { stamp: 'ziarno', font: 'serif', color: '#F3EEE4', ink: '#4A2E21' },
      it: { type: 'Caffè e bar', title: 'Carta caffè', reward: 'un caffè gratis' },
      en: { type: 'Café', title: 'Coffee card', reward: 'a free coffee' },
      pl: { type: 'Kawiarnia', title: 'Karta kawowa', reward: 'darmowa kawa' },
      es: { type: 'Cafetería', title: 'Tarjeta café', reward: 'un café gratis' },
      ru: { type: 'Кофейня', title: 'Кофейная карта', reward: 'бесплатный кофе' } },
    { id: 'pasticceria', icon: 'cake', stamps: 8, color: '#FFFFFF', look: { stamp: 'cornetto', font: 'serif', color: '#FBE3E3', ink: '#C8323C' },
      it: { type: 'Pasticceria', title: 'Carta dolce', reward: 'una brioche gratis' },
      en: { type: 'Bakery', title: 'Pastry card', reward: 'a free pastry' },
      pl: { type: 'Cukiernia', title: 'Słodka karta', reward: 'darmowe ciastko' },
      es: { type: 'Pastelería', title: 'Tarjeta dulce', reward: 'un dulce gratis' },
      ru: { type: 'Кондитерская', title: 'Сладкая карта', reward: 'бесплатная выпечка' } },
    { id: 'aperitivo', icon: 'glass', stamps: 8, color: '#0B0B0C', look: { stamp: 'calice', font: 'wide', color: '#0B0B0C', ink: '#C9A24A' },
      it: { type: 'Aperitivo', title: 'Carta aperitivo', reward: 'uno spritz gratis' },
      en: { type: 'Cocktail bar', title: 'Aperitivo card', reward: 'a free spritz' },
      pl: { type: 'Bar koktajlowy', title: 'Karta aperitivo', reward: 'darmowy spritz' },
      es: { type: 'Coctelería', title: 'Tarjeta aperitivo', reward: 'un spritz gratis' },
      ru: { type: 'Коктейль-бар', title: 'Карта аперитива', reward: 'бесплатный спритц' } },
    { id: 'gelateria', icon: 'cone', stamps: 8, color: '#FFFFFF', look: { stamp: 'cono', font: 'sans', color: '#FFF4D6', ink: '#E07A12' },
      it: { type: 'Gelateria', title: 'Carta gelato', reward: 'una coppetta gratis' },
      en: { type: 'Gelato shop', title: 'Gelato card', reward: 'a free gelato' },
      pl: { type: 'Lodziarnia', title: 'Lodowa karta', reward: 'darmowa gałka lodów' },
      es: { type: 'Heladería', title: 'Tarjeta helado', reward: 'un helado gratis' },
      ru: { type: 'Джелатерия', title: 'Карта мороженого', reward: 'бесплатное мороженое' } },
    { id: 'pizzeria', icon: 'pizza', stamps: 10, color: '#0B0B0C', look: { stamp: 'pizza', font: 'serif', color: '#EEE5D8', ink: '#6B7262' },
      it: { type: 'Pizzeria', title: 'Carta pizza', reward: 'una margherita gratis' },
      en: { type: 'Pizzeria', title: 'Pizza card', reward: 'a free margherita' },
      pl: { type: 'Pizzeria', title: 'Karta pizzerii', reward: 'darmowa margherita' },
      es: { type: 'Pizzería', title: 'Tarjeta pizza', reward: 'una margarita gratis' },
      ru: { type: 'Пиццерия', title: 'Карта пиццы', reward: 'бесплатная маргарита' } },
    { id: 'parrucchiere', icon: 'scissors', stamps: 6, color: '#0B0B0C', look: { stamp: 'forbici', font: 'wide', color: '#0B0B0C', ink: '#FFFFFF' },
      it: { type: 'Parrucchiere', title: 'Carta taglio', reward: 'una piega gratis' },
      en: { type: 'Hair salon', title: 'Haircut card', reward: 'a free blow-dry' },
      pl: { type: 'Fryzjer', title: 'Karta fryzjerska', reward: 'darmowe modelowanie' },
      es: { type: 'Peluquería', title: 'Tarjeta peluquería', reward: 'un peinado gratis' },
      ru: { type: 'Парикмахерская', title: 'Карта парикмахерской', reward: 'бесплатная укладка' } },
    { id: 'estetica', icon: 'leaf', stamps: 6, color: '#FFFFFF', look: { stamp: 'loto', font: 'sans', color: '#C9E3A3', ink: '#2F4A2B' },
      it: { type: 'Centro estetico', title: 'Carta bellezza', reward: 'un trattamento viso gratis' },
      en: { type: 'Beauty salon', title: 'Beauty card', reward: 'a free facial' },
      pl: { type: 'Salon kosmetyczny', title: 'Karta salonu', reward: 'darmowy zabieg na twarz' },
      es: { type: 'Centro de estética', title: 'Tarjeta belleza', reward: 'un tratamiento facial gratis' },
      ru: { type: 'Салон красоты', title: 'Карта красоты', reward: 'бесплатный уход за лицом' } }
  ]
};
