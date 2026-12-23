# 横顔のぼかしを速くする。上着のつやを場面ごとに元へ戻す
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({
'stage.js': [
 ("uniform vec4 uNear; uniform float uSeed;   // uLens [ピントの距離, ぼけの強さ(px・m), 最大の半径(px)]  uNear [ピントが合って見える幅(px), 標本の数, 全体のやわらかさ(px), すき間の影の濃さ]。幅が 1 より大きいときは、カメラの前を横切る人(45cm より手前。センターの肩がない右側は53cm)も大きくぼかす",
  "uniform vec4 uNear; uniform float uSeed, uFront;   // uLens [ピントの距離, ぼけの強さ(px・m), 最大の半径(px)]  uNear [ピントが合って見える幅(px), 標本の数, 全体のやわらかさ(px), すき間の影の濃さ]。uFront が 1 のときは、カメラの前を横切る人(45cm より手前。センターの肩がない右側は53cm)も大きくぼかす"),
 ("if (uNear.x > 1. && z < e)", "if (uFront > 0. && z < e)"),
 ("vec3 pick(vec2 p) { return min(texture(tC, p).rgb * mix(", "vec3 pick(vec2 p, float m) { return min(textureLod(tC, p, m).rgb * mix("),
 ("vec3 s = pick(uv);", "vec3 s = pick(uv, 0.);"),
 ("(mod(i, 2.) < .5 ? .55 : 1.) * uNear.z * e);", "(mod(i, 2.) < .5 ? .55 : 1.) * uNear.z * e, 0.);"),
 ("  if (uLens.y > 0.) { float a = 6.2831853 * h(gl_FragCoord.xy); for (float i = .5; i < uNear.y; i++) { float r = sqrt(i / uNear.y) * uLens.z;",
  "  // 前を横切る人がいなければ、自分のぼけの2倍より遠い点は混ざらない。内側ほど密に拾って面積 r で重みをつけ、標本のすき間は縮めた画像で埋める\n  float R = uFront > 0. ? uLens.z : min(uLens.z, c * 2.), N = clamp(R * 2., 24., uNear.y), d = R / N;\n  if (R > .5) { s *= n = d * .125; float a = 6.2831853 * h(gl_FragCoord.xy); for (float i = .5; i < N; i++) { float r = i * d;"),
 ("s += mix(s / n, pick(q), smoothstep(r - 1., r + 1., k)); n += 1.; }", "s += mix(s / n, pick(q, max(0., log2(2. * r * d) * .5 - 1.)), smoothstep(r - 1., r + 1., k)) * r; n += r; }"),
 ("main = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4,", "main = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter,"),
 ("uNear: { value: new THREE.Vector4(.35, 52, 0, .85) }", "uFront: { value: 0 }, uNear: { value: new THREE.Vector4(.35, 52, 0, .85) }"),
 ("if (i === star) focus = z + .30;", "if (i === star) focus = z + .30; else if (side && Math.abs(z - .4) < .4) U.uFront.value = 1;"),
 ("U.uSeed.value = b * 97 % 61;", "U.uSeed.value = b * 97 % 61; U.uFront.value = 0;"),
 ("U.uNear.value.set(15 * rows / 720, 140, 2.3", "U.uNear.value.set(15 * rows / 720, 56, 2.3"),
],
'body.js': [
 ("if (shine) this.suit.forEach(f => f.w = shine); }", "this.suit.forEach((f, k) => f.w = shine || this.suit0[k]); }"),
 ("this.suit = dyed.map(u => u.fab);", "this.suit = dyed.map(u => u.fab); this.suit0 = this.suit.map(f => f.w);"),
]})
