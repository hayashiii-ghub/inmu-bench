exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({'face.js':[
 # 輪かく（5人とも動画の目印から測った半幅に合わせた）
 ("faceW: 0.97, jawW: 0.98, chinW: 1, chinY: -0.107,","faceW: .9525, jawW: .92, chinW: .58, chinY: -.1059,"),
 ("{ ...BASE, brown: 1, faceW: 1, jawW: 0.98, chinW: 1, chinY: -0.1115,","{ ...BASE, brown: 1, faceW: 1.005, jawW: .7925, chinW: .42, chinY: -.1032,"),
 ("{ ...BASE, brown: 1, faceW: 1.03, jawW: 1, chinW: 1.05, chinY: -0.115,","{ ...BASE, brown: 1, faceW: 1.0125, jawW: .955, chinW: .85, chinY: -.1064,"),
 ("faceW: 0.98, jawW: 0.97, chinW: 1, chinY: -0.106,","faceW: .9925, jawW: .97, chinW: .45, chinY: -.106,"),
 ("FACES.push({ ...FACES[1], faceW: 1, jawW: .98, chinY: -.114,","FACES.push({ ...FACES[1], faceW: .985, jawW: .85, chinW: .50, chinY: -.1055,"),
 # 食堂の柔らかい光では、くぼみと顔の横の暗さを弱める
 ("uniform float uMess; uniform vec3 uSkin,","uniform float uMess, uHall; uniform vec3 uSkin,"),
 ("hAO = clamp(1. - ao * .8, .16, 1.);","hAO = clamp(1. - ao * mix(.8, .42, uHall), .16, 1.);"),
 ("c *= mix(vec3(.56, .46, .42), vec3(1.), smoothstep(.08, .82, face_));","c *= mix(vec3(1.), mix(vec3(.56, .46, .42), vec3(1.), smoothstep(.08, .82, face_)), 1. - uHall);"),
 ("uMess: { value: 0 }, uMole","uMess: { value: 0 }, uHall: { value: 0 }, uMole"),
 ],
 'stage.js':[("d.head.userData.U.uMess.value = 0;","d.head.userData.U.uMess.value = d.head.userData.U.uHall.value = 0;")],
 'hall.js':[
 ("d.head.userData.U.uMess.value = f.L.who === 4 ? 1 : 0;","d.head.userData.U.uMess.value = f.L.who === 4 ? 1 : 0; d.head.userData.U.uHall.value = 1;"),
 ("const own = L.who === undefined && makeFace(L.face, short, FACE.KEYS[0]); if (own) own.add(...ear(L.face));","const own = L.who === undefined && makeFace(L.face, short, FACE.KEYS[0]); if (own) { own.add(...ear(L.face)); own.userData.U.uHall.value = 1; }"),
 ],
 'body.js':[
 ("line: [.070, .068, .058, .040, .024, .004, -.018, .016, .018, -.040, -.062], stubble: 1, scalp: .74 }","line: [.063, .062, .055, .040, .024, .004, -.018, .016, .018, -.040, -.062], stubble: 1, scalp: .90 }"),
 ]})
