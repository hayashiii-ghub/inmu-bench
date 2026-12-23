// 料理人の腕の伸び具合と、肩まわりの断面（胸の座標, cm）
import fs from 'node:fs'; import vm from 'node:vm';
const R = '/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/', box = vm.createContext({ console }); box.window = box;
for (const f of ['three.min.js', 'take.js', 'dance.js', 'face.js', 'body.js', 'hall.js']) { let s = fs.readFileSync(R + f, 'utf8'); if (f === 'hall.js') s = s.replace('window.HALL = {', 'window.HALL = { px, camera, dolly, Robed, '); vm.runInContext(s, box); }
const { HALL, DANCE } = box, M = DANCE.math, L = HALL.CAST.find(l => l.face === 5), play = HALL.act(L.keys, true), d = (a, b) => Math.hypot(...M.sub(a, b)), inv = q => [-q[0], -q[1], -q[2], q[3]];
for (const n of [976, 981, 985, 1010, 1018, 1024]) { const o = HALL.figure(play(n), L); console.log(n, ['左', '右'].map((t, j) => `${t} 肩→手首 ${(d(o.S[j], o.W[j]) * 100).toFixed(1)} / 伸ばした長さ ${((d(o.S[j], o.E[j]) + d(o.E[j], o.W[j])) * 100).toFixed(1)}  手首z ${o.W[j][2].toFixed(2)} 肩z ${o.S[j][2].toFixed(2)}`).join(' | ')); }
const D = Math.PI / 180, proj = (n, P) => { const c = HALL.camera(n), t = c[4] * D, d = M.sub([...P], [c[0], c[1], c[2]]), y = d[1] * Math.cos(t) + d[2] * Math.sin(t), z = -d[1] * Math.sin(t) + d[2] * Math.cos(t); return [957 + d[0] / -z * 1725, 538 - y / -z * 1725].map(Math.round).join(); };
for (const n of [1010, 1018, 1024]) { const o = HALL.figure(play(n), L); console.log(n, ['左', '右'].map((t, j) => `${t} 肩 ${proj(n, o.S[j])} ひじ ${proj(n, o.E[j])} 手首 ${proj(n, o.W[j])}`).join(' | ')); }
const o = HALL.figure(play(1018), L), loc = p => M.qrot(inv(o.qC), M.sub(p, o.C)).map(v => (v * 100).toFixed(1)).join(); console.log('S', o.S.map(loc).join(' / '), 'E', o.E.map(loc).join(' / '), 'N', loc(o.N), 'HC', loc(o.HC));
