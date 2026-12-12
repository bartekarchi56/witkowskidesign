// Renders the highlight stories in stories.html to PNG (1080x1920), one folder per highlight,
// plus a contact sheet per highlight (4 stories side by side).
//   node marketing/instagram/highlights/make.js          every highlight
//   node marketing/instagram/highlights/make.js how      one highlight
const fs = require('fs'), path = require('path'), http = require('http');
let chromium;
try { ({ chromium } = require('playwright')); } catch (e) { ({ chromium } = require('/opt/node22/lib/node_modules/playwright')); }

const ROOT = path.join(__dirname, '..', '..', '..');
const OUT = __dirname;
const only = process.argv[2] || '';
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2', '.svg': 'image/svg+xml', '.png': 'image/png' };
// Folder and file names for each highlight's stories.
const NAMES = {
  how: ['how-it-works', ['scan-qr', 'card-in-wallet', 'staff-stamp', 'they-come-back']],
  clients: ['clients', ['who-its-for', 'real-examples', 'join-in-minutes', 'start-today']],
  gift: ['gift-cards', ['gift-card-in-wallet', 'every-occasion', 'you-see-everything', 'christmas-ready']],
  business: ['for-businesses', ['why-timbro', 'dashboard', 'pricing', 'milan-pilot']],
  notif: ['notifications', ['lock-screen', 'walk-past', 'win-back', 'quiet-hours']],
  about: ['about-me', ['hi-im-bartek', 'why-timbro', 'talk-to-me', 'based-in-milan']],
  made: ['made-by-timbro', ['cafe-card', 'salon-and-barber', 'restaurant-card', 'bakery-and-gelato']],
  types: ['card-types', ['loyalty-card', 'gift-card', 'business-card', 'which-card']],
  clientStory: ['client-stories', ['parzymy-tutaj', 'la-mare']],
  reelCover: ['reel-covers', ['reel-invisible-regular', 'reel-giovedi-it']]
};

const server = http.createServer((req, res) => {
  const file = path.join(ROOT, decodeURIComponent(new URL(req.url, 'http://x').pathname));
  if (!file.startsWith(ROOT)) { res.writeHead(403); return res.end(); }
  fs.readFile(file, (err, data) => {
    if (err) { res.writeHead(404); return res.end(); }
    res.writeHead(200, { 'content-type': TYPES[path.extname(file)] || 'application/octet-stream' }); res.end(data);
  });
});

(async () => {
  await new Promise(r => server.listen(0, r));
  const base = `http://127.0.0.1:${server.address().port}/marketing/instagram/highlights/stories.html`;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2 });
  for (const [set, [folder, files]] of Object.entries(NAMES)) {
    if (only && only !== set) continue;
    fs.mkdirSync(path.join(OUT, folder), { recursive: true });
    const shots = [];
    for (let i = 0; i < files.length; i++) {
      const errors = [];
      page.removeAllListeners('pageerror'); page.on('pageerror', e => errors.push(e.message));
      await page.goto(`${base}?set=${set}&s=${i + 1}`);
      await page.waitForFunction(() => window.READY);
      if (errors.length) throw new Error(`${set} ${i + 1}: ${errors.join('; ')}`);
      const file = path.join(OUT, folder, `${String(i + 1).padStart(2, '0')}-${files[i]}.png`);
      await page.locator('#stage').screenshot({ path: file });
      shots.push(file); console.log('✓', path.relative(OUT, file));
    }
    // Contact sheet: the four stories side by side at half size.
    if (files.length < 2) continue;   // a single story needs no contact sheet
    const sheet = await browser.newPage({ viewport: { width: 4 * 540 + 5 * 30, height: 960 + 60 } });
    const imgs = shots.map(f => `<img src="data:image/png;base64,${fs.readFileSync(f).toString('base64')}" style="width:540px;height:960px;border-radius:14px">`).join('');
    await sheet.setContent(`<body style="margin:0;background:#1b1b1f;display:flex;gap:30px;padding:30px;box-sizing:border-box">${imgs}</body>`);
    await sheet.screenshot({ path: path.join(OUT, `sheet-${folder}.png`) });
    await sheet.close(); console.log('✓', `sheet-${folder}.png`);
  }
  await browser.close(); server.close();
})().catch(e => { console.error(e); process.exit(1); });
