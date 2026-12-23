exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({'hall.js':[
 # 胴着の肩は、腕の付け根で角ばって外へ張る
 ("for (let c = 0; c < 20; c++) G.put(k, i, c, add(p, qrot(r, sub(G.get(k, i, c), c0)))); }",
  "for (let c = 0; c < 20; c++) { const d = qrot(r, sub(G.get(k, i, c), c0)), e = L.yoke ? [0, .20, .36, .14, 0][i] * Math.max(0, dot(unit(d), corner)) ** 2 : 0; G.put(k, i, c, add(p, mul(d, 1 + e))); } }"),
 ("D = mad(S, arm, .55);","D = mad(S, arm, .55), corner = unit(add(mul(sx, s), qrot(o.qC, [0, 1.1, 0])));"),
 ("float yr = vG.y - 2.7 -","float yr = vG.y - 2.25 -"),
 # 人2の帯
 ("[12, 9.25], [16.5, 9], [19.8, 8], [22, 7.2], [24.2, 6.2], [26.7, 5.3], [29.2, 4.5], [33, 3.3], [37, 2.3]], .050,","[12, 9.25], [15.5, 9], [18, 8], [20, 7.1], [21.6, 6.2], [23, 5.4], [24.7, 4.6], [26.2, 4], [28, 3.2], [30, 2.4]], .035,"),
 # 器は頭の上をすべって、笑うとうしろへ傾く
 ("[.006, .064, -.030], [-.52, 0, -.27]]);","[0, 0, 0]]);"),
 ("const slice = T.mesh(","const bowlAt = curve([[933, .006, .100, .046, .26, .965, .03], [978, .006, .098, .042, .27, .96, 0], [1003, .006, .074, .015, .34, .93, -.12], [1012, .006, .062, -.026, .45, .85, -.28], [1027, .006, .060, -.028, .46, .84, -.30]].map(([b, ...v]) => ({ b, v })));\n  const slice = T.mesh("),
 ("if (f.L.who === 4) { const h = o.hand[1],","if (f.L.who === 4) { const w = bowlAt(n); stand(f.cap, [add(o.HC, qrot(o.qH, w.slice(0, 3))), unit(w.slice(3))]); const h = o.hand[1],"),
]})
