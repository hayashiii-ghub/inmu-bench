exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
L=lambda c:((c/255+.055)/1.055)**2.4 if c>10 else c/255/12.92
G=lambda v:round(255*(1.055*min(1,v)**(1/2.4)-.055 if v>.0031308 else 12.92*v))
def m(h,k): return '#'+''.join('%02x'%G(L(int(h[i:i+2],16))*k[j]) for j,i in enumerate((1,3,5)))
edits({'body.js':[
 ("const out = cross(n, d); this.ring(k, i, mad(o, out, pad * w), mul(n, rx * w), mul(out, (rz - pad * .8) * w));",
  "const out = cross(n, d); this.ring(k, i, mad(o, out, pad * w), mul(n, rx * w), mul(out, (rz - pad * .8) * w));\n      // 深く曲げると内側の輪どうしが突き抜けるので、関節の二等分面で止める\n      if (sharp > .25 && t !== 1) { const q = unit(add(d1, d2)), g = t < 1 ? -1 : 1, m = .004 + .02 * Math.abs(t - 1); for (let j = this.s[k].cols; j--;) { const p = this.get(k, i, j), s = dot(sub(p, b), q) * g; if (s < m) this.put(k, i, j, mad(p, q, (m - s) * g)); } }"),
 ("const bob = (part, hem, nape, lift, wave, back = .3) => (p, n, a, y) => {","const bob = (part, hem, nape, lift, wave, back = .3, fall = 0) => (p, n, a, y) => {"),
 ("low = mix(hem, nape, smooth(u, 75, 130)), arc","low = typeof hem === 'function' ? hem(u) : mix(hem, nape, smooth(u, 75, 130)), arc"),
 ("[s * 2 * f, .1 * f, -back * f]), q => 2 + 9","[s * (2 - fall) * f, (.1 - fall) * f, -back * f]), q => 2 + 9"),
],'face.js':[
 ("uniform float uMess, uHall, uFill;","uniform float uMess, uHall, uFill, uShade;"),
 ("uFill: { value: 0 }, uGlow","uFill: { value: 0 }, uShade: { value: 1 }, uGlow"),
 ("uHall * (1. - min(1., cheekT * 1.12)))","uHall * uShade * (1. - min(1., cheekT * 1.12)))"),
],'hall.js':[
 ("d.head.userData.U.uFill.value = f.L.fill ?? .2;","d.head.userData.U.uFill.value = f.L.fill ?? .2; d.head.userData.U.uShade.value = f.L.shade ?? 1;"),
 ("const palm = L.stand ? L.skin : lin(L.skin)","const palm = L.stand ? L.skin : lin(L.palm || L.skin)"),
 ("new THREE.Color(1.02, .84, .62)), lin: L.skin","new THREE.Color(1.02, .84, .62)).multiplyScalar(L.throat || 1), lin: L.skin"),
 # 人1
 ("glow: [2.85, 2.95, 2.35], fill: 0, seed: 1.3, size: 1,",f"glow: [2.85, 2.95, 2.35], fill: 0, shade: .4, throat: 1.7, palm: '{m('#a3786a',(1.3,1.6,1.9))}', bell: .15, seed: 1.3, size: 1,"),
 ("sleeve: '#697885', cuff: [.050, .084]",f"sleeve: '{m('#697885',(1.15,1.17,1.2))}', cuff: [.050, .056]"),
 ("smoothstep(3.0, 3.2, vG.y), smoothstep(.09, .12, abs(q.x))","smoothstep(3.7, 3.9, vG.y), smoothstep(.09, .12, abs(q.x))"),
 ("color: '#6c7664', lin: '#262b21'",f"color: '{m('#6c7664',(.72,.72,.73))}', lin: '#262b21'"),
 ("cut: [[0, .45], [.036, .60], [.072, .78], [.108, .94], [.148, 1.09], [.188, 1.20], [.228, 1.29], [.268, 1.37], [.308, 1.45], [.348, 1.53], [.388, 1.61], [.425, 1.68]]","cut: [[0, .45], [.036, .60], [.074, .78], [.114, .95], [.156, 1.10], [.198, 1.22], [.240, 1.31], [.282, 1.40], [.324, 1.48], [.366, 1.56], [.408, 1.65], [.450, 1.73]]"),
 ("const hem = u => { const a = Math.abs(u * 2 - 1); return .97 - .03 * smooth(a, 0, .5) - .34 * smooth(a, .52, 1); };","const hem = u => run([[.90], [.91], [.95], [.96], [.80], [.56], [.47]], Math.abs(u * 2 - 1))[0];"),
 ("d, -.016 * Math.cos(t)); };","d, -.028 * Math.cos(t)); };"),
 ("r: [487, 587, -.50], rh: [.93, .36, .05, -.3, .8, -.3, .72, .45, .05, .05]","r: [487, 590, -.50], rh: [.93, .36, .05, -.3, .8, -.3, .72, .45, .05, .05]"),
 ("[944, { r: [477, 587, -.50], rh: [.90, .42, .05, -.3, .8, -.3, .80, .45, .05, .6] }], [952, { c: [410, 585, -.52], e: [456, 503, -.50], r: [466, 587, -.49],","[945, { r: [485, 602, -.50], rh: [.93, .36, .05, -.3, .8, -.3, .74, .45, .05, .05] }], [949, { rh: [.86, .48, .05, -.3, .8, -.3, .85, .4, .03, .88] }], [952, { c: [410, 585, -.52], e: [456, 503, -.50], r: [472, 603, -.49],"),
 ("[970, { r: [424, 600, -.48],","[966, { r: [447, 605, -.48],"), ("r: [390, 607, -.50], rp: [.35, -.65, .68]","r: [402, 612, -.50], rp: [.35, -.65, .68]"),
 ("r: [340, 620, -.52], rp: [.38, -.70, .60]","r: [351, 616, -.52], rp: [.38, -.70, .60]"), ("[1005, { c: [235, 596, -.52]","[1004, { r: [294, 628, -.44], rp: [.16, -.58, .80] }], [1005, { c: [235, 596, -.52]"),
 ("r: [272, 640, -.42], rp: [.12, -.55, .83], l: [272, 702","r: [286, 637, -.42], rp: [.12, -.55, .83], l: [272, 702"), ("[1008, { r: [222, 660, -.40],","[1009, { r: [214, 663, -.40],"),
 ("folds: [L.stand ? .0022 : .0052, .012, .008], seed: L.seed + j * 5 + 2","folds: L.bell ? [.0045, .006, .004] : [L.stand ? .0022 : .0052, .012, .008], seed: L.seed + j * 5 + 2"),
 ("      // 広いそで口は重みで下がる\n","      // 手を上げると、広いそでの下側だけがひじへ向かって垂れる\n      if (L.bell) { const slope = L.bell * Math.abs(unit(sub(o.W[j], o.E[j]))[1]); for (let i = 8; i < 16; i++) { const P = Array.from({ length: 20 }, (_, c) => G.get(k, i, c)), m = mul(P.reduce(add), 1 / 20); P.forEach((p, c) => { p[1] -= slope * smooth(i, 7, 12) * smooth((m[1] - p[1]) / len(sub(p, m)), -.3, .9); G.put(k, i, c, p); }); } }\n      // 広いそで口は重みで下がる\n"),
 ("for (const l of [beam, key]) { l.castShadow = true;","for (const l of [beam, key]) { l.castShadow = true;"),
 ("l.shadow.normalBias = .008; Object.assign","l.shadow.normalBias = l === beam ? .022 : .008; Object.assign"),
]})
