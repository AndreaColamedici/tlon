// Podcast: la fotografia vista attraverso un'onda sonora. L'onda è la voce vera di una puntata (assets/data/voce.json, trenta misure al
// secondo): scorre da sola, segue l'audio quando si ascolta, e scorrendo la pagina le barre crescono fino a rivelare tutta la foto.
(() => {
  const sez = document.querySelector('.onda'); if (!sez) return;
  const scena = sez.querySelector('.onda-scena'), tela = sez.querySelector('canvas'), g = tela.getContext('2d'), foto = sez.querySelector('.onda-foto'), voce = sez.querySelector('audio'), tasto = sez.querySelector('.suona'), riga = sez.querySelector('.onda-riga');
  const fermo = matchMedia('(prefers-reduced-motion: reduce)').matches, lim = x => Math.max(0, Math.min(1, x)), dolce = t => t * t * (3 - 2 * t), mix = (a, b, t) => a + (b - a) * t;
  let V = [], righe = [], W, H, d, su, giu, foglio = document.createElement('canvas'), t0 = 0, visto = true, va = false, prima = 0, B = [], ora = -1, largh = 0, forza = .55, nasce = fermo ? 1 : 0;
  function misura() {
    W = scena.clientWidth; H = scena.clientHeight; d = Math.min(devicePixelRatio || 1, 2); tela.width = W * d; tela.height = foglio.height = H * d;
    const largo = W > 900, testo = sez.querySelector('.onda-testo'), sotto = sez.querySelector('.onda-voce'); su = testo.offsetTop + testo.offsetHeight + (largo ? 6 : 14); giu = sotto.offsetTop - 14;
    if (foto.naturalWidth) { const s = Math.max(W / foto.naturalWidth, H / foto.naturalHeight), w = foto.naturalWidth * s, h = foto.naturalHeight * s; largh = w; foglio.width = w * d; foglio.getContext('2d').drawImage(foto, 0, (H - h) * .4 * d, w * d, h * d); }
    const n = largo ? 96 : 40; B = Array.from({length: n}, (_, i) => B[i] || 0); disegna(0);
  }
  function disegna(dt) {
    if (!W || !V.length) return; const r = sez.getBoundingClientRect(), p = fermo ? 0 : lim(-r.top / Math.max(1, r.height - H - 72)), k = dolce(lim(p / (W > 900 ? .72 : .5))), n = B.length, passo = W / n, suona = !voce.paused && !voce.ended;
    if (suona) t0 = voce.currentTime; else if (!fermo) t0 = (t0 + dt * .22) % (V.length / 30);
    forza += ((suona ? 1 : .62) - forza) * Math.min(1, dt * 5); const c = mix((su + giu) / 2, H / 2, k), alta = Math.max(60, giu - su) / 2, gira = largh > W * 1.5 ? mix(.12, .88, dolce(lim((p - .3) / .65))) : .5, ox = (largh - W) * gira;
    if (!largh) return;
    g.clearRect(0, 0, tela.width, tela.height);
    for (let i = 0; i < n; i++) {
      const j = Math.round(t0 * 30 + (i - n / 2) * (suona ? 1.4 : 2.2)), v = V[(j % V.length + V.length) % V.length] / 99, bordo = .55 + .45 * Math.sin(Math.PI * (i + .5) / n), m = (.05 + v * forza * bordo) * dolce(lim(nasce * 2 - i / n));
      B[i] = fermo ? m : B[i] + (m - B[i]) * Math.min(1, dt * (suona ? 22 : 7));
      const x0 = i * passo, q = Math.pow(lim(k * 1.5 - Math.abs(i / n - .5)), 1), h = Math.min(H, mix(B[i] * alta, H, q * q)), w = mix(passo * .56, passo + 1, lim(q * 1.2)), x = x0 + (passo - w) / 2, y0 = Math.max(0, c - h), y1 = Math.min(H, c + h);
      if (y1 - y0 > 1) g.drawImage(foglio, (x + ox) * d, y0 * d, w * d, (y1 - y0) * d, x * d, y0 * d, w * d, (y1 - y0) * d);
    }
    sez.style.setProperty('--via', lim(p / .26).toFixed(3)); sez.classList.toggle('piena', p > .2);
    if (suona) { let i = righe.length - 1; while (i > 0 && righe[i][0] > voce.currentTime + .15) i--; if (i !== ora) { ora = i; riga.textContent = righe[i][1]; } }
  }
  function passo(t) { if (!visto || document.hidden) { va = false; return; } const dt = Math.min(.05, (t - prima) / 1000 || 0); prima = t; nasce = Math.min(1, nasce + dt / 1.1); disegna(dt); requestAnimationFrame(passo); }
  const avvia = () => { if (fermo && voce.paused) return disegna(0); if (!va) { va = true; prima = performance.now(); requestAnimationFrame(passo); } };
  const segna = () => { const s = !voce.paused && !voce.ended; tasto.textContent = s ? tasto.dataset.ferma : tasto.dataset.avvia; tasto.setAttribute('aria-pressed', s); if (voce.ended) { ora = -1; riga.textContent = riga.dataset.base; voce.currentTime = 0; } avvia(); };
  tasto.addEventListener('click', () => { if (voce.paused) voce.play().catch(() => {}); else voce.pause(); }); ['play', 'pause', 'ended'].forEach(n => voce.addEventListener(n, segna));
  sez.classList.add('viva'); if (fermo) sez.classList.add('ferma');
  new IntersectionObserver(e => { visto = e[0].isIntersecting; if (visto) avvia(); else if (!voce.paused) voce.pause(); }).observe(sez); document.addEventListener('visibilitychange', avvia); addEventListener('resize', misura);
  fetch('/assets/data/voce.json').then(r => r.json()).then(j => { V = j.v; righe = j.righe; misura(); avvia(); }); (foto.complete ? Promise.resolve() : foto.decode()).then(misura, () => {}); if (document.fonts) document.fonts.ready.then(misura);
})();
