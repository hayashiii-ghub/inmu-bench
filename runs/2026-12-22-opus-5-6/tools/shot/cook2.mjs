// 料理人の各キーで、頭と腰の奥行きを体の軸に合わせて求める（画面での位置は変えない）
import fs from 'node:fs'; import vm from 'node:vm';
const R = '/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/', box = vm.createContext({ console }); box.window = box;
for (const f of ['three.min.js', 'take.js', 'dance.js', 'face.js', 'body.js', 'hall.js']) { let s = fs.readFileSync(R + f, 'utf8'); if (f === 'hall.js') s = s.replace('window.HALL = {', 'window.HALL = { px, camera, dolly, '); vm.runInContext(s, box); }
const { HALL, DANCE } = box, M = DANCE.math, D = Math.PI / 180, L = HALL.CAST.find(l => l.face === 5), w = L.w, inv = q => [-q[0], -q[1], -q[2], q[3]], face = (n, a, p) => a + Math.atan2(-p[0], HALL.dolly(n)[0] - p[2]) / D;
let s = {}; const out = [];
for (const [n, k] of L.keys) {
  s = { ...s, ...k }; const c = [...HALL.px(n, ...s.c)], qC = M.euler(face(n, s.b[0], c), s.b[1], s.b[2]), C = M.sub(c, M.qrot(qC, [0, .055, L.throat * w]));
  let best = [9]; for (let z = s.c[2] - .2; z < s.c[2] + .2; z += .005) { const e = [...HALL.px(n, s.e[0], s.e[1], z)], HC = M.sub(e, M.qrot(M.euler(face(n, s.h[0], e), s.h[1], s.h[2]), [0, 0, .092])), l = M.qrot(inv(qC), M.sub(HC, C)), g = Math.hypot(l[0], l[2] - .030); if (g < best[0]) best = [g, z, l]; }
  const p = [...HALL.px(n, s.p[0], s.p[1], C[2] - .01)], lean = [(C[0] - p[0]) * 100, (C[1] - p[1]) * 100];
  out.push({ n, e: +best[1].toFixed(3), p: +(C[2] - .01).toFixed(3) }); console.log(n, '頭(胸から見て cm)', best[2].map(v => (v * 100).toFixed(1)).join(), 'eの奥行き', s.e[2], '→', best[1].toFixed(3), '/ 腰の奥行き', s.p[2], '→', (C[2] - .01).toFixed(3), '胸は腰より 右', lean[0].toFixed(1), '上', lean[1].toFixed(1), 'cm');
}
fs.writeFileSync(new URL('cook2.json', import.meta.url), JSON.stringify(out));
