/* Small things every public page shares: the menu on phones, blocks that rise in, filled slider tracks. */
(() => {
  document.documentElement.classList.add('js');
  const start = () => {
    const b = document.querySelector('.burger'), n = document.querySelector('.bar nav');
    if (b && n) {
      const set = on => { n.classList.toggle('open', on); b.setAttribute('aria-expanded', on); };
      b.addEventListener('click', () => set(!n.classList.contains('open')));
      n.addEventListener('click', e => { if (e.target.closest('a')) set(false); });
      addEventListener('keydown', e => { if (e.key === 'Escape') set(false); });
    }
    const io = 'IntersectionObserver' in window && new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting || e.boundingClientRect.top < 0) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px 12% 0px' });
    document.querySelectorAll('.rise').forEach(x => io ? io.observe(x) : x.classList.add('in'));
    document.querySelectorAll('input[type=range]').forEach(SITE.fill);
    document.addEventListener('input', e => { if (e.target.type === 'range') SITE.fill(e.target); });
  };
  window.SITE = { fill: r => r.style.setProperty('--p', `${(r.value - r.min) / (r.max - r.min) * 100}%`) };
  document.readyState === 'loading' ? addEventListener('DOMContentLoaded', start) : start();
})();
