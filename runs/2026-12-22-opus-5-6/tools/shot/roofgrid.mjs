// 頭皮の [角度(度), 高さ(m)] の格子が、描画の画面のどの画素に来るか: node roofgrid.mjs 人(0-4) コマ… → JSON
import { DANCE, BODY, M, beat, proj, headAt } from './side.mjs';
const D = Math.PI / 180, [who, ...fr] = process.argv.slice(2).map(Number), SC = BODY.scalp, out = {};
for (const n of fr) {
  const b = beat(n) + .001, o = DANCE.pose(b, who, false), c = DANCE.camera(b), q = [], eye = [-.032, .032].map(x => proj(c, headAt(o, [x, 0, .087])));
  for (let a = -110; a <= 110; a += 4) for (let y = -.030; y <= .1005; y += .003) {
    const d = [Math.sin(a * D), 0, Math.cos(a * D)], at = t => [d[0] * t, y, d[2] * t]; let t = .14; for (let k = 0; k < 60; k++) { const s = SC(at(t)); if (Math.abs(s) < 1e-4) break; t -= s * .8; }
    if (t < .004) continue; const p = at(t), e = .0008, N = M.unit([0, 1, 2].map(i => SC(p.map((v, j) => v + (i === j ? e : 0))) - SC(p.map((v, j) => v - (i === j ? e : 0))))), P = headAt(o, p), w = M.qrot(o.qH, N), f = M.dot(w, M.unit(M.sub(c.slice(0, 3), P)));
    if (f > .12) q.push([a, +y.toFixed(3), ...proj(c, P).slice(0, 2).map(v => +v.toFixed(1)), +f.toFixed(2)]);
  }
  out[n] = { eye: eye.map(e => e.slice(0, 2).map(v => +v.toFixed(1))), q };
}
console.log(JSON.stringify(out));
