exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({
'dance.js':[
 ("head:  [[-.024, .205, -.118],","head:  [[-.016, .205, -.118],"),
 ("  if (w) { const t = one.track(b); for (const n of NAMES)","  const deep = !linked && (i === 1 && B >= 8.04 && B < 9.67 || i === 3 && B >= 9.67 && B < 11.51) ? .045 : i === 2 ? 0 : .028;   // 頭のうしろで組む手。センターは指先が触れるだけ、ほかの人は深く組む\n  for (const a of ['aL', 'aR']) if (s[a][2] < -.04) s[a] = [s[a][0] - deep * smooth(-s[a][2], .04, .1), ...s[a].slice(1)];\n  if (w) { const t = one.track(b); for (const n of NAMES)"),
],
'body.js':[
 # えり: 首のわきまで斜めに上がる
 ("up1 = at([.108, .097]), up2 = at([.094, .1055]), tail = [[13, 10.95], [16, 10.6], [20, 10.3], [24, 10.2]]","up1 = at([.106, .098]), up2 = at([.0895, .1085]), tail = [[13, 11.45], [16, 11.0], [20, 10.5], [24, 10.2]]"),
 ("[add(rib(.110), mul(up, .5)), p.qC, .0755, .0815, 1.1, 0, .3]","[add(rib(.104), mul(up, .5)), p.qC, .0755, .0815, 1.1, 0, .3]"),
 ("this.chest.position.y -= .012;","this.chest.position.y -= .022;"),
 ("if (raise > .01) for (let i = 8; i < 13; i++) for (let j = 0; j <= 48; j++) { const v = G.get('jacket', i, j); G.put('jacket', i, j, mad(v, qrot(p.qC, [0, 1, 0]), .026 * raise * mix(-.6, 1, smooth(Math.abs(dot(sub(v, p.C), sx)) / w, .06, .16)))); }",
  "if (raise > .01) for (let i = 7; i < 13; i++) for (let j = 0; j <= 48; j++) { const v = G.get('jacket', i, j), x = Math.abs(dot(sub(v, p.C), sx)) / w; G.put('jacket', i, j, mad(v, qrot(p.qC, [0, 1, 0]), raise * ([.045, .045, .036, .026, .020, 0][i - 7] * smooth(x, .08, .17) - (i > 9 ? .018 : 0) * smooth(x, .10, .06)))); }"),
 # 手: 指を太くして、そろえたときのすき間をなくす。手首も太く
 ("[[.0099, .0092, .0085, .0076], [.0102, .0094, .0087, .0078], [.0096, .0089, .0082, .0074], [.0086, .0078, .0072, .0065]]","[[.0107, .0099, .0092, .0082], [.0110, .0101, .0094, .0084], [.0104, .0096, .0088, .0079], [.0094, .0085, .0078, .0070]]"),
 ("bar(add(mad(W, arm, .085), mul(side, o)), .019, at(.004, o * .9), .0176)","bar(add(mad(W, arm, .085), mul(side, o)), .0205, at(.004, o * .9), .0186)"),
 ("this.B = Array.from({ length: 46 }, () => new THREE.Vector4());","this.tint = col(color); this.B = Array.from({ length: 46 }, () => new THREE.Vector4());"),
 ("uH: { value: this.H }, uCol: { value: col(color) } };","uH: { value: this.H }, uCol: { value: this.tint } };"),
 ("o3.userData.fab = u.uFab.value;","o3.userData.fab = u.uFab.value; o3.userData.tint = u.uCol.value;"),
 # そで口: 手を頭のうしろへ回すと、そでが引かれて手首が出る
 ("    [1, -1].forEach((g, j) => {\n      G.limb(j ? 'sr' : 'sl', add(p.S[j], qrot(p.qC, [-g * .010, -.024, 0])), p.E[j], p.W[j], p.An[j], SLEEVE, .24, w);",
  "    [1, -1].forEach((g, j) => {\n      const slip = smooth(dot(sub(p.S[j], p.W[j]), fw), .04, .10);\n      G.limb(j ? 'sr' : 'sl', add(p.S[j], qrot(p.qC, [-g * .010, -.024, 0])), p.E[j], mad(p.W[j], unit(sub(p.W[j], p.E[j])), -.034 * slip), p.An[j], SLEEVE, .24, w);"),
 ("G.ring(j ? 'cr' : 'cl', i, mad(p.W[j], f, o),","G.ring(j ? 'cr' : 'cl', i, mad(p.W[j], f, o - .024 * slip),"),
 # 肌の色合いは、顔・首・手をまとめて変える
 ("    cloth(g, new Piece(G, 'skin').all(64, 60), L, {","    const neck = cloth(g, new Piece(G, 'skin').all(64, 60), L, {"),
 ("    if (i) this.head.add(...ears(i));","    this.skins = [this.head.userData.U.uSkin.value, neck.userData.tint, ...this.hands.map(h => h.tint)]; this.skin0 = this.skins.map(c => c.clone());\n    if (i) this.head.add(...ears(i));"),
 ("  /** カットに合わせて、肌の色合いと上着のつやを変える */\n  tone(skin, shine) { const u = this.head.userData.U.uSkin.value; u.copy(this.skin0 ||= u.clone()).multiply(new THREE.Color(...skin)); this.suit.forEach(f => f.w = shine); }",
  "  /** カットに合わせて、肌の色合い（顔・それ以外）と上着のつやを変える */\n  tone(skin, rest = skin, shine) { this.skins.forEach((c, k) => { const t = k ? rest : skin; c.copy(this.skin0[k]); c.r *= t[0]; c.g *= t[1]; c.b *= t[2]; }); if (shine) this.suit.forEach(f => f.w = shine); }"),
 # 髪
 ("{ color: '#2d180f', n: 21000,","{ color: '#291812', n: 21000,"),
 ("style: (p, n, a, y) => { const u = Math.abs(a), s = p[0] < -.026 + .012 * bell() ? -1 : 1,","style: (p, n, a, y) => { const u = Math.abs(a), z = rnd() < .45, s = p[0] < -.026 + .012 * bell() ? -1 : 1,"),
 ("return [L * (.62 + .5 * rnd()), add(add(add(mul(flow(p, n, .2), (1 - f) * (1 - e)), mul([s * .85, .34, .42], f)),","return [L * (.62 + .5 * rnd()) * (z ? 1.1 : 1), add(add(add(mul(flow(p, n, .2), (1 - f) * (1 - e)), mul(z ? [s * .8, -.15, .55] : [s * .85, .34, .42], f)),"),
 ("8 + 7 * f, .0085, .005 +","8 + 7 * f, .0120, .005 +"),
 ("{ color: '#120f0d', n: 0, k: 1,","{ color: '#2b2723', n: 0, k: 1,"),
],
'face.js':[
 (": mouthY - .0018 + .021 * jaw",": mouthY - .0018 - .40 * max(gapH - .011, 0.) + .021 * jaw"),
 ("c = mix(c, vec3(.030, .019, .015), beard * clamp(max(max(mus, side2 * .8), goat * .62) * 1.6, 0., 1.) * step(.05, r.z) * (.66 + .34 * smoothstep(.20, .70, stroke * .5 + hair * .5)) * .86);",
  "c = mix(c, vec3(.024, .015, .012), beard * clamp(max(max(mus, side2 * .55), goat * .55) * 1.6, 0., 1.) * step(.05, r.z) * mix(.40 + .60 * smoothstep(.34, .62, stroke * .5 + hair * .5), .72, smoothstep(.0003, .0010, fpx)) * .90);"),
 ("- 10. * q.x * q.x), .0052) * mix(.55, 1.,","- 10. * q.x * q.x), .0043) * mix(.55, 1.,"),
 ("browP: .48, crease: .5, browT: .9, browD: .85, stubble: .15,","browP: .48, crease: .5, browT: 1.15, browD: 1, stubble: .15,"),
 ("browP: .48, crease: .35, browT: .9, browD: .9, stubble: .1,","browP: .48, crease: .35, browT: 1.12, browD: 1, stubble: .1,"),
],
'stage.js':[
 ("/** カットごとの人の明るさ */","/** 引きの場面での肌の色合い。動画の顔の中央の色に合わせる */\nconst TAN = [[.77, .68, .65], [.76, .66, .61], [.80, .72, .74], [1.04, .96, .93], [.81, .74, .70]];\n/** カットごとの人の明るさ */"),
 ("if (i % 2) d.tone(solo ? [1, .95, .82] : [1, 1, 1], .10), d.head.userData.U.uScalp.value.x = i === 3 ? solo ? .62 : .9 : 1; if (i === 2) d.tone(!linked && b < 4.05 ? [.84, .72, .63] : [1.02, 1.02, 1.05], near.visible ? .95 : .30);",
  "if (i === 2 && !linked && b < 4.05) d.tone([.84, .72, .63], [1, 1, 1], .30); else if (near.visible) d.tone([1.02, 1.02, 1.05], [1, 1, 1], i === 2 ? .95 : 0); else if (solo) d.tone([1, .95, .82], [1, 1, 1.12]); else d.tone(i === 1 && b >= 35.75 && b < 51.93 ? [.95, .89, .87] : TAN[i], undefined, i === 2 ? .30 : 0);"),
],
'hall.js':[("if (f.L.who === 2) d.tone([1, 1, 1], .30);","d.tone([1, 1, 1]);")],
})
p='/private/tmp/claude-501/s/787324840394/scratchpad/pose/bake.py'; s=open(p).read(); a="    ks=thin(b,W,np.array([1.4,5,1.4,1.3,1.2,20,14,14,3.2,14,20])"
if '引きの場面: ' not in s:
    assert s.count(a)==1
    s=s.replace(a,"""    if s not in (0,27.84):   # 引きの場面: 横へ広く開いた口は笑い（上の歯が見え、口角とほおが上がる）。目はまぶしさで細い
        lau=np.clip((W[:,0]-8)/8,0,1)*np.clip((W[:,1]+3)/8,0,1)
        for c,v in ((2,5),(3,3)): W[:,c]=W[:,c]*(1-lau)+v*lau
        W[:,10]=np.maximum(W[:,10],88*lau); W[:,9]=np.where(d>90,W[:,9],24-10*lau)
"""+a); open(p,'w').write(s)
