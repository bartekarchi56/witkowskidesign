// Copies the pages the app needs into www/ (the app's built-in files): the owner app,
// the shared assets, the dashboard pages it links to and the legal page.
// Run from ios-app/: node copy-web.js
const fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..'), WWW = path.join(__dirname, 'www');
fs.rmSync(WWW, { recursive: true, force: true });
for (const dir of ['owner', 'assets', 'app', 'legal']) fs.cpSync(path.join(ROOT, dir), path.join(WWW, dir), { recursive: true, filter: src => !/\.(mp4|mov|psd|ai)$/i.test(src) && !src.includes(`${path.sep}email`) });
// The app opens owner/. With a slash in front: Capacitor also gives this page for every folder address (/owner/).
fs.writeFileSync(path.join(WWW, 'index.html'), '<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=/owner/index.html"><script>location.replace("/owner/index.html")</script>');
console.log('www ready');
