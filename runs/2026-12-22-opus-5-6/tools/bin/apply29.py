exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({'dance.js':[
 ("[[-.028, .200, -.105], [1, -.12, .10], [-1, .03, -.22]","[[-.058, .205, -.112], [1, -.42, .05], [-1, .03, -.22]"),
 ("[[-.015, .212, -.105], [.316, -.454, .038]","[[-.040, .212, -.110], [.316, -.454, .038]"),
 ("[wide, half, fold] = ['wide', 'half', 'fold']","[wide, half, fold, late] = ['wide', 'half', 'fold']"),
 ("  [b + .59, { p: [o + s * .07, .915, 0], r: [0, -5, 0],","  [b + .59, { ...(late && { a: late }), p: [o + s * .07, .915, 0], r: [0, -5, 0],"),
 ("const LOW = ['toss', 'low', 'low'];","const LOW = ['wide', 'low', 'low', 'toss'];"),
 ("// 2回目の横ステップ。腕を前へ投げ出す","// 2回目の横ステップで、開いた腕を前へ下ろす途中"),
 ],
 'body.js':[
 # 靴底は甲と一体にし、かかとだけを別の部品にする
 ("  const rows = [[.224, .001, -.074, -.071], [.218, .015, -.081, -.061], [.195, .029, -.084, -.049], [.155, .0415, -.085, -.035], [.110, .0455, -.085, -.016], [.065, .041, -.083, .003], [.028, .0365, -.075, .027],",
  "  const rows = [[.224, .001, -.077, -.074], [.218, .016, -.087, -.062], [.195, .031, -.0892, -.048], [.155, .0425, -.0895, -.034], [.110, .0455, -.0895, -.016], [.065, .041, -.0875, .003], [.028, .0365, -.077, .027],"),
 ("sole: slab(.040, .23, .0020, -.0895, .0055), heel: slab(-.093, -.030, -.0005, -.0895, .036) };","slab, heel: slab(-.090, -.028, -.0035, -.0895, .036) };"),
 ("[SHOE.shaft, leather], [SHOE.sole, rubber], [SHOE.heel, rubber]","[SHOE.shaft, leather], [SHOE.heel, rubber]"),
 # 上着
 ("const J = [.0014, .0075, .0055]","const J = [.0014, .0056, .0055]"),
 ("raise * [.070, .062, .045, .026, .010, 0, 0, 0, 0, 0][i]","raise * [.092, .080, .056, .032, .012, 0, 0, 0, 0, 0][i]"),
 ("c3 = hip(.13 + .07 * raise)","c3 = hip(.13 + .092 * raise)"),
 ("(1 - [.34, .20, .06][i] * smooth(rim, 6, 0) ** 2)","(1 - [.15, .05, 0][i] * smooth(rim, 5, 0) ** 2)"),
 ("open = Math.max(near * (.2 + .8 * bow), high * .55) * (1 - inv)","open = Math.max(near * (.2 + .8 * bow), high * .42) * (1 - inv)"),
 (".30 * smooth(rim, 11, 0) * (1 - inv)",".10 * smooth(rim, 9, 0) * (1 - inv)"),
 ("float s = max(line(side, .0012) * step(vG.y, 8.), line(mid, .0012) * step(vG.y, 10.4)); c *= 1. - .45 * s; cAO *= 1. - .3 * line(side, .004) * step(vG.y, 8.);`",
  "float s = max(line(side, .0012) * step(vG.y, 8.), .35 * line(mid, .0012) * step(vG.y, 10.4)), vent = smoothstep(1.75, 1.6, vG.y) * smoothstep(.0045, .0005, mid - .007 * (1.75 - vG.y)); c *= 1. - .45 * s; c *= 1. - .82 * vent; cAO *= (1. - .3 * line(side, .004) * step(vG.y, 8.)) * (1. - .6 * vent);`"),
 ],
 'stage.js':[
 ("float rough = roughness, gloss = 1.; vec2 bump","float rough = roughness, gloss = 1., soak = 0.; vec2 bump"),
 ("float sh = shade(vWp, normalize(vWn)); reflectedLight.indirectSpecular *= gloss; reflectedLight.indirectDiffuse *= sh; reflectedLight.directDiffuse *= sh;","float sh = shade(vWp, normalize(vWn)), dif = mix(sh, 1., soak); reflectedLight.indirectSpecular *= gloss; reflectedLight.indirectDiffuse *= dif; reflectedLight.directDiffuse *= dif;"),
 ("c = mix(c, vec3(.36, .44, .40), seam * .55);","c = mix(c, vec3(.36, .44, .40), seam * .34);"),
 ("  c *= .66; gloss = 2.0;","  c *= vec3(.40, .62, .64); gloss = 2.9; soak = .55;"),
 ("dome('c = c * vec3(1.09, 1.14, 1.19);')","dome('vec2 sp = d.xz / (max(d.y, 0.) + .16); float puff = fbm(sp * vec2(1.7, 1.2) + 2.); c = c * vec3(1.035, 1.06, 1.135) * (1. + .13 * puff);')"),
 ],
 'face.js':[
 ("uniform float uMess, uHall; uniform vec3 uSkin,","uniform float uMess, uHall; uniform vec3 uGlow, uSkin,"),
 ("vec3 c = uSkin * mix(vec3(1.), vec3(1.78, 1.68, 1.36), uHall * (1. - shine));","vec3 c = uSkin * mix(vec3(1.), uGlow, uHall);"),
 ("* (.94 + .08 * noise(n * 90.)) * mix(.24, 1., shine);","* (.94 + .08 * noise(n * 90.)) * mix(.24, 1., shine) * mix(1., .5, uHall);"),
 ("uHall: { value: 0 }, uMole:","uHall: { value: 0 }, uGlow: { value: new THREE.Vector3(1.78, 1.68, 1.36) }, uMole:"),
 ],
 'hall.js':[
 ("put(SHOE.sole.clone().scale(1.06, 1, .80), hide); put(SHOE.heel.clone().scale(1.05, 1, .86), hide);","put(SHOE.slab(-.1, .23, .0035, -.0885, .0085).scale(1.06, 1, .80), hide); put(SHOE.slab(-.1, -.022, .002, -.09, .012).scale(1.05, 1, .86), hide);"),
 ("{ who: 0, glow: 1.75, seed: 1.3,","{ who: 0, glow: [2.60, 2.70, 2.10], seed: 1.3,"),
 ("{ who: 1, seed: 2.7,","{ who: 1, glow: [2.10, 2.10, 1.42], seed: 2.7,"),
 ("{ who: 2, seed: 4.1,","{ who: 2, glow: [1.35, 1.20, .90], seed: 4.1,"),
 ("{ who: 3, nape: true, seed: 5.9,","{ who: 3, glow: [2.95, 3.10, 2.30], nape: true, seed: 5.9,"),
 ("d.head.userData.U.uHall.value = f.L.glow || 1;","d.head.userData.U.uHall.value = 1; d.head.userData.U.uGlow.value.set(...f.L.glow);"),
 ("own.userData.U.uHall.value = 1; }","own.userData.U.uHall.value = 1; if (L.glow) own.userData.U.uGlow.value.set(...L.glow); }"),
 ("{ face: 5, nape: true, seed: 9.1,","{ face: 5, glow: [1.82, 1.52, 1.12], nape: true, seed: 9.1,"),
 # 人2: 出だしはもっと左を向く
 ("e: [680, 500, -.86], h: [-38, 6, 0], r: [598, 662, -.52]","e: [680, 500, -.86], h: [-54, 8, 0], r: [598, 662, -.52]"),
 # 料理人: 投げ終えたあとは少し低い
 ("[995, { c: [1362, 320, .30], b: [-114, 4, 0], e: [1318, 210, .33]","[995, { c: [1362, 336, .30], b: [-114, 4, 0], e: [1318, 226, .33]"),
 ("[1000, { c: [1385, 306, .34], p: [1448, 753, .33], b: [-101, 2, 0], e: [1344, 192, .38]","[1000, { c: [1385, 330, .34], p: [1448, 765, .33], b: [-101, 2, 0], e: [1344, 217, .38]"),
 ("[1005, { c: [1432, 305, .38], p: [1492, 757, .33], b: [-90, 2, 0], e: [1380, 187, .42]","[1005, { c: [1432, 329, .38], p: [1492, 770, .33], b: [-90, 2, 0], e: [1380, 211, .42]"),
 # 窓から落ちる光の筋
 ("  room(scene); const T = table(scene);","""  room(scene); const T = table(scene);
  // 真ん中の窓から落ちる、ほこりに浮いた光の筋
  const haze = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 2.4), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, vertexShader: 'varying vec2 vQ; void main() { vQ = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: 'varying vec2 vQ; void main() { float x = (vQ.x - .5) * 2.4, y = vQ.y; gl_FragColor = vec4(vec3(.150, .130, .090) * (exp(-x * x / .15) + .28 * exp(-x * x / .55)) * smoothstep(0., .55, y) * smoothstep(1., .9, y), 1.); }' }));
  haze.position.set(-.06, 2.0, -1.75); scene.add(haze);"""),
 ],
 })
