// 横顔のカットで測った生えぎわの点（今の顔の表面, mm）を、毛を生やす計算の頭の表面へ移して [角度, 高さ] にする
import fs from 'node:fs'; const src = fs.readFileSync(process.env.APP + 'body.js', 'utf8'), pick = n => src.match(new RegExp('^const ' + n + ' = .*$', 'm'))[0];
const unit = v => { const l = Math.hypot(...v); return v.map(x => x / l); };
const f = new Function('unit', 'M', 'const { clamp, mix, smooth } = M;\n' + ['el', 'melt', 'scalp', 'slope'].map(pick).join('\n') + '\nreturn { scalp, slope };');
const M = { clamp: (x, a, b) => Math.min(b, Math.max(a, x)), mix: (a, b, t) => a + (b - a) * t, smooth: (x, a, b) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); } };
let S; try { S = f(unit, M); } catch (e) { console.log(String(e)); process.exit(1); }
const P = process.argv.slice(2).map(s => s.split(',').map(v => v / 1000)); for (const p of P) { let q = p; for (let i = 0; i < 12; i++) { const n = S.slope(q), d = S.scalp(q); q = q.map((v, k) => v - n[k] * d); } const a = v => (Math.atan2(Math.abs(v[0]), v[2]) * 180 / Math.PI).toFixed(0); console.log('今の顔', a(p) + '°', (p[1] * 1000).toFixed(0), '→ 毛の頭', a(q) + '°', (q[1] * 1000).toFixed(1), ' 差mm', (S.scalp(p) * 1000).toFixed(1)); }
