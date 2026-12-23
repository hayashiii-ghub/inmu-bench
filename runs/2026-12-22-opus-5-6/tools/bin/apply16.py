exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
import re
s=open(ROOT+'face.js').read(); s=re.sub(r'\bflat\b','boxy',s); open(ROOT+'face.js','w').write(s)
P='/private/tmp/claude-501/s/787324840394/scratchpad/pose/'
t=open(P+'sil.py').read().replace("f.get('flat',1)","f.get('boxy',1)"); open(P+'sil.py','w').write(t)
edits({'face.js':[
 ("{ ...BASE, heel: 0, chinZ: 0, cheekZ: 1, mouthZ: 0, noseZ: 0.113, crease: .45, faceW: 1, jawW: 1.02, chinW: 1.12, chinY: -.1195,","{ ...BASE, boxy: .15, chinZ: .006, cheekZ: 1, mouthZ: 0, noseZ: 0.113, crease: .45, faceW: 1.03, jawW: .925, chinW: .83, chinY: -.1173,"),
 # 笑って口を横に引くと、下の歯は下くちびるに隠れ、舌が見える
 ("mouthY - .0018 + .021 * jaw - .012 * pucker","mouthY - .0018 + .021 * jaw - .012 * pucker - .0060 * smile"),
 ("vec3(0., mouthY - .0128, .0650)","vec3(0., mouthY - .0128 + .0045 * smile, .0650 + .0050 * smile)"),
 ],
 'body.js':[
 ("""    if (i) for (const s of [1, -1]) { const e = new THREE.Mesh(EAR, FACE.earMat(i)); e.position.set(s * .0712, -.0165, -.0065); e.scale.set(s * .86, .86, .86); e.rotation.set(-.16, s * -.42, s * -.06, 'YXZ'); e.castShadow = e.receiveShadow = true; e.material.side = THREE.DoubleSide; this.head.add(e); }
""","""    if (i) this.head.add(...ears(i));
"""),
 ("\nconst place = (o, p, q) =>","""
const ears = i => [1, -1].map(s => { const e = new THREE.Mesh(EAR, FACE.earMat(i)); e.position.set(s * .0712, -.0150, -.0120); e.scale.set(s, .98, 1.18); e.rotation.set(-.28, s * -.38, s * -.06, 'YXZ'); e.castShadow = e.receiveShadow = true; e.material.side = THREE.DoubleSide; return e; });

const place = (o, p, q) =>"""),
 ("window.BODY = { LOOK, HAIR, HAIR2, NOISE, LEG, SHOE, EAR,","window.BODY = { LOOK, HAIR, HAIR2, NOISE, LEG, SHOE, ears,"),
 # 髪型
 ("/** 髪型。style は根元ごとの [長さ, 向き, 重さ, うねり, 浮き] */","""/** 毛先のそろった長めの髪。part で左右に分け、前は hem、えりあしは nape の高さまで頭の丸みに沿って落ちる */
const bob = (part, hem, nape, lift, wave) => (p, n, a, y) => {
  const u = Math.abs(a), s = Math.sign(p[0] - part) || 1, f = smooth(u, 80, 30) * smooth(y, .02, .06), low = mix(hem, nape, smooth(u, 75, 130)), arc = .0755 * Math.asin(clamp((y - .035) / .0755, -1, 1)) + .035 - low;
  return [Math.max(.02, arc) * (.90 + .13 * rnd()), add(add(mul(flow(p, n), 1 - .5 * f), mul(n, .12 + .30 * f)), [s * (1.2 + 1.4 * smooth(Math.abs(p[0] - part), .03, 0)) * f, .20 * f, -.6 * f]), mix(22, 12, f), wave, lift * (.6 + .8 * rnd()), .45];
};
/** 髪型。style は根元ごとの [長さ, 向き, 重さ, うねり, 浮き] */"""),
 ("""line: [.084, .074, .058, .034, .002, -.030, -.045, .012, .012, -.055, -.080],
    style: (p, n, a, y) => { const s = Math.sign(p[0] - .006) || 1, f = smooth(Math.abs(a), 80, 30) * smooth(y, .02, .06); return [mix(.150, .158, f) * (.86 + .20 * rnd()), add(add(flow(p, n), mul(n, .15 + .35 * f)), [s * (1.3 + 1.6 * smooth(Math.abs(p[0]), .03, 0)) * f, .20 * f, -.55 * f]), 22 - 6 * f, .0030, .010 + .014 * rnd(), .30]; } },""",
  """line: [.084, .074, .058, .034, .010, -.006, -.014, .008, -.030, -.060, -.080], style: bob(.004, -.088, -.128, .019, .0030) },"""),
 ("""line: [.082, .074, .060, .038, .004, -.028, -.045, .012, .012, -.055, -.080],
    style: (p, n, a, y) => { const s = Math.sign(p[0] - .014) || 1, f = smooth(Math.abs(a), 80, 30) * smooth(y, .02, .06); return [mix(.100, .108, f) * (.92 + .12 * rnd()), add(add(flow(p, n), mul(n, .10 + .30 * f)), [s * (1.3 + 1.6 * smooth(Math.abs(p[0] - .014), .03, 0)) * f, .22 * f, -.80 * f]), 22 - 7 * f, .0012, .007 + .009 * rnd(), .45]; } },""",
  """style: bob(.014, -.068, -.088, .012, .0012) },"""),
 # 耳のうしろは、耳たぶの下まで髪がある
 (".012, -.012, -.026, .016, .018, -.040, -.058]",".012, -.012, -.022, .004, -.030, -.062, -.074]"),
 ("{ color: '#080709', n: 16500, k: 8, clump: .62, tufts: 760, taper: 1, wide: .00044, line: [.076, .074, .063, .043, .018, -.004, -.018, .010, .014, -.052, -.075],","{ color: '#080709', n: 18500, k: 8, clump: .50, tufts: 1500, taper: 1, wide: .00042, line: [.076, .074, .063, .043, .014, -.010, -.019, .002, -.030, -.066, -.080],"),
 ("line: [.063, .062, .055, .040, .024, .004, -.018, .016, .018, -.040, -.062], stubble: 1, scalp: .90 }","line: [.063, .062, .055, .040, .020, -.004, -.019, .004, -.026, -.056, -.070], stubble: 1, scalp: .90 }"),
 ("line: [.072, .070, .060, .044, .028, .010, -.010, .018, .020, -.040, -.062],\n    style: (p, n, a, y) => { const t = smooth(n[1], .10, .85), f = smooth(Math.abs(a), 60, 30) * smooth(y - .066, .022, .002); return [mix(mix(.009, .036, t), .030, f) * (.75 + .4 * rnd()), add(add(flow(p, n, -.35), mul(n, mix(.2, .5, t) + .45 * f)), [.35 * f + bell() * .16, .45 * f, 0]), mix(4, 5, t), .001, .0025 + (.004 + .0165 * t) * (.4 + .6 * rnd()), .5]; } },",
  "line: [.074, .071, .060, .044, .022, .000, -.018, .004, -.026, -.058, -.072],\n    style: (p, n, a, y) => { const t = smooth(n[1], .10, .85), f = smooth(Math.abs(a), 60, 30) * smooth(y - .066, .022, .002), r = 1 - .55 * smooth(Math.abs(p[0]), .012, .062); return [mix(mix(.009, .036, t), .026, f) * r * (.70 + .5 * rnd()), add(add(flow(p, n, -.35), mul(n, mix(.2, .5, t) + .45 * f)), [.35 * f + bell() * .22, .45 * f, 0]), mix(4, 5, t), .001, .0025 + (.004 + .0190 * t * r) * (.4 + .6 * rnd()), .5]; } },"),
 ("line: [.070, .066, .056, .040, .022, .006, -.006, .022, .024, -.036, -.055],","line: [.072, .067, .056, .042, .020, -.006, -.020, .004, -.030, -.060, -.072],"),
 ("f = smooth(u, 62, 30) * smooth(y - .064, .034, .004); return [mix(mix(.013, .042, t), .044, f)","f = smooth(u, 84, 48) * smooth(y - .058, .040, .008); return [mix(mix(.013, .042, t), .044, f)"),
 ("line: [.072, .070, .060, .042, .020, -.002, -.018, .012, .016, -.050, -.072],","line: [.072, .070, .060, .042, .018, -.008, -.019, .004, -.028, -.060, -.074],"),
 ],
 'dance.js':[],
 'hall.js':[
 ("const { LEG, SHOE, EAR, Grid,","const { LEG, SHOE, ears, Grid,"),
 ("""  const ear = i => [1, -1].map(s => { const e = new THREE.Mesh(EAR, FACE.earMat(i)); e.position.set(s * .0712, -.0165, -.0065); e.scale.set(s * .86, .86, .86); e.rotation.set(-.16, s * -.42, s * -.06, 'YXZ'); e.material.side = THREE.DoubleSide; e.castShadow = e.receiveShadow = true; return e; });
""",""),
 ("own.add(...ear(L.face));","own.add(...ears(L.face));"),
 ("line: [.070, .068, .058, .040, .024, .004, -.018, .016, .018, -.040, -.062], stubble: L.scarf","line: [.070, .068, .058, .040, .020, -.004, -.019, .004, -.026, -.056, -.070], stubble: L.scarf"),
 # 人1: 肩掛けの上の縁は、前へ倒れた首のまわりに付ける
 ("const C = 40, up = [.078, .088, .146, -.080, .086], base = [.050, .108, .114, -.096, .114], turn = (j, g) => g + (TAU - 2 * g) * j / C;",
  "const C = 40, base = [.050, .108, .114, -.096, .114], turn = (j, g) => g + (TAU - 2 * g) * j / C;\n      const collar = (o, t) => { const T = add(o.HC, qrot(o.qH, [0, -.072, -.014])), d = unit(sub(T, o.N)), x = qrot(qlerp(o.qC, o.qH, .5), [1, 0, 0]); return mad(mad(mad(mix(o.N, T, .40), x, .070 * Math.sin(t)), unit(cross(x, d)), .073 * Math.cos(t)), d, -.016 * Math.cos(t)); };"),
 ("cut: [[0, .53], [.036, .62],","cut: [[0, .45], [.036, .60],"),
 ("pin: n => [[up, .20], [base, .12]].flatMap(([r, g]) => Array.from({ length: C + 1 }, (_, j) => hoop(at(n).C, at(n).qC, r, w, turn(j, g)))),","pin: n => { const o = at(n); return [t => collar(o, t), t => hoop(o.C, o.qC, base, w, t)].flatMap((f, i) => Array.from({ length: C + 1 }, (_, j) => f(turn(j, i ? .12 : .24)))); },"),
 ("{ who: 0, seed: 1.3,","{ who: 0, glow: 1.75, seed: 1.3,"),
 ("d.head.userData.U.uHall.value = 1; d.detail(","d.head.userData.U.uHall.value = f.L.glow || 1; d.detail("),
 # 人4: 胴のすそを細くしてそでを見せ、素足のてかりを抑える
 ("{ who: 3, seed: 5.9, size: .98, w: 1.02,","{ who: 3, seed: 5.9, size: .98, w: 1.02, belly: .84,"),
 ("{ color: L.skin, lin: L.skin, rough: .5, spec: 1, folds: [.0004, 0, 0], kind: 'shin',","{ color: L.skin, lin: L.skin, rough: .66, spec: .22, folds: [.0004, 0, 0], kind: 'shin',"),
 # 布の表面の波は細かく弱く
 ("return .0010 * ridge(q * vec2(6., 11.) + 1.2 * n2(q * 5.)) + .0009 * ridge(q * vec2(15., 23.) + 1.5 * n2(q * 9.)) + .0004 *","return .0005 * ridge(q * vec2(6., 11.) + .5 * n2(q * 5.)) + .0005 * ridge(q * vec2(15., 23.) + .6 * n2(q * 9.)) + .0004 *"),
 ("[.004, .092, -.014], [-.10, 0, -.20]]);","[.004, .092, -.014], [-.30, 0, -.17]]);"),
 ("wl: [.22, .02], wr: [-.20, -.02], f: [1, 4, 1, 0, 1, 0, -10, 0, 0, 10, 25] }]","wl: [.22, .02], wr: [-.20, -.02], f: [4, 20, 4, 2, 1, 0, -10, 0, 2, 10, 65] }]"),
 ("wl: [-.08, 0], wr: [.02, 0], f: [1, 6, 1, 0, 1, 0, -10, 0, 0, 10, 35] }]","wl: [-.08, 0], wr: [.02, 0], f: [4, 20, 4, 2, 1, 0, -10, 0, 2, 10, 65] }]"),
 ("r: [1425, 806, .16], f: [2, 10, 4, 1, 1, 0, 0, 0, 1, 20, 60] }]","r: [1425, 806, .16], f: [4, 22, 4, 2, 1, 0, 0, 0, 2, 15, 70] }]"),
 ("l: [1540, 828, .60], f: [3, 14, 5, 1, 1, 0, 0, 0, 2, 22, 75] }]","l: [1540, 828, .60], f: [5, 28, 5, 2, 1, 0, 0, 0, 2, 18, 85] }]"),
 ]})
# 横顔のカットの表情と、耳の位置
s=open(P+'bake.py').read(); a=s.index('        hand={505:'); b=s.index('\n',a)
new={505:[6,-22,0,0,0,0,0,0,4,0,0],506:[10,-26,-2,0,0,0,0,0,7,0,0],508:[14,-28,-2,0,0,0,0,0,10,0,0],512:[14,-26,-2,0,0,0,0,0,11,0,0],515:[8,-28,-1,0,0,0,0,0,6,0,0],518:[20,16,1,1,1,0,0,0,15,10,25],521:[30,32,2,2,1,0,0,0,23,20,60],524:[26,36,4,3,1,0,0,0,19,10,75],527:[19,40,5,3,1,0,0,0,14,5,85],530:[9,42,5,3,1,0,0,0,6,25,90],533:[24,34,4,3,1,0,0,0,18,10,80],536:[0,14,2,0,0,0,0,0,0,25,45],539:[14,36,5,3,1,0,0,0,10,0,85],542:[17,32,4,3,1,0,0,0,12,5,80],545:[7,24,4,1,1,0,0,0,4,5,65],548:[0,14,3,0,0,0,0,0,0,15,50],552:[0,12,3,0,0,0,0,0,0,5,50]}
s=s[:a]+'        hand='+repr(new).replace(' ','')+s[b:]; open(P+'bake.py','w').write(s)
s=open(P+'fitside.py').read(); s=s.replace("P['earR']=[-.0735,-.0165,-.0065]; P['lobeR']=[-.0705,-.046,.004]","P['earR']=[-.0800,-.0150,-.0135]; P['lobeR']=[-.0745,-.0465,-.002]").replace("chinY=-.1195","chinY=-.1173"); open(P+'fitside.py','w').write(s)
