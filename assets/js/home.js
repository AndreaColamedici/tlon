// Apertura (i libri di Andrea e Maura danno il colore alla pagina), scaffale e muro della casa editrice.
(() => {
  const hero = document.querySelector('.hero'), muro = document.querySelector('.muro-griglia');
  const fermo = matchMedia('(prefers-reduced-motion: reduce)');
  const cuciti = u => u + '?utm_source=tlon.it&utm_medium=home&utm_campaign=apertura';
  if (hero) fetch('/assets/data/muro.json').then(r => r.json()).then(libri => {
    const foto = hero.querySelector('.libro-foto'), img = foto.querySelector('img'), altro = hero.querySelector('.libro-altro');
    const compra = hero.querySelector('.libro-compra'), titolo = hero.querySelector('.libro-titolo'), autore = hero.querySelector('.libro-autore'), pagina = hero.querySelector('.libro-pagina');
    let qui = 0, giro = 0;
    async function mostra(n) {
      const mio = ++giro, l = libri[n], nuova = new Image();
      nuova.src = '/assets/images/nostri/' + l.i + '.webp';
      try { await nuova.decode(); } catch { return; }
      if (mio !== giro) return;
      qui = n;
      document.documentElement.style.setProperty('--campo', l.c);
      document.documentElement.style.setProperty('--su-campo', l.s);
      img.src = nuova.src; img.alt = l.t; img.width = l.w; img.height = l.h;
      titolo.textContent = l.t; var ed = document.createElement('b'); ed.textContent = l.e; autore.replaceChildren(l.a, ed); pagina.hidden = !l.p; if (l.p) pagina.href = l.p; foto.href = compra.href = cuciti(l.u);
      if (!fermo.matches) foto.animate([{clipPath: 'inset(0 0 0 100%)'}, {clipPath: 'inset(0)'}], {duration: 480, easing: 'cubic-bezier(.2,0,0,1)'});
    }
    altro.hidden = false;
    altro.addEventListener('click', () => mostra((qui + 1) % libri.length));
  }).catch(() => {});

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
