// 前髪の毛先が、生えぎわからどれだけ下がるか・横の髪が頭からどれだけ出るかを数える（センター）
import { BODY } from './side.mjs';
const H = BODY.HAIR[2], o = BODY.makeHair(H, [0, 1, 0]), P = o.geometry.attributes.position.array, S = o.geometry.attributes.aS.array, V = (H.k + 1) * 2, n = P.length / 3 / V, SC = BODY.scalp, low = [], out = {}, D = 180 / Math.PI;
for (let i = 0; i < n; i++) { const at = k => { const j = (i * V + k * 2) * 3; return [P[j], P[j + 1], P[j + 2]]; }, r = at(0), t = at(H.k), a = Math.atan2(r[0], r[2]) * D; if (Math.abs(a) < 30 && r[1] < .085) low.push([r[1] * 1000, (r[1] - t[1]) * 1000, SC(t) * 1000]);
  for (let k = 0; k <= H.k; k++) { const q = at(k), b = Math.round(q[1] * 100); if (Math.abs(q[2] + .01) < .03) (out[b] ||= []).push(Math.abs(q[0]) * 1000); } }
const pc = (L, p) => { L = [...L].sort((a, b) => a - b); return +L[Math.floor(p * (L.length - 1))]?.toFixed(1); };
console.log('毛', n, '前の毛', low.length, '毛先の下がりmm 10/50/90%', [.1, .5, .9].map(p => pc(low.map(l => l[1]), p)), '頭からの浮きmm', [.1, .5, .9].map(p => pc(low.map(l => l[2]), p)));
console.log('横の輪かく(高さcm: 98%の幅mm)', Object.keys(out).map(Number).sort((a, b) => a - b).map(b => b + ':' + pc(out[b], .98)).join(' '));
