// Il Pod: il logo è un cavo solo. In apertura si scrive, poi continua nella pagina: regge i vincitori e attraversa le edizioni.
(() => {
  const fermo = matchMedia('(prefers-reduced-motion: reduce)').matches, lim = x => Math.max(0, Math.min(1, x)), NS = 'http://www.w3.org/2000/svg';
  const liscia = P => { let s = `M${P[0]}`; for (let i = 0; i < P.length - 1; i++) { const a = P[i - 1] || P[i], b = P[i], c = P[i + 1], e = P[i + 2] || c, k = 5.2; s += `C${b[0] + (c[0] - a[0]) / k},${b[1] + (c[1] - a[1]) / k} ${c[0] - (e[0] - b[0]) / k},${c[1] - (e[1] - b[1]) / k} ${c}`; } return s; };
  const cavi = [];
  function cavo(box, punti) { const svg = document.createElementNS(NS, 'svg'), p = document.createElementNS(NS, 'path'); svg.setAttribute('class', 'cavo'); svg.setAttribute('aria-hidden', 'true'); svg.append(p); box.prepend(svg); cavi.push({box, svg, p, punti}); }
  const fila = document.querySelector('.appesi'), ed = document.querySelector('.edizioni');
  // il cavo dei premi: entra da destra, dove finisce il logo, e pende tra una copertina e l'altra
  if (fila) cavo(fila, () => { const F = [...fila.querySelectorAll('.appeso')], W = fila.scrollWidth, P = F.map(f => [f.offsetLeft + f.offsetWidth / 2, f.offsetTop + 6]).reverse(), Q = [[W + 20, 0]]; P.forEach((p, i) => { const a = i ? P[i - 1] : [W + 20, 0]; Q.push([(a[0] + p[0]) / 2, Math.max(a[1], p[1]) + Math.abs(a[0] - p[0]) * .11], p); }); Q.push([-20, 30]); return Q; });
  // il cavo delle edizioni: gira dietro a ogni anno
  if (ed) cavo(ed, () => { const W = ed.clientWidth, H = ed.clientHeight, Q = [[-20, 10]]; ed.querySelectorAll('.anno').forEach((a, i) => { const x = a.offsetLeft + a.offsetWidth / 2, y = a.offsetTop + a.offsetHeight / 2, r = a.offsetWidth * .56, h = a.offsetHeight * .62, s = i % 2 ? -1 : 1; Q.push([x - s * r * .5, y - h * 1.02], [x + s * r * .3, y - h * .98], [x + s * r, y], [x, y + h], [x - s * r * .8, y + h * .35], [x - s * r * .2, y - h * .1], [x + s * r * .55, y + h * 1.25]); }); Q.push([W * .5, H + 10]); return Q; });
  function misura() { cavi.forEach(c => { const W = c.box.scrollWidth, H = c.box.scrollHeight; c.svg.style.width = W + 'px'; c.svg.style.height = H + 'px'; c.svg.setAttribute('viewBox', `0 0 ${W} ${H}`); c.p.setAttribute('d', liscia(c.punti())); c.l = c.p.getTotalLength(); c.p.style.strokeDasharray = c.l; }); passo(); }
  let chiesto = false, y0 = scrollY, vento = 0;
  const appesi = [...document.querySelectorAll('.appeso')];
  function passo() { chiesto = false; const H = innerHeight; cavi.forEach(c => { const r = c.box.getBoundingClientRect(); if (r.top > H * 1.2 || r.bottom < -200) return; c.p.style.strokeDashoffset = fermo ? 0 : c.l * (1 - lim((H * .82 - r.top) / (c.box === fila ? H * .5 : r.height))); }); }
  // le copertine oscillano con lo scorrimento, poi si fermano
  let gira = false; function dondola() { vento *= .955; appesi.forEach((a, i) => { a.style.setProperty('--g', (vento * Math.sin(performance.now() / 260 + i * .9)).toFixed(2) + 'deg'); }); if (vento > .03) requestAnimationFrame(dondola); else { gira = false; appesi.forEach(a => a.style.setProperty('--g', '0deg')); } }
  const soffia = n => { vento = Math.min(6, vento + n); if (!gira && !fermo) { gira = true; requestAnimationFrame(dondola); } };
  addEventListener('scroll', () => { soffia(Math.abs(scrollY - y0) * .012); y0 = scrollY; if (!chiesto) { chiesto = true; requestAnimationFrame(passo); } }, {passive: true});
  appesi.forEach(a => a.addEventListener('pointerenter', () => soffia(2.4)));
  addEventListener('resize', misura); addEventListener('load', misura); misura(); if (document.fonts) document.fonts.ready.then(misura);
  // il logo si scrive
  const logo = document.querySelector('.logo-pod'), filo = logo && logo.querySelector('#filo'); if (!filo) return;
  if (fermo) { logo.classList.add('scritto'); return; }
  const l = filo.getTotalLength(); filo.style.strokeDasharray = l; let t0 = 0; const scrivi = t => { t0 = t0 || t; const k = lim((t - t0) / 2300), e = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; filo.style.strokeDashoffset = l * (1 - e); logo.classList.toggle('acceso', k > .3); if (k < 1) requestAnimationFrame(scrivi); else logo.classList.add('scritto'); }; requestAnimationFrame(scrivi);
})();
