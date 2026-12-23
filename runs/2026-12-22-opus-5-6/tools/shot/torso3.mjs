// 上着の目印の画素から、上半身の向きと、頭に対するずれを解く
import { ctx, DANCE, FACE, THREE, BODY, Dancer, proj, beat } from './side.mjs';
const M = DANCE.math, { qmul, qrot, add, sub, mul } = M;
const FIX0 = { 506: [-1.4, -4.0, .4, -4, -5, -8], 513: [-1.5, .7, -1.0, -4, 6, 14], 520: [3.7, -2.8, -1.0, -17, -5, 7], 527: [1.8, -1.1, -.2, -9, 2, 2], 534: [3.3, -4.3, -.8, -12, -7, -2], 541: [-1.6, -1.2, 1.1, -8, -1, -3], 548: [-4.1, -2.0, -.1, -4, -5, -9] };
const V = {
  506: { nTip: [1000, 890] },
  513: { nTip: [640, 620], nNotch: [755, 680], nLap: [712, 718], nY0: [485, 895], nY2: [660, 965], bk: [510, 415] },
  520: { bk: [430, 985] },
  527: { nTip: [520, 690], nNotch: [645, 730], nLap: [597, 795], nY0: [455, 870], nY2: [605, 930], fY1: [1268, 780], fY2: [1380, 825], fY0: [1428, 752], bk: [425, 460] },
  534: { bk: [355, 985] },
  541: { nTip: [535, 685], nNotch: [660, 712], nLap: [617, 768], nY0: [495, 795], nY2: [637, 870], fY1: [1265, 825], fY2: [1370, 865], fY0: [1430, 790], bk: [433, 475] },
  548: { nTip: [565, 1045], nNotch: [690, 1060], bk: [465, 850] } };
const W = { nTip: .6, nNotch: .6, nLap: .6, bk: .5 };
const d = new Dancer(new THREE.Group(), 2, FACE.KEYS[0]);
const G = d.g, lap = Object.create(null), Piece = BODY.Piece, pc = new Piece(G, 'jacket'), w = d.me.w, find = p => pc.find([p[0] * w / 1.06, p[1]]);
const L = { Tip: [.1238, .0830], Notch: [.113, .0645], Lap: [.1415, .052], Y1: [.1425, .0355], Y2: [.171, .0188], Y0: [.2064, .0377] }; for (const k in L) L[k] = find(L[k]); console.log('格子の上の位置', JSON.stringify(Object.fromEntries(Object.entries(L).map(([k, v]) => [k, v.map(x => +x.toFixed(2))]))));
const K = [1, 1]; let O; const now = (u, r) => { const v = G.at.call({ s: G.s, rest: G.a }, 'jacket', u, r)[0], q = qrot(M.qinv(O.qC), sub(v, O.C)); return add(O.C, qrot(O.qC, [q[0] * K[0], q[1], q[2] * K[1]])); };
let S; ctx.HOOK = (s, me, i) => { if (i === 2) S = [s, me]; };
export const build = (n, x, arms) => { const b = beat(+n), o0 = DANCE.pose(b, 2, false), [s, me] = S, c = DANCE.camera(b), HC = o0.HC, qH = o0.qH; const t = { ...s, neck: [0, 0, 0], f: x[0], r: [0, 0, 0], c: [0, x[1], x[2]], nudge: undefined, ...(arms || {}) }, o = DANCE.rig(t, me), sh = sub(sub(HC, o.HC), [x[3], x[4], x[5]]); for (const k of ['P', 'C', 'N']) o[k] = add(o[k], sh); for (const k of ['S', 'E', 'W', 'J', 'K', 'A']) o[k] = o[k].map(v => add(v, sh)); o.HC = HC; o.qH = qH; O = o; d.shape(o, o); return { o, c }; };
const marks = (n, x) => { const { c } = build(n, x), g = {}; for (const k in V[n]) g[k] = k === 'bk' ? [[13, 11.45], [16, 11.0], [20, 10.5], [24, 10.2]].map(([u, r]) => proj(c, now(48 - u, r))).reduce((a, q) => q[0] < a[0] ? q : a) : (([u, r]) => proj(c, now(k[0] === 'n' ? 48 - u : u, r)))(L[k.slice(1)]); return g; };
const res = (n, x, p) => { const g = marks(n, x), r = []; for (const k in V[n]) { const q = W[k] || 1; r.push(q * (g[k][0] - V[n][k][0]), q * (g[k][1] - V[n][k][1])); } r.push((x[0] - p[0]) * .8, (x[1] - p[1]) * 1.5, (x[2] - p[2]) * 2, (x[3] - p[3]) * 600, (x[4] - p[4]) * 100, (x[5] - p[5]) * 3000); return r; };
const solve = (A, b) => { const n = b.length, m = A.map((r, i) => [...r, b[i]]); for (let i = 0; i < n; i++) { let p = i; for (let j = i + 1; j < n; j++) if (Math.abs(m[j][i]) > Math.abs(m[p][i])) p = j; [m[i], m[p]] = [m[p], m[i]]; for (let j = i + 1; j < n; j++) { const f = m[j][i] / m[i][i]; for (let k = i; k <= n; k++) m[j][k] -= f * m[i][k]; } } const x = Array(n).fill(0); for (let i = n - 1; i >= 0; i--) x[i] = (m[i][n] - m[i].reduce((s, v, k) => k > i && k < n ? s + v * x[k] : s, 0)) / m[i][i]; return x; };
const cost = r => r.reduce((s, v) => s + v * v, 0), P0 = { 506: 75, 513: 60, 520: 45, 527: 30, 534: 30, 541: 28, 548: 30 }; 
const NS = ['513', '527', '541', '548'], S0 = [+(process.env.N0 || 0), 0, .32, .26, .17, .15], PR = { 513: [38, 0, 0, 0, 0, 0], 527: [38, -2, 0, 0, 0, 0], 541: [38, -4, 0, 0, 0, 0], 548: [34, -4, 0, 0, 0, 0] }; let x = [...S0, ...NS.flatMap(n => PR[n])];
const all = x => { ctx.KK = x.slice(0, 6); const r = []; NS.forEach((n, i) => { const y = x.slice(6 + i * 6, 12 + i * 6), g = marks(n, y), p = PR[n]; for (const k in V[n]) { const q = W[k] || 1; r.push(q * (g[k][0] - V[n][k][0]), q * (g[k][1] - V[n][k][1])); } r.push((y[0] - p[0]) * .4, (y[1] - p[1]) * 1.2, (y[2] - p[2]) * 1.5, (y[3] - p[3]) * 500, (y[4] - p[4]) * 100, (y[5] - p[5]) * 1800); }); S0.forEach((v, i) => r.push((x[i] - v) * (i < 2 ? 1e5 : 400))); return r; };
const st = i => i < 6 ? .002 : (i % 6) < 3 ? .05 : 2e-4; let lam = 1e-2; for (const k of ['nTip', 'nNotch', 'nLap']) W[k] = .8;
for (let it = 0; it < 60; it++) { const r = all(x), J = x.map((_, i) => { const y = [...x]; y[i] += st(i); return all(y).map((v, k) => (v - r[k]) / st(i)); }), H = J.map((a, i) => J.map((b, j) => a.reduce((s, v, k) => s + v * b[k], 0) * (i === j ? 1 + lam : 1))), g = J.map(a => -a.reduce((s, v, k) => s + v * r[k], 0)), dd = solve(H, g), y = x.map((v, i) => v + dd[i]); if (cost(all(y)) < cost(r)) { x = y; lam *= .5; } else lam = Math.min(1e5, lam * 4); }
console.log('残り', cost(all(x)).toFixed(0), '狭め 下/肩', x.slice(0, 2).map(v => v.toFixed(3)).join(), 'すべり 胸,肩,えり下,えり', x.slice(2, 6).map(v => v.toFixed(3)).join());
NS.forEach((n, i) => { const y = x.slice(6 + i * 6, 12 + i * 6), g = marks(n, y); console.log(n, '向き 前傾 かしげ', y.slice(0, 3).map(v => v.toFixed(1)).join(), '首mm', y.slice(3).map(v => (v * 1000).toFixed(0)).join(), '|', Object.keys(V[n]).map(k => `${k} ${(g[k][0] - V[n][k][0]).toFixed(0)},${(g[k][1] - V[n][k][1]).toFixed(0)}`).join('  ')); });
