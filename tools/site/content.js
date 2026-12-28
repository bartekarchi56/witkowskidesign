/*
 * The pages people find on Google, one object per page and language: { slug, nav, title, desc, h1, lede, card, blocks, faq }.
 * build.js turns them into plain HTML (/it/…, /en/…, /pl/…). Rules: only what Timbro really does; no em dashes; prices of
 * other services exactly as published, with the date, and what they do better too. Checked: 26 December 2026.
 * Blocks: { h, p:[…] } text · { h, list:[…] } · { h, tiles:[[title, text]…] } · { h, table:{head, rows, note} } · { w:'locations'|'paper', h, p }
 */
const U = { tappi: 'https://www.thetappi.com/guides/pricing-and-plans', loopy: 'https://www.loopyloyalty.com/pricing', mimo: 'https://mimocards.site/pricing', stampioo: 'https://stampioo.com/pricing', stampme: 'https://www.stampme.com/pricing' };
const a = (u, t) => `<a href="${u}" rel="nofollow noopener">${t}</a>`;
const card = (business, title, reward, stamp, bg, ink, font = 'sans', n = 10, on = 6) => ({ business, title, reward, titleEn: title, rewardEn: reward, stamp, color: bg, ink, font, stampsNeeded: n, on });

const yes = { it: 'Sì', en: 'Yes', pl: 'Tak' }, no = { it: 'No', en: 'No', pl: 'Nie' };

module.exports = [
  // ------------------------------------------------------------------ compare
  { id: 'compare', kind: 'compare',
    it: { slug: 'confronto-carte-fedelta-digitali', nav: 'Confronto tra servizi', teaser: 'Prezzi, sedi e funzioni di Timbro, TAPPI, Loopy Loyalty, MIMO, Stampioo e Stamp Me.',
      title: 'Carte fedeltà digitali a confronto: prezzi e funzioni', desc: 'Timbro, TAPPI, Loopy Loyalty, MIMO, Stampioo e Stamp Me a confronto: prezzo al mese, sedi incluse, prova gratuita. Prezzi pubblicati, verificati il 26 dicembre 2026.',
      h1: 'Carte fedeltà digitali a confronto.', lede: 'Quanto costano davvero, quante sedi includono e per chi vanno bene. Anche quando la risposta non siamo noi.',
      card: card('Caffè Aurora', 'Carta caffè', 'un caffè gratis', 'sole', '#FFFFFF', '#2B32FF'),
      blocks: [
        { w: 'locations', h: 'Quante sedi hai?', p: 'Sposta il cursore: ecco il piano più economico di ogni servizio che pubblica prezzi in euro per quel numero di sedi.', note: 'Prezzi mensili senza IVA. TAPPI: Starter per una sede (solo timbri, una persona), da due sedi il piano Growth.' },
        { h: 'I piani, uno accanto all\'altro', table: { head: ['', 'Timbro', 'TAPPI', 'Loopy Loyalty', 'MIMO', 'Stampioo', 'Stamp Me'], rows: [
          ['Primo piano', '€15, 1 sede', '€19, 1 sede', '$25, 1 sede', '€25, 1 sede', '€29, 1 sede', '€29, 1 sede'],
          ['Piano medio', '€29, fino a 3 sedi', '€39 + €10 a sede in più', '$69, 3 sedi', '€45, 3 sedi', '€49, 5 sedi', '€49, 1 sede'],
          ['Prova gratuita', '30 giorni', 'Growth: primo mese a €1', '15 giorni', '14 giorni', '30 giorni', '30 giorni'],
          ['Chi disegna la carta', 'Tu (Start) o noi (Pro)', 'Tu', 'Tu', 'Tu', 'Tu', 'Vedi il loro sito']],
          note: `Prezzi pubblicati, verificati il 26 dicembre 2026; possono cambiare. Controlla sempre alla fonte: ${a(U.tappi, 'TAPPI')}, ${a(U.loopy, 'Loopy Loyalty')}, ${a(U.mimo, 'MIMO')}, ${a(U.stampioo, 'Stampioo')}, ${a(U.stampme, 'Stamp Me')}. Esistono altri servizi, alcuni più economici o gratuiti con limiti. I marchi sono dei rispettivi proprietari.` } },
        { h: 'Come scegliere', tiles: [['Hai un locale o due', 'Conta il prezzo di ingresso e quello che include. Guarda se compleanni, promemoria e carte regalo sono nel primo piano o in quello dopo.'], ['Hai più di otto sedi', 'I piani con sedi illimitate diventano interessanti. Con Timbro, da 11 sedi facciamo un prezzo su misura.'], ['Non vuoi pensarci', 'Chiedi chi disegna la carta e chi ti risponde. È la parte in cui i servizi si somigliano di meno.']] }],
      faq: [['Qual è il servizio più economico?', 'Dipende dalle sedi. Tra quelli in questa pagina, Timbro costa meno per una sede e fino a 8. Fuori da questa lista ci sono app più economiche e piani gratuiti con un tetto di clienti.'], ['Posso passare a Timbro da un altro servizio?', 'Sì. Crei la nuova carta e i clienti la salvano dal nuovo QR. Per non perdere nessuno, tieni attiva la vecchia finché le carte in corso non sono piene.'], ['I clienti devono scaricare un\'app?', 'Con Timbro no: la carta sta in Apple Wallet o Google Wallet.']] },
    en: { slug: 'compare-digital-loyalty-cards', nav: 'Compare services', teaser: 'Prices, locations and features of Timbro, TAPPI, Loopy Loyalty, MIMO, Stampioo and Stamp Me.',
      title: 'Digital loyalty cards compared: prices and features', desc: 'Timbro, TAPPI, Loopy Loyalty, MIMO, Stampioo and Stamp Me side by side: monthly price, locations included, free trial. Published prices, checked on 26 December 2026.',
      h1: 'Digital loyalty cards, compared.', lede: 'What they really cost, how many locations they include and who they suit. Even when the answer isn\'t us.',
      card: card('Caffè Aurora', 'Coffee card', 'a free coffee', 'sole', '#FFFFFF', '#2B32FF'),
      blocks: [
        { w: 'locations', h: 'How many locations do you have?', p: 'Move the slider to see the cheapest plan for that many locations, from each service that publishes euro prices.', note: 'Monthly prices without VAT. TAPPI: Starter for one location (stamps only, one staff member), Growth from two.' },
        { h: 'The plans, side by side', table: { head: ['', 'Timbro', 'TAPPI', 'Loopy Loyalty', 'MIMO', 'Stampioo', 'Stamp Me'], rows: [
          ['First plan', '€15, 1 location', '€19, 1 location', '$25, 1 location', '€25, 1 location', '€29, 1 location', '€29, 1 location'],
          ['Middle plan', '€29, up to 3 locations', '€39 + €10 per extra location', '$69, 3 locations', '€45, 3 locations', '€49, 5 locations', '€49, 1 location'],
          ['Free trial', '30 days', 'Growth: first month €1', '15 days', '14 days', '30 days', '30 days'],
          ['Who designs the card', 'You (Start) or we do (Pro)', 'You', 'You', 'You', 'You', 'See their site']],
          note: `Published prices, checked on 26 December 2026; they can change. Always check at the source: ${a(U.tappi, 'TAPPI')}, ${a(U.loopy, 'Loopy Loyalty')}, ${a(U.mimo, 'MIMO')}, ${a(U.stampioo, 'Stampioo')}, ${a(U.stampme, 'Stamp Me')}. Other services exist, some cheaper or free with limits. Trademarks belong to their owners.` } },
        { h: 'How to choose', tiles: [['You have one or two places', 'The entry price matters, and what it includes. Check whether birthdays, reminders and gift cards are in the first plan or the next one up.'], ['You have more than eight', 'Plans with unlimited locations start to make sense. At Timbro we agree a price with you from 11 locations.'], ['You\'d rather not think about it', 'Ask who designs the card and who answers when you write. That\'s where services differ most.']] }],
      faq: [['Which service is cheapest?', 'It depends on your locations. Of the services on this page, Timbro costs least for one location and up to 8. Outside this list there are cheaper apps, and free plans with a cap on customers.'], ['Can I move to Timbro from another service?', 'Yes. You make the new card and customers save it from the new QR code. To keep everyone, leave the old one running until open cards are full.'], ['Do customers need an app?', 'Not with Timbro: the card lives in Apple Wallet or Google Wallet.']] },
    pl: { slug: 'porownanie-kart-lojalnosciowych', nav: 'Porównanie usług', teaser: 'Ceny, lokale i funkcje: Timbro, TAPPI, Loopy Loyalty, MIMO, Stampioo i Stamp Me.',
      title: 'Cyfrowe karty lojalnościowe: porównanie cen i funkcji', desc: 'Timbro, TAPPI, Loopy Loyalty, MIMO, Stampioo i Stamp Me obok siebie: cena miesięczna, liczba lokali, okres próbny. Opublikowane ceny, sprawdzone 26 grudnia 2026.',
      h1: 'Cyfrowe karty lojalnościowe. Porównanie.', lede: 'Ile naprawdę kosztują, ile lokali obejmują i dla kogo są dobre. Także wtedy, gdy odpowiedzią nie jesteśmy my.',
      card: card('Kawiarnia Aurora', 'Karta kawowa', 'kawa gratis', 'sole', '#FFFFFF', '#2B32FF'),
      blocks: [
        { w: 'locations', h: 'Ile masz lokali?', p: 'Przesuń suwak i zobacz najtańszy plan dla tylu lokali. Porównujemy tu Timbro i TAPPI, bo obie usługi podają ceny w złotych.', note: 'Ceny miesięczne netto. TAPPI: Starter dla jednego lokalu (tylko pieczątki, jedna osoba z obsługi), od dwóch lokali plan Growth.' },
        { h: 'Plany obok siebie', table: { head: ['', 'Timbro', 'TAPPI', 'Loopy Loyalty', 'MIMO', 'Stampioo', 'Stamp Me'], rows: [
          ['Pierwszy plan', '65 zł, 1 lokal', '89 zł, 1 lokal', '25 $, 1 lokal', '25 €, 1 lokal', '29 €, 1 lokal', '29 €, 1 lokal'],
          ['Średni plan', '125 zł, do 3 lokali', '189 zł + 49 zł za kolejny lokal', '69 $, 3 lokale', '45 €, 3 lokale', '49 €, 5 lokali', '49 €, 1 lokal'],
          ['Okres próbny', '30 dni za darmo', 'Growth: pierwszy miesiąc za 5 zł', '15 dni', '14 dni', '30 dni', '30 dni'],
          ['Kto projektuje kartę', 'Ty (Start) albo my (Pro)', 'Ty', 'Ty', 'Ty', 'Ty', 'Sprawdź na ich stronie']],
          note: `Opublikowane ceny, sprawdzone 26 grudnia 2026; mogą się zmienić. Zawsze sprawdź u źródła: ${a(U.tappi, 'TAPPI')}, ${a(U.loopy, 'Loopy Loyalty')}, ${a(U.mimo, 'MIMO')}, ${a(U.stampioo, 'Stampioo')}, ${a(U.stampme, 'Stamp Me')}. Są też inne usługi, niektóre tańsze albo darmowe z limitami. Znaki towarowe należą do ich właścicieli.` } },
        { h: 'Jak wybrać', tiles: [['Masz jeden lub dwa lokale', 'Liczy się cena na start i to, co obejmuje. Sprawdź, czy urodziny, przypomnienia i karty podarunkowe są w pierwszym planie, czy dopiero w wyższym.'], ['Masz więcej lokali', 'Policz cenę za wszystkie lokale razem, a nie za pierwszy. W Timbro od 11 lokali ustalamy cenę indywidualnie.'], ['Nie chcesz się tym zajmować', 'Zapytaj, kto projektuje kartę i kto odpisuje na wiadomości. Tu usługi różnią się najbardziej.']] }],
      faq: [['Która usługa jest najtańsza?', 'To zależy od liczby lokali. Spośród usług na tej stronie Timbro ma najniższą cenę za jeden lokal. Poza tą listą są tańsze aplikacje i darmowe plany z limitem klientów.'], ['Czy mogę przejść do Timbro z innej usługi?', 'Tak. Tworzysz nową kartę, a klienci zapisują ją z nowego kodu QR. Żeby nikogo nie stracić, zostaw starą kartę do czasu, aż klienci zapełnią rozpoczęte.'], ['Czy klienci muszą pobrać aplikację?', 'W Timbro nie: karta jest w Apple Wallet albo Google Wallet.']] } },

  // ------------------------------------------------------------------ paper
  { id: 'paper', kind: 'compare',
    it: { slug: 'carta-fedelta-digitale-o-cartacea', nav: 'Digitale o cartoncino?', teaser: 'Quanto costa stampare cartoncini, e cosa cambia con la carta nel telefono.',
      title: 'Carta fedeltà digitale o cartacea? Costi e differenze', desc: 'Cartoncino a timbri o carta nel Wallet: costi di stampa, carte perse, messaggi ai clienti. Con un calcolatore per il tuo locale.',
      h1: 'Digitale o cartoncino?', lede: 'Il cartoncino funziona da sempre. Ecco cosa guadagni, e cosa no, quando lo sposti nel telefono.',
      card: card('Bar Centrale', 'Carta caffè', 'un caffè gratis', 'punto', '#FFFFFF', '#1D1D1F'),
      blocks: [
        { w: 'paper', h: 'Quanto spendi in cartoncini?', p: 'Metti i tuoi numeri. È solo la stampa: non contiamo il tempo per ordinarli.' },
        { h: 'Cosa cambia al bancone', tiles: [['Non si perde', 'La carta sta accanto ai biglietti del treno e alle carte d\'imbarco. Chi cambia iPhone la ritrova con iCloud.'], ['Puoi scrivere ai clienti', 'Un nuovo dolce, un orario diverso, un regalo di compleanno: il messaggio arriva sul telefono.'], ['Vedi chi torna', 'Quante visite, in quali ore, quanti premi. Con il cartoncino lo sai a occhio.'], ['Nessun timbro in tasca', 'I timbri li aggiunge solo il telefono dello staff.']] },
        { h: 'Quando il cartoncino va bene', p: ['Se hai pochi clienti abituali che conosci per nome, il cartoncino basta e avanza. E alcuni clienti lo preferiranno sempre: puoi tenere entrambi, senza problemi.'] }],
      faq: [['Quanto costa la carta digitale?', 'Con Timbro €15 al mese per una sede, senza limiti di clienti e timbri. I primi 30 giorni sono gratis.'], ['E i cartoncini già iniziati?', 'Quando il cliente salva la carta nuova, puoi aggiungere i timbri che aveva già.'], ['Serve internet alla cassa?', 'Sì, al telefono dello staff serve una connessione per aggiungere i timbri.']] },
    en: { slug: 'digital-vs-paper-loyalty-cards', nav: 'Digital or paper?', teaser: 'What printing paper cards costs, and what changes when the card is in the phone.',
      title: 'Digital vs paper loyalty cards: costs and differences', desc: 'Paper stamp card or a card in Wallet: printing costs, lost cards, messages to customers. With a calculator for your own place.',
      h1: 'Digital or paper?', lede: 'Paper stamp cards have always worked. Here\'s what you gain, and what you don\'t, by moving them to the phone.',
      card: card('Corner Café', 'Coffee card', 'a free coffee', 'punto', '#FFFFFF', '#1D1D1F'),
      blocks: [
        { w: 'paper', h: 'What do your paper cards cost?', p: 'Put in your own numbers. This is printing only: we don\'t count the time spent ordering them.' },
        { h: 'What changes at the counter', tiles: [['It doesn\'t get lost', 'The card sits next to train tickets and boarding passes. On a new iPhone, iCloud brings it back.'], ['You can write to customers', 'A new cake, different hours, a birthday gift: the message lands on their phone.'], ['You see who returns', 'How many visits, at which hours, how many rewards. With paper it\'s guesswork.'], ['No stamp in anyone\'s pocket', 'Only a staff phone can add stamps.']] },
        { h: 'When paper is fine', p: ['If you have a handful of regulars and know them all by name, paper does the job. And some customers will always prefer it: you can happily keep both.'] }],
      faq: [['What does the digital card cost?', 'With Timbro, €15 a month for one location with no limit on customers or stamps. The first 30 days are free.'], ['What about half-full paper cards?', 'When the customer saves the new card, you can add the stamps they already had.'], ['Do I need internet at the till?', 'Yes, the staff phone needs a connection to add stamps.']] },
    pl: { slug: 'karta-lojalnosciowa-cyfrowa-czy-papierowa', nav: 'Cyfrowa czy papierowa?', teaser: 'Ile kosztuje druk kartoników i co się zmienia, gdy karta jest w telefonie.',
      title: 'Karta lojalnościowa cyfrowa czy papierowa? Koszty i różnice', desc: 'Papierowa karta na pieczątki czy karta w telefonie: koszt druku, zgubione karty, wiadomości do klientów. Z kalkulatorem dla Twojego lokalu.',
      h1: 'Cyfrowa czy papierowa?', lede: 'Kartonik na pieczątki działa od zawsze. Zobacz, co zyskujesz, a czego nie, gdy przeniesiesz go do telefonu.',
      card: card('Kawiarnia Rynek', 'Karta kawowa', 'kawa gratis', 'punto', '#FFFFFF', '#1D1D1F'),
      blocks: [
        { w: 'paper', h: 'Ile kosztują Cię kartoniki?', p: 'Wpisz swoje liczby. To sam druk: nie liczymy czasu na zamawianie.' },
        { h: 'Co się zmienia przy ladzie', tiles: [['Nie ginie', 'Karta jest obok biletów na pociąg i kart pokładowych. Na nowym iPhonie wraca razem z iCloud.'], ['Możesz napisać do klientów', 'Nowe ciasto, inne godziny, prezent na urodziny: wiadomość trafia na telefon.'], ['Widzisz, kto wraca', 'Ile wizyt, w jakich godzinach, ile nagród. Przy papierze zostaje zgadywanie.'], ['Nikt nie nosi pieczątki w kieszeni', 'Pieczątki dodaje tylko telefon obsługi.']] },
        { h: 'Kiedy papier wystarczy', p: ['Jeśli masz garstkę stałych gości i znasz ich z imienia, kartonik zupełnie wystarczy. Niektórzy klienci zawsze będą go woleli: możesz spokojnie zostawić jedno i drugie.'] }],
      faq: [['Ile kosztuje karta cyfrowa?', 'W Timbro 65 zł netto miesięcznie za jeden lokal, bez limitu klientów i pieczątek. Pierwsze 30 dni jest za darmo.'], ['Co z zaczętymi kartonikami?', 'Gdy klient zapisze nową kartę, możesz dodać pieczątki, które już miał.'], ['Czy przy kasie potrzebny jest internet?', 'Tak, telefon obsługi musi mieć połączenie, żeby dodać pieczątkę.']] } },

  // ------------------------------------------------------------------ TAPPI
  { id: 'tappi', kind: 'compare',
    it: { slug: 'timbro-o-tappi', nav: 'Timbro e TAPPI', teaser: 'Due servizi simili. Dove è più forte l\'uno e dove l\'altro.',
      title: 'Timbro o TAPPI? Un confronto onesto', desc: 'Timbro e TAPPI a confronto: prezzi per sede, cosa include il primo piano, prova gratuita, tipi di carta. Verificato il 26 dicembre 2026.',
      h1: 'Timbro o TAPPI?', lede: 'Entrambi mettono la carta fedeltà nel Wallet, senza app. La differenza è in cosa trovi nel primo piano e in chi fa il lavoro.',
      card: card('Forno Mirto', 'Carta dolce', 'una brioche gratis', 'ramo', '#F3EEE4', '#4A2E21', 'serif', 8, 5),
      blocks: [
        { h: 'In breve', table: { head: ['', 'Timbro', 'TAPPI'], rows: [
          ['Una sede', '€15 al mese', '€19 al mese (Starter)'], ['Tre sedi', '€29 al mese', '€59 al mese (Growth)'], ['Come inizi', '30 giorni gratis, senza carta di credito', 'Growth: primo mese a €1'],
          ['Telefoni dello staff nel primo piano', '3', '1'], ['Messaggi automatici (compleanno, clienti assenti)', 'Dal primo piano', 'Da Growth'], ['Carte regalo', 'Dal primo piano', 'Non in Starter'], ['Tipi di carta', 'Timbri e carte regalo', 'Più tipi, da Growth'], ['Messaggi a tutti', 'Uno al giorno', 'Senza limiti'], ['Collegamento alla cassa', 'API su richiesta', 'Nel piano Scale']],
          note: `Prezzi senza IVA, dalla ${a(U.tappi, 'pagina prezzi di TAPPI')}, verificati il 26 dicembre 2026. TAPPI è un marchio del suo proprietario.` } },
        { h: 'Scegli Timbro se', list: ['hai un bar, un forno o un ristorante e vuoi i timbri, fatti bene', 'vuoi compleanni, promemoria e carte regalo già nel primo piano', 'hai due o tre sedi: €29 in tutto', 'preferisci che la carta la disegni qualcun altro (piano Pro)'] },
        { h: 'Scegli TAPPI se', list: ['ti servono punti, livelli o abbonamenti, per esempio in palestra', 'vuoi scrivere a tutti i clienti più volte al giorno', 'usi già uno strumento con cui si collega'] }],
      faq: [['Timbro ha le carte a punti?', 'No. Timbro fa carte a timbri e carte regalo. Il premio può essere un omaggio o uno sconto.'], ['Posso provare entrambi?', 'Sì, Timbro è gratis per 30 giorni e non chiede la carta di credito.']] },
    en: { slug: 'timbro-vs-tappi', nav: 'Timbro vs TAPPI', teaser: 'Two similar services. Where each one is stronger.',
      title: 'Timbro vs TAPPI: an honest comparison', desc: 'Timbro and TAPPI compared: price per location, what the first plan includes, free trial, card types. Checked on 26 December 2026.',
      h1: 'Timbro or TAPPI?', lede: 'Both put the loyalty card in Wallet, with no app. The difference is what you get in the first plan, and who does the work.',
      card: card('Forno Mirto', 'Pastry card', 'a free pastry', 'ramo', '#F3EEE4', '#4A2E21', 'serif', 8, 5),
      blocks: [
        { h: 'In short', table: { head: ['', 'Timbro', 'TAPPI'], rows: [
          ['One location', '€15 a month', '€19 a month (Starter)'], ['Three locations', '€29 a month', '€59 a month (Growth)'], ['How you start', '30 days free, no credit card', 'Growth: first month €1'],
          ['Staff phones in the first plan', '3', '1'], ['Automatic messages (birthday, customers who stay away)', 'From the first plan', 'From Growth'], ['Gift cards', 'From the first plan', 'Not in Starter'], ['Card types', 'Stamps and gift cards', 'More types, from Growth'], ['Messages to everyone', 'One a day', 'Unlimited'], ['Connecting a till', 'API on request', 'In the Scale plan']],
          note: `Prices without VAT, from ${a(U.tappi, 'TAPPI\'s pricing page')}, checked on 26 December 2026. TAPPI is a trademark of its owner.` } },
        { h: 'Choose Timbro if', list: ['you run a café, bakery or restaurant and want stamps, done well', 'you want birthdays, reminders and gift cards in the first plan', 'you have two or three locations: €29 for all of them', 'you\'d rather have someone design the card for you (Pro plan)'] },
        { h: 'Choose TAPPI if', list: ['you need points, tiers or memberships, for a gym for example', 'you want to message all your customers several times a day', 'you already use a tool it connects to'] }],
      faq: [['Does Timbro have points cards?', 'No. Timbro makes stamp cards and gift cards. The reward can be something free or a discount.'], ['Can I try both?', 'Yes. Timbro is free for 30 days and doesn\'t ask for a credit card.']] },
    pl: { slug: 'timbro-czy-tappi', nav: 'Timbro czy TAPPI?', teaser: 'Dwie podobne usługi. W czym każda z nich jest mocniejsza.',
      title: 'Timbro czy TAPPI? Uczciwe porównanie', desc: 'Porównanie Timbro i TAPPI: cena za lokal, co obejmuje pierwszy plan, okres próbny, rodzaje kart. Sprawdzone 26 grudnia 2026.',
      h1: 'Timbro czy TAPPI?', lede: 'Obie usługi zapisują kartę lojalnościową w telefonie, bez aplikacji. Różnią się tym, co masz w pierwszym planie i kto wykonuje pracę.',
      card: card('Piekarnia Mirt', 'Słodka karta', 'drożdżówka gratis', 'ramo', '#F3EEE4', '#4A2E21', 'serif', 8, 5),
      blocks: [
        { h: 'W skrócie', table: { head: ['', 'Timbro', 'TAPPI'], rows: [
          ['Jeden lokal', '65 zł miesięcznie', '89 zł miesięcznie (Starter)'], ['Trzy lokale', '125 zł miesięcznie', '287 zł miesięcznie (Growth)'], ['Jak zaczynasz', '30 dni za darmo, bez karty płatniczej', 'Growth: pierwszy miesiąc za 5 zł'],
          ['Telefony obsługi w pierwszym planie', '3', '1'], ['Automatyczne wiadomości (urodziny, dawno niewidziani klienci)', 'Od pierwszego planu', 'Od planu Growth'], ['Karty podarunkowe', 'Od pierwszego planu', 'Nie w Starter'], ['Rodzaje kart', 'Pieczątki i karty podarunkowe', 'Więcej rodzajów, od Growth'], ['Wiadomości do wszystkich', 'Jedna dziennie', 'Bez limitu'], ['Połączenie z kasą', 'API na życzenie', 'W planie Scale']],
          note: `Ceny netto z ${a(U.tappi, 'cennika TAPPI')}, sprawdzone 26 grudnia 2026. TAPPI jest znakiem towarowym swojego właściciela.` } },
        { h: 'Wybierz Timbro, jeśli', list: ['prowadzisz kawiarnię, piekarnię albo restaurację i chcesz dobrze zrobionych pieczątek', 'chcesz mieć urodziny, przypomnienia i karty podarunkowe już w pierwszym planie', 'masz dwa lub trzy lokale: 125 zł za wszystkie razem', 'wolisz, żeby kartę zaprojektował ktoś inny (plan Pro)'] },
        { h: 'Wybierz TAPPI, jeśli', list: ['potrzebujesz punktów, poziomów albo karnetów, na przykład w siłowni', 'chcesz pisać do wszystkich klientów kilka razy dziennie', 'używasz już narzędzia, z którym się łączy'] }],
      faq: [['Czy Timbro ma karty punktowe?', 'Nie. Timbro robi karty na pieczątki i karty podarunkowe. Nagrodą może być coś gratis albo rabat.'], ['Czy mogę wypróbować obie usługi?', 'Tak. Timbro jest darmowe przez 30 dni i nie wymaga karty płatniczej.']] } },

  // ------------------------------------------------------------------ Loopy
  { id: 'loopy', kind: 'compare',
    it: { slug: 'alternativa-loopy-loyalty', nav: 'Alternativa a Loopy Loyalty', teaser: 'Prezzi in euro, tre sedi incluse e qualcuno che risponde in italiano.',
      title: 'Alternativa a Loopy Loyalty in italiano, da €15 al mese', desc: 'Cerchi un\'alternativa a Loopy Loyalty? Timbro costa €15 al mese per una sede e €29 fino a tre, parla italiano e include le carte regalo. Confronto del 26 dicembre 2026.',
      h1: 'Un\'alternativa a Loopy Loyalty.', lede: 'Loopy Loyalty è uno dei servizi storici per le carte a timbri nel Wallet. Timbro fa la stessa cosa pensando ai locali di quartiere, in italiano.',
      card: card('Gelato Lune', 'Carta gelato', 'una coppetta gratis', 'cono', '#FBD9DE', '#A3263B', 'sans', 8, 5),
      blocks: [
        { h: 'Piani e prezzi', table: { head: ['', 'Timbro', 'Loopy Loyalty'], rows: [['1 sede', '€15 al mese', '$25 al mese (Starter)'], ['3 sedi', '€29 al mese', '$69 al mese (Growth)'], ['10 sedi', '€92 al mese', '$95 al mese (Ultimate)'], ['Modelli di carta', '1, illimitati con Pro', '1, 3 o 10'], ['Prova gratuita', '30 giorni', '15 giorni'], ['Clienti', 'Illimitati', 'Illimitati'], ['Apple Wallet e Google Wallet', 'Sì', 'Sì'], ['Disegno della carta', 'Lo facciamo noi con Pro', 'Fai da te'], ['Carte regalo', 'Incluse', 'Non elencate nei piani']],
          note: `Prezzi di Loopy Loyalty in dollari, come pubblicati, verificati il 26 dicembre 2026: ${a(U.loopy, 'controlla alla fonte')}. Loopy Loyalty è un marchio del suo proprietario.` } },
        { h: 'Cosa trovi in più', tiles: [['Assistenza in italiano', 'Scrivi via email, o su WhatsApp con il piano Pro. Ti risponde una persona.'], ['Carta in tre lingue', 'Italiano, inglese e polacco: il turista vede la carta nella sua lingua.'], ['Materiali pronti', 'Poster con il QR da stampare, testi per Instagram e un piano per la prima settimana.']] },
        { h: 'Quando Loopy va meglio', p: ['Con dieci sedi Loopy può costare un po\' meno. E se il tuo team lavora in inglese e si trova già bene, non c\'è motivo di cambiare.'] }],
      faq: [['Devo rifare le carte dei clienti?', 'Sì, ogni cliente salva la nuova carta dal nuovo QR. Puoi aggiungere i timbri che aveva già.'], ['Il cliente nota la differenza?', 'Vede una carta nel Wallet come prima, con il disegno nuovo.']] },
    en: { slug: 'loopy-loyalty-alternative', nav: 'Loopy Loyalty alternative', teaser: 'Euro prices, three locations included and someone to design the card.',
      title: 'Loopy Loyalty alternative from €15 a month', desc: 'Looking for a Loopy Loyalty alternative? Timbro costs €15 a month for one location and €29 for up to three, with gift cards included. Compared on 26 December 2026.',
      h1: 'A Loopy Loyalty alternative.', lede: 'Loopy Loyalty is one of the long-running services for stamp cards in Wallet. Timbro does the same job with neighbourhood places in mind.',
      card: card('Gelato Lune', 'Gelato card', 'a free gelato', 'cono', '#FBD9DE', '#A3263B', 'sans', 8, 5),
      blocks: [
        { h: 'Plans and prices', table: { head: ['', 'Timbro', 'Loopy Loyalty'], rows: [['1 location', '€15 a month', '$25 a month (Starter)'], ['3 locations', '€29 a month', '$69 a month (Growth)'], ['10 locations', '€92 a month', '$95 a month (Ultimate)'], ['Card designs', '1, unlimited on Pro', '1, 3 or 10'], ['Free trial', '30 days', '15 days'], ['Customers', 'Unlimited', 'Unlimited'], ['Apple Wallet and Google Wallet', 'Yes', 'Yes'], ['Card design', 'Done for you on Pro', 'Do it yourself'], ['Gift cards', 'Included', 'Not listed in the plans']],
          note: `Loopy Loyalty prices in dollars, as published, checked on 26 December 2026: ${a(U.loopy, 'check at the source')}. Loopy Loyalty is a trademark of its owner.` } },
        { h: 'What you get on top', tiles: [['A person who answers', 'Write by email, or on WhatsApp on the Pro plan, in English, Italian or Polish.'], ['A card in three languages', 'English, Italian and Polish: visitors see the card in theirs.'], ['Everything for launch day', 'A QR poster to print, texts for Instagram and a plan for the first week.']] },
        { h: 'When Loopy is the better pick', p: ['With ten locations Loopy can cost a little less. And if your team already likes it, there\'s no reason to switch.'] }],
      faq: [['Do customers need a new card?', 'Yes, each customer saves the new card from the new QR code. You can add the stamps they already had.'], ['Will they notice a difference?', 'They see a card in Wallet as before, with the new design.']] },
    pl: { slug: 'alternatywa-dla-loopy-loyalty', nav: 'Alternatywa dla Loopy Loyalty', teaser: 'Ceny w złotych, trzy lokale w cenie i wsparcie po polsku.',
      title: 'Alternatywa dla Loopy Loyalty po polsku, od 65 zł', desc: 'Szukasz alternatywy dla Loopy Loyalty? Timbro kosztuje 65 zł miesięcznie za jeden lokal i 125 zł za trzy, działa po polsku i ma karty podarunkowe.',
      h1: 'Alternatywa dla Loopy Loyalty.', lede: 'Loopy Loyalty to jedna z usług, które od lat robią karty na pieczątki w telefonie. Timbro robi to samo z myślą o lokalach z sąsiedztwa, po polsku.',
      card: card('Lody Luna', 'Karta lodowa', 'gałka gratis', 'cono', '#FBD9DE', '#A3263B', 'sans', 8, 5),
      blocks: [
        { h: 'Plany i ceny', table: { head: ['', 'Timbro', 'Loopy Loyalty'], rows: [['1 lokal', '65 zł miesięcznie', '25 $ miesięcznie (Starter)'], ['3 lokale', '125 zł miesięcznie', '69 $ miesięcznie (Growth)'], ['10 lokali', '398 zł miesięcznie', '95 $ miesięcznie (Ultimate)'], ['Wzory kart', '1, w Pro bez limitu', '1, 3 albo 10'], ['Okres próbny', '30 dni', '15 dni'], ['Klienci', 'Bez limitu', 'Bez limitu'], ['Apple Wallet i Google Wallet', 'Tak', 'Tak'], ['Projekt karty', 'W Pro robimy go my', 'Samodzielnie'], ['Karty podarunkowe', 'W cenie', 'Brak w opisie planów']],
          note: `Ceny Loopy Loyalty w dolarach, tak jak je opublikowano, sprawdzone 26 grudnia 2026: ${a(U.loopy, 'sprawdź u źródła')}. Loopy Loyalty jest znakiem towarowym swojego właściciela.` } },
        { h: 'Co dostajesz dodatkowo', tiles: [['Wsparcie po polsku', 'Piszesz mailem, a w planie Pro także na WhatsAppie. Odpowiada człowiek.'], ['Karta w trzech językach', 'Polski, angielski i włoski: turysta widzi kartę po swojemu.'], ['Materiały na start', 'Plakat z kodem QR do druku, teksty na Instagram i plan na pierwszy tydzień.']] },
        { h: 'Kiedy lepszy jest Loopy', p: ['Przy dziesięciu lokalach Loopy może kosztować trochę mniej. A jeśli Twój zespół już go używa i jest zadowolony, nie ma powodu zmieniać.'] }],
      faq: [['Czy klienci potrzebują nowej karty?', 'Tak, każdy klient zapisuje nową kartę z nowego kodu QR. Możesz dodać pieczątki, które już miał.'], ['Czy klient zauważy różnicę?', 'Zobaczy kartę w telefonie tak jak wcześniej, z nowym wyglądem.']] } },

  // ------------------------------------------------------------------ cafés
  { id: 'cafe', kind: 'for',
    it: { slug: 'carta-fedelta-bar', nav: 'Per bar e caffetterie', teaser: 'Dieci caffè, uno gratis.',
      title: 'Carta fedeltà digitale per bar e caffetterie', desc: 'La carta "10 caffè, uno gratis" nel Wallet dei tuoi clienti. Senza app, si timbra dal telefono. Da €15 al mese, 30 giorni gratis.',
      h1: 'Dieci caffè, uno gratis. Nel telefono.', lede: 'La carta fedeltà del tuo bar in Apple Wallet e Google Wallet. Il cliente la salva alla cassa, tu la timbri con un tocco.',
      card: card('Bar Centrale', 'Carta caffè', 'un caffè gratis', 'sole', '#17734A', '#FFFFFF'),
      blocks: [
        { h: 'Pensata per l\'ora di punta', tiles: [['Un tocco e via', 'Il barista inquadra la carta e tocca una volta. Tre caffè? Tre tocchi.'], ['Il pomeriggio si riempie', 'Timbri doppi dalle 14 alle 17, solo nei giorni che scegli.'], ['Chi manca, torna', 'Dopo tre settimane di assenza parte un promemoria: "Ancora 2 timbri per il tuo caffè".'], ['I turisti capiscono', 'Con il telefono in inglese, la carta è in inglese.']] },
        { h: 'Quale premio funziona al bar', p: ['Il classico è un caffè ogni dieci. Se lo scontrino medio è più alto, prova otto timbri e un cappuccino con brioche. Un premio vicino si raggiunge, e chi lo raggiunge ricomincia.'] },
        { h: 'Per partire ti serve', list: ['il telefono o il tablet che hai già alla cassa', 'il poster con il QR, da stampare in A5', 'dieci minuti per creare la carta'] }],
      faq: [['Funziona con la mia cassa?', 'Timbro lavora accanto alla cassa, sul telefono: non devi cambiare niente.'], ['Quanti baristi possono timbrare?', 'Con Start 3 telefoni, con Pro 10 per ogni sede.'], ['Un cliente può timbrarsi da solo?', 'No, i timbri si aggiungono solo dal telefono dello staff.']] },
    en: { slug: 'loyalty-card-for-cafes', nav: 'For cafés', teaser: 'Ten coffees, one free.',
      title: 'Digital loyalty card for cafés and coffee shops', desc: 'The "10 coffees, one free" card in your customers\' Wallet. No app, stamped from your phone. From €15 a month, 30 days free.',
      h1: 'Ten coffees, one free. In the phone.', lede: 'Your café\'s loyalty card in Apple Wallet and Google Wallet. Customers save it at the till, you stamp it with one tap.',
      card: card('Corner Café', 'Coffee card', 'a free coffee', 'sole', '#17734A', '#FFFFFF'),
      blocks: [
        { h: 'Made for the morning rush', tiles: [['One tap and done', 'The barista scans the card and taps once. Three coffees? Three taps.'], ['Afternoons fill up', 'Double stamps from 2 to 5 pm, only on the days you choose.'], ['Regulars who drift come back', 'After three weeks away, a reminder goes out: "2 more stamps to your free coffee".'], ['Visitors understand it', 'The card is in English, Italian or Polish, depending on the phone.']] },
        { h: 'Which reward works in a café', p: ['The classic is a coffee after ten. If people spend more with you, try eight stamps and a cappuccino with a pastry. A reward within reach gets reached, and whoever reaches it starts again.'] },
        { h: 'What you need to start', list: ['the phone or tablet already at your till', 'the QR poster, printed in A5', 'ten minutes to make the card'] }],
      faq: [['Does it work with my till?', 'Timbro works next to your till, on a phone: you don\'t change anything.'], ['How many staff can stamp?', '3 phones on Start, 10 per location on Pro.'], ['Can customers stamp themselves?', 'No, stamps are only added from a staff phone.']] },
    pl: { slug: 'karta-lojalnosciowa-dla-kawiarni', nav: 'Dla kawiarni', teaser: 'Dziesięć kaw, jedna gratis.',
      title: 'Karta lojalnościowa dla kawiarni w telefonie', desc: 'Karta „10 kaw, jedna gratis” w telefonach Twoich klientów. Bez aplikacji, pieczątki dodajesz telefonem. Od 65 zł miesięcznie, 30 dni za darmo.',
      h1: 'Dziesięć kaw, jedna gratis. W telefonie.', lede: 'Karta lojalnościowa Twojej kawiarni w Apple Wallet i Google Wallet. Klient zapisuje ją przy kasie, a Ty dodajesz pieczątkę jednym dotknięciem.',
      card: card('Kawiarnia Rynek', 'Karta kawowa', 'kawa gratis', 'sole', '#17734A', '#FFFFFF'),
      blocks: [
        { h: 'Zrobiona na poranny ruch', tiles: [['Jedno dotknięcie', 'Barista skanuje kartę i dotyka raz. Trzy kawy? Trzy dotknięcia.'], ['Popołudnia się zapełniają', 'Podwójne pieczątki od 14 do 17, tylko w dni, które wybierzesz.'], ['Klienci wracają', 'Po trzech tygodniach przerwy klient dostaje przypomnienie: „Jeszcze 2 pieczątki i kawa gratis”.'], ['Turyści też ją rozumieją', 'Karta jest po polsku, angielsku albo włosku, zależnie od telefonu.']] },
        { h: 'Jaka nagroda sprawdza się w kawiarni', p: ['Klasyka to kawa po dziesięciu pieczątkach. Jeśli średni rachunek jest wyższy, spróbuj ośmiu pieczątek i cappuccino z ciastkiem. Nagrodę, która jest blisko, da się zdobyć, a kto ją zdobędzie, zaczyna od nowa.'] },
        { h: 'Czego potrzebujesz na start', list: ['telefonu lub tabletu, który już masz przy kasie', 'plakatu z kodem QR w formacie A5', 'dziesięciu minut na stworzenie karty'] }],
      faq: [['Czy to działa z moją kasą?', 'Timbro działa obok kasy, na telefonie. Nie musisz niczego zmieniać.'], ['Ile osób może dodawać pieczątki?', 'W planie Start 3 telefony, w planie Pro 10 na każdy lokal.'], ['Czy klient może sam dodać sobie pieczątkę?', 'Nie, pieczątki dodaje tylko telefon obsługi.']] } },

  // ------------------------------------------------------------------ bakeries, gelato
  { id: 'bakery', kind: 'for',
    it: { slug: 'carta-fedelta-panificio-gelateria', nav: 'Per forni e gelaterie', teaser: 'Ogni giorno, o ogni estate.',
      title: 'Carta fedeltà per panifici, pasticcerie e gelaterie', desc: 'Una carta a timbri nel telefono per forni, pasticcerie e gelaterie: niente cartoncini, messaggi quando esce una novità. Da €15 al mese.',
      h1: 'Il pane di ogni giorno merita un timbro.', lede: 'Per chi passa tutte le mattine e per chi torna a ogni bella giornata: una carta che resta nel telefono, dal forno alla gelateria.',
      card: card('Forno Mirto', 'Carta pane', 'una focaccia gratis', 'ramo', '#F3EEE4', '#4A2E21', 'serif', 8, 5),
      blocks: [
        { h: 'Buona per il banco', tiles: [['Le mani restano pulite', 'Niente timbro e inchiostro vicino al pane: basta il telefono.'], ['Annunci quello che sforni', 'Panettone, colomba, un gusto nuovo: scrivi una volta e lo vedono tutti.'], ['Carte regalo per le feste', 'I clienti le comprano online e le regalano, anche la sera della vigilia.']] },
        { h: 'Idee di premio', list: ['forno: 8 visite, una focaccia', 'pasticceria: 10 visite, una torta monoporzione', 'gelateria: 8 coppette, la nona offerta'] },
        { h: 'E quando la stagione finisce?', p: ['La carta resta nel Wallet anche d\'inverno. A marzo mandi un messaggio, "Siamo aperti", e i timbri dell\'estate scorsa sono ancora lì.'] }],
      faq: [['Posso cambiare il premio per Natale?', 'Sì, lo cambi quando vuoi e la carta si aggiorna sui telefoni.'], ['Le carte regalo costano di più?', 'Sono incluse nei piani. Sulle vendite online Timbro trattiene il 5% con Start e il 2% con Pro.']] },
    en: { slug: 'loyalty-card-for-bakeries', nav: 'For bakeries and gelato', teaser: 'Every morning, or every summer.',
      title: 'Loyalty card for bakeries, pastry and ice cream shops', desc: 'A stamp card in the phone for bakeries, pastry shops and gelato: no paper cards, a message when something new comes out. From €15 a month.',
      h1: 'Daily bread deserves a stamp.', lede: 'For the ones who come every morning and the ones who come every sunny day: a card that stays in the phone, from bakery to gelato.',
      card: card('Mill Lane Bakery', 'Bread card', 'a free focaccia', 'ramo', '#F3EEE4', '#4A2E21', 'serif', 8, 5),
      blocks: [
        { h: 'Good at the counter', tiles: [['Clean hands', 'No ink and stamp next to the bread: just the phone.'], ['Announce what\'s in the oven', 'Christmas cake, Easter buns, a new flavour: write it once and everyone sees it.'], ['Gift cards for the holidays', 'Customers buy them online and give them away, even on the evening before.']] },
        { h: 'Reward ideas', list: ['bakery: 8 visits, a focaccia', 'pastry shop: 10 visits, a small cake', 'gelato: 8 cups, the ninth on you'] },
        { h: 'And when the season ends?', p: ['The card stays in Wallet through the winter. In March you send one message, "We\'re open", and last summer\'s stamps are still there.'] }],
      faq: [['Can I change the reward for Christmas?', 'Yes, change it whenever you like and the card updates on every phone.'], ['Do gift cards cost extra?', 'They\'re included in the plans. On online sales Timbro keeps 5% on Start and 2% on Pro.']] },
    pl: { slug: 'karta-lojalnosciowa-dla-piekarni-i-lodziarni', nav: 'Dla piekarni i lodziarni', teaser: 'Codziennie albo każdego lata.',
      title: 'Karta lojalnościowa dla piekarni, cukierni i lodziarni', desc: 'Karta na pieczątki w telefonie dla piekarni, cukierni i lodziarni: bez kartoników, z wiadomością o nowościach. Od 65 zł miesięcznie.',
      h1: 'Codzienny chleb zasługuje na pieczątkę.', lede: 'Dla tych, którzy przychodzą co rano, i dla tych, którzy wracają w każdy ciepły dzień: karta, która zostaje w telefonie.',
      card: card('Piekarnia Mirt', 'Karta na chleb', 'bochenek gratis', 'ramo', '#F3EEE4', '#4A2E21', 'serif', 8, 5),
      blocks: [
        { h: 'Dobra przy ladzie', tiles: [['Czyste ręce', 'Żadnego tuszu i pieczątki obok pieczywa: wystarczy telefon.'], ['Mówisz, co wyszło z pieca', 'Makowiec, pączki, nowy smak lodów: piszesz raz, a widzą wszyscy.'], ['Karty podarunkowe na święta', 'Klienci kupują je online i dają w prezencie, nawet wieczorem w wigilię.']] },
        { h: 'Pomysły na nagrody', list: ['piekarnia: 8 wizyt, bochenek chleba', 'cukiernia: 10 wizyt, wybrane ciastko', 'lodziarnia: 8 porcji, dziewiąta gratis'] },
        { h: 'A gdy sezon się skończy?', p: ['Karta zostaje w telefonie także zimą. W marcu wysyłasz jedną wiadomość, „Już otwarte”, a pieczątki z zeszłego lata nadal tam są.'] }],
      faq: [['Czy mogę zmienić nagrodę na święta?', 'Tak, zmieniasz ją, kiedy chcesz, a karta aktualizuje się w telefonach.'], ['Czy karty podarunkowe są dodatkowo płatne?', 'Są w cenie planów. Od sprzedaży online Timbro pobiera 5% w planie Start i 2% w planie Pro.']] } },

  // ------------------------------------------------------------------ restaurants
  { id: 'restaurant', kind: 'for',
    it: { slug: 'carta-fedelta-ristorante-pizzeria', nav: 'Per ristoranti e pizzerie', teaser: 'La pizza del giovedì, ogni giovedì.',
      title: 'Carta fedeltà per ristoranti, pizzerie e hamburgerie', desc: 'Fai tornare chi ha mangiato bene: carta a timbri nel Wallet, messaggi e carte regalo per ristoranti, pizzerie e hamburgerie. Da €15 al mese.',
      h1: 'Hanno mangiato bene. Falli tornare.', lede: 'Un timbro a ogni cena, un premio dopo poche visite e un messaggio quando la sala è tranquilla.',
      card: card('Pizzeria Sole', 'Carta pizza', 'una margherita gratis', 'pizza', '#B3362B', '#FFF4E4', 'sans', 6, 4),
      blocks: [
        { h: 'Fatta per chi serve ai tavoli', tiles: [['Con il conto, il QR', 'Un cartellino sul tavolo: il cliente salva la carta mentre aspetta.'], ['Martedì tranquillo?', 'Timbri doppi solo quella sera. Oppure un messaggio la mattina.'], ['Asporto incluso', 'Chi ritira al banco mostra la carta e prende il suo timbro.'], ['Cene da regalare', 'La carta regalo da 50 o 100 euro, venduta online.']] },
        { h: 'Pochi timbri, premio chiaro', p: ['Al ristorante si torna meno spesso che al bar. Sei timbri sono meglio di dieci: una pizza, un dolce o il 20% sul conto. Il premio puoi cambiarlo quando vuoi.'] }],
      faq: [['Un timbro a persona o a tavolo?', 'Decidi tu. Chi serve può aggiungere più timbri, uno dopo l\'altro.'], ['Funziona con più ristoranti?', 'Sì. Con Pro hai fino a 3 sedi per €29 e le statistiche di ognuna.']] },
    en: { slug: 'loyalty-card-for-restaurants', nav: 'For restaurants', teaser: 'Thursday pizza, every Thursday.',
      title: 'Loyalty card for restaurants, pizzerias and burger bars', desc: 'Bring back the people who ate well: a stamp card in Wallet, messages and gift cards for restaurants, pizzerias and burger bars. From €15 a month.',
      h1: 'They ate well. Bring them back.', lede: 'A stamp with every dinner, a reward after a few visits and a message when the room is quiet.',
      card: card('Pizzeria Sole', 'Pizza card', 'a free margherita', 'pizza', '#B3362B', '#FFF4E4', 'sans', 6, 4),
      blocks: [
        { h: 'Made for table service', tiles: [['The code comes with the bill', 'A small card on the table: guests save theirs while they wait.'], ['Quiet Tuesday?', 'Double stamps that evening only. Or a message in the morning.'], ['Takeaway counts too', 'Whoever picks up at the counter shows the card and gets a stamp.'], ['Dinners to give away', 'A €50 or €100 gift card, sold online.']] },
        { h: 'Few stamps, a clear reward', p: ['People visit a restaurant less often than a café. Six stamps beat ten: a pizza, a dessert or 20% off the bill. You can change the reward whenever you like.'] }],
      faq: [['One stamp per person or per table?', 'You decide. Staff can add several stamps, one after another.'], ['Does it work with several restaurants?', 'Yes. Pro covers up to 3 locations for €29, with stats for each one.']] },
    pl: { slug: 'karta-lojalnosciowa-dla-restauracji', nav: 'Dla restauracji', teaser: 'Czwartkowa pizza w każdy czwartek.',
      title: 'Karta lojalnościowa dla restauracji, pizzerii i burgerowni', desc: 'Niech wracają ci, którym smakowało: karta na pieczątki w telefonie, wiadomości i karty podarunkowe dla restauracji, pizzerii i burgerowni. Od 65 zł miesięcznie.',
      h1: 'Smakowało. Teraz niech wrócą.', lede: 'Pieczątka przy każdej kolacji, nagroda po kilku wizytach i wiadomość, gdy na sali jest spokojnie.',
      card: card('Pizzeria Sole', 'Karta na pizzę', 'margherita gratis', 'pizza', '#B3362B', '#FFF4E4', 'sans', 6, 4),
      blocks: [
        { h: 'Pasuje do obsługi przy stolikach', tiles: [['Kod razem z rachunkiem', 'Mała karteczka na stoliku: klient zapisuje kartę, gdy czeka.'], ['Spokojny wtorek?', 'Podwójne pieczątki tylko tego wieczoru. Albo wiadomość rano.'], ['Na wynos też', 'Kto odbiera przy ladzie, pokazuje kartę i dostaje pieczątkę.'], ['Kolacja na prezent', 'Karta podarunkowa na 100 lub 200 zł, sprzedawana online.']] },
        { h: 'Mało pieczątek, jasna nagroda', p: ['Do restauracji wraca się rzadziej niż do kawiarni. Sześć pieczątek jest lepsze niż dziesięć: pizza, deser albo 20% zniżki na rachunek. Nagrodę zmieniasz, kiedy chcesz.'] }],
      faq: [['Jedna pieczątka na osobę czy na stolik?', 'Ty decydujesz. Obsługa może dodać kilka pieczątek, jedną po drugiej.'], ['Czy to działa dla kilku restauracji?', 'Tak. Pro obejmuje do 3 lokali za 125 zł, ze statystykami dla każdego.']] } },

  // ------------------------------------------------------------------ salons
  { id: 'salon', kind: 'for',
    it: { slug: 'carta-fedelta-parrucchiere-barbiere', nav: 'Per parrucchieri e barbieri', teaser: 'Il prossimo taglio, già nel telefono.',
      title: 'Carta fedeltà per parrucchieri, barbieri ed estetisti', desc: 'Una carta a timbri nel Wallet per saloni e barbieri: promemoria a chi manca da tempo, regalo di compleanno, carte regalo. Da €15 al mese.',
      h1: 'Il prossimo taglio, già nel telefono.', lede: 'Per saloni, barbieri e centri estetici: una carta che ricorda ai clienti di tornare, prima che i capelli lo facciano da soli.',
      card: card('Salone Vera', 'Carta taglio', 'un taglio gratis', 'forbici', '#1D1D1F', '#E8C9A0', 'sans', 8, 5),
      blocks: [
        { h: 'Al ritmo del tuo salone', tiles: [['Promemoria al momento giusto', 'Scegli tu dopo quanti giorni di assenza scrivere ai clienti.'], ['Compleanno', 'Un trattamento o uno sconto, in automatico.'], ['Porta un\'amica', 'Chi la porta riceve un timbro in più.'], ['Buoni da regalare', 'Per Natale o la festa della mamma: si comprano online, si usano in salone.']] },
        { h: 'Idee di premio', list: ['8 tagli, il nono offerto', '5 pieghe, un trattamento', '6 visite, 50% su un colore'] }],
      faq: [['Timbro gestisce gli appuntamenti?', 'No, si occupa della fedeltà e delle carte regalo. L\'agenda resta quella che usi.'], ['Posso avere una carta diversa per ogni servizio?', 'Sì, con Pro i modelli di carta sono illimitati.']] },
    en: { slug: 'loyalty-card-for-salons-and-barbers', nav: 'For salons and barbers', teaser: 'The next haircut, already in the phone.',
      title: 'Loyalty card for hair salons, barbers and beauty', desc: 'A stamp card in Wallet for salons and barbers: reminders for clients who stay away, birthday gifts, gift cards. From €15 a month.',
      h1: 'The next haircut, already in the phone.', lede: 'For salons, barbers and beauty studios: a card that reminds clients to come back before their hair does.',
      card: card('Vera Salon', 'Haircut card', 'a free haircut', 'forbici', '#1D1D1F', '#E8C9A0', 'sans', 8, 5),
      blocks: [
        { h: 'At your salon\'s pace', tiles: [['A reminder at the right time', 'You choose how many days to wait before a client who stayed away hears from you.'], ['Birthdays', 'A treatment or a discount, sent automatically.'], ['Bring a friend', 'Whoever brings one gets an extra stamp.'], ['Vouchers to give', 'For Christmas or Mother\'s Day: bought online, used in the salon.']] },
        { h: 'Reward ideas', list: ['8 haircuts, the ninth on you', '5 blow-dries, a treatment', '6 visits, 50% off a colour'] }],
      faq: [['Does Timbro handle bookings?', 'No, it takes care of loyalty and gift cards. Keep the diary you already use.'], ['Can I have a different card for each service?', 'Yes, Pro has unlimited card designs.']] },
    pl: { slug: 'karta-lojalnosciowa-dla-fryzjera-i-barbera', nav: 'Dla fryzjerów i barberów', teaser: 'Następne strzyżenie już w telefonie.',
      title: 'Karta lojalnościowa dla fryzjera, barbera i salonu urody', desc: 'Karta na pieczątki w telefonie dla salonów i barberów: przypomnienie dla dawno niewidzianych klientów, prezent na urodziny, karty podarunkowe. Od 65 zł miesięcznie.',
      h1: 'Następne strzyżenie już w telefonie.', lede: 'Dla salonów fryzjerskich, barberów i studiów urody: karta, która przypomni o wizycie, zanim zrobią to włosy.',
      card: card('Salon Vera', 'Karta na strzyżenie', 'strzyżenie gratis', 'forbici', '#1D1D1F', '#E8C9A0', 'sans', 8, 5),
      blocks: [
        { h: 'W rytmie Twojego salonu', tiles: [['Przypomnienie w dobrym momencie', 'Sam wybierasz, po ilu dniach przerwy klient dostaje wiadomość.'], ['Urodziny', 'Zabieg albo rabat, wysyłane automatycznie.'], ['Poleć znajomego', 'Kto kogoś przyprowadzi, dostaje dodatkową pieczątkę.'], ['Bony na prezent', 'Na święta albo Dzień Matki: kupowane online, używane w salonie.']] },
        { h: 'Pomysły na nagrody', list: ['8 strzyżeń, dziewiąte gratis', '5 modelowań, zabieg pielęgnacyjny', '6 wizyt, 50% zniżki na koloryzację'] }],
      faq: [['Czy Timbro obsługuje rezerwacje?', 'Nie, zajmuje się lojalnością i kartami podarunkowymi. Kalendarz zostaje ten, którego używasz.'], ['Czy mogę mieć osobną kartę dla każdej usługi?', 'Tak, w planie Pro wzory kart są bez limitu.']] } },

  // ------------------------------------------------------------------ Wallet guide
  { id: 'wallet', kind: 'guide',
    it: { slug: 'carta-fedelta-apple-wallet-google-wallet', nav: 'Come funziona nel Wallet', teaser: 'Guida breve ad Apple Wallet e Google Wallet per chi ha un locale.',
      title: 'Carta fedeltà in Apple Wallet e Google Wallet: come funziona', desc: 'Come si mette una carta fedeltà in Apple Wallet e Google Wallet, cosa vede il cliente, come arrivano le notifiche. Guida breve per bar, negozi e ristoranti.',
      h1: 'La carta fedeltà nel Wallet, spiegata.', lede: 'Il Wallet è già sul telefono dei tuoi clienti. Ecco come la tua carta ci arriva e cosa sa fare una volta lì.',
      card: card('Caffè Aurora', 'Carta caffè', 'un caffè gratis', 'stella', '#0B0B0C', '#C9A24A', 'wide', 8, 5),
      blocks: [
        { h: 'Dal QR al telefono', tiles: [['1. Il cliente inquadra', 'Il QR è sul poster alla cassa, sul tavolo o in un link su Instagram.'], ['2. Tocca "Aggiungi"', 'Su iPhone in Apple Wallet, su Android in Google Wallet.'], ['3. La mostra e tu timbri', 'Il telefono dello staff legge il codice sulla carta e aggiunge il timbro.']] },
        { h: 'Cosa sa fare una carta nel Wallet', list: ['si aggiorna da sola: timbri, premio, colori', 'riceve messaggi del tuo locale', 'su iPhone può apparire sulla schermata di blocco vicino al locale', 'non occupa spazio come un\'app e non chiede password'] },
        { h: 'iPhone e Android, le differenze', table: { head: ['', 'iPhone', 'Android'], rows: [['Dove sta', 'Apple Wallet', 'Google Wallet'], ['Da installare', 'Niente', 'Google Wallet, se non c\'è già'], ['Si aggiorna da sola', yes.it, yes.it], ['Promemoria vicino al locale', yes.it, no.it], ['Senza Wallet', 'La carta si apre nel browser', 'La carta si apre nel browser']] } },
        { h: 'Posso farla da solo?', p: ['Tecnicamente sì, ma servono un account sviluppatore Apple, l\'accesso a Google Wallet e un server che aggiorni le carte. Un servizio come Timbro se ne occupa: tu scegli logo, colori e premio.'] }],
      faq: [['Il cliente deve registrarsi?', 'Basta il nome. La data di nascita serve solo se vuole il regalo di compleanno.'], ['Se cambia telefono perde i timbri?', 'No, i timbri sono salvati da Timbro, non solo sul telefono.'], ['Quanto costa ai clienti?', 'Niente.']] },
    en: { slug: 'apple-wallet-google-wallet-loyalty-card', nav: 'How Wallet cards work', teaser: 'A short guide to Apple Wallet and Google Wallet for shop owners.',
      title: 'Loyalty cards in Apple Wallet and Google Wallet: how they work', desc: 'How a loyalty card gets into Apple Wallet and Google Wallet, what customers see and how notifications work. A short guide for cafés, shops and restaurants.',
      h1: 'Loyalty cards in Wallet, explained.', lede: 'Wallet is already on your customers\' phones. Here\'s how your card gets in, and what it can do once it\'s there.',
      card: card('Caffè Aurora', 'Coffee card', 'a free coffee', 'stella', '#0B0B0C', '#C9A24A', 'wide', 8, 5),
      blocks: [
        { h: 'From the code to the phone', tiles: [['1. The customer scans', 'The QR code is on the poster at the till, on the table or behind a link on Instagram.'], ['2. They tap "Add"', 'On iPhone to Apple Wallet, on Android to Google Wallet.'], ['3. They show it, you stamp it', 'A staff phone reads the code on the card and adds the stamp.']] },
        { h: 'What a Wallet card can do', list: ['update itself: stamps, reward, colours', 'receive messages from your place', 'on iPhone, show up on the lock screen near your door', 'take no space like an app, and ask for no password'] },
        { h: 'iPhone and Android, the differences', table: { head: ['', 'iPhone', 'Android'], rows: [['Where it lives', 'Apple Wallet', 'Google Wallet'], ['To install', 'Nothing', 'Google Wallet, if it isn\'t there yet'], ['Updates itself', yes.en, yes.en], ['Reminder near your place', yes.en, no.en], ['Without Wallet', 'The card opens in the browser', 'The card opens in the browser']] } },
        { h: 'Can I make one myself?', p: ['Technically yes, but you need an Apple developer account, access to Google Wallet and a server that updates the cards. A service like Timbro takes care of that: you choose the logo, colours and reward.'] }],
      faq: [['Does the customer have to register?', 'A name is enough. The birthday is only needed for the birthday gift.'], ['Do they lose stamps with a new phone?', 'No, stamps are stored by Timbro, not only on the phone.'], ['What does it cost customers?', 'Nothing.']] },
    pl: { slug: 'karta-lojalnosciowa-apple-wallet-google-wallet', nav: 'Jak działa karta w Wallet', teaser: 'Krótki przewodnik po Apple Wallet i Google Wallet dla właścicieli lokali.',
      title: 'Karta lojalnościowa w Apple Wallet i Google Wallet', desc: 'Jak karta lojalnościowa trafia do Apple Wallet i Google Wallet, co widzi klient i jak działają powiadomienia. Krótki przewodnik dla kawiarni, sklepów i restauracji.',
      h1: 'Karta lojalnościowa w telefonie. Jak to działa.', lede: 'Portfel jest już w telefonach Twoich klientów. Zobacz, jak trafia do niego Twoja karta i co potrafi.',
      card: card('Kawiarnia Aurora', 'Karta kawowa', 'kawa gratis', 'stella', '#0B0B0C', '#C9A24A', 'wide', 8, 5),
      blocks: [
        { h: 'Od kodu do telefonu', tiles: [['1. Klient skanuje', 'Kod QR jest na plakacie przy kasie, na stoliku albo w linku na Instagramie.'], ['2. Dotyka „Dodaj”', 'Na iPhonie do Apple Wallet, na Androidzie do Google Wallet.'], ['3. Pokazuje kartę, a Ty dodajesz pieczątkę', 'Telefon obsługi odczytuje kod z karty i dodaje pieczątkę.']] },
        { h: 'Co potrafi karta w Portfelu', list: ['sama się aktualizuje: pieczątki, nagroda, kolory', 'odbiera wiadomości od Twojego lokalu', 'na iPhonie może pojawić się na zablokowanym ekranie w pobliżu lokalu', 'nie zajmuje miejsca jak aplikacja i nie pyta o hasło'] },
        { h: 'iPhone i Android, różnice', table: { head: ['', 'iPhone', 'Android'], rows: [['Gdzie jest karta', 'Apple Wallet', 'Google Wallet'], ['Co trzeba zainstalować', 'Nic', 'Google Wallet, jeśli go nie ma'], ['Sama się aktualizuje', yes.pl, yes.pl], ['Przypomnienie w pobliżu lokalu', yes.pl, no.pl], ['Bez Portfela', 'Karta otwiera się w przeglądarce', 'Karta otwiera się w przeglądarce']] } },
        { h: 'Czy mogę zrobić ją sam?', p: ['Technicznie tak, ale potrzebujesz konta deweloperskiego Apple, dostępu do Google Wallet i serwera, który aktualizuje karty. Usługa taka jak Timbro robi to za Ciebie: Ty wybierasz logo, kolory i nagrodę.'] }],
      faq: [['Czy klient musi się rejestrować?', 'Wystarczy imię. Data urodzin jest potrzebna tylko do prezentu urodzinowego.'], ['Czy po zmianie telefonu pieczątki znikają?', 'Nie, pieczątki są zapisane w Timbro, a nie tylko w telefonie.'], ['Ile to kosztuje klientów?', 'Nic.']] } }
];
