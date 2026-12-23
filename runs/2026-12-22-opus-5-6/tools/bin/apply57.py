exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({'hall.js':[
 # パンの面が割れて見えるのは頂点を共有しない球のせい。継ぎ目は奥へ回す
 ("const s = new THREE.IcosahedronGeometry(1, 5), q = s.attributes.position, c = [], A = new THREE.Color(a)","const s = new THREE.SphereGeometry(1, 56, 36, -Math.PI / 2), q = s.attributes.position, c = [], A = new THREE.Color(a)"),
 ("china = std('#e4e2dc', .28)","china = std('#c6c5c1', .34)"),
 ("new THREE.Color(.92, .86, .76)","new THREE.Color(1.02, .84, .62)"),
 ("this.hands = [new Hand(g, L.skin), new Hand(g, L.skin)];","const palm = L.stand ? L.skin : lin(L.skin).multiply(new THREE.Color(1.06, .94, .70)); this.hands = [new Hand(g, palm), new Hand(g, palm)];"),
 ("smoothstep(10.52, 10.60, vG.y); c = mix","smoothstep(10.76, 10.84, vG.y); c = mix"), ("(vG.y - 10.55) / .08","(vG.y - 10.79) / .08"),
 ("seed: 2.7, size: 1.02, w: .98,","seed: 2.7, size: 1.02, w: .98, neck2: .88,"), ("seed: 4.1, size: 1, w: 1.05,","seed: 4.1, size: 1, w: 1.05, neck2: .88,"), ("seed: 5.9, size: .92, w: 1.02,","seed: 5.9, size: .92, w: 1.02, neck2: .88,"), ("seed: 7.7, size: 1.04, w: 1,","seed: 7.7, size: 1.04, w: 1, neck2: .90,"),
 # ひざ掛け: 左右へ三角に落ちる
 ("h = (1 - e ** 2.6) ** (1 / 2.6)","h = 1 - e ** 1.7"), ("+ .026 * Math.sin(Math.PI * s), h)","+ .012 * Math.sin(Math.PI * s), h)"),
 ("lap('#a8854f', '#5c4526', .150, [.858, -.180], [.758, -.125], 1)","lap('#a8854f', '#5c4526', .185, [.852, -.180], [.758, -.125], 1)"), ("lap('#4a3d32', '#3a2c20', .190, [.880, -.262], [.760, -.170], 4)","lap('#4a3d32', '#3a2c20', .235, [.868, -.262], [.760, -.170], 4)"),
 ("cuff: [.052, .060], yoke","cuff: [.043, .050], yoke"),
 ("sliceAt = path([[933, 684, 652, -.47, .1, .45, -.9], [952, 680, 648, -.47, .1, .7, -.7],","sliceAt = path([[933, 690, 662, -.47, .05, 1, -.15], [946, 688, 660, -.47, .05, 1, -.15], [954, 678, 648, -.47, .1, .7, -.7],"),
 ("e: [1186, 490, -.87], h: [32, 4, 0]","e: [1192, 490, -.87], h: [22, 3, 0]"),
 ("glow: [2.10, 2.10, 1.42], seed: 2.7","glow: [2.40, 2.70, 1.90], seed: 2.7"),
 ("[33.2, 8.8], [30.6, 8.1], [29.3, 7], [29.2, 6], [29.9, 5], [30.2, 4], [30.6, 3], [30.7, 2], [30.5, 1.2]], .064,","[33.2, 8.8], [31, 8.1], [29.9, 7], [29.7, 6], [30.1, 5], [30.4, 4], [30.6, 3], [30.7, 2], [30.5, 1.2]], .069,"),
]})
s=open('/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/hall.js').read(); n=s.count("'#762e23'"); print(n); open('/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/hall.js','w').write(s.replace("'#762e23'","'#763222'"))
