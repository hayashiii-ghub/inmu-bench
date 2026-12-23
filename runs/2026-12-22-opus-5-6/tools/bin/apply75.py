exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({'body.js':[("{ ...HAIR[0], color: '#0b0d10', n: 17000, clump: .45, tufts: 900, sweep: 1.5,","{ ...HAIR[0], color: '#12181d', n: 17000, clump: .55, tufts: 700, sweep: 1.0,"),
 ("rim: [.028, .038, .046]","rim: [.012, .016, .020]"),
 ("bob(.012, -.058, -.110, .006, .0030, .10)(p, n, a, y)","bob(.012, u => -.040 - .030 * Math.exp(-(((u - 64) / 11) ** 2)) - .115 * smooth(u, 98, 132), 0, .006, .0030, .02, .75)(p, n, a, y)")],
'hall.js':[
 ("seed: 2, paint: L.nape && `{","seed: 2, ...(L.mane && { kind: 'mane', paint: 'c = mix(c, vec3(.004, .0045, .005), smoothstep(.36, .46, 1. - abs(vG.x - 14.) / 14. + .03 * n2(q * vec2(300., 20.))));' }), ...(L.nape && { paint: `{"),
 ("smoothstep(.40, .50, back)); }` });","smoothstep(.40, .50, back)); }` }) });"),
 ("shade: .4, neckTone: 1.7,","shade: .4, neckTone: 1.7, mane: true,"),
 ("P.forEach((p, c) => { p[1] -= slope * smooth(i, 7, 12) * smooth((m[1] - p[1]) / len(sub(p, m)), -.3, .9); G.put(k, i, c, p); }); } }",
  "P.forEach((p, c) => { const r = sub(p, m), up = r[1] / len(r), v = smooth(i, 7, 12); p = mad(m, r, 1 - .45 * v * Math.max(0, up)); p[1] -= slope * v * smooth(-up, -.3, .9); G.put(k, i, c, p); }); } }"),
]})
