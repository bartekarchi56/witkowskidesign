// Fills in the App Store page through Apple's API: texts, screenshots, category, copyright, build, notes for the reviewer.
// Runs in GitHub Actions (.github/workflows/app-store.yml), where the key is. What to do is in ask.json:
//   {"do": "look"}   only says what is filled in       {"do": "fill", "build": "184"}   fills in what is empty
// It never changes a text that is already there, never touches price, countries, seller details, privacy or age answers, and never submits.
// This repository is public, so the log never shows contact details or the test account.
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const API = process.env.ASC_API || 'https://api.appstoreconnect.apple.com', BUNDLE = 'com.witkowskidesign.timbro', HERE = __dirname;
const SITE = 'https://timbro.witkowskidesign.com/', PRIVACY = SITE + 'legal/#privacy-en';
const LOCALES = { 'en-GB': 'en', 'en-US': 'en', it: 'it', pl: 'pl', 'es-ES': 'es', ru: 'ru' };
const b64 = x => Buffer.from(typeof x === 'string' ? x : JSON.stringify(x)).toString('base64url');
function token() {
  const t = Math.floor(Date.now() / 1000), h = b64({ alg: 'ES256', kid: process.env.ASC_KEY_ID, typ: 'JWT' }) + '.' + b64({ iss: process.env.ASC_ISSUER_ID, iat: t - 10, exp: t + 900, aud: 'appstoreconnect-v1' });
  return h + '.' + crypto.sign('sha256', Buffer.from(h), { key: process.env.ASC_KEY_P8, dsaEncoding: 'ieee-p1363' }).toString('base64url');
}
async function api(method, url, body) {
  for (let n = 0; ; n++) {
    const r = await fetch(url.startsWith('http') ? url : API + url, { method, headers: { Authorization: 'Bearer ' + token(), 'Content-Type': 'application/json' }, body: body && JSON.stringify({ data: body }) });
    if ((r.status === 429 || r.status >= 500) && method === 'GET' && n < 4) { await new Promise(k => setTimeout(k, 3000 * (n + 1))); continue; }
    const j = r.status === 204 ? {} : await r.json().catch(() => ({}));
    if (!r.ok) { const e = new Error((j.errors || [{ detail: 'HTTP ' + r.status }]).map(x => x.detail || x.title).join(' / ')); e.status = r.status; throw e; }
    return j;
  }
}
const get = u => api('GET', u), all = async u => { const o = []; while (u) { const j = await get(u); o.push(...j.data); u = j.links && j.links.next; } return o; };
const log = (...a) => console.log(...a); let problems = 0;
const attempt = async (what, f) => { try { await f(); log('  done      ' + what); } catch (e) { problems++; log('  NOT done  ' + what + ': ' + e.message); } };
const OPEN = ['PREPARE_FOR_SUBMISSION', 'DEVELOPER_REJECTED', 'REJECTED', 'METADATA_REJECTED', 'INVALID_BINARY'];
const missing = (have, want) => Object.fromEntries(Object.entries(want).filter(([k, v]) => v && !(have && have[k])));
const kept = (have, want) => Object.keys(want).filter(k => have && have[k] && have[k] !== want[k]);

async function texts(kind, parentType, parentId, list, want, fill) {
  for (const [loc, w] of Object.entries(want)) {
    const l = list.find(x => x.attributes.locale === loc), m = missing(l && l.attributes, w), k = kept(l && l.attributes, w);
    log(`  ${loc}: ${l && l.attributes.name ? l.attributes.name + ': ' : ''}${l ? 'exists' : 'no page yet'}; empty: ${Object.keys(m).join(', ') || 'nothing'}${k.length ? '; already different, left alone: ' + k.join(', ') : ''}`);
    if (!fill || !Object.keys(m).length) continue;
    await attempt(loc + ' ' + Object.keys(m).join(', '), () => l ? api('PATCH', `/v1/${kind}/${l.id}`, { type: kind, id: l.id, attributes: m })
      : api('POST', '/v1/' + kind, { type: kind, attributes: { locale: loc, ...m }, relationships: { [parentType]: { data: { type: parentType === 'appInfo' ? 'appInfos' : 'appStoreVersions', id: parentId } } } }));
  }
}
async function shots(loc, dir, fill) {
  const sets = await all(`/v1/appStoreVersionLocalizations/${loc.id}/appScreenshotSets?limit=50`); let set = sets.find(s => s.attributes.screenshotDisplayType === 'APP_IPHONE_67');
  const files = fs.readdirSync(path.join(HERE, dir)).filter(f => f.endsWith('.png')).sort(), have = set ? await all(`/v1/appScreenshotSets/${set.id}/appScreenshots?limit=50`) : [];
  log(`  ${loc.attributes.locale}: ${have.length} screenshots there: ${have.map(x => (x.attributes.assetDeliveryState || {}).state).join(', ')}`); if (!fill) return;
  const old = have.filter(x => !files.includes(x.attributes.fileName)); if (old.length) return log('            other screenshots are already there, left alone');
  if (!set) set = (await api('POST', '/v1/appScreenshotSets', { type: 'appScreenshotSets', attributes: { screenshotDisplayType: 'APP_IPHONE_67' }, relationships: { appStoreVersionLocalization: { data: { type: 'appStoreVersionLocalizations', id: loc.id } } } })).data;
  const ids = {}; have.forEach(x => ids[x.attributes.fileName] = x.id);
  for (const f of files.filter(f => !ids[f])) await attempt(loc.attributes.locale + ' ' + f, async () => {
    const data = fs.readFileSync(path.join(HERE, dir, f)), s = (await api('POST', '/v1/appScreenshots', { type: 'appScreenshots', attributes: { fileName: f, fileSize: data.length }, relationships: { appScreenshotSet: { data: { type: 'appScreenshotSets', id: set.id } } } })).data;
    for (const o of s.attributes.uploadOperations) { const r = await fetch(o.url, { method: o.method, headers: Object.fromEntries(o.requestHeaders.map(h => [h.name, h.value])), body: data.subarray(o.offset, o.offset + o.length) }); if (!r.ok) throw new Error('upload HTTP ' + r.status); }
    await api('PATCH', '/v1/appScreenshots/' + s.id, { type: 'appScreenshots', id: s.id, attributes: { uploaded: true, sourceFileChecksum: crypto.createHash('md5').update(data).digest('hex') } }); ids[f] = s.id;
  });
  await attempt(loc.attributes.locale + ' order', () => api('PATCH', `/v1/appScreenshotSets/${set.id}/relationships/appScreenshots`, files.filter(f => ids[f]).map(f => ({ type: 'appScreenshots', id: ids[f] }))));
}
async function main() {
  const ask = JSON.parse(fs.readFileSync(path.join(HERE, 'ask.json'))), fill = ask.do === 'fill', L = JSON.parse(fs.readFileSync(path.join(HERE, 'listing.json')));
  const app = (await get('/v1/apps?filter[bundleId]=' + BUNDLE)).data[0]; if (!app) throw new Error('the app is not in App Store Connect yet');
  log(`App: ${app.attributes.name}, main language ${app.attributes.primaryLocale}`);
  const vs = await all(`/v1/apps/${app.id}/appStoreVersions?filter[platform]=IOS&limit=20`), state = v => v.attributes.appVersionState || v.attributes.appStoreState; vs.forEach(v => log(`Version ${v.attributes.versionString}: ${state(v)}`));
  let v = vs.find(x => OPEN.includes(state(x)));
  if (!v && fill && !vs.length) v = (await api('POST', '/v1/appStoreVersions', { type: 'appStoreVersions', attributes: { platform: 'IOS', versionString: '1.0' }, relationships: { app: { data: { type: 'apps', id: app.id } } } })).data;
  if (!v) return log('There is no version that can be changed now.');
  const info = (await all(`/v1/apps/${app.id}/appInfos`)).find(x => OPEN.includes(x.attributes.state || x.attributes.appStoreState)) || (await all(`/v1/apps/${app.id}/appInfos`))[0];
  const A = {}, B = {}; for (const [loc, k] of Object.entries(LOCALES)) { const t = L[k]; A[loc] = { name: t.name, subtitle: t.subtitle, privacyPolicyUrl: k === 'it' ? SITE + 'legal/#privacy' : k === 'pl' ? SITE + 'legal/#privacy-pl' : PRIVACY }; B[loc] = { description: t.description, keywords: t.keywords, promotionalText: t.promo || t.promotional || t.promotionalText, supportUrl: SITE, marketingUrl: SITE }; }
  // "names": {"it": ["first choice", "second choice"]} changes a name that is already there: the first one that Apple accepts
  for (const [loc, tries] of Object.entries(ask.names || {})) {
    const l = (await all(`/v1/appInfos/${info.id}/appInfoLocalizations?limit=50`)).find(x => x.attributes.locale === loc); log(`Name in ${loc} now: ${l && l.attributes.name}`);
    for (const name of l ? tries : []) { try { await api('PATCH', '/v1/appInfoLocalizations/' + l.id, { type: 'appInfoLocalizations', id: l.id, attributes: { name } }); log('  changed to ' + name); break; } catch (e) { log(`  ${name}: ${e.message}`); } }
  }
  for (const [what, l] of [['App Information', await all(`/v1/appInfos/${info.id}/appInfoLocalizations?limit=50`)], ['Version page', await all(`/v1/appStoreVersions/${v.id}/appStoreVersionLocalizations?limit=50`)]])
    for (const x of l.filter(x => !LOCALES[x.attributes.locale])) log(`EXTRA LANGUAGE on ${what}: ${x.attributes.locale}; filled in: ${Object.entries(x.attributes).filter(([k, y]) => y && k !== 'locale').map(([k, y]) => k + ' = ' + String(y).slice(0, 60)).join(', ') || 'nothing'}`);
  log('Name and subtitle'); await texts('appInfoLocalizations', 'appInfo', info.id, await all(`/v1/appInfos/${info.id}/appInfoLocalizations?limit=50`), A, fill);
  log('Texts'); await texts('appStoreVersionLocalizations', 'appStoreVersion', v.id, await all(`/v1/appStoreVersions/${v.id}/appStoreVersionLocalizations?limit=50`), B, fill);
  log('Screenshots'); const locs = await all(`/v1/appStoreVersions/${v.id}/appStoreVersionLocalizations?limit=50`); await Promise.all(locs.filter(l => LOCALES[l.attributes.locale]).map(l => shots(l, LOCALES[l.attributes.locale], fill)));
  const cat = (await get(`/v1/appInfos/${info.id}/primaryCategory`).catch(() => ({}))).data; log('Category: ' + (cat ? cat.id : 'empty'));
  if (fill && !cat) await attempt('category Business', () => api('PATCH', '/v1/appInfos/' + info.id, { type: 'appInfos', id: info.id, relationships: { primaryCategory: { data: { type: 'appCategories', id: 'BUSINESS' } } } }));
  log('Copyright: ' + (v.attributes.copyright || 'empty')); if (fill && !v.attributes.copyright) await attempt('copyright', () => api('PATCH', '/v1/appStoreVersions/' + v.id, { type: 'appStoreVersions', id: v.id, attributes: { copyright: '2026 Witkowski Design' } }));
  const now = (await get(`/v1/appStoreVersions/${v.id}/build`).catch(() => ({}))).data, builds = await all(`/v1/builds?filter[app]=${app.id}&sort=-uploadedDate&limit=5`); log('Build chosen: ' + (now ? now.attributes.version : 'none') + '; newest: ' + builds.slice(0, 5).map(b => b.attributes.version + ' ' + b.attributes.processingState).join(', '));
  if (fill && ask.build && (!now || now.attributes.version !== ask.build)) { const b = builds.find(x => x.attributes.version === ask.build && x.attributes.processingState === 'VALID'); await attempt('build ' + ask.build, async () => { if (!b) throw new Error('not ready'); await api('PATCH', `/v1/appStoreVersions/${v.id}/relationships/build`, { type: 'builds', id: b.id }); }); }
  const rev = (await get(`/v1/appStoreVersions/${v.id}/appStoreReviewDetail`).catch(() => ({}))).data, ra = (rev && rev.attributes) || {}, yes = x => x ? 'filled in' : 'empty'; log(`For the reviewer: contact ${yes(ra.contactEmail && ra.contactPhone && ra.contactFirstName)}, test account ${yes(ra.demoAccountName && ra.demoAccountPassword)}, notes ${yes(ra.notes)}`);
  const notes = fs.readFileSync(path.join(HERE, 'README.md'), 'utf8').split('## App Review: notes for Apple')[1].split('```text\n')[1].split('\n```')[0];
  if (fill && !ra.notes) await attempt('notes for the reviewer', () => rev ? api('PATCH', '/v1/appStoreReviewDetails/' + rev.id, { type: 'appStoreReviewDetails', id: rev.id, attributes: { notes } }) : api('POST', '/v1/appStoreReviewDetails', { type: 'appStoreReviewDetails', attributes: { notes }, relationships: { appStoreVersion: { data: { type: 'appStoreVersions', id: v.id } } } }));
  const age = (await get(`/v1/appInfos/${info.id}/ageRatingDeclaration`).catch(() => ({}))).data; if (age) { const q = Object.entries(age.attributes), e = q.filter(([k, x]) => x === null && !/kidsAgeBand|Override|URL/i.test(k)); log(`Age rating: ${e.length} of ${q.length} answers empty: ${e.map(x => x[0]).join(', ')}`); }
  const pr = await get(`/v1/apps/${app.id}/appPriceSchedule`).catch(() => null); const pp = pr && pr.data ? await get(`/v1/appPriceSchedules/${pr.data.id}/manualPrices?include=appPricePoint&limit=5`).catch(() => null) : null; log('Price: ' + (pp && pp.included ? pp.included.filter(x => x.type === 'appPricePoints').map(x => x.attributes.customerPrice).join(', ') : pr && pr.data ? 'set' : 'not set')); const av = await get(`/v1/apps/${app.id}/appAvailabilityV2`).catch(() => null); log('Countries: ' + (av && av.data ? 'set' : 'not set'));
  if (problems) { log(problems + ' things not done'); process.exitCode = 1; }
}
main().catch(e => { console.log('STOPPED: ' + e.message); process.exit(1); });
