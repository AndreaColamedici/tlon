/* La figura umana della folla: uno scheletro, un volume morbido intorno alle ossa, tre pose
   (in piedi, in ginocchio, prostrata). La geometria si calcola qui, all'apertura della pagina. */
window.FIGURA = (() => {
  const mirror = o => { const r = {}; for (const k in o) if (k[0] === '_') { r['L' + k] = o[k]; r['R' + k] = [-o[k][0], o[k][1], o[k][2]]; } else r[k] = o[k]; return r; };
  const POSE = [
    { pel: [0, .525, 0], che: [0, .735, .004], nek: [0, .825, 0], hed: [0, .915, .012], _hip: [.048, .50, 0], _kne: [.055, .272, .008], _ank: [.056, .042, -.008], _toe: [.066, .02, .075], _sho: [.108, .785, -.004], _elb: [.142, .625, -.012], _han: [.138, .47, .028] },
    { pel: [0, .30, -.01], che: [0, .49, .055], nek: [0, .565, .10], hed: [0, .638, .155], _hip: [.05, .275, 0], _kne: [.066, .05, .03], _ank: [.056, .04, -.20], _toe: [.054, .022, -.29], _sho: [.106, .53, .07], _elb: [.142, .375, .075], _han: [.10, .26, .165] },
    { pel: [0, .165, -.125], che: [0, .262, .065], nek: [0, .255, .158], hed: [0, .185, .232], _hip: [.052, .15, -.10], _kne: [.078, .052, .105], _ank: [.056, .04, -.12], _toe: [.052, .022, -.21], _sho: [.108, .235, .125], _elb: [.15, .115, .185], _han: [.095, .024, .305] }
  ].map(mirror);
  const OSSA = [['pel', 'che', .074, .088], ['che', 'nek', .066, .034], ['nek', 'hed', .032, .05], ['hed', 'hed', .066, .066]];
  for (const s of 'LR') OSSA.push([s + '_hip', s + '_kne', .058, .04], [s + '_kne', s + '_ank', .041, .026], [s + '_ank', s + '_toe', .027, .018], ['che', s + '_sho', .06, .043], [s + '_sho', s + '_elb', .040, .030], [s + '_elb', s + '_han', .030, .020], [s + '_han', s + '_han', .025, .025]);
  const N = OSSA.length, K = .02, dd = new Float64Array(N);
  const prep = q => OSSA.map(([a, b, r, s]) => { const A = q[a], B = q[b], v = [B[0] - A[0], B[1] - A[1], B[2] - A[2]]; return { A, v, L: v[0] ** 2 + v[1] ** 2 + v[2] ** 2, r, s }; });
  const dist = (P, x, y, z) => { let m = 9; for (let i = 0; i < N; i++) { const o = P[i], X = x - o.A[0], Y = y - o.A[1], Z = z - o.A[2]; let t = o.L < 1e-9 ? 0 : (X * o.v[0] + Y * o.v[1] + Z * o.v[2]) / o.L; t = t < 0 ? 0 : t > 1 ? 1 : t; const d = Math.hypot(X - t * o.v[0], Y - t * o.v[1], Z - t * o.v[2]) - (o.r + (o.s - o.r) * t); dd[i] = d; if (d < m) m = d; } return m; };
  const sdf = (P, x, y, z) => { const m = dist(P, x, y, z); let s = 0; for (let i = 0; i < N; i++) { const e = (dd[i] - m) / K; if (e < 12) s += Math.exp(-e); } return Math.max(m - K * Math.log(s) + K * .25, .004 - y); };
  const g3 = [0, 0, 0], grad = (P, x, y, z) => { const e = .002; g3[0] = sdf(P, x + e, y, z) - sdf(P, x - e, y, z); g3[1] = sdf(P, x, y + e, z) - sdf(P, x, y - e, z); g3[2] = sdf(P, x, y, z + e) - sdf(P, x, y, z - e); const l = Math.hypot(...g3) || 1; g3[0] /= l; g3[1] /= l; g3[2] /= l; return g3; };
  /* superficie della prima posa: una cella attraversata, un vertice */
  const h = .0225, x0 = -.23625, y0 = -.034, z0 = -.13, nx = 22, ny = 48, nz = 14, P0 = prep(POSE[0]);
  const F = new Float32Array(nx * ny * nz), id = (i, j, k) => i + nx * (j + ny * k);
  for (let k = 0; k < nz; k++) for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) F[id(i, j, k)] = sdf(P0, x0 + i * h, y0 + j * h, z0 + k * h);
  const cell = new Int32Array(F.length).fill(-1), V = [], T = [];
  for (let k = 0; k < nz - 1; k++) for (let j = 0; j < ny - 1; j++) for (let i = 0; i < nx - 1; i++) {
    let c = 0, X = 0, Y = 0, Z = 0;
    const e = (a, b, d, p, q, r) => { const u = F[id(i + a, j + b, k + d)], v = F[id(i + p, j + q, k + r)]; if ((u < 0) !== (v < 0)) { const t = u / (u - v); c++; X += a + (p - a) * t; Y += b + (q - b) * t; Z += d + (r - d) * t; } };
    for (const a of [0, 1]) for (const b of [0, 1]) { e(0, a, b, 1, a, b); e(a, 0, b, a, 1, b); e(a, b, 0, a, b, 1); }
    if (c) { cell[id(i, j, k)] = V.length / 3; V.push(x0 + (i + X / c) * h, y0 + (j + Y / c) * h, z0 + (k + Z / c) * h); }
  }
  const quad = (a, b, c, d, f) => { if (f) T.push(a, b, c, a, c, d); else T.push(a, c, b, a, d, c); };
  for (let k = 1; k < nz - 1; k++) for (let j = 1; j < ny - 1; j++) for (let i = 1; i < nx - 1; i++) {
    const s = F[id(i, j, k)] < 0, C = (a, b, c) => cell[id(i - a, j - b, k - c)];
    if (s !== F[id(i + 1, j, k)] < 0) quad(C(0, 1, 1), C(0, 0, 1), C(0, 0, 0), C(0, 1, 0), s);
    if (s !== F[id(i, j + 1, k)] < 0) quad(C(1, 0, 1), C(1, 0, 0), C(0, 0, 0), C(0, 0, 1), s);
    if (s !== F[id(i, j, k + 1)] < 0) quad(C(1, 1, 0), C(0, 1, 0), C(0, 0, 0), C(1, 0, 0), s);
  }
  const n = V.length / 3, near = Array.from({ length: n }, () => new Set());
  for (let i = 0; i < T.length; i += 3) for (const [a, b] of [[0, 1], [1, 2], [2, 0]]) { near[T[i + a]].add(T[i + b]); near[T[i + b]].add(T[i + a]); }
  const vic = near.map(s => [...s]);
  const settle = (v, P, times) => { for (let t = 0; t < times; t++) { const o = v.slice(); for (let i = 0; i < n; i++) { const L = vic[i], c = L.length || 1; for (let a = 0; a < 3; a++) { let s = 0; for (const j of L) s += o[j * 3 + a]; v[i * 3 + a] += .32 * (s / c - o[i * 3 + a]); } const x = v[i * 3], y = v[i * 3 + 1], z = v[i * 3 + 2], d = Math.max(-.02, Math.min(.02, sdf(P, x, y, z))), g = grad(P, x, y, z); v[i * 3] -= d * g[0]; v[i * 3 + 1] -= d * g[1]; v[i * 3 + 2] -= d * g[2]; } } return v; };
  const base = settle(Float64Array.from(V), P0, 3);
  /* ogni vertice segue le ossa più vicine */
  const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], unit = a => { const l = Math.hypot(...a) || 1; return a.map(q => q / l); };
  const frame = (a, b, f) => { const d = b.map((q, i) => q - a[i]), y = Math.hypot(...d) > 1e-6 ? unit(d) : [0, 1, 0], x = unit(cross(y, f)); return [x, y, cross(x, y)]; };
  const fr = (p, a, b) => { if (a === b) return frame(p[a === 'hed' ? 'nek' : a[0] + '_elb'], p[a], [1, 0, 0]); const d = p[b].map((q, i) => q - p[a][i]); return frame(p[a], p[b], Math.abs(d[0]) < .9 * Math.hypot(...d) ? [1, 0, 0] : [0, 1, 0]); };
  const W = new Float64Array(n * N);
  for (let i = 0; i < n; i++) { const m = dist(P0, base[i * 3], base[i * 3 + 1], base[i * 3 + 2]); let s = 0; for (let b = 0; b < N; b++) { let w = Math.exp(-(dd[b] - m) / .012); const q = OSSA[b][0][0] + OSSA[b][1][0]; if (q.includes('L') && base[i * 3] < -.012) w = 0; if (q.includes('R') && base[i * 3] > .012) w = 0; W[i * N + b] = w; s += w; } for (let b = 0; b < N; b++) W[i * N + b] /= s; }
  const posa = q => { const P = prep(q), R = OSSA.map(([a, b]) => ({ A: fr(POSE[0], a, b), B: fr(q, a, b), o: POSE[0][a], t: q[a] })), v = new Float64Array(n * 3); for (let i = 0; i < n; i++) for (let b = 0; b < N; b++) { const w = W[i * N + b]; if (w < 1e-4) continue; const r = R[b], d = [0, 1, 2].map(a => base[i * 3 + a] - r.o[a]), l = r.A.map(c => c[0] * d[0] + c[1] * d[1] + c[2] * d[2]); for (let a = 0; a < 3; a++) v[i * 3 + a] += w * (r.B[0][a] * l[0] + r.B[1][a] * l[1] + r.B[2][a] * l[2] + r.t[a]); } return settle(v, P, 14); };
  const p = [base, posa(POSE[1]), posa(POSE[2])];
  const normali = v => { const o = new Float32Array(n * 3); for (let i = 0; i < T.length; i += 3) { const [a, b, c] = [T[i] * 3, T[i + 1] * 3, T[i + 2] * 3], u = cross([v[b] - v[a], v[b + 1] - v[a + 1], v[b + 2] - v[a + 2]], [v[c] - v[a], v[c + 1] - v[a + 1], v[c + 2] - v[a + 2]]); for (const q of [a, b, c]) for (let k = 0; k < 3; k++) o[q + k] += u[k]; } for (let i = 0; i < n; i++) { const l = Math.hypot(o[i * 3], o[i * 3 + 1], o[i * 3 + 2]) || 1; for (let k = 0; k < 3; k++) o[i * 3 + k] /= l; } return o; };
  let N3 = p.map(normali), seg = 0;
  for (let i = 0; i < n; i++) { const g = grad(P0, base[i * 3], base[i * 3 + 1], base[i * 3 + 2]); seg += g[0] * N3[0][i * 3] + g[1] * N3[0][i * 3 + 1] + g[2] * N3[0][i * 3 + 2]; }
  if (seg < 0) { for (let i = 0; i < T.length; i += 3) [T[i + 1], T[i + 2]] = [T[i + 2], T[i + 1]]; N3 = N3.map(a => a.map(q => -q)); }
  return { i: new Uint16Array(T), p: p.map(a => Float32Array.from(a)), n: N3 };
})();
