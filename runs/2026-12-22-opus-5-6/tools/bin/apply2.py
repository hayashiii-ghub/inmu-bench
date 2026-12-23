exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
s=open(ROOT+'hall.js').read()
# 顔にはりついた生地: 作り直し
a=s.index("  const PIE = () => {"); b=s.index("\n",a)
s=s[:a]+r'''  const PIE = () => {
    const n = 150, R = 56, v = [], c = [], ix = [], A = lin('#a98a72'), B = lin('#6f5340'), wob = (x, y, f, p) => Math.sin(x * f + p + 1.7 * Math.sin(y * f * .61 + p)) * Math.sin(y * f * .87 - p + 1.3 * Math.sin(x * f * .53));
    for (let i = 0; i <= R; i++) for (let j = 0; j <= n; j++) {
      const a = j / n * TAU, s = i / R, k = 1 + .045 * Math.sin(a * 3 + 1) + .035 * Math.sin(a * 7 + 2) + .028 * Math.sin(a * 17) + .022 * Math.sin(a * 29 + 1), x = Math.cos(a) * .061 * k * s, y = Math.sin(a) * .092 * k * s, b = .5 * wob(x, y, 95, 1) + .32 * wob(x, y, 210, 4) + .22 * wob(x, y, 470, 2);
      v.push(x + .012, y - .030, .099 + .024 * Math.exp(-(x * x) / .0005 - ((y + .010) ** 2) / .0016) - 7.4 * x * x - 1.5 * y * y - .012 * smooth(s, .93, 1) + .0022 * b); const t = A.clone().lerp(B, clamp(.32 - .55 * b, 0, 1)); c.push(t.r, t.g, t.b);
      if (i < R && j < n) { const q = i * (n + 1) + j; ix.push(q, q + n + 1, q + 1, q + 1, q + n + 1, q + n + 2); }
    }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); g.setIndex(ix); g.computeVertexNormals(); return wear([g, std('#fff', .8, { vertexColors: true, side: THREE.DoubleSide })]);
  };'''+s[b:]
# 食卓に載せた足の裏: 輪かくから起こす
a=s.index("  // 食卓に載せた足の裏"); b=s.index("\n",s.index("const soles",a))
s=s[:a]+r'''  // 食卓に載せた足の裏。底は前と、斜めに切れたかかとの2枚。指が上からのぞく
  const outline = p => new THREE.Shape(new THREE.SplineCurve([...p, p[0]].map(([x, y]) => V2(x, y))).getPoints(90)), slab = (p, d) => new THREE.ExtrudeGeometry(outline(p), { depth: d, bevelSize: .0025, bevelThickness: .0025, bevelSegments: 2, curveSegments: 1 }), rubber = std('#1d1e1a', .75), strapHide = std('#1a0d08', .5), pink = std('#c08a80', .5);
  [[-1, .416, .045], [1, .489, -.012]].forEach(([d, x, tilt]) => {
    const f = new THREE.Group(), add3 = (geo, m, p = [0, 0, 0]) => { const o = new THREE.Mesh(geo, m); o.position.set(...p); o.castShadow = o.receiveShadow = true; f.add(o); };
    add3(slab([[-.028, .062], [0, .075], [.027, .060], [.025, .090], [.033, .125], [.041, .158], [.037, .190], [.020, .213], [-.004, .218], [-.027, .201], [-.040, .168], [-.041, .135], [-.034, .098]].map(([a, b]) => [a * -d, b]), .008), rubber); add3(slab([[0, 0], [.022, .006], [.031, .026], [.029, .050], [.001, .066], [-.031, .048], [-.032, .026], [-.022, .006]].map(([a, b]) => [a * -d, b]), .014), rubber);
    add3(slab([[0, .004], [.024, .012], [.030, .040], [.027, .085], [.038, .150], [.030, .196], [0, .210], [-.032, .180], [-.037, .130], [-.029, .080], [-.030, .035], [-.022, .010]].map(([a, b]) => [a * -d, b]), .030), strapHide, [0, 0, -.034]);
    [[.004, .224, .0150], [.026, .212, .0105], [.036, .196, .0098], [.041, .180, .0092]].forEach(([a, b, r]) => add3(new THREE.SphereGeometry(r, 20, 14), pink, [a * -d, b, -.016]));
    f.position.set(x, TOP - .004, -.016); f.rotation.set(-.05, 0, -tilt); scene.add(f);
  });'''+s[b:]
reps=[
 # 料理: 細い麺のような山を1つの形にまとめる
 ("greens = (p, r) => { for (let i = 0; i < 34; i++) { const t = rand(0, TAU), k = Math.sqrt(rand()) * r, h = rand(.008, .013); lump([h * 1.3, h * .6, h], ['#6b5a14', '#3f3f12', '#8a6a1c'][i % 3], ['#2c2f0d', '#a07c28', '#55430f'][i % 3], .3, 5, { roughness: .35 }).position.set(p[0] + Math.cos(t) * k, TOP + .012 + .022 * Math.max(0, 1 - k / r) * rand(.5, 1.1), p[2] + Math.sin(t) * k * DEPTH); } };",
  "greens = (p, r) => { const pos = [], nor = [], co = [], ix = []; for (let i = 0; i < 90; i++) { const t = rand(0, TAU), k = Math.sqrt(rand()) * r * .8, y = .010 + .026 * (1 - (k / r) ** 2) * rand(.45, 1), h = rand(0, TAU), L = rand(.010, .020), q = new THREE.TubeGeometry(new THREE.CatmullRomCurve3([-1, -.4, .3, 1].map(a => new THREE.Vector3(Math.cos(t) * k + Math.cos(h) * L * a + rand(-.004, .004), y - .004 * a * a + rand(-.002, .003), (Math.sin(t) * k + Math.sin(h) * L * a) * DEPTH))), 8, rand(.0016, .0030), 5), at = pos.length / 3, c = lin(['#b8902c', '#8d8a26', '#c9a23c', '#5d6a1e'][i % 4]).multiplyScalar(rand(.6, 1.05)); pos.push(...q.attributes.position.array); nor.push(...q.attributes.normal.array); for (let m = q.attributes.position.count; m--;) co.push(c.r, c.g, c.b); ix.push(...Array.from(q.index.array, m => m + at)); } const s = new THREE.BufferGeometry(); for (const [n, a] of [['position', pos], ['normal', nor], ['color', co]]) s.setAttribute(n, new THREE.Float32BufferAttribute(a, 3)); s.setIndex(ix); mesh(s, std('#fff', .45, { vertexColors: true }), [p[0], TOP, p[2]]); };"),
 ("line = std('#15171d', .4), pewter = std('#77736d', .40, { metalness: .85, envMapIntensity: 1.4 }), clay = std('#4a2412', .38)","line = std('#2a2e36', .5), pewter = std('#a7a29a', .42, { metalness: .8, envMapIntensity: 1.5 }), clay = std('#74432e', .42)"),
 (", [new THREE.TorusGeometry(.110, .0011, 6, 72).rotateX(Math.PI / 2).translate(0, .0122, 0), line]]) {","]) {"),
 ("greens(P(532, 0, -.24), .045)","greens(P(532, 0, -.24), .040)"),
 ("totalEmissiveRadiance += vec3(.105, .088, .062) * back","totalEmissiveRadiance += vec3(.030, .026, .018) * back"),
 # 明かり: 正面からの柔らかい光を広げ、顔のくぼみを浅くする
 ("c += vec3(2.3, 2.2, 2.05) * smoothstep(.72, .97, dot(d, normalize(vec3(-.45, .62, .64)))); c += vec3(.55, .52, .48) * smoothstep(.4, 1., dot(d, normalize(vec3(.5, .35, .8))));","c += vec3(2.0, 1.92, 1.80) * smoothstep(.55, .95, dot(d, normalize(vec3(-.45, .55, .70)))); c += vec3(.85, .80, .74) * smoothstep(.3, 1., dot(d, normalize(vec3(.5, .25, .83))));"),
 # パンの1切れは、鉢のかげで寝かせて持つ
 ("sliceAt = path([[933, 680, 658, -.48, 0, 1, .1], [952, 664, 656, -.48, 0, 1, .1], [972, 656, 660, -.48, 0, 1, .1], [983, 646, 664, -.48, 0, 1, .1], [991, 640, 664, -.48, 0, 1, .1], [1000, 648, 650, -.48, -.08, 1, 0], [1010, 658, 652, -.48, -.05, 1, 0], [1027, 634, 667, -.48, -.05, 1, 0]]);",
  "sliceAt = path([[933, 684, 652, -.47, .1, .45, -.9], [952, 680, 648, -.47, .1, .7, -.7], [972, 660, 654, -.47, .1, .7, -.7], [983, 646, 656, -.47, .1, .8, -.6], [991, 642, 652, -.47, .05, .9, -.4], [1000, 646, 646, -.47, -.10, 1, -.2], [1010, 655, 648, -.47, -.10, 1, -.2], [1027, 634, 665, -.47, -.10, 1, -.2]]);"),
]
bad=[(x[:90],s.count(x)) for x,_ in reps if s.count(x)!=1]
if bad: print('NG',*bad,sep='\n'); raise SystemExit(1)
for x,y in reps: s=s.replace(x,y)
open(ROOT+'hall.js','w').write(s); print('hall applied')
f=open(ROOT+'face.js').read(); i=f.index("const SKIN = `"); j=f.index("\n",i)
f=f[:i]+"const SKIN = `\n#if NUM_DIR_LIGHTS > 0\nfor (int k = 0; k < NUM_DIR_LIGHTS; k++) { float nl = dot(normal, directionalLights[k].direction); reflectedLight.directDiffuse += diffuseColor.rgb * directionalLights[k].color * vec3(.0634, .027, .0166) * max(0., (nl + .45) / 1.45 - max(nl, 0.)) * cAO; }\n#endif\n`;"+f[j:]
open(ROOT+'face.js','w').write(f); print('face applied')
