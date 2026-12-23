exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({'hall.js':[
 ("topPaint: () => `{ c = mix(c, ${glsl('#4c4f42')}, smoothstep(.022, .034, abs(q.x)) *","topPaint: () => `{ if (vG.y > 3.7 && abs(q.x) > .14) discard; c = mix(c, ${glsl('#4c4f42')}, smoothstep(.022, .034, abs(q.x)) *"),
 ("bell: .15,","bell: true,"),
 ("      // 手を上げると、広いそでの下側だけがひじへ向かって垂れる\n      if (L.bell) { const slope = L.bell * Math.abs(unit(sub(o.W[j], o.E[j]))[1]); for (let i = 8; i < 16; i++) { const P = Array.from({ length: 20 }, (_, c) => G.get(k, i, c)), m = mul(P.reduce(add), 1 / 20); P.forEach((p, c) => { const r = sub(p, m), up = r[1] / len(r), v = smooth(i, 7, 12); p = mad(m, r, 1 - .45 * v * Math.max(0, up)); p[1] -= slope * v * smooth(-up, -.3, .9); G.put(k, i, c, p); }); } }\n",
  "      // 広いそで口は上のふちが手首に載り、手を上げるほど下のふちがひじのほうへ下がる\n      if (L.bell) { const d = unit(sub(o.W[j], o.E[j])), up = unit(mad([0, 1, 0], d, -d[1])), wide = Math.hypot(d[0], d[2]); for (let i = 7; i < 16; i++) { const v = smooth(i, 6, 12), P = Array.from({ length: 20 }, (_, c) => G.get(k, i, c)), m = mul(P.reduce(add), 1 / 20), h = P.map(p => dot(sub(p, m), up)), top = Math.max(...h); P.forEach((p, c) => G.put(k, i, c, mad(mad(p, up, -v * wide * Math.max(0, top - .030)), d, v * (h[c] - top) * .95 * d[1]))); } }\n"),
],'body.js':[
 ("nn = scalp(q) < .03 ? slope(q) : N,","nn = scalp(q) < (H.near || .03) ? slope(q) : N,"),
 ("wide: .00040, rim: [.012, .016, .020],","wide: .00040, near: .2, rim: [.012, .016, .020],"),
]})
