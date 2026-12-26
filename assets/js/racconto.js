/* Movimento di Il Progetto, Eventi e delle pagine di Andrea e Maura: tutto segue lo scorrimento, un solo ciclo di disegno. */
(function () {
  'use strict';
  var R = document.documentElement, q = function (s, c) { return (c || document).querySelector(s); }, qq = function (s, c) { return [].slice.call((c || document).querySelectorAll(s)); };
  var fermo = matchMedia('(prefers-reduced-motion: reduce)').matches, lim = function (x) { return x < 0 ? 0 : x > 1 ? 1 : x; };

  /* menu */
  var h = q('#hamburger'), mm = q('#mobileMenu');
  if (h && mm) {
    var apri = function (si) { h.classList.toggle('active', si); mm.classList.toggle('active', si); h.setAttribute('aria-expanded', si); document.body.style.overflow = si ? 'hidden' : ''; };
    h.addEventListener('click', function () { apri(!mm.classList.contains('active')); });
    h.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); h.click(); } });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && mm.classList.contains('active')) { apri(false); h.focus(); } });
    qq('a', mm).forEach(function (a) { a.addEventListener('click', function () { apri(false); }); });
  }

  /* entrate */
  var io = new IntersectionObserver(function (v) { v.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('qui'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -8% 0px' });
  qq('.entra').forEach(function (e) { io.observe(e); });
  /* un elemento ritagliato non interseca: si osserva il contenitore, si carica la foto in anticipo e la si scopre quando c'è */
  var presto = new IntersectionObserver(function (v) { v.forEach(function (e) { if (e.isIntersecting) { qq('.svela img', e.target).forEach(function (i) { i.loading = 'eager'; }); presto.unobserve(e.target); } }); }, { rootMargin: '1400px 0px' });
  qq('.svela').forEach(function (e) { presto.observe(e.parentElement); var im = q('img', e), vai = function () { e.classList.add('qui'); }; var o = new IntersectionObserver(function (v) { if (v[0].isIntersecting) { o.disconnect(); if (im && !im.complete) { im.loading = 'eager'; im.addEventListener('load', vai); im.addEventListener('error', vai); } else vai(); } }, { rootMargin: '0px 0px -8% 0px' }); o.observe(e.parentElement); });

  /* la citazione si accende parola per parola */
  var cit = q('.origine blockquote p, .accende'), parole = [];
  if (cit && !fermo) {
    var t = cit.textContent; cit.setAttribute('aria-label', t); cit.textContent = '';
    t.split(' ').forEach(function (w, i) { var e = document.createElement('i'); e.textContent = w; e.setAttribute('aria-hidden', 'true'); if (i) cit.append(' '); cit.append(e); parole.push(e); });
  }

  /* il varco: il nome è una finestra, e ci si entra */
  var varco = q('.varco'), cv = varco && q('canvas', varco), g = cv && cv.getContext('2d'), V = null;
  function misura() {
    if (!g) return;
    var w = cv.clientWidth, H = cv.clientHeight, d = Math.min(devicePixelRatio || 1, 2); cv.width = w * d; cv.height = H * d;
    var righe = w / H < .9 ? ['TL', 'ON'] : ['TLON'], font = function (p) { g.font = '800 ' + p + "px 'Bricolage Grotesque', sans-serif"; };
    g.setTransform(1, 0, 0, 1, 0, 0); font(200); var larga = Math.max.apply(0, righe.map(function (r) { return g.measureText(r).width; }));
    var p = 200 * w * .93 / larga; p = Math.min(p, H * (righe.length > 1 ? .42 : .86) / .72); font(p);
    var cap = g.measureText('T').actualBoundingBoxAscent, passo = cap * 1.1, alto = cap + passo * (righe.length - 1), y0 = 72 + (H - 72) * .46 - alto / 2 + cap;
    /* centro dell'asta della L: letto dai pixel, non stimato */
    var x0 = (w - g.measureText(righe[0]).width) / 2, xl = x0 + g.measureText('T').width, o = document.createElement('canvas'), n = Math.ceil(g.measureText('L').width) + 4; o.width = n; o.height = 2;
    var c = o.getContext('2d'); c.font = g.font; c.fillText('L', 0, cap / 2); var px = c.getImageData(0, 0, n, 1).data, a = -1, b = n; for (var i = 0; i < n; i++) { if (px[i * 4 + 3] > 200) { if (a < 0) a = i; } else if (a >= 0) { b = i; break; } }
    if (a < 0) { a = n * .1; b = n * .35; }
    V = { w: w, H: H, d: d, righe: righe, p: p, passo: passo, y0: y0, fx: xl + (a + b) / 2, fy: y0 - cap / 2, max: 2.4 * Math.max(w, H) / Math.min(b - a, cap) };
  }
  function disegna(p) {
    if (!V) return;
    var s = Math.exp(p * Math.log(V.max)), m = lim(p * 1.6), cx = V.fx + (V.w / 2 - V.fx) * m, cy = V.fy + (V.H / 2 - V.fy) * m;
    g.setTransform(V.d, 0, 0, V.d, 0, 0); g.globalCompositeOperation = 'source-over'; g.clearRect(0, 0, V.w, V.H); if (p >= 1) return;
    g.fillStyle = '#F5C400'; g.fillRect(0, 0, V.w, V.H); g.globalCompositeOperation = 'destination-out';
    g.setTransform(V.d * s, 0, 0, V.d * s, V.d * (cx - V.fx * s), V.d * (cy - V.fy * s)); g.font = '800 ' + V.p + "px 'Bricolage Grotesque', sans-serif";
    V.righe.forEach(function (r, i) { g.fillText(r, (V.w - g.measureText(r).width) / 2, V.y0 + i * V.passo); });
  }

  /* l'occhio: anelli che si aprono sul ritratto, cerchi per Andrea, ovali per Maura */
  var occhio = q('.occhio'), oc = occhio && q('canvas', occhio), og = oc && oc.getContext('2d'), O = null, mira = { x: 0, y: 0, tx: 0, ty: 0 }, nasce = 0;
  function misuraOcchio() {
    if (!og) return;
    var w = oc.clientWidth, H = oc.clientHeight, d = Math.min(devicePixelRatio || 1, 2), f = +occhio.dataset.forma, c = occhio.dataset.centro.split(','), cx = w * c[0], cy = H * (w > 900 ? +c[1] : .46), r0 = Math.min(H * .25, w * (w > 900 ? .28 : .44) / f);
    oc.width = w * d; oc.height = H * d; var lx = Math.max(cx, w - cx) / f, ly = Math.max(cy, H - cy), lungo = Math.hypot(lx, ly);
    O = { w: w, H: H, d: d, f: f, cx: cx, cy: cy, r0: r0, lungo: lungo, max: lungo * 1.12 / r0, col: occhio.dataset.anelli.split(',') };
  }
  function disegnaOcchio(p) {
    if (!O) return;
    og.setTransform(O.d, 0, 0, O.d, 0, 0); og.clearRect(0, 0, O.w, O.H); if (p >= 1) return;
    var s = Math.exp(p * Math.log(O.max)) * nasce, passo = 1.3, n = Math.ceil(Math.log(O.lungo * 1.4 / Math.max(O.r0 * s, 8)) / Math.log(passo)), k = O.col.length;
    n = Math.max(1, n); og.fillStyle = O.col[(n - 1) % k]; og.fillRect(0, 0, O.w, O.H);
    for (var i = n - 1; i >= 0; i--) {
      var R0 = O.r0 * s * Math.pow(passo, i), dx = mira.x * i * 7, dy = mira.y * i * 7;
      if (i) og.fillStyle = O.col[(i - 1) % k]; else og.globalCompositeOperation = 'destination-out';
      og.beginPath(); og.ellipse(O.cx + dx, O.cy + dy, R0 * O.f, R0, 0, 0, 7); og.fill();
    }
    og.globalCompositeOperation = 'source-over';
  }
  var pOcchio = 0;
  if (occhio && !fermo) {
    var t0 = 0, moto = false, gira1 = function (t) {
      if (!t0) t0 = t; var a = lim((t - t0) / 1300); nasce = 1 - Math.pow(1 - a, 4); mira.x += (mira.tx - mira.x) * .09; mira.y += (mira.ty - mira.y) * .09; disegnaOcchio(pOcchio);
      if (a < 1 || Math.abs(mira.tx - mira.x) + Math.abs(mira.ty - mira.y) > .004) requestAnimationFrame(gira1); else moto = false;
    }, avvia = function () { if (!moto) { moto = true; requestAnimationFrame(gira1); } };
    avvia(); if (matchMedia('(hover: hover)').matches) occhio.addEventListener('pointermove', function (e) { mira.tx = e.clientX / innerWidth * 2 - 1; mira.ty = e.clientY / innerHeight * 2 - 1; avvia(); });
  }

  /* i libri: ogni campo spazza il precedente */
  var sfoglia = q('.sfoglia'), pag = sfoglia ? qq('.pagina', sfoglia) : [], alta = matchMedia('(min-height: 560px)');
  if (sfoglia) sfoglia.addEventListener('focusin', function (e) {
    var i = pag.indexOf(e.target.closest('.pagina')); if (i < 0 || fermo || !alta.matches || !e.target.matches(':focus-visible')) return;
    q('.sfoglia-scena', sfoglia).scrollLeft = 0; scrollTo({ top: scrollY + sfoglia.getBoundingClientRect().top + (sfoglia.offsetHeight - innerHeight) * i / (pag.length - 1), behavior: 'instant' });
  });

  /* le stanze: ogni fotografia si apre come una porta sulla precedente */
  var stanze = qq('.stanza').map(function (e) { return { e: e, f: qq('.stanza-foto figure', e) }; });

  /* scorrimento */
  var viaggio = q('.viaggio'), vr = viaggio && q('.rotaia', viaggio), nastri = qq('.nastro'), anni = qq('.storia .anno, .mondi .nome'), scorre = qq('.scorre'), largo = matchMedia('(min-width: 901px)');
  function corsa() { if (viaggio) viaggio.style.setProperty('--corsa', Math.max(0, vr.scrollWidth - innerWidth) + 'px'); }
  var chiesto = false;
  function passo() {
    chiesto = false; var H = innerHeight, r;
    if (varco && !fermo) { r = varco.getBoundingClientRect(); if (r.bottom > -50) { var p = lim(-r.top / (r.height - H)); disegna(lim(p / .74)); varco.style.setProperty('--a', lim(1 - p * 6)); varco.style.setProperty('--b', lim((p - .66) / .2)); } }
    if (occhio && !fermo) { r = occhio.getBoundingClientRect(); if (r.bottom > -50) { p = lim(-r.top / (r.height - H)); pOcchio = lim(p / .82); disegnaOcchio(pOcchio); occhio.style.setProperty('--a', lim(pOcchio / .3).toFixed(4)); var velo = lim((pOcchio - .26) / .2); occhio.style.setProperty('--b', velo.toFixed(3)); occhio.classList.toggle('dentro', velo > .45); } }
    if (sfoglia && !fermo && alta.matches) { r = sfoglia.getBoundingClientRect(); if (r.top < H && r.bottom > 0) { var av = lim(-r.top / (r.height - H)) * (pag.length - 1); pag.forEach(function (a, i) { if (!i) return; var x = lim((av - (i - 1) - .22) / .56); x = x * x * (3 - 2 * x); a.style.setProperty('--x', ((1 - x) * 100).toFixed(2)); }); } } else pag.forEach(function (a) { a.style.setProperty('--x', 0); });
    if (!fermo && largo.matches && alta.matches) stanze.forEach(function (s) { r = s.e.getBoundingClientRect(); if (r.top > H || r.bottom < 0) return; var v = lim(-r.top / (r.height - H)) * (s.f.length - 1); s.f.forEach(function (f, i) { var x = i ? lim((v - (i - 1) - .2) / .6) : 1; x = x * x * (3 - 2 * x); f.style.setProperty('--x', x.toFixed(4)); f.classList.toggle('ora', x > .5 && v < i + .5); }); });
    if (parole.length) { r = cit.getBoundingClientRect(); var k = lim((H * .86 - r.top) / (H * .5 + r.height * .4)) * parole.length; parole.forEach(function (e, i) { e.classList.toggle('qui', i < k); }); }
    if (fermo) return;
    if (viaggio && largo.matches) { r = viaggio.getBoundingClientRect(); if (r.top < H && r.bottom > 0) vr.style.transform = 'translate3d(' + -Math.max(0, Math.min(r.height - H, -r.top)) + 'px,0,0)'; } else if (vr) vr.style.transform = '';
    nastri.forEach(function (n, i) { r = n.getBoundingClientRect(); if (r.top > H || r.bottom < 0) return; var t = n.firstElementChild, e = t.scrollWidth - n.clientWidth; if (e <= 0) return; var p = lim((H - r.top) / (H + r.height)); if (n.dataset.verso === '-1') p = 1 - p; t.style.transform = 'translate3d(' + -e * p + 'px,0,0)'; });
    anni.forEach(function (a) { r = a.getBoundingClientRect(); if (r.top > H || r.bottom < 0) return; var k = lim(1 - Math.abs(r.top + r.height / 2 - H * .5) / (H * .42)); k = k * k * (3 - 2 * k); a.style.setProperty('--w', Math.round(200 + 600 * k)); a.style.setProperty('--l', Math.round(100 - 16 * k)); a.style.setProperty('--lu', Math.round(100 * k) + '%'); });
    scorre.forEach(function (e) { r = e.getBoundingClientRect(); if (r.top < H && r.bottom > 0) e.style.setProperty('--p', lim((H - r.top) / (H + r.height)).toFixed(4)); });
  }
  function chiedi() { if (!chiesto) { chiesto = true; requestAnimationFrame(passo); } }
  function tutto() { misura(); misuraOcchio(); corsa(); if (fermo && V) disegna(1); passo(); }
  addEventListener('scroll', chiedi, { passive: true }); var lw = 0; addEventListener('resize', function () { if (innerWidth !== lw || largo.matches) { lw = innerWidth; tutto(); } });
  addEventListener('load', tutto); if (document.fonts) document.fonts.load("800 100px 'Bricolage Grotesque'").then(tutto, tutto); tutto();

  /* la vetrina */
  var vet = q('.vetrina');
  if (vet) {
    var L = qq('.lastra', vet), B = qq('.scelta button[data-i]', vet), F = q('.ferma', vet), ora = 0, tm, va = !fermo;
    var mostra = function (i) { if (i === ora && L[i].classList.contains('ora')) return; L.forEach(function (l) { l.classList.remove('prima'); }); L[ora].classList.remove('ora'); L[ora].classList.add('prima'); ora = i; vet.style.setProperty('--c0', L[i].style.getPropertyValue('--c')); var im = q('img', L[i]); im.loading = 'eager'; L[i].classList.remove('prima'); void L[i].offsetWidth; L[i].classList.add('ora'); L.forEach(function (l, j) { l.setAttribute('aria-hidden', j !== i); }); B.forEach(function (b, j) { if (j === i) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current'); }); q('img', L[(i + 1) % L.length]).loading = 'eager'; };
    var gira = function () { clearInterval(tm); if (va) tm = setInterval(function () { if (!document.hidden && scrollY < innerHeight) mostra((ora + 1) % L.length); }, 5200); F.textContent = va ? F.dataset.ferma : F.dataset.avvia; };
    B.forEach(function (b, i) { b.addEventListener('click', function () { mostra(i); va = false; gira(); }); }); F.addEventListener('click', function () { va = !va; gira(); }); mostra(0); gira();
  }

  /* i filmati partono solo quando si vedono, e si possono fermare */
  qq('video[data-film]').forEach(function (v) {
    var b = v.parentElement.querySelector('button'), voluto = !fermo, vis = false, fai = function () { if (voluto && vis) { var p = v.play(); if (p) p.catch(function () {}); } else v.pause(); if (b) b.textContent = voluto ? b.dataset.ferma : b.dataset.avvia; };
    new IntersectionObserver(function (e) { vis = e[0].isIntersecting; fai(); }, { threshold: .15 }).observe(v); if (b) b.addEventListener('click', function () { voluto = !voluto; fai(); });
  });
})();
