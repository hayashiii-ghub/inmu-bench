# 画面の柔らかさとざらつきを、測った動画の値に合わせる。やわらかさはピントのぼけのあとにかける
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({'stage.js': [
 ("uNear [ピントが合って見える幅(px), 標本の数, 全体のやわらかさ(px), すき間の影の濃さ]", "uNear [ピントが合って見える幅(px), 標本の数, 全体のやわらかさ(正規分布の幅 px), すき間の影の濃さ]"),
 ("uniform sampler2D tC, tA; uniform vec3 uLens; uniform vec4 uNear; uniform float uSeed, uFront, uZoom;", "uniform sampler2D tC, tA; uniform vec3 uLens; uniform vec4 uNear; uniform float uFront, uZoom;"),
 ("  if (uNear.z > 0.) { for (float i = 0.; i < 8.; i++) s += pick(uv + vec2(cos(i * .7854), sin(i * .7854)) * (mod(i, 2.) < .5 ? .55 : 1.) * uNear.z * e, 0.); s /= 9.; }\n", ""),
 ("s /= 28.; }   // 一気に引くズームのぶれ\n", """s /= 28.; }   // 一気に引くズームのぶれ
  o = vec4(s, 1.);
}`;
/** 画面全体のやわらかさ(横)。ピントのぼけは奥と手前を画素ごとに二択で分けるので、人の輪かくがギザギザに戻る。そのため、ぼけのあとにかける */
const ACROSS = /* glsl */`
uniform sampler2D tM; uniform vec4 uNear; uniform vec2 uRes;
vec3 soften(vec2 d) {
  float k = max(1., uNear.z * .5), g = max(uNear.z / k, .05); vec4 w = exp(-vec4(1., 4., 9., 16.) / (2. * g * g)); vec2 p = vec2(w.x + w.y, w.z + w.w) + 1e-6, a = vec2(w.x + 2. * w.y, 3. * w.z + 4. * w.w) / p; d *= k / uRes;   // となり合う2画素を、間の1点でまとめて拾う
  return (texture(tM, uv).rgb + (texture(tM, uv + d * a.x).rgb + texture(tM, uv - d * a.x).rgb) * p.x + (texture(tM, uv + d * a.y).rgb + texture(tM, uv - d * a.y).rgb) * p.y) / (1. + 2. * (p.x + p.y));
}
`, WIDE = ACROSS + 'void main() { o = vec4(soften(vec2(1., 0.)), 1.); }';
/** やわらかさ(縦)と、色の仕上げ */
const FINISH = ACROSS + /* glsl */`
uniform float uSeed; float h(vec2 p) { vec3 q = fract(vec3(p.xyx) * .1031); q += dot(q, q.yzx + 33.33); return fract((q.x + q.y) * q.z); }
void main() {
  vec3 s = soften(vec2(0., 1.));
"""),
 ("s += (h(gl_FragCoord.xy + uSeed) - .5) * .016; o = vec4(s, 1.);", "s += (h(gl_FragCoord.xy + uSeed) - .5) * .005; o = vec4(s, 1.);   // 空の色の段差を防ぐだけのざらつき。動画にはほとんどない"),
 ("/** 拍ごとのぼけの強さ（画面の高さ720のときの px・m） */", "/** 拍ごとのぼけの強さ（画面の高さ720のときの px・m）。全体のやわらかさ(uNear の3番目、高さ1076のときの px)は、35コマで細かい模様の強さを動画と比べて決めた */"),
 ("raw = { ...U, tA: { value: null } };", "raw = { ...U, tA: { value: null } }, across = { ...U, tM: { value: null } }, last = { ...U, tM: { value: null } };"),
 ("passLens = quad(gl, LENS, U); let main, ao, soft, aspect, rows;", "passLens = quad(gl, LENS, U), passWide = quad(gl, WIDE, across), passFinish = quad(gl, FINISH, last); let main, ao, soft, lens, wide, aspect, rows;\n  const develop = () => { passAO(ao); passSoft(soft); passLens(lens); passWide(wide); passFinish(null); };"),
 ("for (const t of [main, ao, soft]) t?.dispose();", "for (const t of [main, ao, soft, lens, wide]) t?.dispose(); [lens, wide] = [0, 1].map(() => new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, depthBuffer: false })); across.tM.value = lens.texture; last.tM.value = wide.texture;"),
 ("hall.update(b, crew, tan, rows); U.uNear.value.set(.35, 52, 0, .85);", "hall.update(b, crew, tan, rows); U.uNear.value.set(.35, 52, .5 * rows / 1076, .85);"),
 ("gl.setRenderTarget(main); gl.render(hall.scene, cam); passAO(ao); passSoft(soft); passLens(null); return;", "gl.setRenderTarget(main); gl.render(hall.scene, cam); develop(); return;"),
 ("U.uNear.value.set(15 * rows / 720, 56, 2.3 * rows / 720, .70);", "U.uNear.value.set(15 * rows / 720, 56, 2.4 * rows / 1076, .70);"),
 ("} else { U.uNear.value.set(.35, 52, 0, .85);", "} else { U.uNear.value.set(.35, 52, (solo ? star === 1 ? 2.1 : 1.6 : b < 4.05 ? 1 : 1.35) * rows / 1076, .85);"),
 ("gl.setRenderTarget(main); gl.render(scene, cam); passAO(ao); passSoft(soft); passLens(null);", "gl.setRenderTarget(main); gl.render(scene, cam); develop();"),
]})
