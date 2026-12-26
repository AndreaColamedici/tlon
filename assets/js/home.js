// Scaffale di Andrea e Maura e muro della casa editrice.
(() => {
  const muro = document.querySelector('.muro-griglia');
  const fermo = matchMedia('(prefers-reduced-motion: reduce)');
  const fila = document.querySelector('.nostri-fila');
  if (fila) document.querySelectorAll('[data-passo]').forEach(b => b.addEventListener('click', () =>
    fila.scrollBy({left: b.dataset.passo * fila.clientWidth * .7, behavior: fermo.matches ? 'auto' : 'smooth'})));

  if (!muro) return;
  const testo = document.querySelector('#muroTitolo span'), base = testo.textContent;
  const voci = [...muro.children].filter(v => !v.matches('.muro-shop')), fine = muro.querySelector('.muro-shop');
  const leggi = e => {
    const a = e.target.closest('a[data-a]');
    muro.classList.toggle('puntato', !!a);
    testo.textContent = a ? a.firstElementChild.alt + (a.dataset.a ? ' – ' + a.dataset.a : '') : base;
  };
  if (matchMedia('(hover: hover)').matches) muro.addEventListener('mouseover', leggi);
  const lascia = () => { muro.classList.remove('puntato'); testo.textContent = base; };
  muro.addEventListener('mouseleave', lascia); muro.addEventListener('focusin', leggi); muro.addEventListener('focusout', lascia);
  const bottoni = [...document.querySelectorAll('[data-ordine]')];
  bottoni.forEach(b => b.addEventListener('click', () => {
    if (b.getAttribute('aria-pressed') === 'true') return;
    const fila = b.dataset.ordine === 'data' ? [...voci].sort((x, y) => x.style.getPropertyValue('--d') - y.style.getPropertyValue('--d')) : voci;
    const riordina = () => { muro.replaceChildren(...fila, fine); muro.scrollLeft = 0; bottoni.forEach(x => x.setAttribute('aria-pressed', x === b)); };
    if (!document.startViewTransition || fermo.matches) return riordina();
    voci.forEach((v, i) => v.style.viewTransitionName = 'libro-' + i);
    document.startViewTransition(riordina).finished.finally(() => voci.forEach(v => v.style.viewTransitionName = ''));
  }));
})();

// Il volo: scorrendo si attraversano le fotografie, fino alla piazza che riempie lo schermo.
(() => {
  const m = document.querySelector('.mondo');
  if (!m || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  m.classList.add('vola');
  const scena = m.querySelector('.mondo-scena'), fine = m.querySelector('.mondo-fine'), foto = [...m.querySelectorAll('.volo')].map(e => ({e, t: e.querySelector('figcaption'), x: +e.dataset.x, y: +e.dataset.y}));
  const lim = x => Math.max(0, Math.min(1, x)), PRIMA = 1.6, PASSO = .72, FONDO = PRIMA + foto.length * PASSO + .35;
  let W, H, chiesto = false, px = 0, py = 0;
  new IntersectionObserver((v, o) => { if (v[0].isIntersecting) { m.querySelectorAll('img').forEach(i => { i.loading = 'eager'; }); o.disconnect(); } }, {rootMargin: '1200px 0px'}).observe(m);
  function misura() { W = scena.clientWidth; H = scena.clientHeight; foto.forEach(f => { f.w = f.e.offsetWidth; f.h = f.e.offsetHeight; }); disegna(); }
  function disegna() {
    chiesto = false;
    const r = m.getBoundingClientRect(); if (r.top > innerHeight || r.bottom < 0) return;
    const vede0 = lim(1 - (r.top - 72) / (H * .14)), p = lim((72 - r.top) / (r.height - H)), camera = lim(p / .84) * (FONDO - 1), stretto = W < H;
    foto.forEach((f, i) => {
      const d = PRIMA + i * PASSO - camera, s = 1 / d, vede = d > .3 && d < 6.2;
      f.e.style.visibility = vede ? 'visible' : 'hidden'; if (!vede) return;
      f.t.style.opacity = lim((1.9 - d) / .35);
      f.e.style.zIndex = 40 - i; f.e.style.opacity = vede0 * Math.min(lim((d - .3) / .16), lim((6.2 - d) / 2.2));
      f.e.style.transform = `translate(${(f.x * W * (stretto ? .95 : 1) - f.w / 2 + px * W * .03) * s}px,${(f.y * H * (stretto ? 1 : .8) - f.h / 2 + py * H * .03) * s}px) scale(${s})`;
    });
    const s = 1 / (FONDO - camera); fine.style.transform = `scale(${s})`; fine.style.opacity = lim(p * 8);
    m.style.setProperty('--fine', lim((p - .84) / .09)); m.classList.toggle('arrivato', p > .85);
  }
  const chiedi = () => { if (!chiesto) { chiesto = true; requestAnimationFrame(disegna); } };
  addEventListener('scroll', chiedi, {passive: true}); addEventListener('resize', misura); addEventListener('load', misura);
  if (matchMedia('(hover: hover)').matches) scena.addEventListener('pointermove', e => { px = .5 - e.clientX / W; py = .5 - e.clientY / H; chiedi(); });
  misura();
})();
