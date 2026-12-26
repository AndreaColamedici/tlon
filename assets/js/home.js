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
