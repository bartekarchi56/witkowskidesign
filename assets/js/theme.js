/* Light and dark for the public site, the dashboard, login and till, like the owners' app: follows the phone until the visitor chooses.
   Loaded in <head> without defer, so a dark page never flashes white. Same setting as the app ('timbro:theme'). */
(() => {
  const KEY = 'timbro:theme', sys = matchMedia('(prefers-color-scheme: dark)'), root = document.documentElement;
  const saved = () => { try { const v = localStorage.getItem(KEY); return v === 'light' || v === 'dark' ? v : 'auto'; } catch (e) { return 'auto'; } };
  const isDark = () => saved() === 'auto' ? sys.matches : saved() === 'dark';
  const WORDS = { it: ['Tema scuro', 'Tema chiaro'], en: ['Dark mode', 'Light mode'], pl: ['Tryb ciemny', 'Tryb jasny'] };
  const names = () => {
    const w = (WORDS[root.lang] || WORDS.en)[isDark() ? 1 : 0];
    document.querySelectorAll('.theme-b').forEach(b => { b.setAttribute('aria-label', w); b.title = w; const s = b.querySelector('span'); if (s) s.textContent = w; });
  };
  const apply = () => {
    const on = isDark(); root.classList.toggle('dark', on);
    let m = document.querySelector('meta[name=theme-color]');
    if (!m) { m = document.createElement('meta'); m.name = 'theme-color'; document.head.append(m); }
    m.content = on ? '#000000' : '#F2F2F7';
    names(); dispatchEvent(new Event('themechange'));
  };
  const flip = () => {
    const next = isDark() ? 'light' : 'dark';
    // the phone's own setting again? then keep following the phone
    try { (next === 'dark') === sys.matches ? localStorage.removeItem(KEY) : localStorage.setItem(KEY, next); } catch (e) { root.classList.toggle('dark'); return; }
    document.startViewTransition ? document.startViewTransition(apply) : apply();
  };
  const ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><g class="sun"><circle cx="12" cy="12" r="4"/><path d="M12 3v1.6M12 19.4V21M3 12h1.6M19.4 12H21M5.6 5.6l1.2 1.2M17.2 17.2l1.2 1.2M5.6 18.4l1.2-1.2M17.2 6.8l1.2-1.2"/></g><path class="moon" d="M20 14.2A8.2 8.2 0 0 1 9.8 4 8.2 8.2 0 1 0 20 14.2z"/></svg>';
  const button = word => { const b = document.createElement('button'); b.type = 'button'; b.className = 'theme-b' + (word ? ' word' : ''); b.innerHTML = ICON + (word ? '<span></span>' : ''); b.addEventListener('click', flip); return b; };
  const start = () => {
    const lang = document.querySelector('header .lang, main > .top .lang'), menu = document.querySelector('.bar nav'), side = document.querySelector('.side-foot .lang');
    if (lang) lang.after(button());
    if (side) side.before(button(true));   // the dashboard's sidebar
    if (menu) menu.append(button(true));
    names(); new MutationObserver(names).observe(root, { attributes: true, attributeFilter: ['lang'] });
  };
  apply();
  sys.addEventListener('change', apply);
  addEventListener('storage', e => { if (e.key === KEY) apply(); });
  document.readyState === 'loading' ? addEventListener('DOMContentLoaded', start) : start();
})();
