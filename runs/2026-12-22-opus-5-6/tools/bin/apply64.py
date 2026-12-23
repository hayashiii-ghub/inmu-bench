exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({'body.js':[
 ("varying vec3 vU, vV, vW, vSt, vG; varying vec2 vQ; varying float vFlat;\nvec4 cr(","varying vec3 vU, vV, vW, vSt, vG; varying vec2 vQ; varying float vFlat, vCut;   // vCut は格子の4つ目の値。正の所を消すかは塗り側が決める\nvec4 cr("),
 ("vec3 cell(ivec2 c) {","vec4 cell(ivec2 c) {"), ("int(uAt.x)), 0).xyz; }","int(uAt.x)), 0); }"),
 ("V = vec3(0.); P = vec3(0.);\n","V = vec3(0.); P = vec3(0.); vCut = 0.;\n"),
 ("{ vec3 q = cell(ivec2(i) + ivec2(x - 1, y - 1)); P += q * a[x] * b[y]; U += q * da[x] * b[y]; V += q * a[x] * db[y]; }","{ vec4 q = cell(ivec2(i) + ivec2(x - 1, y - 1)); P += q.xyz * a[x] * b[y]; U += q.xyz * da[x] * b[y]; V += q.xyz * a[x] * db[y]; vCut += q.w * a[x] * b[y]; }"),
 ("varying vec3 vU, vV, vW, vSt, vG; varying vec2 vQ; varying float vFlat;\nuniform vec3 uCol","varying vec3 vU, vV, vW, vSt, vG; varying vec2 vQ; varying float vFlat, vCut;\nuniform vec3 uCol"),
],'hall.js':[
 ("const y = tip - .072; for (const p of [A, B])","const y = tip - .050; for (const p of [A, B])"),
 ("if (L.square) d = mad(d, sz, dot(d, sz) * ([.50, .60, .78, .94, 1][i] - 1)); G.put(k, i, c, add(p, d)); } }",
  "if (L.square) d = mad(d, sz, dot(d, sz) * ([.50, .60, .78, .94, 1][i] - 1)); G.put(k, i, c, add(p, d)); } }\n"
  "      // 胴着のそでぐりは肩先から下ほど内へ寄る。その線より内側のそでは胴着の下に隠れる\n"
  "      if (L.square) for (let i = 0; i < 16; i++) for (let c = 0; c < 20; c++) { const p = G.get(k, i, c), q = sub(p, o.C); G.put(k, i, c, [...p, half - .010 - .30 * clamp(tip - dot(q, sy), 0, .16) - dot(q, sx) * s - [0, 0, 0, 0, 0, .02, .05][i > 6 ? 6 : i] - (i > 6 ? .1 : 0)]); }"),
 ("folds: [L.stand ? .0022 : .0070, .020, .012], seed: L.seed + j * 5 + 2, lin: lin(L.sleeve).multiplyScalar(.45), ...(L.sleevePaint && {","folds: [L.stand ? .0022 : .0052, .012, .008], seed: L.seed + j * 5 + 2, lin: lin(L.sleeve).multiplyScalar(.45), ...(L.square && { kind: 'armhole', paint: 'if (vCut > 0.) discard; cAO *= 1. - .55 * smoothstep(-.012, 0., vCut);' }), ...(L.sleevePaint && {"),
 ("float nb = smoothstep(10.76, 10.84, vG.y);","float nb = smoothstep(${(L.collarBand || 10.76).toFixed(2)}, ${((L.collarBand || 10.76) + .08).toFixed(2)}, vG.y);"),
 ("exp(-pow((vG.y - 10.79) / .08, 2.)); }` : '';","exp(-pow((vG.y - ${((L.collarBand || 10.76) + .03).toFixed(2)}) / .08, 2.)); }` : '';"),
 ("square: [.198, .088, .130], loose: 1.25,","square: [.198, .088, .130], collarBand: 10.05, loose: 1.25, reach: .10,"), ("square: [.202, .047, .091],","square: [.202, .047, .091], collarBand: 10.35,"),
 # 首は胴着の開きいっぱいから立ち上げる
 (".forEach(([c, x, z, a, d], i) => G.ring('skin', i, c, mul(x, a), mul(z, d)));",".forEach(([c, x, z, a, d], i) => G.ring('skin', i, c, mul(x, a), mul(z, d)));\n    if (L.square) for (let c = 0; c < 28; c++) { const u = (24 + c * 48 / 28) % 48, p = mix(G.get('top', 12, Math.floor(u)), G.get('top', 12, Math.ceil(u) % 48), u % 1); G.put('skin', 0, c, mad(mix(p, o.N, .05), sy, -.004)); }"),
 # 人4 脚は食卓に載る高さ、中の服の下
 ("seat: [[.56, .56, -.88], [.49, .800, -.55], [.460, .803, -.07]]","seat: [[.56, .56, -.88], [.505, .784, -.55], [.460, .797, -.07]]"),
 ("skin: '#ac7c66', gap: .075,","skin: '#ac7c66', gap: .065,"),
 ("[1370, 775, -.262]]]),","[1370, 775, -.262]]], { edge: .0012, paint: 'c *= mix(.07, 1., smoothstep(11.5, 13.5, min(vG.x, 66. - vG.x)));' }),"),
 ("[1410, 751, -.52], [1427, 745, -.58]]]) };","[1410, 751, -.52], [1427, 745, -.58]]], { paint: 'c *= mix(.36, 1.2, smoothstep(9., 17., min(vG.x, 48. - vG.x) + 3. * n2(q * 20.)));' }) };"),
 # 人2 手
 ("rh: [.85, .42, .28, -.35, .8, -.4, .80, .45, .02, .74]","rh: [.62, .36, .70, -.35, .8, -.4, .78, .45, .02, .74]"),
]})
