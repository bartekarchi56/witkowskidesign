// Apple Wallet: builds a signed .pkpass ("store card" style).
import { PKPass } from 'passkit-generator';
import { settings } from './settings.js';
import { colours, rgb, strip, icon, logo } from './images.js';
import { LABELS } from './input.js';
import { currentMessage, nearLocation, doubleWhen, reviewUrl, placeLink } from './messages.js';

// notice: an extra message from the server (e.g. a reminder) shown as the news.
export async function buildApplePass({ card, customer, lang, notice }) {
  const L = LABELS[lang];
  const { bg, fg } = colours(card);
  const en = lang === 'en';
  const title = (en && card.titleEn) || card.title;
  const reward = (en && card.rewardEn) || card.reward;
  // The café's own message. Wallet shows it on the lock screen when this field
  // changes; while there is one, the plain "Stamps: 7/8" alert is left out.
  const news = currentMessage(card, customer, lang, notice);
  const near = nearLocation(card, customer, lang);
  const place = placeLink(card);

  const passJson = {
    formatVersion: 1,
    passTypeIdentifier: settings.apple.passTypeIdentifier,
    teamIdentifier: settings.apple.teamIdentifier,
    serialNumber: `${card.id}-${customer.id}`,
    organizationName: card.business,
    description: `${title} · ${card.business}`,
    backgroundColor: rgb(bg),
    foregroundColor: rgb(fg),
    labelColor: rgb(fg),
    storeCard: {
      headerFields: card.hideCount ? [] : [{ key: 'stamps', label: L.stamps, value: `${customer.stamps}/${card.stampsNeeded}`, ...(news ? {} : { changeMessage: L.change }) }],
      // hideFields: only the stamps on the front; the reward and the name go on the back.
      secondaryFields: card.hideFields ? [] : card.hideReward ? [{ key: 'member', label: L.member, value: customer.name }] : [
        { key: 'reward', label: L.reward, value: reward },
        { key: 'member', label: L.member, value: customer.name, textAlignment: 'PKTextAlignmentRight' }
      ],
      backFields: [
        ...(card.hideFields ? [{ key: 'reward', label: L.reward, value: reward }, { key: 'member', label: L.member, value: customer.name }] : card.hideReward ? [{ key: 'reward', label: L.reward, value: reward }] : []),
        { key: 'news', label: L.news, value: news || L.quiet, changeMessage: '%@' },
        ...(doubleWhen(card, lang) ? [{ key: 'double', label: L.double, value: doubleWhen(card, lang) }] : []),
        ...(place ? [{ key: 'place', label: L.where, value: `${place.address || card.business} · ${L.directions}`, attributedValue: `<a href="${place.appleUrl}">📍 ${place.address ? place.address.replace(/&/g, '&amp;') : card.business}<br>${L.directions}</a>` }] : []),
        ...(reviewUrl(card) ? [{ key: 'review', label: L.review, value: reviewUrl(card), attributedValue: `<a href="${reviewUrl(card)}">${L.review}</a>` }] : []),
        { key: 'how', label: L.how, value: L.howText(card.stampsNeeded) },
        { key: 'code', label: 'Code', value: customer.id },
        { key: 'by', label: L.by, value: settings.brand }
      ]
    },
    barcodes: [{ format: 'PKBarcodeFormatQR', message: customer.id, messageEncoding: 'iso-8859-1', altText: customer.id }],
    // Live updates (database cards only): Wallet asks this server for the new pass after each stamp.
    ...(customer.secret && /^https:\/\//.test(settings.publicUrl) ? { webServiceURL: settings.publicUrl + '/passkit', authenticationToken: customer.secret } : {}),
    ...(near ? { locations: [near], maxDistance: 100 } : {})
  };

  // With an uploaded logo Apple shows the image; without one, the name as text.
  const logo2x = await logo(card, 2);
  if (!logo2x) passJson.logoText = card.business;

  const files = {
    'pass.json': Buffer.from(JSON.stringify(passJson)),
    'icon.png': await icon(card, 29), 'icon@2x.png': await icon(card, 58), 'icon@3x.png': await icon(card, 87),
    'strip.png': await strip(card, customer.stamps, { scale: 1 }),
    'strip@2x.png': await strip(card, customer.stamps, { scale: 2 }),
    'strip@3x.png': await strip(card, customer.stamps, { scale: 3 })
  };
  if (logo2x) Object.assign(files, { 'logo.png': await logo(card, 1), 'logo@2x.png': logo2x, 'logo@3x.png': await logo(card, 3) });

  const { signerCert, signerKey, signerKeyPassphrase, wwdr } = settings.apple;
  const pass = new PKPass(files, { signerCert, signerKey, signerKeyPassphrase, wwdr });
  return pass.getAsBuffer();
}
