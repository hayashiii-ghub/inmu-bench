// うなじの髪の前の縁（肌との境目）を、首と頭の面の 角度・高さ に直す: node napef.mjs
import fs from 'node:fs'; let s = fs.readFileSync('nape.mjs', 'utf8'); s = s.slice(0, s.indexOf('J.pose.forEach')).replace("node nape.mjs", ''); fs.writeFileSync('_n.mjs', s + `
J.pose.forEach((p, i) => { const n = p[0]; if (!R[n]) return; const c = DANCE.camera(beat(+n)), qi = qinv(J.Q[i]), o = mul(sub(qrot(qi, sub(c.slice(0, 3), J.HC[i])), [0, -.021, 0]), 1 / 1.035);
  for (const k of ['v', 'r']) console.log(n, k === 'v' ? '動画' : '描画', R[n][k].map(([, y, e]) => { const d = qrot(qi, ray(c, [e, y])), t0 = -(o[0] * d[0] + o[1] * d[1] + o[2] * d[2]); for (let t = t0 - .15; t < t0 + .15; t += .0005) { const P = add(o, mul(d, t)); if (skin(P) < 0) return P[1] < -.012 ? (Math.atan2(-P[0], P[2]) / D).toFixed(0) + '°' + (P[1] * 1000).toFixed(0) : ''; } return ''; }).filter(Boolean).join('  ')); });`);
await import('./_n.mjs');
