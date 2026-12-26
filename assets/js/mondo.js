// L'apertura: un pianeta di fotografie e libri. I pezzi arrivano sparsi e fanno un mondo; si gira con la mano,
// ogni pezzo porta alla sua pagina, scorrendo ci si entra. Dati: tools/genera-mondo.py. Senza WebGL resta l'immagine ferma.
(() => {
  const sez = document.querySelector('.cielo'), scena = sez && sez.querySelector('.cielo-scena'), tela = sez && sez.querySelector('canvas');
  const gl = tela && tela.getContext('webgl', {alpha: true, antialias: true, premultipliedAlpha: true});
  if (!gl) { tela.insertAdjacentHTML('beforebegin', sez.querySelector('noscript').textContent); return; }
  const fermo = matchMedia('(prefers-reduced-motion: reduce)').matches, lingua = +sez.dataset.lingua, voce = sez.querySelector('.cielo-voce');
  const lim = x => Math.max(0, Math.min(1, x)), dolce = t => t * t * (3 - 2 * t), mix = (a, b, t) => a + (b - a) * t;
  const VS = `attribute vec3 p,c;attribute vec3 t;attribute vec2 s;uniform mat3 rot;uniform float monta,D,tocca,alza;uniform vec2 f,o;varying vec2 uv;varying vec2 us;varying float z,k;
void main(){k=clamp(monta*1.7-s.x*.7,0.,1.);k=1.-pow(1.-k,3.);vec3 q=c*(1.+(1.-k)*(1.2+2.6*s.x))+(p-c)*mix(.35,1.,k);if(abs(s.y-tocca)<.5)q+=c*.075*alza;
float g=(1.-k)*(s.x-.5)*3.;q=vec3(q.x*cos(g)-q.z*sin(g),q.y-(1.-k)*(.9+fract(s.x*7.)*1.4),q.x*sin(g)+q.z*cos(g));vec3 w=rot*q;z=D-w.z;uv=t.xy;us=vec2(t.z,0.);gl_Position=vec4(w.x*f.x+o.x*z,w.y*f.y+o.y*z,z*.5,z);}`;
  const FS = `precision mediump float;uniform sampler2D foto;uniform vec3 campo;uniform float dietro,dentro,soglia;varying vec2 uv,us;varying float z,k;
void main(){vec2 u=uv;if(dietro>.5)u.x=us.x-u.x;vec3 c=texture2D(foto,u).rgb;float m=dietro*.6*(1.-dentro);vec3 n=c*(1.-m)+campo*m;float a=smoothstep(.1,.42,z)*smoothstep(0.,.25,k)*mix(1.,smoothstep(.9,1.,k),step(soglia,gl_FragCoord.y));gl_FragColor=vec4(n*a,a);}`;
  const prog = gl.createProgram();
  for (const [t, s] of [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, FS]]) { const h = gl.createShader(t); gl.shaderSource(h, s); gl.compileShader(h); if (!gl.getShaderParameter(h, gl.COMPILE_STATUS)) { console.warn(gl.getShaderInfoLog(h)); return; } gl.attachShader(prog, h); }
  gl.linkProgram(prog); gl.useProgram(prog);
  const U = n => gl.getUniformLocation(prog, n), u = {}; ['rot', 'monta', 'D', 'tocca', 'alza', 'f', 'o', 'campo', 'dietro', 'dentro', 'soglia'].forEach(n => u[n] = U(n));
  gl.uniform3f(u.campo, ...getComputedStyle(sez).backgroundColor.match(/[\d.]+/g).slice(0, 3).map(v => v / 255));
  let T = [], quanti = 0, W, H, R, D, F, ox, oy, a = fermo ? 5.3 : 4.9, va = .055, tilt = .36, mx = 0, my = 0, tx = 0, ty = 0, nato = .45, visto = true, gira = false, prima = 0, presa = null, tocca = -1, alza = 0, rot = [];

  function sfera(lon, lat) { return [Math.cos(lat) * Math.sin(lon), Math.sin(lat), Math.cos(lat) * Math.cos(lon)]; }
  function semina(dati) {
    T = dati; const v = [], ix = [], NX = 8, NY = 5;
    dati.forEach(([lon, lat, la, al, u0, v0, u1, v1], n) => {
      const c = sfera(lon, lat), s = (n * .61803) % 1, b = v.length / 11;
      for (let j = 0; j <= NY; j++) for (let i = 0; i <= NX; i++) {
        // la larghezza segue il parallelo di ogni punto, così la foto non si stringe verso il polo
        const y = lat + al * (j / NY - .5), p = sfera(lon + la * (i / NX - .5) * Math.cos(lat) / mix(Math.cos(lat), Math.cos(y), .85), y);
        v.push(...p, ...c, mix(u0, u1, i / NX), mix(v1, v0, j / NY), u0 + u1, s, n);
      }
      for (let j = 0; j < NY; j++) for (let i = 0; i < NX; i++) { const q = b + j * (NX + 1) + i; ix.push(q, q + 1, q + NX + 2, q, q + NX + 2, q + NX + 1); }
    });
    quanti = ix.length;
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(v), gl.STATIC_DRAW);
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint16Array(ix), gl.STATIC_DRAW);
    [['p', 3, 0], ['c', 3, 12], ['t', 3, 24], ['s', 2, 36]].forEach(([n, k, o]) => { const l = gl.getAttribLocation(prog, n); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, k, gl.FLOAT, false, 44, o); });
    gl.enable(gl.CULL_FACE); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
  }
  function misura() {
    W = scena.clientWidth; H = scena.clientHeight; const d = Math.min(devicePixelRatio || 1, 2), testo = sez.querySelector('.cielo-testo').offsetHeight;
    tela.width = W * d; tela.height = H * d; gl.viewport(0, 0, tela.width, tela.height);
    // il pianeta sorge sotto il titolo e occupa tutto il resto
    const largo = W > 800; R = largo ? Math.max(W * .4, (H - testo) * .95) : Math.max(W * .82, (H - testo) * .62); cima = largo ? testo - R * .02 : testo + 6; cx = largo ? W * .6 : W * .5;
    // la frase accanto al pianeta: se il bordo la toccherebbe, il pianeta si sposta a destra
    const dice = sez.querySelector('.cielo-dice');
    if (W > 1180) { const giu = Math.min(R, dice.offsetTop + dice.offsetHeight - cima + 24); cx = Math.max(cx, Math.min(W * .7, dice.offsetLeft + dice.offsetWidth + 28 + Math.sqrt(R * R - (R - giu) * (R - giu)))); }
    disegna();
  }
  let cima = 0, cx = 0;
  function disegna() {
    if (!quanti || !W) return;
    const r = sez.getBoundingClientRect(), p = fermo ? 0 : lim(-r.top / Math.max(1, r.height - scena.offsetHeight - 72));
    const e = Math.pow(p, 1.25); D = mix(3.2, .08, e); const D0 = 3.2, f0 = R * Math.sqrt(D0 * D0 - 1), f = mix(f0, Math.max(W, H) * .62, dolce(lim(p * 1.1))); F = f;
    const k = dolce(lim(p / .42)); ox = mix(cx / W * 2 - 1, 0, k); oy = mix(1 - (cima + R) / H * 2, 0, k);
    const X = mix(tilt + my * .1, 0, k), Y = a + mx * .16, cX = Math.cos(X), sX = Math.sin(X), cY = Math.cos(Y), sY = Math.sin(Y);
    rot = [cY, sX * sY, -cX * sY, 0, cX, sX, sY, -sX * cY, cX * cY];
    gl.uniformMatrix3fv(u.rot, false, rot); gl.uniform1f(u.monta, fermo ? 1 : nato); gl.uniform1f(u.D, D); gl.uniform1f(u.tocca, tocca); gl.uniform1f(u.alza, alza);
    gl.uniform2f(u.f, f * 2 / W, f * 2 / H); gl.uniform2f(u.o, ox, oy); gl.uniform1f(u.dentro, lim((1.5 - D) / .6)); gl.uniform1f(u.soglia, (1 - cima / H) * tela.height);
    gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
    gl.uniform1f(u.dietro, 1); gl.cullFace(gl.FRONT); gl.drawElements(gl.TRIANGLES, quanti, gl.UNSIGNED_SHORT, 0);
    gl.uniform1f(u.dietro, 0); gl.cullFace(gl.BACK); gl.drawElements(gl.TRIANGLES, quanti, gl.UNSIGNED_SHORT, 0);
    sez.style.setProperty('--via', lim(p / .16)); sez.classList.toggle('entrato', p > .12);
  }
  function passo(t) {
    if (!visto || document.hidden) { gira = false; return; }
    const dt = Math.min(.05, (t - prima) / 1000 || 0); prima = t;
    nato = Math.min(1, nato + dt / 1.3); if (!presa) { a += va * dt; va += ((tocca >= 0 ? .008 : .055) - va) * Math.min(1, dt * 1.6); }
    mx += (tx - mx) * .06; my += (ty - my) * .06; alza += ((tocca >= 0 ? 1 : 0) - alza) * .16; disegna(); requestAnimationFrame(passo);
  }
  const avvia = () => { if (fermo) return disegna(); if (!gira && quanti) { gira = true; prima = performance.now(); requestAnimationFrame(passo); } };

  // quale pezzo sta sotto il punto: raggio, sfera, latitudine e longitudine
  function sotto(x, y) {
    const r = tela.getBoundingClientRect(), dx = ((x - r.left) / W * 2 - 1 - ox) * W / 2 / F, dy = (1 - (y - r.top) / H * 2 - oy) * H / 2 / F, A = dx * dx + dy * dy + 1, d2 = D * D - A * (D * D - 1);
    if (d2 < 0 || D < 1.1) return -1;
    const s = (D - Math.sqrt(d2)) / A, w = [dx * s, dy * s, D - s], q = [0, 1, 2].map(i => rot[i * 3] * w[0] + rot[i * 3 + 1] * w[1] + rot[i * 3 + 2] * w[2]);
    const lat = Math.asin(Math.max(-1, Math.min(1, q[1]))), lon = Math.atan2(q[0], q[2]);
    return T.findIndex(k => { let g = (lon - k[0]) % (Math.PI * 2); if (g > Math.PI) g -= Math.PI * 2; if (g < -Math.PI) g += Math.PI * 2; return Math.abs(g) < k[2] / 2 && Math.abs(lat - k[1]) < k[3] / 2; });
  }
  function dici(n, x, y) {
    tocca = n; scena.style.cursor = n < 0 ? 'grab' : 'pointer'; voce.hidden = n < 0; if (n < 0) return;
    voce.firstElementChild.textContent = T[n][8][lingua]; voce.lastElementChild.textContent = T[n][9][lingua]; voce.href = T[n][10][lingua];
    const r = scena.getBoundingClientRect(), w = voce.offsetWidth, h = voce.offsetHeight; voce.style.transform = `translate(${Math.max(12, Math.min(W - w - 12, x - r.left + 18))}px,${Math.max(8, Math.min(H - h - 12, y - r.top + 20))}px)`;
  }
  tela.addEventListener('pointerdown', e => { presa = {x: e.clientX, x0: e.clientX, y0: e.clientY, a}; tela.setPointerCapture(e.pointerId); });
  tela.addEventListener('pointermove', e => {
    if (e.pointerType === 'mouse') { tx = e.clientX / innerWidth * 2 - 1; ty = e.clientY / innerHeight * 2 - 1; }
    if (presa) { const d = (e.clientX - presa.x) / R; presa.x = e.clientX; a += d; va = Math.max(-2, Math.min(2, d * 40)); if (Math.abs(e.clientX - presa.x0) > 6) dici(-1); if (fermo) disegna(); }
    else if (e.pointerType === 'mouse') { dici(sotto(e.clientX, e.clientY), e.clientX, e.clientY); if (fermo) { alza = 1; disegna(); } }
  });
  tela.addEventListener('pointerup', e => {
    const q = presa; presa = null; if (!q || Math.hypot(e.clientX - q.x0, e.clientY - q.y0) > 6) return;
    const n = sotto(e.clientX, e.clientY); if (n < 0) return dici(-1);
    if (e.pointerType === 'mouse') location.href = T[n][10][lingua]; else { dici(n, e.clientX, e.clientY); avvia(); }
  });
  tela.addEventListener('pointercancel', () => { presa = null; }); tela.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse' && e.relatedTarget !== voce) dici(-1); });
  addEventListener('scroll', () => { if (tocca >= 0) dici(-1); }, {passive: true});
  new IntersectionObserver(v => { visto = v[0].isIntersecting; if (visto) avvia(); }).observe(sez);
  document.addEventListener('visibilitychange', avvia); addEventListener('resize', misura);

  // prima il foglio piccolo, così il mondo appare subito; quello grande lo sostituisce appena è pronto
  const grande = gl.getParameter(gl.MAX_TEXTURE_SIZE) >= 4096 && innerWidth * Math.min(devicePixelRatio, 2) > 1000 ? 4096 : 2048;
  const prendi = lato => { const f = new Image(); f.src = '/assets/images/home/mondo-' + lato + '.webp'; return f.decode().then(() => f); };
  const stendi = f => { gl.bindTexture(gl.TEXTURE_2D, gl.createTexture()); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, f); for (const [k, v] of [[gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR]]) gl.texParameteri(gl.TEXTURE_2D, k, v); };
  if (document.fonts) document.fonts.ready.then(() => quanti && misura());
  Promise.all([fetch('/assets/data/mondo.json').then(r => r.json()), prendi(1280)]).then(([dati, piccolo]) => {
    stendi(piccolo); semina(dati); sez.classList.add('vivo'); if (fermo) nato = 1; misura(); avvia();
    prendi(grande).then(f => { stendi(f); disegna(); }).catch(() => {});
  }).catch(e => console.warn(e));
})();
