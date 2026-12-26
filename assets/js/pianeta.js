// Il pianeta Tlon e l'indice delle dimensioni: un oggetto solo.
// Ogni dimensione è una terra. A riposo il globo gira e i nomi si accendono quando la loro terra passa davanti;
// scegliendo un nome è il globo a voltarsi. Senza WebGL o senza script resta l'elenco con le descrizioni.
(() => {
  const sez = document.querySelector('.pianeta'), tela = sez && sez.querySelector('canvas');
  const gl = tela && tela.getContext('webgl', {alpha: true, antialias: false});
  if (!gl) return;
  const voci = [...sez.querySelectorAll('.pianeta-nomi li')], legami = voci.map(v => v.querySelector('a'));
  const cartiglio = sez.querySelector('.pianeta-cartiglio'), filo = sez.querySelector('.pianeta-filo path');
  const fermo = matchMedia('(prefers-reduced-motion: reduce)'), stretto = matchMedia('(max-width: 800px)');
  const TAU = Math.PI * 2, TILT = 23.4 * Math.PI / 180, SOGLIA = .49, SEME = 1940;

  // ---- la geografia: rumore a seme fisso, sempre la stessa dal 1940 di Borges
  const hash = (x, y, z) => {
    let h = x * 374761393 + y * 668265263 + z * 2147483647 + SEME * 1274126177;
    h = (h ^ (h >>> 13)) * 1274126177; h = (h ^ (h >>> 16)) >>> 0;
    return h / 4294967295;
  };
  const liscia = t => t * t * (3 - 2 * t), mix = (a, b, t) => a + (b - a) * t;
  const valore = (x, y, z) => {
    const i = Math.floor(x), j = Math.floor(y), k = Math.floor(z), u = liscia(x - i), v = liscia(y - j), w = liscia(z - k);
    const f = c => mix(mix(hash(i, j, c), hash(i + 1, j, c), u), mix(hash(i, j + 1, c), hash(i + 1, j + 1, c), u), v);
    return mix(f(k), f(k + 1), w);
  };
  const quota = (x, y, z) => {
    let s = 0, a = .5, f = 1.55;
    for (let o = 0; o < 5; o++) { s += a * valore(x * f + 11, y * f + 7, z * f + 3); a *= .5; f *= 2.05; }
    return s;
  };

  let quanti = 0, terre = [];
  function semina() {
    const N = stretto.matches ? 26000 : 70000, dati = [], alti = [], aureo = Math.PI * (3 - Math.sqrt(5));
    for (let i = 0; i < N; i++) {
      const y = Math.max(-1, Math.min(1, 1 - i / (N - 1) * 2 + (hash(i, 2, 2) - .5) * .006)), r = Math.sqrt(1 - y * y);
      const th = aureo * i + (hash(i, 1, 1) - .5) * .06, x = Math.cos(th) * r, z = Math.sin(th) * r, n = quota(x, y, z);
      if (n <= SOGLIA && hash(i, 3, 9) < .58) continue;
      dati.push(x, y, z, n > SOGLIA ? Math.min(1, .35 + (n - SOGLIA) * 6) : -1);
      if (n > SOGLIA + .03 && Math.abs(y) < .62 && i % 5 === 0) alti.push({x, y, z, n, a: Math.atan2(-x, z)});
    }
    // una terra per ogni nome, in ordine di longitudine: girando, il pianeta legge l'elenco dall'alto in basso
    const passo = TAU / voci.length;
    voci.forEach((_, k) => {
      const centro = -Math.PI + passo * (k + .5);
      let meglio = null, voto = -1e9;
      for (const p of alti) {
        const d = Math.abs(p.a - centro), v = p.n * 2 - Math.max(0, d - passo * .3) * 3 - Math.abs(p.y) * .15;
        if (v > voto && terre.every(t => t.x * p.x + t.y * p.y + t.z * p.z < .93)) { voto = v; meglio = p; }
      }
      terre.push(meglio);
    });
    quanti = dati.length / 4;
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(dati), gl.STATIC_DRAW);
  }

  const VERTICI = `attribute vec4 p; uniform vec2 giro, inclina, alza, lato, centro; uniform float raggio, dpr; uniform vec3 scelta; varying float a;
    void main(){ vec3 v = vec3(p.x*giro.x + p.z*giro.y, p.y, p.z*giro.x - p.x*giro.y);
      v = vec3(v.x*inclina.x - v.y*inclina.y, v.x*inclina.y + v.y*inclina.x, v.z);
      v = vec3(v.x, v.y*alza.x - v.z*alza.y, v.y*alza.y + v.z*alza.x);
      float k = 1. / (1. - v.z/9.), luce = max(0., dot(v, normalize(vec3(-.5,.55,.68)))), orlo = sqrt(min(1., abs(v.z)+.1));
      vec2 s = centro + vec2(v.x, -v.y)*raggio*k; gl_Position = vec4(s.x/lato.x*2.-1., 1.-s.y/lato.y*2., 0., 1.);
      float vicino = smoothstep(.9, .975, dot(p.xyz, scelta)), t = step(0., p.w), m = raggio/480.;
      a = mix(.26 + .3*luce, (.5 + .5*pow(luce,.7))*(.62 + .38*p.w), t); a = mix(a, max(a, t), vicino*t);
      float g = mix(1.15, 1.55 + 1.*p.w + luce*.6, t) * (1. + vicino*t);
      if (v.z < 0.) { a = t*.13; g = 1.1; }
      gl_PointSize = max(1.2, g*orlo*max(m,.62)*dpr*1.25); }`;
  const FRAMMENTI = `precision mediump float; uniform vec3 tinta; varying float a;
    void main(){ float d = length(gl_PointCoord-.5); float c = a*smoothstep(.5,.36,d); gl_FragColor = vec4(tinta*c, c); }`;
  const prog = gl.createProgram();
  for (const [tipo, testo] of [[gl.VERTEX_SHADER, VERTICI], [gl.FRAGMENT_SHADER, FRAMMENTI]]) {
    const s = gl.createShader(tipo); gl.shaderSource(s, testo); gl.compileShader(s); gl.attachShader(prog, s);
  }
  gl.linkProgram(prog);
  if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) return;
  gl.useProgram(prog); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
  const U = n => gl.getUniformLocation(prog, n), u = Object.fromEntries(['giro', 'inclina', 'alza', 'lato', 'centro', 'raggio', 'dpr', 'scelta', 'tinta'].map(n => [n, U(n)]));

  let W = 0, H = 0, R = 0, cx = 0, cy = 0, dpr = 1, ang = 0, alza = 0, qui = -1, scelto = -1, presa = null, spinta = 0, gira = false, prima = 0, conta = 0, lungo = 290, alto = 0, ancore = [];
  const scelta = [0, 0, 1];
  function misura() {
    const r = tela.getBoundingClientRect(), s = sez.getBoundingClientRect();
    if (!r.width) return;
    dpr = Math.min(devicePixelRatio || 1, 2); W = r.width; H = r.height;
    tela.width = Math.round(W * dpr); tela.height = Math.round(H * dpr); gl.viewport(0, 0, tela.width, tela.height);
    if (stretto.matches) { R = W * .54; cx = W * .5; cy = H * .62; } else { R = Math.min(H * .6, W * .355); cx = W * .705; cy = H * .5; }
    ancore = legami.map(l => { const b = l.getBoundingClientRect(); return [b.right - s.left, b.top - s.top + b.height * .55]; });
  }
  function proietta(p) {
    const c = Math.cos(ang), s = Math.sin(ang), ct = Math.cos(TILT), st = Math.sin(TILT), ca = Math.cos(alza), sa = Math.sin(alza);
    const x = p.x * c + p.z * s, z = p.z * c - p.x * s, X = x * ct - p.y * st, y = x * st + p.y * ct;
    const Y = y * ca - z * sa, Z = y * sa + z * ca, k = 1 / (1 - Z / 9);
    return [cx + X * R * k, cy - Y * R * k, Z];
  }
  const alzata = p => Math.atan2(p.y * Math.cos(TILT), Math.hypot(p.x, p.z)) * .7;
  const verso = a => ((a - ang + Math.PI) % TAU + TAU) % TAU - Math.PI;

  function accendi(i) {
    if (i === qui) return;
    qui = i;
    voci.forEach((v, k) => v.classList.toggle('acceso', k === i));
    cartiglio.textContent = voci[i].querySelector('p').textContent;
    lungo = cartiglio.offsetWidth; alto = cartiglio.offsetHeight;
  }
  function disegna() {
    if (conta++ % 6 === 0 || !gira) gl.uniform3fv(u.tinta, (getComputedStyle(sez).color.match(/[\d.]+/g) || [0, 0, 0]).slice(0, 3).map(v => v / 255));
    gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
    gl.uniform2f(u.giro, Math.cos(ang), Math.sin(ang)); gl.uniform2f(u.inclina, Math.cos(TILT), Math.sin(TILT)); gl.uniform2f(u.alza, Math.cos(alza), Math.sin(alza));
    gl.uniform2f(u.lato, W, H); gl.uniform2f(u.centro, cx, cy); gl.uniform1f(u.raggio, R); gl.uniform1f(u.dpr, dpr); gl.uniform3fv(u.scelta, scelta);
    gl.drawArrays(gl.POINTS, 0, quanti);
    if (stretto.matches || qui < 0) return;
    const [x, y] = proietta(terre[qui]), [ax, ay] = ancore[qui];
    filo.setAttribute('d', `M${ax + 18} ${ay}L${x} ${y}`);
    cartiglio.style.transform = `translate(${Math.min(x, W - lungo - 16)}px,${Math.min(y, H - alto - 16)}px)`;
  }
  function passo(ora) {
    if (!gira) return;
    const dt = Math.min(.05, (ora - prima) / 1000 || .016); prima = ora;
    if (scelto >= 0) ang += verso(terre[scelto].a) * (1 - Math.exp(-dt * 5));
    else if (presa === null) { ang += (.13 + spinta) * dt; spinta *= Math.exp(-dt * 2.5); }
    accendi(scelto >= 0 ? scelto : terre.reduce((m, t, i) => Math.abs(verso(t.a)) < Math.abs(verso(terre[m].a)) ? i : m, 0));
    const t = terre[qui], k = 1 - Math.exp(-dt * 4);
    alza += (alzata(t) - alza) * k; ['x', 'y', 'z'].forEach((c, i) => scelta[i] += (t[c] - scelta[i]) * (1 - Math.exp(-dt * 7)));
    disegna(); requestAnimationFrame(passo);
  }
  function subito(i) { const t = terre[i]; ang = t.a; alza = alzata(t); scelta.splice(0, 3, t.x, t.y, t.z); accendi(i); disegna(); }
  function scegli(i) { scelto = i; if (fermo.matches && i >= 0) subito(i); }

  // sul telefono il globo resta in alto e si volta verso il nome che si sta leggendo
  function leggi() {
    if (!stretto.matches) return;
    const riga = innerHeight * .68;
    let m = 0, d = 1e9;
    voci.forEach((v, i) => { const b = v.getBoundingClientRect(), q = Math.abs(b.top + b.height / 2 - riga); if (q < d) { d = q; m = i; } });
    if (m !== scelto) scegli(m);
  }

  function parti() {
    semina();

    const posto = gl.getAttribLocation(prog, 'p'); gl.enableVertexAttribArray(posto); gl.vertexAttribPointer(posto, 4, gl.FLOAT, false, 0, 0);
    sez.classList.add('vivo'); misura(); ang = terre[0].a; subito(0); leggi();
    new ResizeObserver(() => { misura(); if (!stretto.matches) scelto = -1; leggi(); disegna(); }).observe(sez);
    document.fonts.ready.then(() => { misura(); disegna(); });
    addEventListener('scroll', leggi, {passive: true});
    voci.forEach((v, i) => {
      v.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse' && !stretto.matches) scegli(i); });
      legami[i].addEventListener('focus', () => scegli(i));
    });
    const lascia = () => { if (!stretto.matches) scegli(-1); };
    sez.querySelector('.pianeta-nomi').addEventListener('pointerleave', lascia);
    sez.querySelector('.pianeta-nomi').addEventListener('focusout', lascia);
    tela.addEventListener('pointerdown', e => { if (e.button || stretto.matches) return; presa = e.clientX; spinta = 0; tela.setPointerCapture(e.pointerId); });
    tela.addEventListener('pointermove', e => {
      if (presa === null) return;
      const d = (e.clientX - presa) / R; presa = e.clientX; ang += d; spinta = Math.max(-3, Math.min(3, d * 40));
      if (fermo.matches) { accendi(terre.reduce((m, t, i) => Math.abs(verso(t.a)) < Math.abs(verso(terre[m].a)) ? i : m, 0)); const t = terre[qui]; scelta.splice(0, 3, t.x, t.y, t.z); disegna(); }
    });
    const molla = () => presa = null;
    tela.addEventListener('pointerup', molla); tela.addEventListener('pointercancel', molla);
    let vista = false;
    const regola = () => { const va = vista && !document.hidden && !fermo.matches; if (va && !gira) { gira = true; prima = performance.now(); requestAnimationFrame(passo); } else if (!va) gira = false; };
    new IntersectionObserver(v => { vista = v.at(-1).isIntersecting; regola(); }).observe(sez);
    document.addEventListener('visibilitychange', regola); fermo.addEventListener('change', regola);
  }
  // si semina solo quando ci si avvicina: chi si ferma ai libri non paga il pianeta
  const guardia = new IntersectionObserver(v => { if (v.some(x => x.isIntersecting)) { guardia.disconnect(); parti(); } }, {rootMargin: '900px'});
  guardia.observe(sez);
})();
