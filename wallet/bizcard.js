// Business cards (Bartosz's and the ones sold, PEOPLE below) as an Apple Wallet pass ("generic" style): GET /bizcard.pkpass,
// a Google Wallet save link: GET /bizcard-google
// and a contact file: GET /bizcard.vcf. The page /wizytowka/ on the website links to both.
// Change the details here; the card in people's Wallets updates next time it is opened anew.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { PKPass } from 'passkit-generator';
import jwt from 'jsonwebtoken';
import { settings } from './settings.js';

const TIMBRO_TEXT = 'Karty lojalnościowe w Apple i Google Wallet dla kawiarni, piekarni i sklepów. Bez aplikacji i bez papieru.';
const LAMARE = {
  company: 'LA MARE Sp. z o.o.', web: 'https://lamare.pl/', dir: 'lamare', page: 'lamare',
  vcardOrg: 'La Mare Houseboats', note: 'Houseboats production from Poland',   // what the saved contact shows
  bg: [2, 20, 34], fg: [250, 250, 248], label: [255, 174, 58], hex: '#021422',
  logo: 'lamare-white.png', googleLogo: 'lamare-icon.png', hero: 'lamare-photo-hero.jpg', strip: true,   // strip: Apple card with the houseboat photo
  about: ['La Mare Houseboats', 'Houseboats production from Poland.'], en: true   // en: the card is in English
};
// Each card: /bizcard/<id>.pkpass, /bizcard/<id>.vcf, /bizcard/<id>/google (Bartek's also at the old /bizcard.* paths).
export const PEOPLE = {
  'bartosz-witkowski': {
    name: 'Bartosz Witkowski', role: 'Założyciel Timbro', company: 'abit.', phone: '+48 530 340 988', email: 'abit@witkowskidesign.com',
    web: 'https://timbro.witkowskidesign.com', instagram: '@timbro.loyalty', city: 'Bydgoszcz · Milano',
    dir: '', page: '', bg: [27, 27, 25], fg: [250, 250, 248], label: [150, 150, 146], hex: '#1B1B19',
    googleLogo: 'abit-icon.png', hero: 'abit-hero.png', about: ['Timbro', TIMBRO_TEXT]
  },
  'witold-witkowski': { ...LAMARE, name: 'Witold Witkowski', hero: 'lamare-dubai-hero.jpg', role: 'CEO', phone: '+48 516 005 998', email: 'biuro@lamare.pl' },
  'michal-witkowski': { ...LAMARE, name: 'Michał Witkowski', hero: 'lamare-dubai-hero.jpg', role: 'Sales', phone: '+48 531 005 988', email: 'info@lamare.pl' },
  'malgorzata-witkowska': { ...LAMARE, name: 'Małgorzata Witkowska', role: 'Designer', phone: '+48 516 005 988', email: 'info@lamare.pl' },
  'bartosz-witkowski-lamare': { ...LAMARE, name: 'Bartosz Witkowski', role: 'Designer', phone: '+48 530 340 988', email: 'bartek.archi56@gmail.com' },
  'teresa-erbetta': { ...LAMARE, name: 'Teresa Erbetta', hero: 'lamare-dubai-hero.jpg', role: 'Advisor', phone: '+971 58 563 1550', email: 'teresadiana.erbetta@gmail.com' },
  'yaro-drozdz': { ...LAMARE, name: 'Yaro Drozdz', hero: 'lamare-sunset-hero.jpg', googleVer: 'v4', role: 'Manager, New Markets', phone: '+48 790 513 264', email: 'global@lamare.pl', web: 'https://lamare.pl/en/' },
  // Bartek's Timbro card in blue and white, in English, to share with anyone.
  'bartosz-timbro': {
    name: 'Bartosz Witkowski', role: 'Founder', company: 'Timbro', phone: '+48 530 340 988', email: 'abit@witkowskidesign.com',
    web: 'https://timbro.witkowskidesign.com', instagram: '@timbro.loyalty', city: 'Bydgoszcz · Milano',
    dir: 'timbro', page: 'timbro', bg: [31, 79, 224], fg: [255, 255, 255], label: [200, 214, 255], hex: '#1F4FE0',
    googleLogo: 'timbro-icon.png', hero: 'timbro-hero.png', en: true,
    about: ['Timbro', 'Loyalty cards in Apple and Google Wallet for cafés, bakeries and shops. No app, no paper.']
  }
};
export const ME = PEOPLE['bartosz-witkowski'];
const person = id => PEOPLE[id] || ME;
// Card wording: Polish, or English for cards with en: true.
const W = ME => (pl, en) => ME.en ? en : pl;
const rgb = c => `rgb(${c.join(', ')})`;
// The QR on the card opens the card's web page (Wallet buttons and "save contact"), not just the contact file.
const CARD_SITE = 'https://timbro.witkowskidesign.com';
const PAGES = { 'witold-witkowski': 'lamare/witold/', 'michal-witkowski': 'lamare/michal/', 'malgorzata-witkowska': 'lamare/malgorzata/', 'bartosz-witkowski-lamare': 'lamare/bartosz/', 'teresa-erbetta': 'lamare/teresa/', 'yaro-drozdz': 'lamare/yaro/', 'bartosz-timbro': 'timbro/' };
const pageUrl = id => `${CARD_SITE}/wizytowka/${PAGES[id] || ''}`;
const vcfUrl = id => id === 'bartosz-witkowski' ? `${settings.publicUrl}/bizcard.vcf` : `${settings.publicUrl}/bizcard/${id}.vcf`;
const ascii = t => t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/ł/g, 'l').replace(/Ł/g, 'L');

const DIR = path.join(path.dirname(fileURLToPath(import.meta.url)), 'bizcard');
const file = (dir, n) => fs.readFileSync(path.join(DIR, dir, n));

export function vcard(id = 'bartosz-witkowski') {
  const ME = person(id);
  const [first, ...rest] = ME.name.split(' ');
  return ['BEGIN:VCARD', 'VERSION:3.0', `N:${rest.join(' ')};${first};;;`, `FN:${ME.name}`, `ORG:${ME.vcardOrg || ME.company}`, `TITLE:${ME.role.replace(/,/g, '\\,')}`,
    `TEL;TYPE=CELL:${ME.phone.replace(/\s/g, '')}`, `EMAIL;TYPE=WORK:${ME.email}`, `URL:${ME.web}`, ...(ME.note ? [`NOTE:${ME.note}`] : []),
    ...(ME.instagram ? [`X-SOCIALPROFILE;TYPE=instagram:https://instagram.com/${ME.instagram.replace('@', '')}`] : []), 'END:VCARD', ''].join('\r\n');
}

export async function buildBizcard(id = 'bartosz-witkowski') {
  const ME = person(id);
  const tel = ME.phone.replace(/\s/g, ''), w = W(ME), longRole = ME.role.length > 12;
  const passJson = {
    formatVersion: 1,
    passTypeIdentifier: settings.apple.passTypeIdentifier,
    teamIdentifier: settings.apple.teamIdentifier,
    serialNumber: `bizcard-${id}-v3`,   // v3: the QR opens the card page (a new number, so phones take the new card)
    organizationName: ME.name,
    description: `${ME.name} · ${ME.company}`,
    backgroundColor: rgb(ME.bg),
    foregroundColor: rgb(ME.fg),
    labelColor: rgb(ME.label),
    // With a photo (ME.strip): Apple's "event ticket" layout (company, then phone and e-mail, in two rows), the name over the photo; else the plain "generic" card.
    [ME.strip ? 'eventTicket' : 'generic']: {
      ...(ME.strip ? {
        // A long role would be cut off next to the logo: it goes above the name instead of the company (the logo and the back say that).
        headerFields: longRole ? [] : [{ key: 'role', label: ME.role.toUpperCase(), value: ' ' }],
        primaryFields: [],   // nothing over the photo (bizcard/lamare/strip-<id>.png)
        secondaryFields: [{ key: 'name', label: (longRole ? ME.role : ME.company).toUpperCase(), value: ME.name }],   // the name under the photo, the company as its label
        auxiliaryFields: [
          { key: 'phone', label: w('TELEFON', 'PHONE'), value: ME.phone },
          { key: 'email', label: 'E-MAIL', value: ME.email, textAlignment: 'PKTextAlignmentRight' }
        ]
      } : {
        primaryFields: [{ key: 'name', label: ME.role.toUpperCase(), value: ME.name }],
        secondaryFields: [{ key: 'company', label: w('FIRMA', 'COMPANY'), value: ME.company }],
        auxiliaryFields: [
          { key: 'phone', label: w('TELEFON', 'PHONE'), value: ME.phone },
          { key: 'email', label: 'E-MAIL', value: ME.email, textAlignment: 'PKTextAlignmentRight' }
        ]
      }),
      backFields: [
        { key: 'b-phone', label: w('Telefon', 'Phone'), value: ME.phone, attributedValue: `<a href="tel:${tel}">${ME.phone}</a>` },
        { key: 'b-email', label: 'E-mail', value: ME.email, attributedValue: `<a href="mailto:${ME.email}">${ME.email}</a>` },
        { key: 'b-web', label: w('Strona', 'Website'), value: ME.web, attributedValue: `<a href="${ME.web}">${ME.web.replace('https://', '')}</a>` },
        { key: 'b-name', label: w('Imię i nazwisko', 'Name'), value: ME.name },
        { key: 'b-company', label: w('Firma', 'Company'), value: ME.company },
        ...(ME.instagram ? [{ key: 'b-ig', label: 'Instagram', value: ME.instagram }] : []),
        ...(ME.city ? [{ key: 'b-where', label: w('Gdzie', 'Where'), value: ME.city }] : []),
        { key: 'b-what', label: ME.about[0], value: ME.about[1] }
      ]
    },
    // Scanning the code saves the contact.
    barcodes: [{ format: 'PKBarcodeFormatQR', message: pageUrl(id), messageEncoding: 'iso-8859-1' }]
  };
  const files = { 'pass.json': Buffer.from(JSON.stringify(passJson)) };
  for (const n of ['icon.png', 'icon@2x.png', 'icon@3x.png', 'logo.png', 'logo@2x.png', 'logo@3x.png', ...(ME.strip ? ['strip.png', 'strip@2x.png', 'strip@3x.png'] : [])]) files[n] = file(ME.dir, n.startsWith('strip') ? n.replace('strip', `strip-${id}`) : n);
  const { signerCert, signerKey, signerKeyPassphrase, wwdr } = settings.apple;
  return new PKPass(files, { signerCert, signerKey, signerKeyPassphrase, wwdr }).getAsBuffer();
}

// Google Wallet: a "generic" pass in a signed save link, nothing is created in advance.
// The logo and banner are public files of the website (wizytowka/).
const SITE = 'https://timbro.witkowskidesign.com/wizytowka';
export function bizcardGoogleUrl(origin, id = 'bartosz-witkowski') {
  const ME = person(id), w = W(ME), lang = ME.en ? 'en' : 'pl';
  const site = ME.page ? `${SITE}/${ME.page}` : SITE;
  const { issuerId, serviceAccount } = settings.google;
  const objectId = `${issuerId}.bizcard_${ascii(id).replace(/-/g, '_')}_${ME.googleVer || 'v3'}`;   // a new number when a card changes: Google keeps the saved one as it was
  const img = (n, d) => ({ sourceUri: { uri: `${site}/${n}` }, contentDescription: { defaultValue: { language: lang, value: d } } });
  const genericObject = {
    id: objectId, classId: `${issuerId}.bizcard`, state: 'ACTIVE',
    cardTitle: { defaultValue: { language: lang, value: ME.company } },
    subheader: { defaultValue: { language: lang, value: ME.role } },
    header: { defaultValue: { language: lang, value: ME.name } },
    hexBackgroundColor: ME.hex,
    logo: img(ME.googleLogo, ME.company),
    heroImage: img(ME.hero, ME.company),
    textModulesData: [
      { id: 'phone', header: w('Telefon', 'Phone'), body: ME.phone },
      { id: 'email', header: 'E-mail', body: ME.email },
      ...(ME.instagram ? [{ id: 'ig', header: 'Instagram', body: ME.instagram }] : []),
      { id: 'about', header: ME.about[0], body: ME.about[1] }
    ],
    linksModuleData: { uris: [
      { id: 'tel', uri: `tel:${ME.phone.replace(/\s/g, '')}`, description: w('Zadzwoń', 'Call') },
      { id: 'mail', uri: `mailto:${ME.email}`, description: w('Napisz e-mail', 'Send an email') },
      { id: 'web', uri: ME.web, description: ME.web.replace('https://', '') }
    ] },
    barcode: { type: 'QR_CODE', value: pageUrl(id) }
  };
  const token = jwt.sign({
    iss: serviceAccount.client_email, aud: 'google', typ: 'savetowallet', origins: origin ? [origin] : [],
    payload: { genericClasses: [{ id: `${issuerId}.bizcard` }], genericObjects: [genericObject] }
  }, serviceAccount.private_key, { algorithm: 'RS256' });
  return `https://pay.google.com/gp/v/save/${token}`;
}
