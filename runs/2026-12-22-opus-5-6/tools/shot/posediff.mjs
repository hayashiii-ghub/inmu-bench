// 納品物と ver/ の骨格を全区間で比べ、1mm より大きく変わった拍の範囲と、1コマで急に動く所を出す
import fs from 'node:fs'; import vm from 'node:vm';
const load = d => { const c = vm.createContext({ console }); c.window = c; for (const f of ['three.min.js', 'take.js', 'dance.js']) vm.runInContext(fs.readFileSync(d + f, 'utf8'), c); return c.DANCE; };
const A = load('/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/'), B = load(new URL('../ver/', import.meta.url).pathname);
const pts = o => [o.P, o.C, o.N, o.HC, ...o.S, ...o.E, ...o.W, ...o.K, ...o.A].flat(), step = 133 / 60 / 60;
for (const linked of [false, true]) for (let i = 0; i < 5; i++) {
  const R = []; let prevA, prevB, jump = [0, 0, 0];
  for (let b = 4.05; b < 59.5; b += step) {
    const a = pts(A.pose(b, i, linked)), q = pts(B.pose(b, i, linked)), d = Math.max(...a.map((v, k) => Math.abs(v - q[k])));
    if (d > .001) { const l = R.at(-1); if (l && b - l[1] < step * 1.5) { l[1] = b; l[2] = Math.max(l[2], d); } else R.push([b, b, d]); }
    if (prevB && !B.SHOTS.some(s => Math.abs(s[0][0] - b) < step * 1.2)) { const vB = Math.max(...q.map((v, k) => Math.abs(v - prevB[k]))), vA = Math.max(...a.map((v, k) => Math.abs(v - prevA[k]))); if (vB > jump[0]) jump = [vB, vA, b]; }
    prevA = a; prevB = q;
  }
  console.log(linked ? '通し' : '動画', '人', i + 1, '変わった拍', R.map(r => `${r[0].toFixed(2)}–${r[1].toFixed(2)}(${(r[2] * 100).toFixed(0)}cm)`).join(' '), '| 1/60秒の最大の動き', (jump[0] * 100).toFixed(1) + 'cm', '前は同じ所で', (jump[1] * 100).toFixed(1) + 'cm', '拍', jump[2].toFixed(2));
}
