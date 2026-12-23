exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
import re
S='/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/'
H=open(S+'hall.js').read(); F=open(S+'face.js').read()
def grab(p,t=H): m=re.search(p,t,re.S); assert m,p; return m.group(0)
PIE_OLD=grab(r"    const n = 150, R = 56, v = \[\], c = \[\], ix = \[\], A = lin\('#b99a83'\).*?ix\.push\(q, q \+ n \+ 1, q \+ 1, q \+ 1, q \+ n \+ 1, q \+ n \+ 2\); \}\n    \}\n")
PIE_NEW="""    // 輪かくは1009コマの画素を頭の座標(m)に直したもの。上が細く、下が広い
    const n = 150, R = 56, v = [], c = [], ix = [], A = lin('#bb9d87'), B = lin('#8f6f5a'), M = [.008, -.020], wob = (x, y, f, p) => Math.sin(x * f + p + 1.7 * Math.sin(y * f * .61 + p)) * Math.sin(y * f * .87 - p + 1.3 * Math.sin(x * f * .53));
    const rim = [[-.036, .023], [-.025, .044], [-.002, .055], [.014, .062], [.021, .055], [.038, .057], [.045, .040], [.048, .016], [.057, -.023], [.064, -.058], [.059, -.076], [.050, -.089], [.033, -.091], [.019, -.094], [.007, -.089], [-.021, -.085], [-.050, -.075], [-.042, -.057], [-.033, -.034], [-.029, -.016], [-.037, 0]].map(([x, y]) => V2(x, y)), edge = new THREE.SplineCurve([...rim, rim[0]]).getSpacedPoints(n);
    for (let i = 0; i <= R; i++) for (let j = 0; j <= n; j++) {
      const a = j / n * TAU, s = i / R, k = s * (1 + .010 * Math.sin(a * 17) + .008 * Math.sin(a * 29 + 1)), x = M[0] + (edge[j].x - M[0]) * k, y = M[1] + (edge[j].y - M[1]) * k, b = .6 * wob(x, y, 95, 1) + .22 * wob(x, y, 210, 4) + .10 * wob(x, y, 470, 2);
      v.push(x, y, .113 + .009 * Math.exp(-(x * x) / .0008 - ((y + .038) ** 2) / .0022) - 4.4 * x * x - (y > -.030 ? 1.3 : .15) * (y + .030) ** 2 - .008 * smooth(s, .93, 1) + .0008 * b + .0010 * Math.exp(-(((y + .044 + .004 * Math.sin(x * 70)) / .0022) ** 2))); const t = A.clone().lerp(B, clamp(.20 - .30 * b + .55 * smooth(y, -.050, .030), 0, 1)); c.push(t.r, t.g, t.b);
      if (i < R && j < n) { const q = i * (n + 1) + j; ix.push(q, q + 1, q + n + 1, q + 1, q + n + 2, q + n + 1); }
    }
"""
FOOT_OLD=grab(r"  \[\[-1, \.404, \.115\], \[1, \.514, -\.08\]\]\.forEach\(\(\[d, x, tilt\]\) => \{.*?scene\.add\(f\);\n  \}\);\n")
FOOT_NEW="""  [[.404, [[-.0025, .005], [.012, .017], [.018, .038], [.019, .054], [0, .070], [-.025, .086], [-.034, .063], [-.033, .036], [-.020, .011]], [[-.008, .121], [-.0145, .150], [-.012, .182], [.002, .209], [.0226, .2228], [.045, .213], [.060, .185], [.0655, .150], [.057, .116], [.040, .101], [.015, .103]],
    [[-.022, .018], [.014, .026], [.022, .060], [.046, .098], [.058, .150], [.048, .195], [.022, .214], [-.002, .195], [-.008, .150], [-.010, .110], [-.027, .082], [-.031, .045]], [[.0344, .2235, .0140], [.0585, .2070, .0098], [.0672, .1870, .0074], [.0700, .1720, .0052]]],
  [.514, [[-.0077, .005], [.010, .015], [.0204, .044], [.018, .066], [.0086, .088], [-.012, .070], [-.0328, .054], [-.030, .032], [-.020, .012]], [[-.0226, .106], [0, .113], [.0115, .137], [.014, .165], [.0115, .189], [-.001, .207], [-.0125, .2115], [-.030, .196], [-.0415, .160], [-.040, .122]],
    [[-.016, .016], [.014, .024], [.018, .060], [.008, .100], [.010, .150], [.006, .188], [-.012, .203], [-.028, .188], [-.037, .150], [-.034, .110], [-.026, .075], [-.030, .045]], [[-.0254, .2065, .0132], [-.0400, .1945, .0082], [-.0440, .1810, .0060]]]].forEach(([x, heel, front, shank, toes]) => {
    const f = new THREE.Group(), add3 = (geo, m, p = [0, 0, 0]) => { const o = new THREE.Mesh(geo, m); o.position.set(...p); o.castShadow = o.receiveShadow = true; f.add(o); };
    add3(slab(front, .008), rubber); add3(slab(heel, .014), rubber); add3(slab(shank, .030), strapHide, [0, 0, -.034]); for (const [a, b, r] of toes) add3(new THREE.SphereGeometry(r, 20, 14), pink, [a, b, -.012]);
    f.position.set(x, .737, .006); f.rotation.set(-.05, 0, 0); scene.add(f);
  }); { const o = new THREE.Mesh(new THREE.SphereGeometry(1, 20, 14).scale(.030, .034, .05), std('#5a3022', .5)); o.position.set(.452, .790, -.06); scene.add(o); }
"""
CUT_OLD="[...p, half - .010 - .30 * clamp(tip - dot(q, sy), 0, .16) - dot(q, sx) * s -"
edits({
'face.js':[
 ("vec3(.030, .007, .006) * mix(1., 1.9, uHall); float th","vec3(.030, .007, .006) * mix(1., 1.2, uHall); float th"),
 ("+ .0005 * pow(abs(w - .5) * 2., 4.) + (ax > .0083 && ax < .0148 ? .0009 : 0.) : mouthY","+ (.0005 * pow(abs(w - .5) * 2., 4.) + (ax > .0083 && ax < .0148 ? .0009 : 0.)) * (1. - uHall) : mouthY"),
 ("* smoothstep(-.16, .06, edge) *","* mix(smoothstep(-.16, .06, edge), 1., .8 * uHall) *"),
 ("sign(h.x) * (w - .5) * .7,","sign(h.x) * (w - .5) * .7 * (1. - uHall),"),
 ("+ smoothstep(.9885, .9935, dot(R, b))) * iris;","+ smoothstep(.9885, .9935, dot(R, b))) * iris * mix(1., .10, uHall);"),
 ("vec3(.024, .015, .011), uHall), clamp(bm * browD * mix(1., 1.05, uHall)","vec3(.032, .021, .015), uHall), clamp(bm * browD * mix(1., .94, uHall)"),
 # たれは下くちびるから下。口の両わきでは口角の高さまで
 ("* step(.02, r.z); c = mix(c, vec3(.33, .145, .008) * (.75 + .5 * noise(vec3(p.xy * 300., 1.))), mess * .92);","* step(.02, r.z) * smoothstep(.0012, -.0012, r.y - mouthLine(q.x) - .008 * smoothstep(mouthW * .95, mouthW * 1.12, q.x)); c = mix(c, vec3(.34, .150, .008) * (.86 + .28 * noise(vec3(p.xy * 90., 1.))), mess * .94);"),
 ("hR = mix(hR, .34, lips);","hR = mix(hR, .34, lips); hR = mix(hR, .26, mess);"),
 ("browT: 1.5 }",None) if False else ("open: .45, browT: 1.5","open: .45, browT: 1.05"),
 ("browT: 1.5, lip: '#84503f'","browT: 1.15, lip: '#84503f'"),
 ("open: .14, browT: 1.6, browD: 1.1","open: .14, browT: .82, browD: .95"),
 ("brow2: .0112, browT: 1.5","brow2: .0112, browT: .98"),
],
'body.js':[
 ("{ ...HAIR[2], n: 13000, k: 6, clump: .50, line: [.066, .058, .034, .014, -.004, -.016, -.022, -.024, -.028, -.060, -.074],","{ ...HAIR[2], color: '#2f2f2a', n: 13000, k: 6, clump: .50, line: [.069, .061, .036, .010, -.012, -.026, -.031, -.032, -.032, -.060, -.074],"),
 ("r = 1 - .50 * smooth(Math.abs(p[0]), .026, .068);","r = 1 - .36 * smooth(Math.abs(p[0]), .026, .068);"),
 ("line: [.063, .046, .010, -.006, -.018, -.026, -.030, -.031, -.034, -.060, -.072],\n    style","line: [.068, .051, .014, -.005, -.018, -.026, -.030, -.031, -.034, -.060, -.072],\n    style"),
 ("{ ...HAIR[3], color: '#231f1a',","{ ...HAIR[3], color: '#2a2621',"),
],
'hall.js':[
 # 肩: 切り口は、カメラから見て胴着の縁に重なる向きにする
 (CUT_OLD,"[...p, half - .010 - .30 * clamp(tip - dot(q, sy), 0, .16) + dot(q, sz) * slant - dot(q, sx) * s -"),
 ("      if (L.square) for (let i = 0; i < 16; i++) for (let c = 0; c < 20; c++) { const p = G.get(k, i, c), q = sub(p, o.C);","      const look = sub(o.S[j], [0, EYE, dolly(n ?? 933)[0]]), slant = clamp(s * dot(look, sx) / dot(look, qrot(o.qC, [0, 0, 1])), -.7, .7);\n      if (L.square) for (let i = 0; i < 16; i++) for (let c = 0; c < 20; c++) { const p = G.get(k, i, c), q = sub(p, o.C);"),
 # 織り目は、この距離では動画にも見えない
 ("wool(L.top, { weave: L.weave ?? .3,","wool(L.top, { weave: L.weave ?? .10,"),("wool(L.sleeve, { weave: L.weave ?? .3,","wool(L.sleeve, { weave: L.weave ?? .10,"),
 ("setback: .018, weave: .35, creases","setback: .018, weave: .08, creases"),
 ("lin(L.palm || L.skin).multiply(new THREE.Color(1.06, .94, .70))","lin(L.palm || L.skin).multiply(new THREE.Color(...(L.tan || [1.06, .94, .70])))"),
 ("kind: 'shin', skin: true, weave: 0, seed: 3 });\n    if (head)","kind: 'shin', skin: true, weave: 0, seed: 3 });\n    if (head)") if False else ("L.legs ? wool(L.legs, { seed: L.seed + (k === 'lr') * 7 }) : { color: L.skin,","L.legs ? wool(L.legs, { seed: L.seed + (k === 'lr') * 7 }) : { color: lin(L.skin).multiplyScalar(2.1),"),
 # 上着の丈
 ("[t, t > .3 ? a * mix1(1, slim, smooth(t, .3, 1)) : a, d]), .05);","[t > 1 ? 1 + (t - 1) * (L.short || 1) : t, t > .3 ? a * mix1(1, slim, smooth(t, .3, 1)) : a, d]), .05);"),
 ("{ who: 1, glow: [2.30, 2.55, 1.80], fill: .08,","{ who: 1, glow: [2.30, 2.55, 1.85], fill: .08, shade: .8, tan: [3.0, 3.3, 2.8], short: .60,"),
 ("under: '#8a785c', long: 1.24, skin: '#ad7a6c', feet: true, seat: [[-.58, .50, -1.2], [-.57, .50, -.82], [-.57, .09, -.82]],","under: '#8a785c', long: .97, skin: '#ad7a6c', feet: true, seat: [[-.58, .50, -1.2], [-.57, .50, -.82], [-.58, .09, -.93]],"),
 ("{ who: 2, glow: [1.35, 1.20, .90],","{ who: 2, glow: [1.47, 1.42, 1.24], shade: .35, short: .84,"),
 ("robe: '#1c0608', under: '#8a7a5e', long: 1.24, skin: '#b17e6d', feet: true, seat: [[-.02, .50, -1.2], [-.02, .50, -.82], [-.02, .09, -.82]],","robe: '#340f10', under: '#8a7a5e', long: 1.05, skin: '#b17e6d', feet: true, seat: [[-.02, .50, -1.2], [-.02, .50, -.82], [-.055, .09, -.93]],"),
 ("straps: [[[[27, 4.8], [30, 6.5], [31, 9], [31, 11], [31, 12.6]], .075, .012, 3, '#0d253a', 'robe']],","straps: [[[[21, 4.8], [18, 6.5], [17, 8], [17, 9.6], [17, 11]], .072, .012, 3, '#0d253a', 'robe']],"),
 # 人3: 右手は杯を握ったまま下がり、最後は杯と器の陰に入る
 ("r: [814, 690, -.48], rh: [.40, -.20, .88, .9, 0, -.4, .3, .3, .1, .3], l: [1062, 690, -.54], f:","r: [818, 677, -.50], rh: [.80, -.35, -.25, .35, .85, .1, .62, .5, .05, .6], l: [1062, 690, -.54], f:"),
 ("h: [0, -3, 0], r: [822, 700, -.52], l: [1066, 694, -.54], rp: [-.4, -1, -.2] }], [1007, { r: [838, 736, -.66], l: [1050, 736, -.66], rp: [-.35, -.2, -1], lp: [.35, -.2, -1] }], [1027,","h: [0, -3, 0], r: [814, 689, -.52], l: [1066, 694, -.54], rp: [-.45, -1, -.1] }], [1007, { r: [812, 701, -.55], l: [1050, 736, -.66], lp: [.35, -.2, -1] }], [1016, { r: [804, 716, -.58] }], [1027,"),
 # 人4
 ("{ who: 3, glow: [2.95, 3.10, 2.30], nape: true,","{ who: 3, glow: [2.95, 3.25, 2.70], shade: .45, ear: [1.2, 1.05, 1], nape: true,"),
 ("top: '#483f3a', sleeve: '#ab8459',","top: '#3b332e', sleeve: '#c49a6a',"),
 ("    straps: [[[[45, 7], [41, 8.6], [36.5, 9.2], [33, 9], [30.2, 8.1], [29.1, 7], [29, 6], [29.6, 5], [29.9, 4], [30, 3], [30, 2.4]], .054, .006, 1.6, '#69332b']],\n",
  "    panel: { color: '#69332b', h: .007, creases: [.24, .46, .70, .88], rows: [[41, 10.9, 41.5, 8.4], [37.5, 11, 38.5, 8.2], [35, 10.8, 36.4, 8], [32.4, 10.4, 35.4, 7.8], [30.4, 9.95, 35, 7.5], [28.4, 9.4, 34.8, 7.1], [27.4, 8.8, 34.7, 6.6], [26.9, 8.1, 34.6, 6.1], [26.8, 7.1, 34.6, 5.4], [26.7, 6.1, 34.4, 4.8], [26.3, 5, 34, 4.1], [26.2, 4, 33.6, 3.3], [26.2, 3, 33.4, 2.5], [26.2, 2, 33.4, 1.6]] },\n"),
 ("[1006, { c: [1252, 566, -.92], e: [1223, 484, -.87], h: [-40, -3, 0], f: [8, -2, 0, 1, 4, 0, -20, 0, 9, 0, 10] }], [1012, { c: [1256, 570, -.92], b: [4, -16, 0], e: [1250, 474, -.87], h: [0, -26, 0],","[1006, { c: [1252, 566, -.92], e: [1220, 482, -.87], h: [-38, -5, 0], f: [8, -2, 0, 1, 4, 0, -20, 0, 9, 0, 10] }], [1009, { e: [1243, 470, -.87], h: [-13, -20, 0] }], [1012, { c: [1256, 570, -.92], b: [4, -16, 0], e: [1250, 471, -.87], h: [0, -28, 0],"),
 ("e: [1245, 486, -.89], h: [-2, -34, -3] }]] },","e: [1245, 483, -.89], h: [-2, -38, -3] }]] },"),
 ("e: [1226, 481, -.87], h: [-38, 0, 0],","e: [1220, 481, -.87], h: [-36, 0, 0],"),
 # 人5
 ("{ who: 4, glow: [1.78, 1.43, 1.05],","{ who: 4, glow: [2.75, 2.28, 1.78], shade: .35, ear: [1.7, 1.5, 1.3], short: .66,"),
 ("under: '#747f67', long: 1.13,","under: '#747f67', long: .95,"),
 ("e: [1745, 456, -.50], h: [-26, -12, 5], f: [40,","e: [1744, 452, -.50], h: [-26, -12, 5], f: [40,"),
 ("e: [1790, 455, -.50] }], [1027, { c: [1818, 594, -.54], e: [1802, 460, -.50],","e: [1784, 448, -.50] }], [1027, { c: [1818, 594, -.54], e: [1799, 455, -.50],"),
 ("      put(new Piece(G, 'robe').patch(40, 70, (s, t) => [mix1(33, 46, s), mix1(1, 12.6, t), .016 * smooth(s, 0, .04) * smooth(t, 1, .98) + .001]), vest);\n",""),
 ("    more: (G, put, wool) => {\n      // 前のあいた胴着と","    // 胴着のすそは、いすの横へまっすぐ垂れる。933コマの輪かくを [画素u, 画素v] で左右に写した\n    drapes: () => { const side = [[[1622, 745], [1612, 790], [1611, 835], [1608, 885], [1604, 935], [1599, 985]], [[1640, 745], [1650, 790], [1654, 840], [1653, 890], [1650, 940], [1646, 986]]].map(k => curve(k.map(([u, v], b) => ({ b, v: px(933, u, v, -.42) })))); return { tail: { cols: 10, color: '#12343d', lin: '#0a2126', edge: .0014, folds: [.0008, .003, .003], cut: Array.from({ length: 11 }, (_, i) => [i * .045, .10]), still: (i, j) => mad(mix(side[0](i / 2), side[1](i / 2), j / 10), [0, 0, 1], .010 * Math.sin(j * 1.3 + i * .1)) } }; },\n    more: (G, put, wool) => {\n      // 前のあいた胴着と"),
 ("vec3(.37, .155, .007) * (.80 + .30 * n2(q * 60.))","vec3(.38, .140, .003) * (.80 + .30 * n2(q * 60.))"),
 ("d.tone([1, 1, 1]); d.head.userData.U.uMess","d.tone([1, 1, 1], f.L.ear); d.head.userData.U.uMess"),
 # 床: 手前ほど暗く赤い
 ("vec3 c = mix(vec3(.168, .093, .053), vec3(.215, .132, .081), r) * (1. + .30 * b + .16 * s);","vec3 c = mix(vec3(.168, .093, .053), vec3(.215, .132, .081), r) * (1. + .30 * b + .16 * s) * mix(vec3(1.26, 1.19, 1.11), vec3(.74, .62, .51), smoothstep(-2.4, -.4, vWp.z));"),
 ("c = mix(c, vec3(.17, .14, .11), j * .55);","c = mix(c, vec3(.17, .14, .11), j * .38);"),
 # もや: いちばん明るいのは窓の上半分で、弓形の上ではない
 (".40 * exp(-x * x / .07 - pow((P.y - 2.62) / .22, 2.))",".34 * exp(-x * x / .07 - pow((P.y - 2.45) / .24, 2.))"),
 ("* smoothstep(0., .55, y) * smoothstep(1., .9, y), 1.); }' }));","* smoothstep(0., .50, y) * smoothstep(.96, .66, y), 1.); }' }));"),
 # 食卓の上
 ("vec3 k = mix(vec3(1.), vec3(.74, .77, .82), s); reflectedLight.directDiffuse *= k; reflectedLight.indirectDiffuse *= k; }')",
  "vec3 k = mix(vec3(1.), vec3(.74, .77, .82), s);\\n  // 物の底に接する影 [x, z, 半径]\\n  const vec3 C[11] = vec3[11](vec3(-.471, -.255, .046), vec3(-.250, -.273, .040), vec3(-.842, -.335, .075), vec3(-.572, -.51, .076), vec3(-.004, -.50, .082), vec3(.052, -.23, .084), vec3(.817, -.27, .080), vec3(-.672, -.131, .028), vec3(-.696, -.42, .028), vec3(.663, -.24, .028), vec3(-.164, -.47, .032)); float u = 0.; for (int i = 0; i < 11; i++) u = max(u, smoothstep(C[i].z + .034, C[i].z - .004, length(vQ - C[i].xy - vec2(0., .010)))); k *= 1. - .62 * u; reflectedLight.directDiffuse *= k; reflectedLight.indirectDiffuse *= k; }')"),
 ("pewter = std('#b9b9b4', .40, { metalness: .8, envMapIntensity: 2.3 }), clay = std('#7e4e32', .42), steel = std('#2f2d2b', .95);","pewter = std('#b9b9b4', .40, { metalness: .8, envMapIntensity: 3 }), clay = std('#a57359', .42), steel = std('#121111', .7);"),
 ("[.036, 0], [.037, .005], [.020, .013], [.0085, .024], [.0080, .040], [.0125, .050], [.0085, .058], [.015, .066], [.030, .078], [.0375, .100],","[.036, 0], [.037, .005], [.031, .011], [.018, .022], [.0105, .036], [.0095, .050], [.0125, .062], [.022, .074], [.0325, .088], [.0375, .108],"),
 ("const o = mesh(cup, pewter); o.position.set(p[0], TOP, p[2]);","const o = mesh(cup, pewter), e = new THREE.Mesh(new THREE.TorusGeometry(.0392, .0013, 6, 56).rotateX(Math.PI / 2), brim); e.position.y = .152; o.add(e); o.position.set(p[0], TOP, p[2]);"),
 ("  const goblet = (p, s = .77) =>","  const brim = std('#e8e6e0', .4, { emissive: '#4a4844' }), goblet = (p, s = .77) =>"),
 # 丸パン: 角の丸い箱に近い形。右側は切り口で白い
 ("const lump = (r, a, b, bump, f, o = {}) =>","const lump = (r, a, b, bump, f, o = {}, sq = 1, cut = 0) =>"),
 ("k = 1 + bump * (n + .4 * m); q.setXYZ(i, x * r[0] * k, Math.max(y, -.55) * r[1] * k, z * r[2] * k); const t = A.clone().lerp(B, clamp(.34 + .45 * y + .5 * n + .4 * m, 0, 1)); c.push(t.r, t.g, t.b);","k = 1 + bump * (n + .4 * m), box = v => Math.sign(v) * Math.abs(v) ** sq, w = cut * smooth(x, .10, .75); q.setXYZ(i, box(x) * r[0] * k, Math.max(box(y), -.55) * r[1] * k, box(z) * r[2] * k); const t = A.clone().lerp(B, clamp(.34 + .45 * y + .5 * n + .4 * m + .25 * cut - 1.2 * w, 0, 1)).multiplyScalar(1 + 1.5 * w); c.push(t.r, t.g, t.b);"),
 ("bread([-.2505, 0, -.265], [.056, .042, .048], .052, '#e6be7c', '#a8622a'); bread([-.293, 0, -.262], [.029, .030, .030], .062, '#e8bd70', '#b06a24');","lump([.055, .036, .042], '#e4c48c', '#9c5426', .05, 3.6, {}, .74, 1).position.set(-.243, TOP + .060, -.265); bread([-.290, 0, -.255], [.021, .022, .022], .079, '#ecca90', '#b8743a');"),
 # 食パン
 ("a = lin('#ddcb74'), b = lin('#d8d0ac');","a = lin('#ecd68c').multiplyScalar(1.35), b = lin('#e6ddc0').multiplyScalar(1.45);"),
 ("hide = std('#120a06', .45, { side: THREE.DoubleSide })","hide = std('#0d0604', .8, { side: THREE.DoubleSide })"),
 ("rubber = std('#1d1e1a', .75), strapHide = std('#1a0d08', .5)","rubber = std('#2c2f27', .8), strapHide = std('#170d09', .7)"),
 (FOOT_OLD,FOOT_NEW),(PIE_OLD,PIE_NEW),
],
})
