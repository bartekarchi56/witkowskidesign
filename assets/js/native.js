/*
 * Website pages opened inside the iPhone app (ios-app/, Capacitor): the owner app links to the
 * dashboard, the staff till, the poster and the legal page. There they would sit under the clock
 * and have no way back. Inside the app only, this script:
 *   - keeps the page below the status bar (safe area),
 *   - adds a "‹ App" button that goes back to the owner app,
 *   - points the Timbro logo at the owner app (the website's home page is not in the app).
 * On the website it does nothing. Load it on every page the owner app links to.
 */
(function () {
  const C = window.Capacitor;
  if (!(C && C.isNativePlatform && C.isNativePlatform())) return;
  const home = new URL('../owner/index.html', location.href).href;
  const label = { it: 'App', en: 'App', pl: 'Aplikacja', es: 'App', ru: 'Приложение' }[(window.I18N && I18N.lang) || 'en'] || 'App';

  // The safe area only has a size when the page covers the whole screen.
  let vp = document.querySelector('meta[name=viewport]');
  if (!vp) { vp = document.createElement('meta'); vp.name = 'viewport'; document.head.appendChild(vp); }
  if (!/viewport-fit=cover/.test(vp.content)) vp.content = (vp.content ? vp.content + ', ' : '') + 'viewport-fit=cover';

  const css = document.createElement('style');
  css.textContent = `
    html.native body{padding-top:env(safe-area-inset-top,0px)}
    html.native body:has(.appbar){padding-top:0}
    html.native .appbar{padding-top:calc(12px + env(safe-area-inset-top,0px))}
    html.native body > .bar{margin-top:0}
    .native-back{display:inline-flex;align-items:center;gap:2px;margin-right:6px;padding:8px 12px 8px 8px;border:0;border-radius:99px;
      background:#ECEDF2;color:#111;font:600 15px/1 var(--font, system-ui);text-decoration:none;flex:0 0 auto}
    .native-back:active{transform:scale(.97)}
    .native-back svg{width:18px;height:18px}
    .native-back.float{position:fixed;left:12px;top:calc(8px + env(safe-area-inset-top,0px));z-index:100;box-shadow:0 2px 10px rgba(0,0,0,.12)}`;
  document.head.appendChild(css);
  document.documentElement.classList.add('native');

  function add() {
    if (document.querySelector('.native-back')) return;
    const a = document.createElement('a');
    a.className = 'native-back'; a.href = home;
    a.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>' + label;
    const bar = document.querySelector('.appbar, header.top, .top, body > .bar');
    if (bar) bar.insertBefore(a, bar.firstChild); else { a.classList.add('float'); document.body.appendChild(a); }
    // The logo goes back to the app, not to the website's home page.
    document.querySelectorAll('a.brand').forEach(b => { b.href = home; });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', add); else add();
})();
