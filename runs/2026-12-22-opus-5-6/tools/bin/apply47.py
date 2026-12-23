exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
p='/private/tmp/claude-501/s/787324840394/scratchpad/bin/cookkeys.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r("(1915,262),(-50,4,4)","(1915,262),(-43,4,4)"); r("(1446,210),(-49,4,4)","(1446,210),(-43,4,4)")
r("(1422,175),(-77,4,2)","(1422,175),(-74,4,2)"); r("(1448,169),(-66,3,3)","(1448,169),(-61,3,3)"); r("(1466,163),(-61,3,4)","(1466,163),(-55,3,4)"); r("(1505,155),(-54,3,4)","(1505,155),(-47,3,4)"); r("(1551,147),(-48,3,4)","(1551,147),(-41,3,4)")
r("l: [1092, 547, .06]","l: [1092, 547, .02]"); r("l: [1092, 505, 0]","l: [1092, 505, -.04]"); r("r: [1211, 458, -.06]\"","r: [1222, 462, -.08]\""); r("l: [1147, 565, .02]","l: [1147, 565, -.03]"); r("r: [1245, 540, 0]","r: [1262, 545, 0]")
open(p,'w').write(s)
edits({'body.js':[
 # 筒の布は合わせ目の左右で模様がつながらないので、そこだけしわを平らにする
 ("varying vec3 vU, vV, vW, vSt, vG; varying vec2 vQ;\nvec4 cr(","varying vec3 vU, vV, vW, vSt, vG; varying vec2 vQ; varying float vFlat;\nvec4 cr("),
 ("dot(U, V) - aR.z); P += N * (aP.z + folds(aQ, vSt));","dot(U, V) - aR.z); vFlat = uAt.w > .5 ? smoothstep(0., .03, min(aP.x, uAt.z - aP.x) * aR.x) : 1.; P += N * (aP.z + vFlat * folds(aQ, vSt));   // 筒の合わせ目は左右で模様が食い違うので、しわを消して閉じる"),
 ("varying vec3 vU, vV, vW, vSt, vG; varying vec2 vQ;\nuniform vec3 uCol","varying vec3 vU, vV, vW, vSt, vG; varying vec2 vQ; varying float vFlat;\nuniform vec3 uCol"),
 ("float h = folds(q, vSt), hx = (folds(q + vec2(e, 0.), vSt) - h) / e, hy = (folds(q + vec2(0., e), vSt) - h) / e;","float h = folds(q, vSt) * vFlat, hx = (folds(q + vec2(e, 0.), vSt) * vFlat - h) / e, hy = (folds(q + vec2(0., e), vSt) * vFlat - h) / e;"),
 ("k = FACE.FACES[i].ear || 1; e.position.set(s * .0738, -.0150, -.0130)","A = FACE.FACES[i], k = A.ear || 1; e.position.set(s * .0738, -.0150 - (A.earY || 0), -.0130)"),
],'face.js':[
 ("eyeU: .0040, eyeD: .0026, noseW: .0212, noseZ: .109, mouthW: .0275, lipU: .0088, lipD: .0112, brow0: .0150, brow1: .0192, brow2: .0140, browP: .48, browT: 1, stubble: .12, shine: .2,",
  "eyeU: .0040, eyeD: .0026, noseW: .0212, noseZ: .109, mouthW: .0265, lipU: .0102, lipD: .0122, brow0: .0150, brow1: .0192, brow2: .0140, browP: .48, browT: 1, stubble: .06, shine: .5, boxy: .45, full: 1.3, ear: .80, earY: .006,"),
],'hall.js':[
 ("      put(new Piece(G, 'top').patch(8, 80, (s, t) => [47.45 + s * 1.1, mix1(2.3, 11.4, t), .0032 * smooth(s, 0, .25) * smooth(s, 1, .75) + .0004]), { ...white, paint: 'c *= 1.27;', kind: 'cookback' });\n",""),
 # 首: 上の輪は頭の中へ入れ、あごのうしろにふくらみを出さない
 ("[mix(o.N, T, .75), nx, nz, .057, .058], [add(o.HC, qrot(o.qH, [0, -.056, -.018])), nx, nz, .058, .060], [add(o.HC, qrot(o.qH, [0, -.026, -.022])), nx, nz, .053, .056]]",
  "[mix(o.N, T, .75), nx, nz, .052, .056], [add(o.HC, qrot(o.qH, [0, -.066, -.024])), nx, nz, .050, .054], [add(o.HC, qrot(o.qH, [0, -.030, -.030])), nx, nz, .040, .044]]"),
 ("smoothstep(4.05, 4.35, vG.y + .5 * (back - .8)","smoothstep(3.84, 4.02, vG.y + .5 * (back - .8)"),
 # 肩: 胴の肩先を薄くし、そでを太く・高く・うしろから出す
 ("TORSO.forEach(([yf, zf, yb, zb, a, lift], i) => ring('top', 4 + i, add(rib(yf, zf * (i > 5 ? chest(i) : 1)), mul(up, lift)), add(rib(yb, zb), mul(up, lift))",
  "TORSO.forEach(([yf, zf, yb, zb, a, lift], i) => ring('top', 4 + i, add(rib(yf, zf * (i > 5 ? chest(i) : thin(i))), mul(up, lift)), add(rib(yb, zb * thin(i)), mul(up, lift))"),
 ("const chest = i => i < 4 ?","const thin = i => i === 4 || i === 5 ? L.thin || 1 : 1, chest = i => i < 4 ?"),
 ("cuff = L.cuff || [.050, .052]; G.limb(k, add(o.S[j], qrot(o.qC, [-s * .006, -.006, 0])), o.E[j], o.W[j], o.An[j], SLEEVE(cuff), .24, w);",
  "cuff = L.cuff || [.050, .052], [fat, rise, back] = L.cap || [1, 0, 0], prof = SLEEVE(cuff).map(([t, a, d], i) => { const f = mix1(1, fat, smooth(i, 9, 4)); return [t, a * f, d * f]; }), S = add(o.S[j], qrot(o.qC, [-s * .006, rise - .006, back])); G.limb(k, S, o.E[j], o.W[j], o.An[j], prof, .24, w);"),
 ("const S = add(o.S[j], qrot(o.qC, [-s * .006, -.006, 0])), arm = sub(o.E[j], S), d = unit(arm), A = add(add(o.C, qrot(o.qC, [s * .092 * w, .006, -.008 * w])), mul(up, .8)), B = mad(S, d, .012), D = mad(S, arm, .55), prof = SLEEVE(cuff);",
  "const arm = sub(o.E[j], S), d = unit(arm), A = add(add(o.C, qrot(o.qC, [s * .092 * w, .006 + rise, back - .008 * w])), mul(up, .8)), B = mad(S, d, .012), D = mad(S, arm, .55);"),
 ("collar: true, throat: .070, neck2: .90,","collar: true, throat: .070, neck2: .90, thin: .80, cap: [1.24, .014, -.014],"),
 ("glow: [1.80, 1.56, 1.22], nape","glow: [1.80, 1.52, 1.12], nape"),
 # 帽子: ふちのうしろを頭の外まで出す
 ("const HAT = () => wear([lathe(","const HAT = () => { const cap = lathe("),
 ("308, 22).scale(1, .85, 1.20), std(new THREE.Color('#e6ebf8')","308, 22).scale(1, .85, 1.20), q = cap.attributes.position; for (let i = 0; i < q.count; i++) { const k = Math.max(0, 1 - q.getY(i) / .19); q.setZ(i, q.getZ(i) * (1 + .098 * k) - .0098 * k); } cap.computeVertexNormals(); return wear([cap, std(new THREE.Color('#e6ebf8')"),
 ("{ side: THREE.DoubleSide }), [0, .012, .007], [-.62, 0, 0]]);","{ side: THREE.DoubleSide }), [0, .012, .007], [-.62, 0, 0]]); };"),
 ("line: [.070, .068, .058, .040, .026, .010, -.008, -.020, -.026, -.056, -.070]","line: [L.face === 5 ? .066 : .070, L.face === 5 ? .063 : .068, L.face === 5 ? .054 : .058, .040, .026, .010, -.008, -.020, -.026, -.056, -.070]"),
]})
