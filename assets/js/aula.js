// Formazione: quarantotto sedie. In apertura fanno una domanda, poi si dispongono come chiede ogni formato:
// file per lo speech, cerchi per il workshop, un cammino per i percorsi, gradoni per la docenza.
// La sedia rossa è la tua. Le sedie vicine al puntatore si voltano. Senza WebGL resta l'immagine ferma.
(() => {
  const sez = document.querySelector('.aula'), scena = sez && sez.querySelector('.aula-scena'), tela = sez && sez.querySelector('canvas');
  const gl = tela && tela.getContext('webgl', {alpha: true, antialias: true, premultipliedAlpha: true});
  if (!gl) { if (tela) tela.insertAdjacentHTML('beforebegin', sez.querySelector('noscript').textContent); return; }
  const fermo = matchMedia('(prefers-reduced-motion: reduce)').matches, detti = [...sez.querySelectorAll('.aula-dice')], N = 48, PI = Math.PI;
  const lim = x => Math.max(0, Math.min(1, x)), dolce = t => t * t * (3 - 2 * t), mix = (a, b, t) => a + (b - a) * t;

  // le disposizioni: x, z (verso chi guarda), altezza, angolo; la prima sedia è la rossa. Poi mezza larghezza, mezza profondità, altezza dell'occhio
  const verso = (x, z, cx, cz) => Math.atan2(cx - x, cz - z);
  function domanda() {
    const v = [[-.44, 6, 0, 0]];
    for (const r of [2.55, 3.45]) {
      const c = [], cx = 0, cz = -2.6; for (let a = -1.02 * PI; a <= .36 * PI; a += .02) c.push([cx + r * Math.cos(a), cz + r * Math.sin(a)]);
      const f = c[c.length - 1], x = r < 3 ? -.45 : .45, z1 = 3.3; for (let t = .02; t <= 1; t += .02) { const u = 1 - t, gx = x, gz = 1.1; c.push([u * u * f[0] + 2 * u * t * gx + t * t * x, u * u * f[1] + 2 * u * t * gz + t * t * z1]); }
      let L = [0]; for (let i = 1; i < c.length; i++) L.push(L[i - 1] + Math.hypot(c[i][0] - c[i - 1][0], c[i][1] - c[i - 1][1]));
      const n = r < 3 ? 20 : 24; for (let k = 0; k < n; k++) { const m = L[L.length - 1] * k / (n - 1); let i = L.findIndex(l => l >= m - 1e-6); v.push([...c[i], 0, 0]); }
    }
    v.push([.44, 6, 0, 0], [-.44, 5.1, 0, 0], [.44, 5.1, 0, 0]); return v;
  }
  function file() { const v = [[0, 5.2, 0, PI]]; for (let r = 0; r < 6; r++) for (let i = 0; i < 8; i++) if (v.length < N) { const x = (i - 3.5) * 1.12 + (i > 3 ? .5 : -.5), z = 2 - r * 1.3; v.push([x, z, 0, verso(x, z, 0, 9)]); } return v; }
  function cerchi() { const v = []; for (const [x, z] of [[0, 3.6], [-4.6, 3.4], [4.6, 3.4], [-2.4, 0], [2.4, 0], [-4.6, -3.4], [0, -3.4], [4.6, -3.4]]) for (let i = 0; i < 6; i++) { const a = PI / 2 + i * PI / 3, p = x + 1.25 * Math.cos(a), q = z + 1.25 * Math.sin(a); v.push([p, q, 0, verso(p, q, x, z)]); } return v; }
  function cammino() { const P = t => [6.6 * Math.sin(t * PI * 3) * (.62 + .38 * t), -5.4 + 11 * t], c = []; let l = 0; const L = [0]; for (let i = 0; i <= 900; i++) { c.push(P(i / 900)); if (i) L.push(l += Math.hypot(c[i][0] - c[i - 1][0], c[i][1] - c[i - 1][1])); } const v = []; for (let k = 0; k < N; k++) { const m = l * (1 - k / (N - 1)), i = Math.min(899, L.findIndex(x => x >= m - 1e-6)); v.push([...c[i], 0, verso(...c[i], ...c[i + 1])]); } return v; }
  function gradoni() { const v = [[0, 4.4, 0, PI]]; [[3.1, 8], [4.4, 11], [5.7, 13], [7, 15]].forEach(([r, n], k) => { for (let i = 0; i < n; i++) { const a = PI * (1.07 + .86 * i / (n - 1)), x = r * Math.cos(a), z = 4.2 + r * Math.sin(a) * 1.02; v.push([x, z, k * .62, verso(x, z, 0, 4.4)]); } }); return v; }
  const D = [[domanda(), 4.3, 6.6, 1.12, .1], [file(), 5.4, 5.6, .62, 0], [cerchi(), 7, 5, .8, 0], [cammino(), 6.9, 6, .8, 0], [gradoni(), 8.3, 4.6, .6, .8]];
  // ogni sedia va al posto libero più vicino, così gli spostamenti restano brevi
  for (let d = 1; d < D.length; d++) { const da = D[d - 1][0], a = D[d][0], liberi = a.slice(1), r = [a[0]]; for (let i = 1; i < N; i++) { let m = 0, b = 1e9; liberi.forEach((p, j) => { const q = (p[0] - da[i][0]) ** 2 + (p[1] - da[i][1]) ** 2; if (q < b) { b = q; m = j; } }); r.push(liberi.splice(m, 1)[0]); } D[d][0] = r; }

  const VS = `attribute vec3 p;attribute vec3 n;attribute float i;uniform vec4 s[${N}];uniform vec3 cam;uniform vec2 f,o;uniform mediump float ombra;varying float luce,rossa;
void main(){vec4 q=s[int(i+.5)];float g=q.w,c=cos(g),d=sin(g);vec3 v=vec3(p.x*c+p.z*d,p.y+q.y,-p.x*d+p.z*c),m=vec3(n.x*c+n.z*d,n.y,-n.x*d+n.z*c);
if(ombra>.5){v.x+=v.y*.42;v.z-=v.y*.3;v.y=.002;}v.x+=q.x;v.z+=q.z-cam.z;luce=n.y>.5?1.:.74+.2*m.z-.1*m.x;rossa=i<.5?1.:0.;
float a=sin(cam.x),b=cos(cam.x),h=v.y*b-v.z*a,z=cam.y-(v.y*a+v.z*b);gl_Position=vec4(v.x*f.x+o.x*z,h*f.y+o.y*z,z*1.02-2.,z);}`;
  const FS = `precision mediump float;uniform mediump float ombra;varying float luce,rossa;void main(){vec3 c=ombra>.5?vec3(.106,.63,.408):mix(vec3(1.,1.,.99),vec3(.9,.2,.18),rossa)*mix(vec3(.62,.78,.72),vec3(1.),luce);gl_FragColor=vec4(c,1.);}`;
  const prog = gl.createProgram();
  for (const [t, s] of [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, FS]]) { const h = gl.createShader(t); gl.shaderSource(h, s); gl.compileShader(h); if (!gl.getShaderParameter(h, gl.COMPILE_STATUS)) { console.warn(gl.getShaderInfoLog(h)); return; } gl.attachShader(prog, h); }
  gl.linkProgram(prog); if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) { console.warn(gl.getProgramInfoLog(prog)); return; } gl.useProgram(prog); const u = {}; ['s', 'cam', 'f', 'o', 'ombra'].forEach(n => u[n] = gl.getUniformLocation(prog, n));
  // una sedia: seduta, schienale, quattro gambe
  const v = [], box = (k, x0, x1, y0, y1, z0, z1) => { const P = [[x0, x1], [y0, y1], [z0, z1]]; for (let a = 0; a < 3; a++) for (const w of [0, 1]) { const b = (a + 1) % 3, c = (a + 2) % 3, n = [0, 0, 0]; n[a] = w ? 1 : -1; for (const [m, q] of w ? [[0, 0], [1, 0], [1, 1], [0, 0], [1, 1], [0, 1]] : [[0, 0], [1, 1], [1, 0], [0, 0], [0, 1], [1, 1]]) { const p = [0, 0, 0]; p[a] = P[a][w]; p[b] = P[b][m]; p[c] = P[c][q]; v.push(...p, ...n, k); } } };
  for (let k = 0; k < N; k++) { box(k, -.33, .33, .5, .58, -.32, .32); box(k, -.33, .33, .76, 1.2, -.36, -.29); for (const x of [-.31, .25]) { box(k, x, x + .06, 0, .5, .25, .31); box(k, x, x + .06, 0, 1.2, -.35, -.29); } }
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(v), gl.STATIC_DRAW);
  [['p', 3, 0], ['n', 3, 12], ['i', 1, 24]].forEach(([n, k, o]) => { const l = gl.getAttribLocation(prog, n); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, k, gl.FLOAT, false, 28, o); });
  gl.enable(gl.DEPTH_TEST); gl.enable(gl.CULL_FACE); gl.clearColor(0, 0, 0, 0); const quanti = v.length / 7, S = new Float32Array(N * 4), gira = new Float32Array(N);

  let W, H, area, nato = fermo ? 1 : 0, visto = true, va = false, prima = 0, mira = null, cam = {}; const CAM = 24;
  function misura() {
    W = scena.clientWidth; H = scena.clientHeight; const d = Math.min(devicePixelRatio || 1, 2), largo = W > 900;
    tela.width = W * d; tela.height = H * d; gl.viewport(0, 0, tela.width, tela.height);
    // dove stanno le sedie: accanto al titolo in apertura, poi sotto il nome del formato
    const sotto = Math.max(...detti.slice(1).map(e => largo ? e.firstElementChild.offsetTop + e.firstElementChild.offsetHeight : e.offsetTop + e.offsetHeight));
    area = fermo ? [largo ? [W * .5, W - 32, 40, detti[0].offsetHeight - 24] : [20, W - 20, detti[0].querySelector('p').offsetTop + detti[0].querySelector('p').offsetHeight + 24, detti[0].offsetHeight - 16]] : [largo ? [W * .47, W - 32, 40, H - 24] : [16, W - 16, detti[0].offsetTop + detti[0].offsetHeight, H - 16], largo ? [W * .33, W - 32, Math.min(sotto + 10, H * .3), H - 24] : [16, W - 16, sotto, H - 24]]; disegna(0);
  }
  function disegna(dt) {
    if (!W) return; const r = sez.getBoundingClientRect(), p = fermo ? 0 : lim((72 - r.top) / Math.max(1, r.height - H)), av = p * (D.length - 1), k = Math.min(D.length - 2, Math.floor(av)), t = lim((av - k - .2) / .6), A = D[k], B = D[k + 1], T = dolce(t), Q = area[0].map((a, i) => k ? area[1][i] : mix(a, (area[1] || area[0])[i], T)), R1 = k ? area[1] : area[0], R2 = area[1] || area[0];
    const el = mix(A[3], B[3], T), sc = (X, q) => Math.min((q[1] - q[0]) / 2 / (X[1] + .5), (q[3] - q[2]) / 2 / ((X[2] + .4) * Math.sin(X[3]) + (.7 + X[4]) * Math.cos(X[3]))), s = mix(sc(A, R1), sc(B, R2), T) * .96, f = s * CAM;
    cam = {el, f, ox: (Q[0] + Q[1]) / W - 1, oy: 1 - (Q[2] + Q[3]) / H, cz: mix(A === D[0] ? .3 : A === D[1] ? -.3 : 0, B === D[1] ? -.3 : B === D[4] ? .6 : 0, T)};
    for (let i = 0; i < N; i++) {
      const rit = (i * .61803) % 1, x = dolce(lim(t * 1.5 - rit * .5)), a = A[0][i], b = B[0][i], nasce = 1 - Math.pow(1 - lim(nato * 1.9 - rit * .9), 3);
      let g = a[3], dg = (b[3] - a[3]) % (2 * PI); if (dg > PI) dg -= 2 * PI; if (dg < -PI) dg += 2 * PI; g += dg * x;
      const X = mix(a[0], b[0], x), Z = mix(a[1], b[1], x), Y = mix(a[2], b[2], x) + Math.sin(x * PI) * (.5 + rit * 1.1) + (1 - nasce) * (9 + rit * 8);
      let voglia = 0; if (mira) { const m = Math.hypot(mira[0] - X, mira[1] - Z), forza = lim(1.25 - m / 4.2); let w = (verso(X, Z, mira[0], mira[1]) - g) % (2 * PI); if (w > PI) w -= 2 * PI; if (w < -PI) w += 2 * PI; voglia = m > .3 ? w * forza : 0; }
      gira[i] += (voglia - gira[i]) * Math.min(1, dt * 5); S.set([X, Y, Z, g + gira[i] + (1 - nasce) * 3], i * 4);
    }
    gl.uniform4fv(u.s, S); gl.uniform3f(u.cam, el, CAM, cam.cz); gl.uniform2f(u.f, f * 2 / W, f * 2 / H); gl.uniform2f(u.o, cam.ox, cam.oy); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.uniform1f(u.ombra, 1); gl.disable(gl.CULL_FACE); gl.depthMask(false); gl.drawArrays(gl.TRIANGLES, 0, quanti); gl.depthMask(true); gl.enable(gl.CULL_FACE); gl.uniform1f(u.ombra, 0); gl.drawArrays(gl.TRIANGLES, 0, quanti);
    if (!fermo) detti.forEach((e, i) => { const o = lim((.42 - Math.abs(av - i)) / .14); e.style.opacity = o; e.style.visibility = o ? 'visible' : 'hidden'; e.style.transform = `translateY(${(i - av) * 90}px)`; });
  }
  function passo(t) { if (!visto || document.hidden) { va = false; return; } const dt = Math.min(.05, (t - prima) / 1000 || 0); prima = t; nato = Math.min(1, nato + dt / 2.4); disegna(dt); requestAnimationFrame(passo); }
  const avvia = () => { if (fermo) return disegna(0); if (!va) { va = true; prima = performance.now(); requestAnimationFrame(passo); } };
  if (!fermo && matchMedia('(hover: hover)').matches) {
    // il punto del pavimento sotto il puntatore
    scena.addEventListener('pointermove', e => { const r = tela.getBoundingClientRect(), a = ((e.clientX - r.left) / W * 2 - 1 - cam.ox) * W / 2 / cam.f, b = (1 - (e.clientY - r.top) / H * 2 - cam.oy) * H / 2 / cam.f, z = -b * CAM / (Math.sin(cam.el) - b * Math.cos(cam.el)), d = CAM - z * Math.cos(cam.el); mira = [a * d, z + cam.cz]; });
    scena.addEventListener('pointerleave', () => { mira = null; });
  }
  new IntersectionObserver(e => { visto = e[0].isIntersecting; if (visto) avvia(); }).observe(sez); document.addEventListener('visibilitychange', avvia); addEventListener('resize', misura);
  if (!fermo) sez.classList.add('viva'); misura(); (document.fonts ? document.fonts.ready : Promise.resolve()).then(misura); avvia();
})();

// i temi: una lastra aperta alla volta
(() => {
  const T = [...document.querySelectorAll('.tema')]; if (!T.length) return;
  const apri = t => T.forEach(x => { x.classList.toggle('aperto', x === t); x.querySelector('button').setAttribute('aria-expanded', x === t); });
  T.forEach(t => { t.addEventListener('click', () => apri(t)); if (matchMedia('(hover: hover) and (min-width: 901px)').matches) t.addEventListener('pointerenter', () => apri(t)); t.querySelector('button').addEventListener('focus', e => { if (e.target.matches(':focus-visible')) apri(t); }); });
  document.querySelector('.temi').classList.add('attivi'); apri(T[0]);
})();
