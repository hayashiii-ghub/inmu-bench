exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({
'face.js':[
 ("browT: .82, browD: .95","beard: .6, stubble: .3, browT: .82, browD: .95"),
 ("browT: 1.15, lip: '#84503f'","stubble: .3, browT: 1.15, lip: '#84503f'"),
],
'body.js':[
 ("{ ...HAIR[2], color: '#2f2f2a', n: 13000, k: 6, clump: .50, line: [.069, .061, .036, .010, -.012, -.026, -.031, -.032, -.032, -.060, -.074],","{ ...HAIR[2], color: '#252622', n: 13000, k: 6, clump: .50, line: [.069, .061, .034, -.002, -.030, -.044, -.048, -.046, -.038, -.060, -.074],"),
 ("{ ...HAIR[3], color: '#2a2621',","{ ...HAIR[3], color: '#26251f',"),
],
'hall.js':[
 ("- .008 * smooth(s, .93, 1) + .0008 * b + .0010 * Math.exp(","- .0015 * smooth(s, .95, 1) + .0007 * b + .0005 * Math.exp("),
 ("clamp(.20 - .30 * b + .55 * smooth(y, -.050, .030), 0, 1)","clamp(.05 - .28 * b + .95 * smooth(y, -.070, .040), 0, 1)"),
 ("glow: [1.47, 1.42, 1.24], shade: .35,","glow: [1.32, 1.22, 1.08], shade: .30, reach: [0, .10],"),
 ("glow: [2.95, 3.25, 2.70], shade: .45, ear:","glow: [2.65, 3.02, 2.50], shade: .40, neckTone: 1.4, ear:"),
 # 下の服は、上の服のすそから下だけが見える。上の服を突き抜けないよう、隠れる所を細くする
 ("[t > 1 ? 1 + (t - 1) * L.long : t, a * .94 * (t > .3 ? mix1(1, slim, smooth(t, .3, 1)) : 1), d * .9]), .035);","[t > 1 ? 1 + (t - 1) * L.long : t, a, d].map((v, m) => m ? v * (m > 1 ? .9 : .94 * (t > .3 ? mix1(1, slim, smooth(t, .3, 1)) : 1)) * (L.stand ? 1 : mix1(.62, 1, smooth(1 + (t - 1) * L.long, 1 + .45 * (L.short || 1), 1 + .78 * (L.short || 1)))) : v)), .035);"),
 (".75 * Math.exp(-(((s - k + .012 * Math.sin(t * 7 + k * 9)) / .022) ** 2))",".55 * Math.exp(-(((s - k + .012 * Math.sin(t * 7 + k * 9)) / .040) ** 2))"),
 ("sandal(lin(L.skin).multiplyScalar(.42))","sandal(lin(L.skin).multiplyScalar(.13))"),
 ("hide = std('#0d0604', .8, { side: THREE.DoubleSide })","hide = new THREE.MeshLambertMaterial({ color: '#0d0604', side: THREE.DoubleSide })"),
 ("steel = std('#121111', .7);","steel = new THREE.MeshLambertMaterial({ color: '#1b1b1a' });"),
 ("const wood = std('#1b120a', .6), leg","const wood = new THREE.MeshLambertMaterial({ color: '#22160e' }), leg"),
 ("std('#1b120a', .6)).position.set(x + s * w * .35, .31, z)","new THREE.MeshLambertMaterial({ color: '#1b120a' })).position.set(x + s * w * .35, .31, z)"),
 ("scale(.030, .034, .05), std('#5a3022', .5)); o.position.set(.452, .790, -.06);","scale(.022, .024, .04), std('#2c140d', .6)); o.position.set(.452, .786, -.07);"),
 ("under: '#8a785c', long: .97,","under: '#453b2c', long: .97,"),("under: '#8a7a5e', long: 1.05,","under: '#463c2d', long: 1.05,"),
 ("robe: '#935d40', under:","robe: '#7c4d35', under:"),("robe: '#3d3041', under:","robe: '#30263a', under:"),
 ("[1009, { e: [1243, 470, -.87], h: [-13, -20, 0] }]","[1009, { e: [1243, 470, -.87], h: [-13, -20, 0], f: [44, 12, 6, 9, -4, 55, 0, 0, 41, 78, 95] }]"),
 ("l === beam ? .022 : .008;","l === beam ? .022 : .015;"),
],
})
