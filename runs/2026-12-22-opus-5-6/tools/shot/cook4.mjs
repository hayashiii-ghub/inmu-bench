// 手首の奥行きとひじの張る向きを総当たりし、ひじが動画の位置に来る組を探す
import fs from 'node:fs'; import vm from 'node:vm';
const R = '/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/', box = vm.createContext({ console }); box.window = box;
for (const f of ['three.min.js', 'take.js', 'dance.js', 'face.js', 'body.js', 'hall.js']) { let s = fs.readFileSync(R + f, 'utf8'); if (f === 'hall.js') s = s.replace('window.HALL = {', 'window.HALL = { px, camera, dolly, '); vm.runInContext(s, box); }
const { HALL, DANCE } = box, M = DANCE.math, L = HALL.CAST.find(l => l.face === 5), play = HALL.act(L.keys, true), D = Math.PI / 180;
const proj = (n, P) => { const c = HALL.camera(n), t = c[4] * D, d = M.sub([...P], [c[0], c[1], c[2]]), y = d[1] * Math.cos(t) + d[2] * Math.sin(t), z = -d[1] * Math.sin(t) + d[2] * Math.cos(t); return [957 + d[0] / -z * 1725, 538 - y / -z * 1725]; };
// [コマ, 手首u, 手首v, ひじの目標u, v]
for (const [n, u, v, eu, ev] of [[1008, 1520, 764, 1575, 610], [1016, 1580, 782, 1650, 615], [1018, 1592, 786, 1672, 615], [1024, 1664, 798, 1732, 620], [1027, 1692, 802, 1750, 622]]) {
  const out = []; for (const z of [.60, .66, .72, .78]) for (let a = -90; a <= 90; a += 6) for (let b = -60; b <= 60; b += 6) { const s = { ...play(n) }; s.l = [...HALL.px(n, u, v, z)]; s.lp = [Math.sin(a * D) * Math.cos(b * D), Math.sin(b * D), Math.cos(a * D) * Math.cos(b * D)]; const o = HALL.figure(s, L), e = proj(n, o.E[0]); out.push([Math.hypot(e[0] - eu, e[1] - ev), z, s.lp.map(t => +t.toFixed(2)).join(), e.map(Math.round).join(), o.E[0][2].toFixed(2)]); }
  for (const z of [.60, .66, .72, .78]) { const b = out.filter(q => q[1] === z).sort((p, q) => p[0] - q[0])[0]; console.log(n, 'z', z, 'ずれpx', b[0].toFixed(0), 'lp', b[2], 'ひじ', b[3], 'ひじz', b[4]); }
}
