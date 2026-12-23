# 横顔のカットの背景・ぼけ・通る人
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({
'stage.js': [
 ("m = big + .6 * puff, high =", "m = (big + .6 * puff) * mix(.25, 1., step(.9, uK.x)), high ="),
 ("on = d.group.visible = linked || i === 2 || b >= DANCE.SHOTS[1][0][0],", "on = d.group.visible = linked || i === 2 || b >= DANCE.SHOTS[1][0][0] && (i || !side),"),
 ("const town = makeTown(scene);", """const town = makeTown(scene), cloth = Object.assign(document.createElement('canvas'), { width: 1408, height: 432 }), ink = cloth.getContext('2d'), kept = seed; ink.scale(32, 32);   // 横顔の大写しで後ろにぼけて見える街。1mを32画素で描く
const block = (x, y, w, h, c) => { ink.fillStyle = c; ink.fillRect(x, y, w, h); };
for (let i = 0; i < 1100; i++) { const v = (i / 1100) ** .75, z = .5 + 2.1 * v, x = rand(-1, 44), y = 13 * v, w = z * rand(.7, 2), h = z * rand(.45, 1);
  if (rand() < (v < .14 ? .62 : .22)) { ink.fillStyle = pick(['#4b565c', '#566067', '#434d50', '#5b5e5c']); ink.beginPath(); ink.ellipse(x, y + h * .6, w * .7, h * .8, 0, 0, 7); ink.fill(); continue; }
  block(x, y, w, h * 1.5, pick(['#aaa5aa', '#bdb8bb', '#8d888e', '#7b767e', '#a0978f', '#c6c2c4', '#6d6870'])); block(x - .08 * z, y, w + .16 * z, h * .38, pick(['#5a5560', '#4c4850', '#6a5a54', '#54606a', '#78685f'])); for (let k = 0; k < 3; k++) block(x + w * (.12 + .3 * k), y + h * .62, w * .16, h * .32, '#4a4750'); }
block(25.6, 8.2, 15, 5, '#958c81'); block(31.8, 7.5, 5, 1.5, '#c4bfba'); block(29.6, 7.6, 1.9, 1.5, '#3c3231'); block(37.2, 11.2, 3, 1.8, '#c2bfc2'); block(27.4, 11.9, 1.2, 1.2, '#aeb0b8'); seed = kept;
ink.globalCompositeOperation = 'destination-out'; const fade = ink.createLinearGradient(0, 0, 0, 1.1); fade.addColorStop(0, '#000'); fade.addColorStop(1, '#0000'); ink.fillStyle = fade; ink.fillRect(0, 0, 44, 1.1);
const haze = new THREE.Mesh(new THREE.PlaneGeometry(44, 13.5), new THREE.MeshBasicMaterial({ map: Object.assign(new THREE.CanvasTexture(cloth), { colorSpace: THREE.SRGBColorSpace }), transparent: true, depthWrite: false, fog: false })); haze.position.set(0, -5.85, -30); town.add(haze);"""),
 # 空の明るさをカットごとに変える
 ("new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false,", "new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, uniforms: { uK: { value: new THREE.Vector3(1, 1, 1) } },"),
 ("fragmentShader: SKY + `varying vec3 vD; void main() {", "fragmentShader: SKY + `varying vec3 vD; uniform vec3 uK; void main() {"),
 ("gl_FragColor = vec4(c, 1.); }` }));", "gl_FragColor = vec4(c * uK, 1.); }` }));"),
 # 横顔のカットでは、床と奥の手すりを隠し、近くの手すりだけにする
 ("const RISE = .0205;\nfunction makeRoof(scene) {\n", "const RISE = .0205;\nfunction makeRoof(stage) {\n  const scene = new THREE.Group(); stage.add(scene);\n"),
 ("put(near, new THREE.CylinderGeometry(.025, .025, 5, 12), rail, 0, 1.36, -1.12).rotation.z = Math.PI / 2; for (let x = -2.4; x < 2.4; x += .1) put(near, slat, rail, x, 1, -1.12);\n  scene.add(near); return near;", "put(near, new THREE.CylinderGeometry(.050, .050, 5, 12), bar, 0, 1.329, -1.12).rotation.z = Math.PI / 2; for (let x = -2.4; x < 2.4; x += .123) put(near, slat, thin, x, 1, -1.12);\n  put(near, new THREE.PlaneGeometry(6, 1), new THREE.MeshBasicMaterial({ color: '#3a383d', transparent: true, opacity: .55, depthWrite: false, fog: false }), 0, .84, -1.3);\n  stage.add(near); return [near, scene];"),
 ("const near = new THREE.Group(), slat = new THREE.CylinderGeometry(.0085, .0085, .7, 8);", "const near = new THREE.Group(), slat = new THREE.CylinderGeometry(.020, .020, .7, 8), bar = std('#968681', .8), thin = std('#8a7a72', .8);"),
 ("      const blur = (linked ? 4 : ramp(BLUR, b)) * rows / 720,", "      wing.visible = side; piping.forEach(c => c.set(side ? '#a04a1c' : BODY.LOOK[1].pipe)); if (side) { const p = DANCE.pose(b, 1, false), at = add(p.N, qrot(p.qC, [0, .044, .016])); wing.position.set(...at); wing.quaternion.set(...p.qC); }\n      const blur = (linked ? 4 : ramp(BLUR, b)) * rows / 720,"),
 ("hall = makeHall(gl);", "hall = makeHall(gl);\n  // 横顔のカットで手前を横切る人の、上着の外へ出したシャツのえり。大きくぼけるので、すぼまった筒で足りる\n  const wing = new THREE.Mesh(new THREE.CylinderGeometry(.071, .104, .075, 24, 1, true).rotateX(.34), std('#d3a2a8', .8, { side: THREE.DoubleSide })); scene.add(wing); const piping = crew[1].group.children.map(o => o.userData.tint).filter(c => c?.equals(new THREE.Color(BODY.LOOK[1].pipe)));"),
 ("const near = makeRoof(scene);", "const [near, roof] = makeRoof(scene);"),
 ("[27.84, 1, 0, 0], [31.82, 1, 0, 0],", "[27.84, 1, 0, -.4], [28.25, 1, 0, -.5], [28.545, 1, 0, -.6], [29.063, 1, 0, -1.8], [29.58, 1, 0, -1.75], [30.1, 1, 0, -1.4], [30.61, 1, 0, -.96], [31.82, 1, 0, -.9],"),
 ("/** 引きの場面での肌の色合い。", "/** 横顔のカットの、手すりの上下のずれ [拍, m] */\nconst RAIL = [[27.84, .01], [28.545, .005], [29.063, .029], [29.58, .018], [30.1, .018], [30.61, .006], [31.83, .006]];\n/** 引きの場面での肌の色合い。"),
 ("      near.visible = !linked && b >= 27.84 && b < 31.83;\n", "      const side = near.visible = !linked && b >= 27.84 && b < 31.83; roof.visible = !side; haze.visible = side; near.position.y = ramp(RAIL, b); sky.material.uniforms.uK.value.set(...(side ? [.81, .79, .80] : [1, 1, 1])); scene.fog.density = side ? .017 : .00045; scene.fog.color.setRGB(...(side ? [.166, .160, .178] : [.58, .61, .65]));\n"),
 ("const side = near.visible ? 1 : 0; keys[0].intensity = (2.3 - 1.5 * side)", "keys[0].intensity = (2.3 - 1.5 * side)"),
 # レンズ: 前ぼけと、全体のやわらかさ
 ("uniform sampler2D tC, tA; uniform vec3 uLens; uniform float uSeed;   // [ピントの距離, ぼけの強さ(px・m), 最大の半径(px)]\nfloat coc(float z) { return clamp(uLens.y * (1. / uLens.x - 1. / z) - .35, 0., uLens.z); }",
  "uniform sampler2D tC, tA; uniform vec3 uLens; uniform vec4 uNear; uniform float uSeed;   // uLens [ピントの距離, ぼけの強さ(px・m), 最大の半径(px)]  uNear [ピントが合って見える幅(px), 標本の数, 全体のやわらかさ(px), すき間の影の濃さ]。幅が 1 より大きいときは、カメラの前を横切る人(45cm より手前。センターの肩がない右側は53cm)も大きくぼかす\nfloat coc(float z, float x) { float k = uLens.y * (1. / uLens.x - 1. / z), e = mix(.45, .53, smoothstep(.45, .60, x)); if (uNear.x > 1. && z < e) return uLens.z * smoothstep(e, e - .03, z); return clamp(k - uNear.x, 0., uLens.z); }"),
 ("  float z = vz(uv), c = coc(z), n = 1.; vec3 s = pick(uv); vec2 e = 1. / uRes;\n", "  float z = vz(uv), c = coc(z, uv.x), n = 1.; vec3 s = pick(uv); vec2 e = 1. / uRes;\n  if (uNear.z > 0.) { for (float i = 0.; i < 8.; i++) s += pick(uv + vec2(cos(i * .7854), sin(i * .7854)) * (mod(i, 2.) < .5 ? .55 : 1.) * uNear.z * e); s /= 9.; }\n"),
 ("texture(tA, p).x, .85), vec3(4.));", "texture(tA, p).x, uNear.w), vec3(4.));"),
 ("k = coc(w);", "k = coc(w, q.x);"),
 ("for (float i = .5; i < 52.; i++) { float r = sqrt(i / 52.) * uLens.z;", "for (float i = .5; i < uNear.y; i++) { float r = sqrt(i / uNear.y) * uLens.z;"),
 ("uLens: { value: new THREE.Vector3(3, 0, 1) },", "uLens: { value: new THREE.Vector3(3, 0, 1) }, uNear: { value: new THREE.Vector4(.35, 52, 0, .85) },"),
 ("U.uLens.value.set(linked ? 4 : hall.focus(b), 7 * rows / 720, 5 * rows / 720);", "U.uNear.value.set(.35, 52, 0, .85); U.uLens.value.set(linked ? 4 : hall.focus(b), 7 * rows / 720, 5 * rows / 720);"),
 ("U.uLens.value.set(Math.max(.3, focus), blur, Math.min(26 * rows / 720, blur * .5));", "if (side) { U.uNear.value.set(15 * rows / 720, 140, 2.3 * rows / 720, .70); U.uLens.value.set(focus - .30, blur, 64 * rows / 720); } else { U.uNear.value.set(.35, 52, 0, .85); U.uLens.value.set(Math.max(.3, focus), blur, Math.min(26 * rows / 720, blur * .5)); }"),
 ("uScalp.value.x = solo ? .60 : .90;", "uScalp.value.x = solo ? .60 : !linked && b >= 27.84 && b < 31.83 ? .68 : .90;"),
 ("d.tone([.87, .74, .80], [1, .76, .74], i === 2 ? .95 : 0);", "d.tone(i === 3 ? [1.1, .93, .86] : [.87, .74, .80], i === 3 ? [1.1, .92, .84] : [.95, .71, .66], i === 2 ? .40 : i === 3 ? .6 : 0, i === 2 ? [.24, 1.42, 1.11] : i === 1 ? [2, 2.6, 2.4] : undefined);"),
 ("[27.84, 44], [31.82, 44]", "[27.84, 23], [28.18, 25], [28.4, 42], [31.82, 42]"),
],
'dance.js': [
 ("[拍, x, z]。動画と同じカメラのときだけ使う", "[拍, x, z, 体の向き(度), 高さのずれ]。動画と同じカメラのときだけ使う"),
 ("[[27.84, 1.7, .41], [30.8, .75, .41], [31.05, .29, .41], [31.28, .2, .41], [31.43, .16, .41], [31.57, .1, .41], [31.72, -.02, .41], [31.83, -.12, .41]]", "[[27.84, 1.373, 0.55, 90, 0], [30.8, 0.613, 0.55, 90, 0], [31.05, 0.320, 0.55, 85, 0], [31.205, 0.237, 0.55, 80, 0], [31.28, 0.217, 0.55, 78, 0], [31.353, 0.185, 0.55, 74, 0], [31.43, 0.133, 0.55, 70, 0], [31.5, 0.077, 0.55, 68, 0], [31.575, 0.021, 0.55, 66, 0], [31.72, -0.083, 0.55, 66, 0], [31.83, -0.147, 0.55, 66, 0]]"),
 ("[[27.84, 1.9, .5], [28.9, .8, .5], [29.1, .38, .5], [29.21, .26, .5], [29.36, .09, .5], [29.51, -.06, .5], [29.62, -.26, .5], [29.75, -.6, .5], [30.3, -1.3, -.45], [30.85, -.7, -.45], [31.1, -.45, -.45], [31.83, -.42, -.45]]", "[[27.84, 1.68, 0.56, 180, -0.055], [28.9, 0.76, 0.56, 180, -0.055], [29.063, 0.36, 0.56, 180, -0.055], [29.137, 0.262, 0.56, 180, -0.055], [29.21, 0.252, 0.56, 180, -0.055], [29.284, 0.187, 0.56, 180, -0.055], [29.358, 0.086, 0.56, 195, -0.036], [29.432, -0.01, 0.56, 225, -0.030], [29.506, -0.04, 0.56, 245, -0.030], [29.58, -0.31, 0.56, 255, -0.055], [29.62, -0.42, 0.56, 255, -0.055], [29.75, -0.62, 0.56, 270, -0.055], [30.3, -1.24, -0.38, 85, 0.04], [30.85, -0.67, -0.38, 85, 0.04], [31.1, -0.435, -0.38, 85, 0.04], [31.83, -0.405, -0.38, 85, 0.04]]"),
 ("[[27.84, -1.9, -.65], [29.8, -.95, -.65], [30.1, -.7, -.65], [30.54, -.58, -.65], [30.84, -.44, -.65], [30.98, -.36, -.65], [31.83, -.42, -.65]]", "[[27.84, -4, -0.65, 45, 0.09], [28.5, -1.9, -0.65, 45, 0.09], [29.8, -0.95, -0.65, 45, 0.09], [30.1, -0.7, -0.65, 45, 0.09], [30.54, -0.58, -0.65, 60, 0.09], [30.84, -0.40, -0.55, 105, 0.09], [30.98, -0.33, -0.55, 130, 0.09], [31.83, -0.385, -0.55, 140, 0.08]]"),
 ("PASS[i] = curve(PASS[i].map(([b, x, z]) => ({ b, v: [x, z] })));", "PASS[i] = curve(PASS[i].map(([b, ...v]) => ({ b, v })));"),
 ("{ const [x, z] = PASS[i](b); me = { ...me, x, z }; }", "{ const [x, z, f, y] = PASS[i](b); me = { ...me, x, z }; s.f = f; s.h = [0, 0, 0]; s.p = add(s.p, [0, y, 0]); s.aL = ARMS.hang.flat(); s.aR = ARMS.hang.flat(); }"),
],
})
