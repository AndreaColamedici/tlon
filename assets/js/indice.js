// L'indice analitico del catalogo: parola → libro → shop. Dati in assets/data/parole.json.
(async () => {
  const lista = document.getElementById('parole'), scheda = document.getElementById('schedaLibro'),
        campo = document.getElementById('cercaParola'), tutte = document.getElementById('paroleTutte'),
        vuoto = document.getElementById('paroleVuoto');
  if (!lista) return;
  const {libri} = await (await fetch('./assets/data/parole.json')).json();
  const voci = [...lista.querySelectorAll('a')], stretto = matchMedia('(max-width: 960px)');
  const piano = s => s.normalize('NFKD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[’']/g, ' ');
  const indice = voci.map(a => piano(a.textContent + ' ' + a.dataset.l.split(',').map(i => libri[i].t + ' ' + libri[i].a).join(' ')));
  const el = (tag, cls, testo) => { const e = document.createElement(tag); if (cls) e.className = cls; if (testo) e.textContent = testo; return e; };
  let corrente;

  function apri(a, scrivi) {
    if (corrente) corrente.removeAttribute('aria-current');
    corrente = a; a.setAttribute('aria-current', 'true');
    const l = libri[a.dataset.l.split(',')[0]];
    const riga = el('div', 'riga'), img = el('img'), testo = el('div'), azioni = el('div', 'azioni');
    img.src = l.i; img.alt = 'Copertina di ' + l.t; img.width = img.height = 600;
    testo.append(el('h2', '', l.t), el('p', 'di', l.a));
    riga.append(img, testo);
    const compra = el('a', 'compra', 'Vai al libro nello shop'); compra.href = a.href; azioni.append(compra);
    (l.v || []).forEach(([s, n]) => { const v = el('a', 'voce', 'La voce «' + n + '» nell’Enciclopedia'); v.href = './enciclopedia/voce/' + s + '/'; azioni.append(v); });
    scheda.replaceChildren(riga, ...(l.p ? [el('blockquote', '', '«' + l.p + '»')] : []), azioni);
    scheda.hidden = false;
    posa();
    if (scrivi) history.replaceState(null, '', '#' + a.id);
  }
  // sul telefono la scheda si apre sotto la parola, sullo schermo largo resta a lato
  function posa() {
    if (stretto.matches && corrente) corrente.parentElement.after(scheda);
    else document.querySelector('.indice-corpo').append(scheda);
  }
  stretto.addEventListener('change', posa);
  function breve(si) { lista.classList.toggle('breve', si); tutte.hidden = !si; }

  lista.addEventListener('click', e => {
    const a = e.target.closest('.parole > li > a');
    if (!a || e.metaKey || e.ctrlKey) return;
    e.preventDefault(); apri(a, true);
  });
  tutte.textContent = 'Mostra tutte le ' + voci.length + ' parole';
  tutte.addEventListener('click', () => { breve(false); voci.find(a => a.parentElement.matches('.oltre')).focus({preventScroll: true}); });
  campo.addEventListener('input', () => {
    const q = piano(campo.value.trim()); let n = 0, prima;
    breve(!q);
    voci.forEach((a, i) => { const si = !q || indice[i].includes(q); a.parentElement.hidden = !si; if (si) { n++; prima ??= a; } });
    vuoto.hidden = n > 0; scheda.hidden = !n;
    if (q && prima) apri(prima);
  });

  function daIndirizzo() {
    const a = location.hash.startsWith('#parola-') && document.getElementById(location.hash.slice(1));
    if (a) { breve(false); apri(a); a.scrollIntoView({block: 'center'}); }
    return a;
  }
  breve(true);
  addEventListener('hashchange', daIndirizzo);
  if (!daIndirizzo() && !stretto.matches) apri(document.getElementById('parola-anvedi') || voci[0]);
})();
