// 食堂の場面（動画の31.07〜34.2秒）。石の広間と食卓、長衣の5人、料理人、給仕を作り、投げた皿が顔に当たるまでを描く。
// 位置は動画のコマから読んだ画素で書き、奥行きを決めて実寸(m)へ直す。床が y=0、食卓の手前の縁が z=0、奥の壁が z=-4.7。
(function () {
'use strict';
const { math, curve, ik, BONE } = DANCE, { add, sub, mul, mad, cross, dot, len, unit, mix, clamp, smooth, qrot, qlerp, qbasis, euler } = math, TAU = Math.PI * 2, WZ = -4.7;
const FROM = 59.57, TO = 66.53, frameOf = b => (b * 60 / DANCE.BPM + DANCE.VIDEO_START) * 30 + 1;
let seed = 5; const rand = (a = 0, b = 1) => { seed = seed * 16807 % 2147483647; return a + (b - a) * seed / 2147483647; };
const V2 = (x, y) => new THREE.Vector2(x, y), std = (color, roughness = .8, o) => new THREE.MeshStandardMaterial({ color, roughness, ...o });

// ───── カメラ。ほぼ水平のまま、食卓へゆっくり近づく ─────
const EYE = 1.19, TILT = -2.39 * Math.PI / 180, LENS = 1725;   // 高さ(m)、上下の向き、焦点距離(画素。画面は1914×1076)
const dolly = curve([[933, 3], [940, 2.98], [952, 2.9], [972, 2.656], [983, 2.529], [991, 2.395], [1000, 2.314], [1010, 2.207], [1027, 2.105]].map(([b, z]) => ({ b, v: [z] })));
const camera = n => [0, EYE, dolly(n)[0], 0, TILT * 360 / TAU, 34.64];
/** コマ n の画素 (u, v) に写っていて、奥行きが z の点 */
const px = (n, u, v, z) => { const c = dolly(n)[0], x = (u - 957) / LENS, y = (538 - v) / LENS, d = [x, y * Math.cos(TILT) + Math.sin(TILT), y * Math.sin(TILT) - Math.cos(TILT)], t = (z - c) / d[2]; return [d[0] * t, EYE + d[1] * t, z]; };

// ───── 広間。動かない壁と窓は、明るさまで絵の具のように描く ─────
const FBM = BODY.NOISE + 'float fbm(vec2 p) { float s = 0., a = .5; for (int i = 0; i < 5; i++) { s += a * n2(p); p = mat2(1.6, 1.2, -1.2, 1.6) * p + 3.1; a *= .5; } return s; }\n';
const painted = (body, o = {}) => new THREE.ShaderMaterial({ side: THREE.DoubleSide, ...o,
  vertexShader: 'attribute vec3 aS; varying vec3 P, N, S; void main() { P = (modelMatrix * vec4(position, 1.)).xyz; N = normalize(mat3(modelMatrix) * normal); S = aS; gl_Position = projectionMatrix * viewMatrix * vec4(P, 1.); }',
  fragmentShader: FBM + 'varying vec3 P, N, S; void main() { vec3 c = vec3(0.); float a = 1.;' + body + ' gl_FragColor = vec4(c, a); }' });
const WIN = [-1.79, -.06, 1.70];
/** 上が弓形の窓の輪かく。左下→左の縁→弓形→右の縁→下の縁。[x, y, どの辺か] */
const outline = (cx, w, y0, ys, yt, grow = 0) => {
  w += grow; y0 -= grow; ys += grow * .3; yt += grow; const p = [], h = yt - ys, R = (w * w + h * h) / (2 * h), a = Math.asin(w / R), line = (x0, ya, x1, yb, n, s) => { for (let i = 0; i < n; i++) p.push([x0 + (x1 - x0) * i / n, ya + (yb - ya) * i / n, s]); };
  line(cx - w, y0, cx - w, ys, 12, 0); for (let i = 0; i < 24; i++) { const t = -a + 2 * a * i / 24; p.push([cx + R * Math.sin(t), yt - R + R * Math.cos(t), 1]); } line(cx + w, ys, cx + w, y0, 12, 2); line(cx + w, y0, cx - w, y0, 12, 3); return p;
};
const PLASTER = 'float n = fbm(P.xy * 2.1 + S.x), m = fbm(P.xy * 9. + 4.), k = n2(P.xy * 160.); float grit = 1. + .30 * n + .16 * m + .05 * k;';
const WALL = PLASTER + /* glsl */`
  vec2 q = P.xy; vec3 olive = vec3(.152, .130, .076), wine = vec3(.150, .092, .062); float e = .006;
  float low = smoothstep(.985, .965, q.y); c = olive;
  // 窓と窓のあいだの板絵と、腰の高さから下の赤い壁
  vec4 B[4]; B[0] = vec4(-3.12, -2.43, 1.04, 2.22); B[1] = vec4(-1.16, -.70, 1.04, 2.25); B[2] = vec4(.594, 1.07, 1.04, 2.25); B[3] = vec4(2.34, 3.05, 1.04, 2.22);
  for (int i = 0; i < 4; i++) { vec4 b = B[i]; float d = max(max(b.x - q.x, q.x - b.y), max(b.z - q.y, q.y - b.w)); c = mix(c, wine, smoothstep(e, -e, d) * .92); c *= 1. - .38 * exp(-pow((d + .035) / .007, 2.)) - .20 * exp(-pow(d / .008, 2.)); c = mix(c, wine * .9, low * smoothstep(.12, -.02, max(b.x - q.x, q.x - b.y)) * .75); }
  // 窓の上の弓形の帯
  for (int i = 0; i < 3; i++) { float x = i == 0 ? ${WIN[0].toFixed(2)} : i == 1 ? ${WIN[1].toFixed(2)} : ${WIN[2].toFixed(2)}; vec2 r = q - vec2(x, 2.52); float d = length(r) ; float arc = smoothstep(.80, .79, d) * step(0., r.y); c = mix(c, wine * .72, arc * .8); c *= 1. - .4 * exp(-pow((d - .80) / .010, 2.)) * step(0., r.y); }
  c *= 1. - .35 * exp(-pow((q.y - .975) / .007, 2.)) - .30 * exp(-pow((q.y - 2.515) / .008, 2.));
  c = mix(c, vec3(.20, .165, .105), .22 * smoothstep(.1, .5, fbm(q * vec2(1.1, 2.6) + 7.)));   // はげた漆喰
  float glow = 0.; for (int i = 0; i < 3; i++) { float x = i == 0 ? ${WIN[0].toFixed(2)} : i == 1 ? ${WIN[1].toFixed(2)} : ${WIN[2].toFixed(2)}; glow += (i == 1 ? 1.1 : .55) * exp(-pow((q.x - x) / .95, 2.) - pow((q.y - 1.35) / 1.15, 2.)); }
  c *= grit * (.17 + .74 * glow) * mix(1., 1.10, low); c *= 1. - .62 * smoothstep(2.7, 4.6, abs(q.x)); c *= mix(1., .52, smoothstep(2.45, 3.2, q.y)); c += vec3(.0022, .0022, .0012);
`;
/** 窓の外わくから内わくへ、斜めに深くなる面。S は [辺, 奥まり 0〜1, 窓の番号] */
const SPLAY = PLASTER + /* glsl */`
  float w = S.z, s = S.x, t = S.y; vec3 base = vec3(.46, .37, .215); float L;
  float beam = smoothstep(-.35, .35, sin(P.y * 5.2 + P.z * 7. + fbm(P.zy * 2.) * 2.)) * .35 + .72;
  if (s < .5) L = w < .5 ? .92 * beam : w < 1.5 ? .52 : .17; else if (s < 1.5) L = .20 + .12 * t; else if (s < 2.5) L = w < .5 ? .19 : w < 1.5 ? .50 : .80 * beam;
  else { float x = (P.x - (w < .5 ? ${WIN[0].toFixed(2)} : w < 1.5 ? ${WIN[1].toFixed(2)} : ${WIN[2].toFixed(2)})) / .48, g = w < .5 ? smoothstep(-.25, .15, x) * smoothstep(1., .8, x - (1. - t) * .1) : w < 1.5 ? smoothstep(.25, .5, abs(x)) : smoothstep(.25, -.15, x) * smoothstep(-1., -.8, x + (1. - t) * .1); L = .42 + 1.05 * g; }
  c = base * L * grit * (1. - .25 * smoothstep(1.9, 3., P.y) * step(.5, abs(s - 1.)));
`;
const GLASS = /* glsl */`
  float w = S.z, h = clamp((P.y - 1.228) / 1.62, 0., 1.); vec2 q = vec2(P.x - S.x, P.y); c = (w == 1. ? mix(vec3(.62, .57, .43), vec3(2.6, 2.6, 2.5), smoothstep(.15, .95, h)) : mix(vec3(.66, .63, .54), vec3(1.15, 1.15, 1.12), smoothstep(.0, .8, h))) * (1. + .06 * fbm(P.xy * 5.));
  vec2 d = vec2(q.x / .116 + q.y / .184, q.x / .116 - q.y / .184); vec2 f = abs(fract(d) - .5); float ln = min(.5 - f.x, .5 - f.y) * .098, aa = fwidth(q.x) * .8; float lead = smoothstep(.0032 + aa, .0032 - aa * .3, ln), bar = smoothstep(.013, .009, abs(q.y - 2.076)), side = smoothstep(.236, .244, abs(q.x)) + smoothstep(1.246, 1.238, q.y);
  c = mix(c, vec3(.10, .088, .062) * (w == 1. ? 2.4 : 1.), clamp(lead * .80 + bar * .95 + side, 0., 1.));
`;
const STONE = PLASTER + 'c = vec3(.092, .076, .047) * grit * (.16 + .62 * pow(clamp(dot(N, normalize(vec3(-sign(P.x) * .85, .05, .55))), 0., 1.), 1.3)) * mix(1., .55, smoothstep(2.4, 3.3, P.y));';

function room(scene) {
  const put = (geo, m, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); scene.add(o); return o; }, shape = p => new THREE.Shape(p.map(([x, y]) => V2(x, y)));
  const wall = shape([[-7, 0], [7, 0], [7, 4.8], [-7, 4.8]]), splay = painted(SPLAY), v = [], s = [], ix = [], frame = painted(PLASTER + 'c = vec3(.105, .094, .062) * grit * (.8 + .5 * smoothstep(2.6, 1.2, P.y));'), glass = painted(GLASS);
  WIN.forEach((x, w) => {
    const O = outline(x, .502, .971, 2.846, 3.038), I = outline(x, .335, 1.165, 2.77, 2.93), hole = outline(x, .262, 1.228, 2.70, 2.847); wall.holes.push(new THREE.Path(O.map(([a, b]) => V2(a, b))));
    O.forEach((a, i) => { const b = O[(i + 1) % O.length], c = I[i], d = I[(i + 1) % I.length], at = v.length / 3; for (let k = 0; k <= 6; k++) for (const [p, q] of [[a, c], [b, d]]) { v.push(p[0] + (q[0] - p[0]) * k / 6, p[1] + (q[1] - p[1]) * k / 6, WZ - .5 * k / 6); s.push(a[2], k / 6, w); } for (let k = 0; k < 6; k++) ix.push(at + 2 * k, at + 2 * k + 1, at + 2 * k + 2, at + 2 * k + 1, at + 2 * k + 3, at + 2 * k + 2); });
    const f = shape(I); f.holes.push(new THREE.Path(hole.map(([a, b]) => V2(a, b)))); put(new THREE.ExtrudeGeometry(f, { depth: .05, bevelEnabled: false }), frame, 0, 0, WZ - .5);
    const g = new THREE.ShapeGeometry(shape(hole)); g.setAttribute('aS', new THREE.Float32BufferAttribute(Array.from({ length: g.attributes.position.count }, () => [x, 0, w]).flat(), 3)); put(g, glass, 0, 0, WZ - .48);
  });
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.setAttribute('aS', new THREE.Float32BufferAttribute(s, 3)); g.setIndex(ix); g.computeVertexNormals(); put(g, splay);
  const plaster = painted(WALL); put(new THREE.ShapeGeometry(wall), plaster, 0, 0, WZ).castShadow = true;
  // 縦長の画面と、斜めから見たときに見える続きの壁。影は落とさない（壁の上を越えてくる光をさえぎると、料理人の明るさが変わる）
  for (const [w, h, x, y] of [[26, 5.2, 0, 7.4], [6, 4.8, -10, 2.4], [6, 4.8, 10, 2.4]]) put(new THREE.PlaneGeometry(w, h), plaster, x, y, WZ);
  // 左右の柱と、柱頭から立ち上がる弓形の骨
  const stone = painted(STONE), pillar = new THREE.LatheGeometry([[.24, 0], [.24, .1], [.19, .16], [.185, 2.14], [.215, 2.16], [.215, 2.2], [.19, 2.22], [.21, 2.3], [.30, 2.42], [.32, 2.44], [.32, 2.47], [.35, 2.49], [.35, 2.58], [0, 2.585]].map(([r, y]) => V2(r, y)), 40);
  for (const x of [-3.43, 3.36]) { put(pillar, stone, x, 0, WZ + .22); for (const [c, r] of [[Math.sign(-x) * 2.08, .1], [Math.sign(x) * 1.95, .1], [Math.sign(-x) * 1.9, .05]]) put(new THREE.TorusGeometry(Math.abs(c), r, 10, 40, 1.1).rotateY(c > 0 ? Math.PI : 0), stone, x + c, 2.56, WZ + .18 + (r < .06 ? .1 : 0)); }
  // 壁の燭台
  const green = painted('c = vec3(.010, .020, .016) * (.5 + 1.1 * max(0., N.y * .5 + .5 - .3 * N.x)) * (1. + .5 * n2(P.xy * 60.));');
  for (const x of [-2.80, 2.68]) { put(new THREE.ConeGeometry(.055, .34, 10).rotateX(Math.PI), green, x, 1.53, WZ + .09); for (const [d, y] of [[-.11, 1.76], [0, 1.79], [.11, 1.76]]) { put(new THREE.CylinderGeometry(.034, .018, .05, 10), green, x + d, y, WZ + .12); put(new THREE.CylinderGeometry(.010, .010, .07, 6), painted('c = vec3(.09, .075, .045);'), x + d, y + .05, WZ + .12); } put(new THREE.TorusGeometry(.11, .015, 8, 20, Math.PI).rotateZ(Math.PI), green, x, 1.75, WZ + .12); }
  // 窓からの光のもや
  const haze = put(new THREE.PlaneGeometry(9, 4), painted(/* glsl */`
    float g = 0.; for (int i = 0; i < 3; i++) { float x = P.x - (i == 0 ? ${WIN[0].toFixed(2)} : i == 1 ? ${WIN[1].toFixed(2)} : ${WIN[2].toFixed(2)}), A = i == 1 ? 1. : .10, d = 2.75 - P.y, w = .24 + max(d, 0.) * .36; g += A * (.40 * exp(-x * x / .07 - pow((P.y - 2.62) / .22, 2.)) + .17 * exp(-x * x / .45 - pow((P.y - 2.45) / .75, 2.)) + .15 * smoothstep(w, w * .25, abs(x)) * smoothstep(-.35, .2, d) * exp(-max(d, 0.) * .55)); }
    c = vec3(1., .93, .74) * g * (1. + .10 * fbm(P.xy * vec2(3., .8)));`, { transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }), 0, 1.9, WZ + 1.2); haze.renderOrder = 5;
  // 床: 素焼きのタイル
  const tiles = std('#fff', .55); tiles.onBeforeCompile = m => {
    m.vertexShader = 'varying vec3 vWp;\n' + m.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvWp = (modelMatrix * vec4(position, 1.)).xyz;');
    m.fragmentShader = 'varying vec3 vWp;\n' + FBM + m.fragmentShader.replace('#include <color_fragment>', /* glsl */`
      vec2 q = vec2(vWp.x * .985 + vWp.z * .17, vWp.z * .985 - vWp.x * .17) / .40, i = floor(q), f = abs(fract(q) - .5), px = fwidth(q); float j = max(smoothstep(.5 - .012 - px.x, .5 - .006, f.x), smoothstep(.5 - .012 - px.y, .5 - .006, f.y)), r = h1(i), b = fbm(vWp.xz * 1.6), s = fbm(vWp.xz * 9.);
      vec3 c = mix(vec3(.168, .093, .053), vec3(.215, .132, .081), r) * (1. + .30 * b + .16 * s); c = mix(c, c * .55, smoothstep(.15, .5, fbm(vWp.xz * 3.4 + 8.)) * .45); c = mix(c, vec3(.17, .14, .11), j * .55); diffuseColor.rgb = c; float rf = clamp(.50 + .18 * s + .25 * j, .25, .9);`)
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor = rf;')
      .replace('#include <aomap_fragment>', 'vec2 tb = abs(vWp.xz - vec2(0., -.36)) - vec2(.80, .16); vec3 under = mix(vec3(.30, .24, .17), vec3(1.), smoothstep(0., .62, length(max(tb, 0.)))); reflectedLight.indirectDiffuse *= under; reflectedLight.indirectSpecular *= under;');
  };
  const floor = put(new THREE.PlaneGeometry(26, 12).rotateX(-Math.PI / 2), tiles, 0, 0, -.5); floor.receiveShadow = true;
}

// ───── 食卓と料理 ─────
const TOP = .755, HALF = .968, DEEP = .6;
function table(scene) {
  const g = new THREE.Group(); scene.add(g); const mesh = (geo, m, p = [0, 0, 0], r) => { const o = new THREE.Mesh(geo, m); o.position.set(...p); if (r) o.rotation.set(...r); o.castShadow = o.receiveShadow = true; g.add(o); return o; };
  // 白い布。角は余った布が三角に垂れる
  const hang = .205, U = 200, W = 90, v = [], uv = [], ix = [];
  const at = (a, b) => {
    const x = Math.abs(a), sx = Math.sign(a), ox = Math.max(x - HALF, 0), oz = Math.max(b, 0), bz = Math.max(-DEEP - b, 0), n = .0022 * Math.sin(a * 9 + 1.3 * Math.sin(a * 4)) + .0016 * Math.sin(a * 23 + b * 11), z = clamp(b, -DEEP, 0), o = oz || bz, r = Math.hypot(ox, o); if (!r) return [a, TOP + n * .5, b];
    const k = Math.atan2(o, ox), f = (ox && o ? .05 + .20 * Math.sin(2 * k) ** 1.4 : .05), e = .012 * (1 - Math.exp(-r / .012)), wave = (ox ? 0 : .010 * Math.sin(a * 7.5 + 2) + .006 * Math.sin(a * 17)) * r / hang;
    return [sx * (Math.min(x, HALF) + Math.cos(k) * (f * r + e)), TOP + n * .5 - r * Math.sqrt(1 - f * f) + .006 * Math.exp(-r / .01), z + (oz ? 1 : -1) * (Math.sin(k) * (f * r + e) + wave)];
  };
  for (let j = 0; j <= W; j++) for (let i = 0; i <= U; i++) { const a = (i / U * 2 - 1) * (HALF + hang), b = -DEEP - hang + j / W * (DEEP + 2 * hang); v.push(...at(a, b)); uv.push(a, b); if (i < U && j < W) { const k = j * (U + 1) + i; ix.push(k, k + U + 1, k + 1, k + 1, k + U + 1, k + U + 2); } }
  const c = new THREE.BufferGeometry(); c.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); c.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); c.setIndex(ix); c.computeVertexNormals();
  const linen = std('#e9e6df', .82, { side: THREE.DoubleSide }); linen.onBeforeCompile = m => {
    m.vertexShader = 'varying vec2 vQ; varying vec3 vWp;\n' + m.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvQ = uv; vWp = (modelMatrix * vec4(position, 1.)).xyz;');
    m.fragmentShader = 'varying vec2 vQ; varying vec3 vWp;\n' + FBM + /* glsl */`
      float ridge(vec2 q) { float n = n2(q); return sqrt(n * n + .01); }
      float linen(vec2 q) { return .0005 * ridge(q * vec2(6., 11.) + .5 * n2(q * 5.)) + .0005 * ridge(q * vec2(15., 23.) + .6 * n2(q * 9.)) + .0004 * ridge(q * vec2(41., 33.)) + .0009 * exp(-pow((q.x + .60 + .01 * n2(q * 9.)) / .005, 2.)) + .0008 * exp(-pow((q.x - .02) / .005, 2.)); }\n` + m.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
      diffuseColor.rgb *= mix(vec3(.84, .88, .96), vec3(.64, .67, .70), smoothstep(-.01, .02, vQ.y)) * (1. + .05 * fbm(vQ * 6.) + .03 * n2(vQ * 900.)); float hem = vQ.y - .185; diffuseColor.rgb *= 1. - .12 * exp(-hem * hem / 4e-6);`)
      .replace('#include <normal_fragment_begin>', `#include <normal_fragment_begin>
      { const float e = .002; vec3 dx = dFdx(vWp), dy = dFdy(vWp); float h = linen(vQ), hx = (linen(vQ + vec2(e, 0.)) - h) / e, hy = (linen(vQ + vec2(0., e)) - h) / e; vec3 U = normalize(vec3(1., 0., 0.)), W = normalize(cross(U, normal)); normal = normalize(normal - (viewMatrix * vec4(1., 0., 0., 0.)).xyz * hx * 1.6 + W * hy * 1.6 * (gl_FrontFacing ? 1. : -1.)); }`)
      // 裏から日が当たるところは、布を透けて明るい
      .replace('#include <aomap_fragment>', '#include <aomap_fragment>\nreflectedLight.directDiffuse = mix(reflectedLight.directDiffuse, diffuseColor.rgb * vec3(.80, .77, .72), .55 * smoothstep(.01, -.02, vQ.y));\n{ const vec4 S[6] = vec4[6](vec4(-.500, -.165, .108, .125), vec4(-.238, -.185, .104, .108), vec4(.056, -.185, .128, .108), vec4(-.835, -.300, .118, .100), vec4(.822, -.235, .124, .100), vec4(.0, -.465, .128, .100)); float s = 0.; for (int i = 0; i < 6; i++) s = max(s, smoothstep(1.08, .90, length((vQ - S[i].xy) / S[i].zw))); vec3 k = mix(vec3(1.), vec3(.74, .77, .82), s); reflectedLight.directDiffuse *= k; reflectedLight.indirectDiffuse *= k; }')
      .replace('#include <emissivemap_fragment>', `float back = 0.; for (int i = 0; i < 2; i++) { vec2 d = vQ - vec2(i == 0 ? -.235 : .245, .115); d.x += d.y * (i == 0 ? .25 : -.25); back += smoothstep(.055, .035, abs(d.x)) * smoothstep(.062, .045, abs(d.y)); } totalEmissiveRadiance += vec3(.030, .026, .018) * back * step(0., vQ.y);`);
  };
  mesh(c, linen);
  // 脚: 両端の厚い板と、前後へ広がる足
  const wood = std('#1b120a', .6), leg = new THREE.Shape(); leg.moveTo(-.07, .70); leg.lineTo(.07, .70); leg.lineTo(.06, .22); leg.quadraticCurveTo(.08, .10, .26, .06); leg.lineTo(.28, 0); leg.lineTo(.17, 0); leg.quadraticCurveTo(0, .06, -.17, 0); leg.lineTo(-.28, 0); leg.lineTo(-.26, .06); leg.quadraticCurveTo(-.08, .10, -.06, .22);
  for (const x of [-.835, .80]) mesh(new THREE.ExtrudeGeometry(leg, { depth: .06, bevelSize: .006, bevelThickness: .006, bevelSegments: 2 }).translate(0, 0, -.03).rotateY(-Math.PI / 2), wood, [x, 0, -.30]);
  mesh(new THREE.BoxGeometry(1.86, .04, .54), wood, [0, .72, -.30]);

  const lathe = (p, n = 48) => new THREE.LatheGeometry(p.map(([r, y]) => V2(r, y)), n), china = std('#b5b4b0', .6, { emissive: '#85837d' }), line = std('#2a2e36', .5), pewter = std('#b9b9b4', .40, { metalness: .8, envMapIntensity: 2.3 }), clay = std('#7e4e32', .42), steel = std('#2f2d2b', .95);
  // 皿はふちの角と内側に濃い線が1本ずつ入る
  const plate = () => { const p = new THREE.Group(), ring = (r, w, y) => new THREE.TorusGeometry(r, w, 6, 96).rotateX(Math.PI / 2).translate(0, y, 0); for (const [geo, m] of [[lathe([[0, .006], [.070, .006], [.086, .012], [.108, .0215], [.1290, .0284], [.1314, .0284], [.1316, .0268], [.108, .0180], [.088, .0085], [.071, .0020], [.069, 0], [0, 0]], 96), china], [ring(.1309, .0010, .0280), line], [ring(.1065, .0010, .0208), line]]) { const o = new THREE.Mesh(geo, m); o.castShadow = o.receiveShadow = true; p.add(o); } return p; };
  const set = (o, [x, , z], s = 1) => { o.position.set(x, TOP, z); o.scale.setScalar(s); g.add(o); return o; }, cup = lathe([[0, 0], [.036, 0], [.037, .005], [.020, .013], [.0085, .024], [.0080, .040], [.0125, .050], [.0085, .058], [.015, .066], [.030, .078], [.0375, .100], [.0385, .128], [.0400, .152], [.0385, .152], [.0365, .128], [.034, .100], [.02, .082], [0, .078]]);
  const goblet = (p, s = .77) => { const o = mesh(cup, pewter); o.position.set(p[0], TOP, p[2]); o.scale.setScalar(s); return o; };
  /** でこぼこした丸い塊。色は上ほど濃く焼ける */
  const lump = (r, a, b, bump, f, o = {}) => { const s = new THREE.SphereGeometry(1, 56, 36, -Math.PI / 2), q = s.attributes.position, c = [], A = new THREE.Color(a), B = new THREE.Color(b); const ph = rand(0, 9); for (let i = 0; i < q.count; i++) { const x = q.getX(i), y = q.getY(i), z = q.getZ(i), n = Math.sin(x * f + ph) * Math.sin(y * f * 1.3 + ph * 2) * Math.sin(z * f * .9 + ph), m = Math.sin(x * f * 3.1 + ph) * Math.sin(z * f * 2.7 - ph) * Math.sin(y * f * 2.3), k = 1 + bump * (n + .4 * m); q.setXYZ(i, x * r[0] * k, Math.max(y, -.55) * r[1] * k, z * r[2] * k); const t = A.clone().lerp(B, clamp(.34 + .45 * y + .5 * n + .4 * m, 0, 1)); c.push(t.r, t.g, t.b); } s.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); s.computeVertexNormals(); return mesh(s, std('#fff', .55, { vertexColors: true, ...o })); };
  const bread = (p, r, y = .03, a = '#dfa961', b = '#a5622a') => lump(r, a, b, .05, 3.1).position.set(p[0], TOP + y, p[2]), greens = (p, r, h = 1, tint = 1) => { const pos = [], nor = [], co = [], ix = []; for (let i = 0; i < 90; i++) { const t = rand(0, TAU), k = Math.sqrt(rand()) * r * .8, y = .010 + .026 * h * (1 - (k / r) ** 2) * rand(.45, 1), w = rand(0, TAU), L = rand(.010, .020), q = new THREE.TubeGeometry(new THREE.CatmullRomCurve3([-1, -.4, .3, 1].map(a => new THREE.Vector3(Math.cos(t) * k + Math.cos(w) * L * a + rand(-.004, .004), y - .004 * a * a + rand(-.002, .003), Math.sin(t) * k + Math.sin(w) * L * a))), 8, rand(.0016, .0030), 5), at = pos.length / 3, c = lin(['#b8902c', '#8f7c22', '#c9a23c', '#66601c'][i % 4]).multiplyScalar(rand(.6, 1.05) * tint); pos.push(...q.attributes.position.array); nor.push(...q.attributes.normal.array); for (let m = q.attributes.position.count; m--;) co.push(c.r, c.g, c.b); ix.push(...Array.from(q.index.array, m => m + at)); } const s = new THREE.BufferGeometry(); for (const [n, a] of [['position', pos], ['normal', nor], ['color', co]]) s.setAttribute(n, new THREE.Float32BufferAttribute(a, 3)); s.setIndex(ix); mesh(s, std('#fff', .45, { vertexColors: true }), [p[0], TOP, p[2]]); };
  const fork = (x, z, a, flip = 1) => { const o = new THREE.Group(); const b = (w, h, d, X) => { const q = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), steel); q.position.x = X * flip; o.add(q); }; b(.10, .0035, .008, 0); b(.045, .0035, .017, .07); for (const s of [-1, 0, 1]) { const q = new THREE.Mesh(new THREE.BoxGeometry(.035, .003, .0035), steel); q.position.set(.11 * flip, 0, s * .0065); o.add(q); } o.position.set(x, TOP + .004, z); o.rotation.y = a; g.add(o); };
  // 位置と大きさは、動画の940コマと1018コマの画素から机の面へ逆算した
  goblet([-.672, 0, -.131]); goblet([-.696, 0, -.42]); goblet([.663, 0, -.24]);
  for (const [x, z, s] of [[-.842, -.335, .84], [-.572, -.51, .85], [-.004, -.50, .91], [.052, -.23, .94], [.817, -.27, .89]]) set(plate(), [x, 0, z], s);
  greens([-.832, 0, -.335], .050); lump([.046, .022, .040], '#a87f24', '#6b5519', .10, 5).position.set(-.832, TOP + .016, -.335); greens([-.010, 0, -.50], .064, .5, .5); greens([.826, 0, -.27], .044); lump([.038, .020, .034], '#a87f24', '#6b5519', .10, 5).position.set(.826, TOP + .016, -.27);
  const bowl = (p, s, h) => { const o = mesh(lathe([[0, 0], [.044, 0], [.046, .006], [.068, .017], [.085, .036], [.094, .060], [.0965, .073], [.0920, .073], [.088, .058], [.078, .036], [.060, .020], [.03, .013], [0, .012]]), clay); o.position.set(p[0], TOP, p[2]); o.scale.set(s, h, s); return o; }; bowl([-.471, 0, -.255], .95, .93); bowl([-.250, 0, -.273], .84, .62);
  bread([-.2505, 0, -.265], [.056, .042, .048], .052, '#e6be7c', '#a8622a'); bread([-.293, 0, -.262], [.029, .030, .030], .062, '#e8bd70', '#b06a24'); bread([.092, 0, -.215], [.048, .034, .044], .026, '#ebb654', '#b46a24'); bread([.0037, 0, -.215], [.032, .027, .031], .021, '#dfa24a', '#a4561c');
  lump([.020, .015, .020], '#7a2f14', '#3d1006', .10, 5, { roughness: .22 }).position.set(.046, TOP + .016, -.188);
  fork(-.879, -.224, .03, 1); fork(-.695, -.55, 1.30, -1); fork(-.417, -.545, 1.30, -1); fork(-.133, -.547, 1.77, -1); fork(.158, -.54, 1.85, -1); fork(.869, -.15, Math.PI + .02, 1);
  return { plate, goblet, steel, china, lump, mesh };
}
/** 背もたれのある木のいす。a は向き（0で背もたれが奥、座る人が手前を向く） */
function chair(scene, x, z, a, w = .36, d = .35) {
  const g = new THREE.Group(), m = std('#5d3a1c', .55), b = (W, H, D, X, Y, Z, rx = 0) => { const o = new THREE.Mesh(new THREE.BoxGeometry(W, H, D), m); o.position.set(X, Y, Z); o.rotation.x = rx; o.castShadow = o.receiveShadow = true; g.add(o); return o; }; g.position.set(x, 0, z); g.rotation.y = a; scene.add(g);
  for (const s of [-1, 1]) { b(.036, .40, .036, s * w / 2, .20, d / 2); b(.036, .42, .040, s * w / 2, .20, -d / 2 - .012, .06); b(.034, .495, .038, s * w / 2, .6425, -d / 2 - .035, -.09); b(.022, .032, d, s * w / 2, .17, 0); b(.022, .030, d, s * w / 2, .27, 0); }
  b(w + .05, .032, d + .05, 0, .40, 0); b(w, .034, .022, 0, .215, d / 2); b(w, .05, .024, 0, .36, d / 2);
  for (const [y, h, z0] of [[.56, .05, -.022], [.79, .075, -.052]]) { const s = new THREE.Shape(); s.moveTo(-w / 2, -h / 2); s.quadraticCurveTo(0, -h * .1, w / 2, -h / 2); s.lineTo(w / 2, h * .3); s.quadraticCurveTo(0, h * 1.25, -w / 2, h * .3); const o = new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: .018, bevelSize: .003, bevelThickness: .003, bevelSegments: 2 }), m); o.position.set(0, y, -d / 2 + z0); o.castShadow = o.receiveShadow = true; g.add(o); }
  return g;
}

// ───── 長衣の人 ─────
const { LEG, SHOE, ears, Grid, Piece, Hand, cloth, makeHair } = BODY;
const mix1 = (a, b, t) => a + (b - a) * t, lin = c => new THREE.Color(c), glsl = c => `vec3(${lin(c).toArray().map(v => v.toFixed(4))})`;
/** そで。[a, b] はそで口の幅と厚みの半分 */
const SLEEVE = ([a, b]) => [[-.17, .066, .058], [-.14, .064, .058], [-.07, .060, .057], [.06, .056, .056], [.28, .054, .056], [.55, .053, .058], [.8, .053, .060], [1, .053, .062], [1.2, mix1(.052, a, .1), mix1(.060, b, .1)], [1.4, mix1(.052, a, .35), mix1(.058, b, .35)], [1.6, mix1(.052, a, .7), mix1(.056, b, .7)], [1.78, a * .98, b * .98], [1.86, a, b], [1.87, a * .96, b * .94], [1.78, a * .90, b * .86], [1.6, a * .80, b * .76]];
/** 胸の基準点から見た胴の輪。[前の高さ, 前の奥行き, 後ろの高さ, 後ろの奥行き, 幅の半分, 腕につられて上がる割合] */
const TORSO = [[-.215, .138, -.195, -.134, .182, 0], [-.145, .136, -.120, -.137, .192, 0], [-.088, .134, -.048, -.138, .198, .1], [-.042, .128, .020, -.131, .198, .4], [-.005, .118, .054, -.115, .158, .7], [.024, .106, .090, -.099, .142, .7], [.045, .093, .104, -.080, .104, .4], [.060, .079, .110, -.066, .080, .3], [.056, .074, .105, -.061, .075, .3]];
/** 料理人の立ちえり。並びは TORSO と同じ */
const COLLAR = [[.046, .078, .092, -.078, .088], [.062, .067, .104, -.074, .074], [.080, .061, .117, -.073, .068], [.096, .058, .129, -.073, .066], [.094, .053, .127, -.068, .061]];
/** 座ったひざ下まで、立ったすそまで。[腰→ひざ→足首の位置, 横の半径, 前後の半径] */
const SEATED = [[-.36, .05, .04], [-.33, .13, .09], [-.24, .185, .125], [-.05, .200, .135], [.2, .205, .125], [.45, .213, .115], [.7, .220, .110], [.88, .224, .110], [1, .224, .112], [1.12, .223, .112], [1.35, .226, .108], [1.6, .235, .110], [1.82, .247, .118], [1.835, .242, .114], [1.8, .228, .104]];
const STANDING = [[-.10, .165, .130], [.05, .178, .142], [.25, .190, .152], [.5, .198, .158], [.75, .205, .162], [1, .212, .166], [1.25, .220, .172], [1.5, .228, .178], [1.72, .236, .184], [1.735, .232, .180], [1.7, .215, .165]];
const run = (P, t) => { t = clamp(t, 0, 1) * (P.length - 1); const k = Math.min(P.length - 2, Math.floor(t)), f = t - k, q = i => P[clamp(i, 0, P.length - 1)]; return P[0].map((_, m) => { const a = q(k - 1)[m], b = q(k)[m], c = q(k + 1)[m], d = q(k + 2)[m]; return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3); }); };
/** 面の上に掛けた帯状の布。pts は [列, 輪] の道すじ、half は幅の半分(m)、fold はひだの数 */
const strap = (P, pts, half, h, fold, n = 28, m = 72) => P.patch(n, m, (s, t) => {
  const c = run(pts, t), a = run(pts, t - .02), b = run(pts, t + .02), [mu, mv] = P.size(c[0], c[1]), x = (b[0] - a[0]) * mu, y = (b[1] - a[1]) * mv, l = Math.hypot(x, y) || 1, o = (s - .5) * 2 * half;
  return [c[0] - y / l * o / mu, c[1] + x / l * o / mv, h * smooth(s, 0, .035) * smooth(s, 1, .965) * (1 + .30 * Math.sin(s * fold * TAU + .9 * Math.sin(t * 4))) + .0008];
});

/** 布を体にかぶせ、重さで垂れた形を 933〜1027 コマまで順に求めておく（どのコマへ飛んでも同じ形になる）。
 *  cut は型紙で、上から順に [上端からの距離, その高さでの長さ]。pin(n) は上端の点、bars(n) はぶつかる棒 [端, 端, 太さ, 太さ]、start(i, j) は落とし始めの位置 */
const drape = (cut, C, pin, bars, start, { hold = 1, board = false, warm = 110, drag = .965, grip = .06 } = {}) => {
  const R = cut.length, W = C + 1, N = R * W, x = new Float64Array(N * 3), old = new Float64Array(N * 3), tie = [], id = (i, j) => (i * W + j) * 3;
  const link = (i, j, y, z, l, k) => { if (y < R && z <= C && z >= 0) tie.push([id(i, j), id(y, z), l, k, i < hold ? 0 : .5, y < hold ? 0 : .5]); };
  cut.forEach(([s, l], i) => { const h = l / C, [s1, l1] = cut[i + 1] || [s, l], v = s1 - s, d = Math.hypot(v, (h + l1 / C) / 2); for (let j = 0; j <= C; j++) { link(i, j, i, j + 1, h, 1); link(i, j, i + 1, j, v, 1); link(i, j, i + 1, j + 1, d, .4); link(i, j, i + 1, j - 1, d, .4); link(i, j, i, j + 2, 2 * h, -.25); link(i, j, i + 2, j, (cut[i + 2]?.[0] ?? 0) - s, -.12); x.set(start(i, j), id(i, j)); } });
  old.set(x); const out = [], go = [0, 0, 0]; let was;
  const step = (top, body) => {
    const mid = mul(top.reduce((a, p) => add(a, p), [0, 0, 0]), 1 / top.length); for (let m = 0; m < 3; m++) go[m] = was ? (mid[m] - was[m]) * (1 - drag) : 0; was = mid; top.forEach((p, j) => x.set(p, j * 3));
    for (let k = hold * W * 3; k < N * 3; k += 3) for (let m = 0; m < 3; m++) { const v = clamp((x[k + m] - old[k + m]) * drag + go[m], -.03, .03); old[k + m] = x[k + m]; x[k + m] += v - (m === 1 ? .00272 : 0); }
    for (let it = 0; it < 7; it++) {
      for (const [a, b, l, k, wa, wb] of tie) { const dx = x[b] - x[a], dy = x[b + 1] - x[a + 1], dz = x[b + 2] - x[a + 2], d = Math.sqrt(dx * dx + dy * dy + dz * dz) || 1e-6; if (k < 0 && d > l) continue; const e = (d - l) / d * Math.abs(k), s = wa + wb ? e / (wa + wb) : 0; x[a] += dx * s * wa; x[a + 1] += dy * s * wa; x[a + 2] += dz * s * wa; x[b] -= dx * s * wb; x[b + 1] -= dy * s * wb; x[b + 2] -= dz * s * wb; }
      if (it % 2 === 0) for (let k = hold * W * 3; k < N * 3; k += 3) {
        for (const [a, b, ra, rb] of body) { const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], px = x[k] - a[0], py = x[k + 1] - a[1], pz = x[k + 2] - a[2], t = clamp((px * ux + py * uy + pz * uz) / (ux * ux + uy * uy + uz * uz), 0, 1), r = ra + (rb - ra) * t, dx = px - ux * t, dy = py - uy * t, dz = pz - uz * t, d = Math.sqrt(dx * dx + dy * dy + dz * dz) || 1e-6; if (d < r) { const e = r / d - 1; x[k] += dx * e; x[k + 1] += dy * e; x[k + 2] += dz * e; const mx = x[k] - old[k], my = x[k + 1] - old[k + 1], mz = x[k + 2] - old[k + 2], q = (mx * dx + my * dy + mz * dz) / (d * d); x[k] -= (mx - dx * q) * grip; x[k + 1] -= (my - dy * q) * grip; x[k + 2] -= (mz - dz * q) * grip; for (let m = 0; m < 3; m++) old[k + m] += (x[k + m] - old[k + m]) * .35; } }
        if (board && x[k + 2] > -.612 && x[k + 1] < TOP + .006) { if (x[k + 2] > -.60) x[k + 1] = TOP + .006; else x[k + 2] = -.612; for (let m = 0; m < 3; m++) old[k + m] += (x[k + m] - old[k + m]) * .5; }
      }
    }
  };
  // 1コマを2回に分け、体の形も間を補う
  let p0 = pin(933), b0 = bars(933); for (let k = warm; k--;) step(p0, b0); out.push(Float32Array.from(x)); const half = (a, b) => a.map((p, i) => typeof p === 'number' ? (p + b[i]) / 2 : half(p, b[i]));
  for (let n = 934; n <= 1027; n++) { const p = pin(n), b = bars(n); step(half(p0, p), half(b0, b)); step(p, b); p0 = p; b0 = b; out.push(Float32Array.from(x)); }
  return { R, W, put(G, name, n) { const f = clamp(n - 933, 0, 94), i = Math.min(93, Math.floor(f)), a = out[i], b = out[i + 1], t = f - i; for (let r = 0; r < R; r++) for (let j = 0; j < W; j++) { const o = (r * W + j) * 3; G.put(name, R - 1 - r, j, [a[o] + (b[o] - a[o]) * t, a[o + 1] + (b[o + 1] - a[o + 1]) * t, a[o + 2] + (b[o + 2] - a[o + 2]) * t]); } } };
};
/** 型紙の寸法を、しわの計算の元になる形として格子に書く */
const lay = (G, k, cut, C) => { let y = 0; cut.forEach(([s, l], i) => { const r = l / TAU; if (i) y -= Math.sqrt(Math.max(1e-6, (s - cut[i - 1][0]) ** 2 - (r - cut[i - 1][1] / TAU) ** 2)); G.ring(k, cut.length - 1 - i, [0, y, 0], [r, 0, 0], [0, 0, r]); }); };
/** 体を棒の集まりで表したもの。pad は布の厚みぶんのすき間 */
const bars = (o, w, pad, legs) => {
  const r = (x, y, z) => add(o.C, qrot(o.qC, [x * w, y, z * w])), h = (x, y, z) => add(o.P, qrot(o.qP, [x * w, y, z * w])), B = [-.062, 0, .062].map(x => [r(x, -.07, -.002), h(x, .08, 0), .128 * w + pad, .124 * w + pad]);
  [1, -1].forEach((g, j) => { const S = add(o.S[j], [0, -.022, 0]); if (legs) B.push([o.J[j], o.Kj[j], .088 + pad, .062 + pad], [o.Kj[j], o.Aj[j], .058 + pad, .048 + pad]); else B.push([r(g * .035, .050, -.008), S, .050 + pad, .050 + pad], [S, o.E[j], .055 + pad, .060 + pad], [o.E[j], o.W[j], .060 + pad, .052 + pad]); });
  return B;
};

class Robed {
  /** L は衣装。top 胴 / sleeve そで / robe・under すそ / cuff そで口 / w 体の幅 / stand 立っている / legs ズボン / drapes 垂らす布 */
  constructor(scene, L, head, at) {
    const g = this.group = new THREE.Group(), first = at(933), D = L.drapes?.(at, L.w || 1) || {}; this.L = L; this.head = head; this.D = {}; scene.add(g);
    const G = this.g = new Grid({ top: [13, 48, 2.4], sl: [16, 20], sr: [16, 20], skin: [6, 28], ...(L.robe && { robe: [L.stand ? 11 : 15, 48, 2.3] }), ...(L.under && { under: [L.stand ? 11 : 15, 48, 2.3] }), ...((L.legs || L.shins) && { ll: [LEG.length, 20], lr: [LEG.length, 20] }), ...(L.collar && { collar: [5, 28, 2, true] }), ...Object.fromEntries(Object.entries(D).map(([k, d]) => [k, [d.cut.length, d.cols, 2, true]])) });
    this.shape({ ...first, E: first.S.map(s => add(s, [0, -.29, 0])), W: first.S.map(s => add(s, [0, -.56, 0])), An: [[1, 0, 0], [1, 0, 0]] }); for (const [k, d] of Object.entries(D)) lay(G, k, d.cut, d.cols); G.keep();
    const wool = (color, x = {}) => ({ color, rim: true, fill: L.lift, sheen: color, rough: .88, spec: .10, seed: L.seed, folds: [.0028, .012, .010], kind: 'wool', lin: lin(color).multiplyScalar(.35), ...x }), put = (P, o) => cloth(g, P, L, o);
    // 下に着た丸首は、胴の布の上端を塗り分けて見せる
    const neck = L.neck ? `{ float nb = smoothstep(${(L.collarBand || 10.76).toFixed(2)}, ${((L.collarBand || 10.76) + .08).toFixed(2)}, vG.y); c = mix(c, ${glsl(L.neck)} * (1. + .06 * n2(q * 300.)), nb); cAO *= 1. - .45 * exp(-pow((vG.y - ${((L.collarBand || 10.76) + .03).toFixed(2)}) / .08, 2.)); }` : '';
    put(new Piece(G, 'top').all(128, 76), wool(L.top, { weave: L.weave ?? .3, folds: L.creases || (L.stand ? [.0016, .008, .006] : [.0028, .012, .010]), ...((L.topPaint || neck) && { kind: 'top' + L.seed, paint: neck + (L.topPaint?.(G.s.top.arc) || '') }) }));
    ['sl', 'sr'].forEach((k, j) => put(new Piece(G, k).all(48, 120), wool(L.sleeve, { weave: L.weave ?? .3, folds: [L.stand ? .0022 : .0052, .012, .008], seed: L.seed + j * 5 + 2, lin: lin(L.sleeve).multiplyScalar(.45), ...(L.square && { kind: 'armhole', paint: 'if (vCut > 0.) discard; cAO *= 1. - .55 * smoothstep(-.012, 0., vCut);' }), ...(L.sleevePaint && { kind: 'sleeve' + L.seed, paint: L.sleevePaint, spec: .4 }) })));
    if (L.robe) put(new Piece(G, 'robe').all(128, 90), wool(L.robe, { folds: [.0050, .010, .010], ...(L.robePaint && { kind: 'robe' + L.seed, paint: L.robePaint, spec: .4 }) }));
    if (L.under) put(new Piece(G, 'under').all(96, 60), wool(L.under, { folds: [.0045, .008, .008], seed: L.seed + 8 }));
    for (const k of ['ll', 'lr']) if (G.s[k]) put(new Piece(G, k).all(36, 90), L.legs ? wool(L.legs, { seed: L.seed + (k === 'lr') * 7 }) : { color: L.skin, lin: L.skin, rough: .66, spec: .22, folds: [.0004, 0, 0], kind: 'shin', skin: true, weave: 0, seed: 3 });
    if (head) put(new Piece(G, 'skin').all(48, 36), { color: lin(L.skin).multiply(L.nape ? new THREE.Color(1.24, 1.0, .75) : new THREE.Color(1.02, .84, .62)), lin: L.skin, rough: .5, spec: .8, folds: [.0004, .0016, .0006], kind: L.nape ? 'nape' : 'shin', skin: true, weave: 0, seed: 2, paint: L.nape && `{ float back = 1. - abs(vG.x - 14.) / 14.; c = mix(c, vec3(.0035, .003, .003), .93 * smoothstep(3.10, 3.34, vG.y + 2.4 * (back - 1.) + .06 * n2(q * vec2(420., 60.))) * smoothstep(.40, .50, back)); }` });
    if (L.collar) put(new Piece(G, 'collar').all(80, 20), wool(L.top, { folds: [.0008, .002, .002], lin: L.top }));
    for (const [pts, half, h, fold, color, band = 'top'] of L.straps || []) put(strap(new Piece(G, band), pts, half, h, fold), wool(color, { folds: [.0020, .005, .005], seed: L.seed + 3 }));
    for (const [k, d] of Object.entries(D)) {
      const sim = this.D[k] = d.still ? { put: (G, k) => d.cut.forEach((_, i) => { for (let j = 0; j <= d.cols; j++) G.put(k, d.cut.length - 1 - i, j, d.still(i, j)); }) } : drape(d.cut, d.cols, d.pin, d.bars, d.start, d), R = d.cut.length - 1, C = d.cols, o = wool(d.color, { folds: d.folds || [.0022, .006, .006], seed: L.seed + 6, lin: d.lin, ...(d.paint && { kind: k + L.seed, paint: d.paint }) }); sim.put(G, k, 933);
      put(new Piece(G, k).all(C * 4, R * 8), o); put(new Piece(G, k).cord([...Array.from({ length: R * 2 + 1 }, (_, i) => [.02, R - i / 2]), ...Array.from({ length: C + 1 }, (_, j) => [mix1(.02, C - .02, j / C), .03]), ...Array.from({ length: R * 2 + 1 }, (_, i) => [C - .02, i / 2])], d.edge || .0024, 0, 7), { ...o, kind: 'wool', paint: '' });
    }
    L.more?.(G, put, wool, g);
    const palm = L.stand ? L.skin : lin(L.skin).multiply(new THREE.Color(1.06, .94, .70)); this.hands = [new Hand(g, palm), new Hand(g, palm)]; if (head) g.add(head);
    if (L.feet) this.feet = [0, 1].map(() => { const f = sandal(lin(L.skin).multiplyScalar(.42)); g.add(f); return f; });
  }
  shape(o, n) {
    const G = this.g, L = this.L, w = L.w || 1, B = L.belly || 1, low = L.flare || 1, hip = (y, z = 0) => add(o.P, qrot(o.qP, [0, y, z * w])), rib = (y, z = 0) => add(o.C, qrot(o.qC, [0, y, z * w])), X = (q, a) => qrot(q, [a * w, 0, 0]);
    const sx = unit(sub(o.S[0], o.S[1])), up = sub(mul(add(o.S[0], o.S[1]), .5), rib(.004)), ring = (k, i, f, b, x, ...turn) => G.ring(k, i, mul(add(f, b), .5), x, mul(sub(f, b), .5), ...turn);   // 列は 0=背中・12=本人の右・24=前・36=左
    [[-.08, .158 * low, .192 * low], [.04, .146 * low, .180 * low], [.14, .134 * B, .168 * B]].forEach(([y, d, a], i) => ring('top', i, hip(y, d), hip(y, -d), X(o.qP, a), 0, Math.PI));
    ring('top', 3, mix(hip(.14, .136 * B), rib(-.215, .138 * B), .5), mix(hip(.14, -.134 * B), rib(-.195, -.134 * B), .5), X(qlerp(o.qP, o.qC, .5), .172 * B), 0, Math.PI);
    const trim = i => L.waist ? mix1(L.waist, 1, i / 2 > 1 ? 1 : i / 2) : 1, thin = i => i === 4 || i === 5 ? L.thin || 1 : 1, chest = i => i < 4 ? L.chest || 1 : i > 5 ? L.neck2 || 1 : 1; TORSO.forEach(([yf, zf, yb, zb, a, lift], i) => ring('top', 4 + i, add(rib(yf, zf * trim(i) * (i > 5 ? chest(i) : thin(i))), mul(up, lift)), add(rib(yb - (1 - thin(i)) * .06, zb * trim(i) * (1 + thin(i)) / 2), mul(up, lift)), i < 2 ? X(o.qC, a * chest(i) * trim(i)) : mul(sx, L.square && [, , .99, 1, 1, .80][i] * L.square[0] || a * w * chest(i)), 0, Math.PI));
    // そでなしの胴着は、肩先が角ばって腕の付け根より上に張り出す。輪の左右だけを持ち上げて作る
    const sy = qrot(o.qC, [0, 1, 0]), sz = qrot(o.qC, [0, 0, 1]), [half, tip, neck] = L.square || [];
    if (L.square) [tip - .055, tip - .006, mix1(tip, neck, .36), mix1(tip, neck, .78), neck, neck - .003].forEach((y, i) => { const P = Array.from({ length: 48 }, (_, c) => sub(G.get('top', 7 + i, c), o.C)), a = Math.abs(dot(P[12], sx)), z = dot(P[24], sz), h = (dot(P[12], sy) + dot(P[36], sy)) / 2; P.forEach((p, c) => { const r = (dot(p, sx) / a) ** 2, k = i > 3 ? r + (1 - r) * smooth(dot(p, sz) / z, .2, -.5) : r; G.put('top', 7 + i, c, add(o.C, mad(p, sy, (y - h) * k))); }); });
    if (L.collar) COLLAR.forEach(([yf, zf, yb, zb, a], i) => ring('collar', i, rib(yf, zf), rib(yb, zb), X(o.qC, a), .05 + .02 * i));
    const side = qrot(o.qP, [1, 0, 0]), T = add(o.HC, qrot(o.qH, [0, -.072, -.014])), nd = unit(sub(T, o.N)), nx = qrot(qlerp(o.qC, o.qH, .5), [1, 0, 0]), nz = unit(cross(nx, nd));
    (L.nape ? [[rib(.01), qrot(o.qC, [1, 0, 0]), qrot(o.qC, [0, 0, 1]), .064, .040], [mad(o.N, nd, .010), nx, nz, .050, .040], [mix(o.N, T, .45), nx, nz, .051, .045], [mix(o.N, T, .75), nx, nz, .052, .060], ...[[-.066, .052, .067], [-.030, .058, .067]].map(([y, a, d]) => [add(o.HC, qrot(o.qH, [0, y, -.022])), qrot(o.qH, [1, 0, 0]), qrot(o.qH, [0, 0, 1]), a, d])]
      : [[rib(.01), qrot(o.qC, [1, 0, 0]), qrot(o.qC, [0, 0, 1]), .100, .070], [mad(o.N, nd, .010), nx, nz, .068, .064], [mix(o.N, T, .45), nx, nz, .059, .060], [mix(o.N, T, .75), nx, nz, .059, .060], [T, nx, nz, .061, .063], [add(o.HC, qrot(o.qH, [0, -.03, -.014])), nx, nz, .05, .055]]).forEach(([c, x, z, a, d], i) => G.ring('skin', i, c, mul(x, a), mul(z, d)));
    if (L.square) for (let c = 0; c < 28; c++) { const u = (24 + c * 48 / 28) % 48, p = mix(G.get('top', 12, Math.floor(u)), G.get('top', 12, Math.ceil(u) % 48), u % 1); G.put('skin', 0, c, mad(mix(p, o.N, .05), sy, -.004)); }
    [1, -1].forEach((s, j) => {
      const k = j ? 'sr' : 'sl', cuff = L.cuff || [.050, .052], reach = [].concat(L.reach || 0), [fat, back] = L.cap || [1, 0], prof = SLEEVE(cuff).map(([t, a, d], i) => { const f = mix1(1, fat, smooth(i, 9, 4)) * (L.cap && !i ? .5 : 1) * mix1(1, L.loose || 1, smooth(i, 11, 8)); return [t + (reach[j] ?? reach[0]) * smooth(i, 8, 11), a * f, d * f]; }), S = add(o.S[j], qrot(o.qC, [-s * .006, -.006, back])); G.limb(k, S, o.E[j], o.W[j], o.An[j], prof, .24, w);
      // つけ根は、胴の中から横へ出て腕の向きへ曲がる
      const arm = sub(o.E[j], S), d = unit(arm), A = add(add(o.C, qrot(o.qC, [s * (L.cap ? .050 : .092) * w, L.cap ? .030 : .006, back - .008 * w])), mul(up, .8)), B = mad(S, d, L.cap ? .045 : .012), D = mad(S, arm, .55); if (L.square) { const y = tip - .050; for (const p of [A, B]) p.splice(0, 3, ...mad(p, sy, y - dot(sub(p, o.C), sy))); }
      for (let i = 0; i < 5; i++) { const u = i / 5, p = add(add(mul(A, (1 - u) ** 2), mul(B, 2 * u * (1 - u))), mul(D, u * u)), t = unit(add(mul(sub(B, A), 1 - u), mul(sub(D, B), u))), q = [...cross(d, t), 1 + dot(d, t)], m = Math.hypot(...q) || 1, r = q.map(v => v / m), c0 = mad(S, arm, prof[i][0]); for (let c = 0; c < 20; c++) { let d = qrot(r, sub(G.get(k, i, c), c0)); if (L.square) d = mad(d, sz, dot(d, sz) * ([.50, .60, .78, .94, 1][i] - 1)); G.put(k, i, c, add(p, d)); } }
      // 胴着のそでぐりは肩先から下ほど内へ寄る。その線より内側のそでは胴着の下に隠れる
      if (L.square) for (let i = 0; i < 16; i++) for (let c = 0; c < 20; c++) { const p = G.get(k, i, c), q = sub(p, o.C); G.put(k, i, c, [...p, half - .010 - .30 * clamp(tip - dot(q, sy), 0, .16) - dot(q, sx) * s - [0, 0, 0, 0, 0, .02, .05][i > 6 ? 6 : i] - (i > 6 ? .1 : 0)]); }
      // 広いそで口は重みで下がる
      for (let i = 9; i < 16; i++) for (let c = 0; c < 20; c++) { const p = G.get(k, i, c); p[1] -= Math.max(0, cuff[1] - .05) * .8 * smooth(i, 8, 12); G.put(k, i, c, p); }
    });
    const body = (k, prof, pleat, a = o.P, b = o.K, c = o.A) => { G.limb(k, a, b, c, side, prof, .30, w); for (let i = 0; i < prof.length; i++) { const f = pleat * smooth(prof[i][0], .8, 1.8); if (f) for (let j = 0; j < 48; j++) { const p = G.get(k, i, j), t = Math.min(prof[i][0], 2), m = t < 1 ? mix(a, b, t) : mix(b, c, t - 1), r = sub(p, m), e = 1 + f * (Math.cos(j / 48 * TAU * 9 + L.seed) + .6 * Math.sin(j / 48 * TAU * 5 + L.seed * 2)); G.put(k, i, j, [m[0] + r[0] * e, p[1], m[2] + r[2] * e]); } } }, slim = L.slim || 1;
    if (L.robe) body('robe', (L.stand ? STANDING : SEATED).map(([t, a, d]) => [t, t > .3 ? a * mix1(1, slim, smooth(t, .3, 1)) : a, d]), .05);
    if (L.under) body('under', (L.stand ? STANDING : SEATED).map(([t, a, d]) => [t > 1 ? 1 + (t - 1) * L.long : t, a * .94 * (t > .3 ? mix1(1, slim, smooth(t, .3, 1)) : 1), d * .9]), .035);
    if (L.legs || L.shins) [0, 1].forEach(j => G.limb(j ? 'lr' : 'll', o.J[j], o.Kj[j], o.Aj[j], side, LEG.map(([t, a, d]) => L.legs ? [t, a * .80, d * .80] : [t, a * .60 * (t > 1.4 ? .72 : 1), d * .60 * (t > 1.4 ? .75 : 1)]), .19, .92));
    if (n !== undefined) for (const k in this.D) this.D[k].put(G, k, n);
  }
  update(o, face, n) {
    this.shape(o, n); this.g.tex.needsUpdate = true; [0, 1].forEach(j => this.hands[j].update(o.W[j], o.E[j], o.hand[j], .90));
    if (this.head) { if (this.head.parent !== this.group) this.group.add(this.head); this.head.position.set(...o.HC); this.head.quaternion.set(...o.qH); this.head.scale.setScalar(this.L.size || 1); this.head.userData.set(...face.map((v, k) => v / ([1, 5, 6, 7, 8, 9, 10].includes(k) ? 100 : 1000))); }
    this.feet?.forEach((f, j) => { f.position.set(...o.Aj[j]); f.quaternion.set(...euler(o.yaw + (j ? -14 : 14), 0, 0)); });
  }
}
/** 革のサンダルをはいた足 */
function sandal(skin) {
  const g = new THREE.Group(), flesh = std(skin, .5), hide = std('#120a06', .45, { side: THREE.DoubleSide }), put = (geo, m) => { const o = new THREE.Mesh(geo, m); o.castShadow = o.receiveShadow = true; g.add(o); return o; };
  put(SHOE.up.clone().scale(.86, .74, .70).translate(0, -.012, 0), flesh); for (let i = 0; i < 5; i++) put(new THREE.SphereGeometry([.015, .012, .0115, .011, .010][i], 14, 10), flesh).position.set([-.026, -.006, .009, .022, .033][i], -.066, [.155, .160, .153, .144, .132][i]);
  put(SHOE.slab(-.1, .23, .0035, -.0885, .0085).scale(1.06, 1, .80), hide); put(SHOE.slab(-.1, -.022, .002, -.09, .012).scale(1.05, 1, .86), hide);
  for (const [z, r, y, w, tilt] of [[.112, .046, -.080, .030, .1], [.062, .047, -.080, .026, .5], [.020, .046, -.078, .024, .9]]) { const b = put(new THREE.CylinderGeometry(1, 1, w, 24, 1, true, -Math.PI / 2, Math.PI).rotateX(-Math.PI / 2), hide); b.scale.set(r, .040 + (.112 - z) * .55, 1); b.position.set(0, y, z); b.rotation.x = -tilt; }
  const a = put(new THREE.TorusGeometry(.040, .0065, 8, 28).rotateX(Math.PI / 2), hide); a.position.set(0, -.012, -.030); a.scale.set(.95, 2, 1.15); return g;
}

/** 人の動き。[コマ, {…}] で、書いていない項目は前のキーのまま（位置は世界の中で止まる）。
 *  c=えりの前, e=両目の間, l/r=左右の手首, p=腰 は [画素u, 画素v, 奥行き]。b=胴, h=頭 は [左右, 前傾, 横傾き]（度）。
 *  lh/rh=手 [指先の向き×3, 親指の向き×3, 握り, 親指, 開き, 人さし指の握り]、lp/rp=ひじを張る向き、f=表情（take.js の face と同じ並び） */
const act = (keys, seen) => {
  const face = (n, a, p) => seen ? [a[0] + Math.atan2(-p[0], dolly(n)[0] - p[2]) * 360 / TAU, a[1], a[2]] : a;
  let s = {}; const list = keys.map(([n, k]) => { s = { ...s, ...k }; for (const m of 'celrp') if (k[m]) s[m] = px(n, ...k[m]); return [n, { ...s, b: face(n, s.b, s.c), h: face(n, s.h, s.e) }]; }), names = Object.keys(list[0][1]), at = curve(list.map(([b, o]) => ({ b, v: names.flatMap(m => o[m]) })));
  return n => { const v = at(n), o = {}; let i = 0; for (const m of names) { const l = list[0][1][m].length; o[m] = v.slice(i, i += l); } return o; };
};
/** 状態から骨格へ。seat は座る人の [腰, ひざ, 足首]（世界の座標） */
const figure = (s, L) => {
  const qC = euler(...s.b), qP = euler(s.b[0], s.b[1] * .25, s.b[2] * .3), qH = euler(...s.h), w = L.w || 1, C = sub(s.c, qrot(qC, [0, .055, (L.throat || .085) * w])), HC = sub(s.e, qrot(qH, [0, 0, .092 * (L.size || 1)])), P = s.p ? sub(s.p, qrot(qP, [0, .13, 0])) : L.seat[0], side = qrot(qP, [1, 0, 0]);
  const K = L.seat ? L.seat[1] : [P[0], P[1] * .55, P[2] + .02], A = L.seat ? L.seat[2] : [K[0], .09, P[2] - .01], gap = L.gap || .10, step = j => { const v = j ? s.wr : s.wl; return v ? [v[0], 0, v[1]] : [0, 0, 0]; };
  const o = { P, qP, C, qC, HC, qH, N: add(C, qrot(qC, [0, .045, -.012])), K, A, S: [], E: [], W: [], An: [], hand: [], J: [], Kj: [], Aj: [], yaw: s.b[0] };
  [1, -1].forEach((g, j) => {
    const T = j ? s.r : s.l, h = j ? s.rh : s.lh, r = qrot([-qC[0], -qC[1], -qC[2], qC[3]], sub(T, C)), S = add(C, qrot(qC, [g * (BONE.shoulder - .016) * w, .004 + .045 * smooth(r[1], -.05, .35), (L.setback || 0) * (smooth(r[2], .15, .40) - 1) + .035 * smooth(r[2], .2, .5)])), [E, W, n] = ik(S, T, BONE.upper * (L.arm || 1), BONE.fore * (L.arm || 1), j ? s.rp : s.lp), F = unit(h.slice(0, 3)), t = h.slice(3, 6), U = unit(mad(t, F, -dot(t, F)));
    o.S.push(S); o.E.push(E); o.W.push(W); o.An.push(n); o.hand.push({ F, T: U, N: mul(cross(F, U), g), curl: h[6], thumb: h[7], spread: h[8], index: h[9] });
    o.J.push(mad(P, side, g * .09)); o.Kj.push(add(mad(K, side, g * gap), mul(step(j), .5))); o.Aj.push(add(mad(A, side, g * gap * (L.shins ? .6 : 1)), step(j)));
  });
  return o;
};

// ───── 出てくる人 ─────
const FLAT = [.1, -1, .15, -.3, .1, -1], NEUTRAL = [0, -2, -1, 0, 0, 0, 0, 0, 0, 10, 0], LAUGH = [34, 15, 7, 7, 1, 0, 0, 0, 32, 32, 95];
const MESS = 'c = mix(c, vec3(.37, .155, .007) * (.80 + .30 * n2(q * 60.)), ms * .96); cR = mix(cR, .30, ms); cS = mix(cS, .45, ms); hx += ms * .05 * n2(q * 90.); hy += ms * .05 * n2(q * 90. + 9.);';
/** 輪 r で、正面の中心から横に x(m) 離れた列までの数 */
const HALFW = [.192, .180, .168, .172, ...TORSO.map(r => r[4])], away = (x, r) => { const i = clamp(Math.floor(r), 0, 11), a = mix1(HALFW[i], HALFW[i + 1], r - i); return Math.asin(Math.min(1, (x / a) ** 1.2)) / TAU * 48; };
/** 体に沿う輪の上の点。前と後ろの [高さ, 奥行き] と幅の半分から */
const hoop = (o, q, [yf, zf, yb, zb, a], w, t) => add(o, qrot(q, [Math.sin(t) * a * w, (yf + yb) / 2 + (yf - yb) / 2 * Math.cos(t), ((zf + zb) / 2 + (zf - zb) / 2 * Math.cos(t)) * w]));
const CAST = [
  { who: 0, glow: [2.85, 2.95, 2.35], fill: 0, seed: 1.3, size: 1, w: .95, belly: 1.02, reach: [-.35, 0], top: '#0a0a0b', sleeve: '#697885', cuff: [.050, .084], robe: '#453947', under: '#546577', long: 1.14, skin: '#a3786a', feet: true, gap: .09, seat: [[-1.41, .50, -.66], [-1.03, .50, -.60], [-1.05, .09, -.50]],
    topPaint: () => `{ c = mix(c, ${glsl('#4c4f42')}, smoothstep(.022, .034, abs(q.x)) * mix(smoothstep(5., 6., vG.y), smoothstep(3.0, 3.2, vG.y), smoothstep(.09, .12, abs(q.x)))); float z = smoothstep(2.95, 2.85, vG.y), g = sin(q.x * 190. + 2. * n2(q * 20.)); c = mix(c, ${glsl('#453947')}, z); hx += z * .30 * g * smoothstep(2.3, 2., vG.y); cAO *= 1. - .5 * exp(-pow((vG.y - 2.3) / .10, 2.)) - .4 * exp(-pow((vG.y - 2.9) / .08, 2.)); }`,
    drapes: (at, w) => {
      const C = 40, base = [.050, .108, .114, -.096, .114], turn = (j, g) => g + (TAU - 2 * g) * j / C;
      const collar = (o, t) => { const T = add(o.HC, qrot(o.qH, [0, -.072, -.014])), d = unit(sub(T, o.N)), x = qrot(qlerp(o.qC, o.qH, .5), [1, 0, 0]); return mad(mad(mad(mix(o.N, T, .40), x, .070 * Math.sin(t)), unit(cross(x, d)), .073 * Math.cos(t)), d, -.016 * Math.cos(t)); };
      return { cape: { cols: C, hold: 2, color: '#6c7664', lin: '#262b21', folds: [.0016, .005, .005], edge: .0032, cut: [[0, .45], [.036, .60], [.072, .78], [.108, .94], [.148, 1.09], [.188, 1.20], [.228, 1.29], [.268, 1.37], [.308, 1.45], [.348, 1.53], [.388, 1.61], [.425, 1.68]],
        pin: n => { const o = at(n); return [t => collar(o, t), t => hoop(o.C, o.qC, base, w, t)].flatMap((f, i) => Array.from({ length: C + 1 }, (_, j) => f(turn(j, i ? .12 : .24)))); }, bars: n => bars(at(n), w, .020).filter((_, i) => i !== 5),   // 左の前腕は、すそを押し上げずに前から抜ける
       
        start: (i, j) => { const o = at(933), t = turn(j, .12), s = Math.max(0, .040 * i - .035); return add(hoop(o.C, o.qC, base, w, t), qrot(o.qC, [Math.sin(t) * s, .03 * Math.min(1, s * 9), Math.cos(t) * s])); } } };
    },
    keys: [[933, { c: [420, 586, -.52], b: [62, 26, 0], e: [476, 508, -.50], h: [50, 8, 4], r: [486, 578, -.38], rh: [.93, .36, .05, -.3, .8, -.3, .72, .45, .05, .05], rp: [-.2, -1, .4], l: [500, 676, -.62], lh: [1, -.05, .1, 0, .3, 1, .4, .4, .1, .4], lp: [-.2, -.6, -1], f: [1.5, 6, 2.5, 0, 1, 0, 30, 0, 0, 20, 35] }],
      [944, { r: [482, 580, -.38], rh: [.90, .42, .05, -.3, .8, -.3, .80, .45, .05, .6] }], [952, { c: [410, 585, -.52], e: [456, 503, -.50], r: [470, 586, -.38], rh: [.86, .48, .05, -.3, .8, -.3, .85, .4, .03, .85] }], [964, { c: [380, 585, -.52], e: [430, 501, -.50], r: [452, 586, -.38] }],
      [983, { c: [343, 592, -.52], e: [385, 515, -.50], h: [56, 8, 3], r: [407, 602, -.38], f: [1, 4, 1, 0, 2, 0, 30, 0, 0, 10, 15] }], [1000, { c: [268, 596, -.52], b: [66, 24, 0], e: [324, 490, -.50], h: [74, 2, 0], r: [350, 612, -.38], f: [5, 4, 1, 1, 3, 0, 30, 0, 4, 0, 20] }],
      [1005, { c: [235, 596, -.52], e: [285, 474, -.50], h: [68, -6, 0], r: [304, 628, -.36], l: [272, 702, -.60], lh: [.1, -.95, .2, 0, .3, 1, .4, .4, .1, .4], f: [16, 10, 5, 3, 3, 0, 0, 0, 14, 40, 80] }], [1008, { r: [258, 650, -.35], l: [280, 694, -.62] }], [1010, { c: [204, 592, -.52], b: [60, 12, 0], e: [234, 463, -.50], h: [58, -14, 0], f: LAUGH }], [1012, { r: [243, 700, -.34], rh: [.93, .32, .1, -.2, .6, -.7, .3, .4, .15, .3], l: [285, 690, -.62], lh: [.9, .35, .1, 0, .6, .8, .7, .4, .05, .7] }], [1016, { r: [265, 677, -.32], rh: [.85, .50, .1, -.3, .6, -.7, .25, .4, .15, .25], l: [312, 690, -.64] }],
      [1018, { c: [212, 622, -.50], b: [64, 26, 0], e: [272, 498, -.48], h: [64, 2, 0] }], [1020, { r: [250, 732, -.28], rh: [1, .10, .1, 0, .4, -.9, .12, .4, .15, .12], l: [328, 690, -.64] }], [1027, { c: [250, 686, -.46], b: [68, 50, 0], e: [346, 580, -.42], h: [72, 36, 0], r: [240, 787, -.16], rh: [1, -.04, .1, .1, .1, -1, .12, .4, .12, .1], rp: [-1, .1, .5], l: [362, 716, -.64] }]] },
  { who: 1, glow: [2.30, 2.55, 1.80], fill: .08, seed: 2.7, size: 1.02, w: .98, neck2: .88, square: [.198, .088, .130], collarBand: 10.05, loose: 1.25, reach: .10, top: '#763222', lift: .40, sleeve: '#9b8d7b', cuff: [.055, .068], neck: '#ddd2bb', robe: '#260a09', under: '#8a785c', long: 1.24, skin: '#ad7a6c', feet: true, seat: [[-.58, .50, -1.2], [-.57, .50, -.82], [-.57, .09, -.82]],
    straps: [[[[3, 8.2], [7.5, 9.2], [11.5, 9.6], [15.8, 9.75], [18.8, 9.5], [20.8, 8.9], [22, 8.1], [22.6, 7.4], [23.1, 6.7], [23.6, 5.8], [24.4, 5], [25.6, 4.2], [27.3, 3.4], [29.2, 2.7]], .042, .006, 1.6, '#87501e']],
    keys: [[933, { c: [693, 577, -.92], b: [-12, 14, -2.5], e: [674, 503, -.86], h: [-57, 8, 0], r: [624, 655, -.50], rh: [.94, -.12, .28, -.1, .9, -.4, .70, .45, .02, .66], rp: [-.72, -.40, -.56], l: [748, 660, -.46], lh: [-.94, -.12, .28, .1, .9, -.4, .70, .45, .02, .66], lp: [.45, -.60, -.60], f: NEUTRAL }],
      [952, { c: [693, 572, -.92], e: [667, 498, -.86], r: [608, 651, -.48], l: [741, 663, -.465] }], [965, { e: [655, 495, -.86], h: [-45, 7, 0] }], [972, { c: [670, 578, -.92], b: [-2, 12, -2.5], e: [652, 494, -.86], h: [-31, 6, 0], r: [590, 650, -.46], rp: [-.75, -.50, -.43], l: [734, 669, -.495], lp: [.50, -.80, -.25] }], [976, { e: [653, 492, -.86], h: [-14, 5, 0] }], [980, { e: [664, 490, -.86], h: [8, 5, 0] }], [984, { c: [656, 577, -.92], b: [6, 12, -1.5], e: [680, 484, -.86], h: [29, 4, 0], r: [570, 652, -.44], l: [720, 668, -.51] }], [988, { e: [681, 481, -.86], h: [44, 3, 0] }],
      [991, { c: [630, 567, -.92], b: [10, 10, 1], e: [670, 478, -.86], h: [52, 2, 0], r: [560, 653, -.43], l: [711, 666, -.53], f: [2, -4, -1, 0, 2, 0, 30, 0, 2, 0, 0] }], [1000, { c: [602, 566, -.92], b: [12, 9, 7], e: [636, 472, -.86], h: [58, 0, 0], r: [546, 655, -.42], rh: [.62, .36, .70, -.35, .8, -.4, .78, .45, .02, .74], rp: [-.72, -.64, .10], l: [703, 665, -.545], lh: [-.86, .30, .40, .2, .8, .2, .72, .6, .02, .68], lp: [.52, -.82, -.10] }],
      [1006, { e: [624, 466, -.86] }], [1008, { c: [584, 568, -.92], b: [14, 9, 11], e: [616, 464, -.86], h: [57, -8, 0], f: LAUGH }], [1010, { e: [609, 462, -.86] }], [1013, { e: [599, 462, -.86], c: [566, 571, -.92], r: [528, 656, -.42], rp: [-.62, -.75, .26], l: [693, 680, -.60], lp: [.42, -.85, -.10] }], [1016, { e: [578, 462, -.86] }], [1018, { e: [573, 459, -.86], c: [543, 575, -.92], b: [18, 8, 17], r: [530, 650, -.42] }], [1020, { c: [541, 575, -.92], b: [18, 8, 17], e: [566, 459, -.86], h: [57, -13, 0], r: [546, 634, -.44], rh: [.93, .20, .3, -.1, .9, -.3, .7, .4, .05, .1] }], [1027, { c: [553, 576, -.92], b: [22, 8, 15], e: [566, 461, -.86], h: [57, -15, 0], r: [597, 592, -.50], rh: [.95, .26, .15, -.1, .9, -.3, .85, .4, .02, 0], rp: [-.76, -.64, .06], l: [690, 690, -.62], lp: [.22, -.77, -.60] }]] },
  { who: 2, glow: [1.35, 1.20, .90], seed: 4.1, size: 1, w: 1.05, neck2: .88, top: '#642f36', sleeve: '#d9cfba', cuff: [.036, .040], square: [.202, .047, .091], collarBand: 10.35, neck: '#e2d8c6', robe: '#1c0608', under: '#8a7a5e', long: 1.24, skin: '#b17e6d', feet: true, seat: [[-.02, .50, -1.2], [-.02, .50, -.82], [-.02, .09, -.82]],
    straps: [[[[45, 7], [41, 8.5], [36.5, 8.95], [33.2, 8.8], [31, 8.1], [29.9, 7], [29.7, 6], [30.1, 5], [30.4, 4], [30.6, 3], [30.7, 2], [30.5, 1.2]], .069, .007, 2.2, '#266492'], [[[27, 4.8], [30, 6.5], [31, 9], [31, 11], [31, 12.6]], .075, .012, 3, '#0d253a', 'robe']],
    keys: [[933, { c: [952, 556, -.92], b: [0, 10, 0], e: [950, 500, -.87], h: [0, 17, 0], r: [886, 562, -.70], rh: [.85, .30, -.25, 0, .9, .1, .62, .5, .05, .6], rp: [-.45, -1, .1], l: [1056, 662, -.56], lh: [-.45, -.18, .88, -.9, 0, -.4, .25, .3, .15, .25], lp: [.4, -1, -.2], f: [0, -6, -2, 0, -3, 0, 0, 0, 0, 10, 0] }],
      [946, { r: [888, 566, -.70] }], [952, { c: [953, 556, -.92], e: [949, 498, -.87], h: [0, 14, 0], r: [872, 592, -.64] }], [958, { r: [846, 636, -.56] }], [964, { c: [952, 555, -.92], e: [950, 485, -.87], h: [0, 9, 0], r: [832, 660, -.50] }], [976, { c: [948, 550, -.92], e: [947, 475, -.87] }],
      [985, { c: [941, 544, -.92], b: [0, 4, 0], e: [942, 462, -.87], h: [0, 0, 0], f: [0, -8, -3, 0, 4, 0, 0, 0, 0, 30, 0] }], [991, { c: [938, 540, -.92], b: [0, -2, 0], e: [940, 452, -.87], h: [0, -7, 0], r: [814, 690, -.48], rh: [.40, -.20, .88, .9, 0, -.4, .3, .3, .1, .3], l: [1062, 690, -.54], f: [0, -8, -3, 0, 0, 0, 0, 0, 0, 100, 0] }],
      [1000, { c: [938, 540, -.92], e: [937, 451, -.87], h: [0, -3, 0], r: [822, 700, -.52], l: [1066, 694, -.54], rp: [-.4, -1, -.2] }], [1007, { r: [838, 736, -.66], l: [1050, 736, -.66], rp: [-.35, -.2, -1], lp: [.35, -.2, -1] }], [1027, { c: [941, 548, -.92], e: [938, 456, -.87] }]] },
  { who: 3, glow: [2.95, 3.10, 2.30], nape: true, seed: 5.9, size: .92, w: 1.02, neck2: .88, belly: .84, top: '#483f3a', sleeve: '#ab8459', cuff: [.046, .050], square: [.179, .079, .102], shins: true, skin: '#ac7c66', gap: .065, seat: [[.56, .56, -.88], [.505, .784, -.55], [.460, .797, -.07]],
    topPaint: () => `{ float y = (vG.y - 8.9) / 2.2, v = smoothstep(.0012, -.0008, abs(q.x) - .015 * y) * step(0., y); c = mix(c, ${glsl('#a88a58')}, v); cAO *= 1. - .4 * smoothstep(.005, .0, abs(abs(q.x) - .015 * y)) * step(0., y); }`,
    straps: [[[[45, 7], [41, 8.6], [36.5, 9.2], [33, 9], [30.2, 8.1], [29.1, 7], [29, 6], [29.6, 5], [29.9, 4], [30, 3], [30, 2.4]], .054, .006, 1.6, '#69332b']],
    drapes: (at, w) => {
      // 両ひざを覆って食卓の奥の縁へ落ちる上着と、食卓の上に筒の口を開けた中の服。1018コマの輪かくを [画素u, 画素v, 奥行き] で左から写した
      const lap = (color, back, rows, more) => { const f = rows.map(r => curve(r.map((p, b) => ({ b, v: px(1018, ...p) })))), R = 14, C = (rows[0].length - 1) * 2; return { cols: C, color, lin: back, edge: .0022, folds: [.0005, .0012, .0012], cut: Array.from({ length: R + 1 }, (_, i) => [i / R * .5, .62]), ...more,
        still: (i, j) => { const s = i / R, k = rows[2] ? [2 * s * s - 3 * s + 1, 4 * s - 4 * s * s, 2 * s * s - s] : [1 - s, s], P = f.map(g => g(j / 2)); return [0, 1, 2].map(c => P.reduce((t, p, m) => t + p[c] * k[m], 0)); } }; };
      const knee = [[1141, 731, -.63], [1150, 722, -.64], [1162, 710, -.63], [1180, 695, -.61], [1198, 680, -.59], [1214, 671, -.57], [1232, 669, -.55], [1254, 675, -.55], [1278, 690, -.55], [1310, 700, -.56], [1342, 690, -.55], [1362, 681, -.56], [1377, 684, -.58], [1390, 697, -.60], [1403, 713, -.62], [1417, 730, -.63], [1427, 744, -.62]];
      return {
        inner: lap('#a8854f', '#3a2a18', [[[1238, 742, -.55], [1205, 742, -.55], [1185, 742, -.55], [1168, 741, -.56], [1160, 738, -.57], [1170, 735, -.57], [1188, 728, -.56], [1200, 712, -.55], [1210, 697, -.54], [1222, 688, -.53], [1240, 684, -.52], [1265, 695, -.52], [1310, 715, -.53], [1345, 697, -.52], [1362, 690, -.53], [1374, 700, -.54], [1384, 720, -.55], [1393, 733, -.56], [1405, 740, -.57], [1413, 741, -.57], [1405, 744, -.56], [1393, 744, -.55], [1365, 744, -.55]],
          [[1235, 773, -.262], [1200, 773, -.262], [1176, 771, -.28], [1160, 759, -.38], [1152, 749, -.46], [1168, 755, -.41], [1195, 756, -.385], [1211, 751, -.37], [1223, 739, -.35], [1236, 721, -.32], [1251, 712, -.30], [1270, 713, -.29], [1310, 735, -.30], [1345, 716, -.29], [1360, 716, -.30], [1372, 735, -.34], [1381, 752, -.38], [1393, 760, -.39], [1412, 761, -.41], [1424, 755, -.46], [1418, 768, -.33], [1400, 775, -.262], [1370, 775, -.262]]], { edge: .0012, paint: 'c *= mix(.07, 1., smoothstep(7.7, 9., min(vG.x, 44. - vG.x)));' }),
        robe4: lap('#5a4638', '#2c1f18', [knee.map(([u, v]) => [1284 + (u - 1284) * .84, v + 24, -.80]), knee,
          [[1141, 732, -.62], [1155, 742, -.53], [1175, 743, -.51], [1190, 734, -.47], [1201, 714, -.42], [1215, 697, -.38], [1235, 690, -.35], [1256, 693, -.34], [1278, 704, -.34], [1310, 722, -.36], [1345, 704, -.34], [1365, 700, -.35], [1378, 710, -.38], [1385, 730, -.44], [1393, 747, -.49], [1410, 751, -.52], [1427, 745, -.58]]], { paint: 'c *= mix(.36, 1.2, smoothstep(6., 11.3, min(vG.x, 32. - vG.x) + 2. * n2(q * 20.)));' }) };
    },
    keys: [[933, { c: [1186, 562, -.92], b: [6, -12, 3], e: [1192, 490, -.87], h: [22, 3, 0], r: [1112, 722, -.78], rh: [.3, -.8, .5, .9, 0, .3, .3, .3, .1, .3], rp: [-.6, -.2, -1], l: [1286, 722, -.78], lh: [-.3, -.8, .5, -.9, 0, .3, .3, .3, .1, .3], lp: [.6, -.2, -1], f: [0, -2, 0, 0, 1, 0, 20, 0, 0, 30, 0] }],
      [964, { c: [1204, 558, -.92], e: [1202, 488, -.87], h: [4, 5, 0] }], [985, { c: [1218, 560, -.92], h: [0, 4, 0], e: [1212, 480, -.87] }], [991, { c: [1230, 561, -.92], e: [1212, 478, -.87], h: [-24, 2, 0] }], [1000, { c: [1248, 566, -.92], e: [1226, 481, -.87], h: [-38, 0, 0], f: [5, -4, 0, 0, 3, 0, -20, 0, 6, 0, 0] }],
      [1006, { c: [1252, 566, -.92], e: [1223, 484, -.87], h: [-40, -3, 0], f: [8, -2, 0, 1, 4, 0, -20, 0, 9, 0, 10] }], [1012, { c: [1256, 570, -.92], b: [4, -16, 0], e: [1250, 474, -.87], h: [0, -26, 0], f: [37, 12, 8, 9, -1, 60, 0, 0, 34, 62, 100] }], [1027, { c: [1260, 586, -.93], b: [4, -19, 0], e: [1245, 486, -.89], h: [-2, -34, -3] }]] },
  { who: 4, glow: [1.78, 1.43, 1.05], seed: 7.7, size: 1.04, w: 1, neck2: .90, belly: 1.04, slim: .62, gap: .065, top: '#be734a', sleeve: '#c7c8a2', cuff: [.058, .072], neck: '#c9c8b4', robe: '#935d40', under: '#747f67', long: 1.13, skin: '#a87c6d', feet: true, seat: [[1.38, .50, -.72], [1.18, .53, -.36], [1.07, .09, -.30]],
    topPaint: arc => `float y = ${arc[11].toFixed(3)} - q.y, w1 = n2(vec2(q.x * 60., 1.)); float ms = max(smoothstep(.004, -.003, y - .105 - .15 * pow(.5 + .5 * sin(q.x * 165. + 1.2 + 2. * w1), 2.5) - .03 * w1) * smoothstep(.066, .056, abs(q.x) + .012 * n2(vec2(q.y * 40., 2.))), smoothstep(.004, -.004, length((vec2(q.x, y) - vec2(-.004, .345)) * vec2(1., 1.3)) - .046 - .012 * n2(q * 70.))) * smoothstep(.012, .016, y); ${MESS} { float bl = exp(-pow((vG.y - 2.6) / .16, 2.)); c = mix(c, vec3(.045, .018, .008), smoothstep(.3, .5, bl)); cAO *= 1. - .3 * bl; }`,
    sleevePaint: `float ms = smoothstep(.06, .20, n2(q * vec2(30., 11.) + 3.) - .10 - .55 * abs(vG.x - 13.) / 10. + .30 * smoothstep(5., 11., vG.y)); ${MESS}`,
    robePaint: `float ms = smoothstep(.004, -.004, length((vec2(vG.x - 25., vG.y - 6.4)) * vec2(.028, .045)) - .050 - .022 * n2(q * vec2(52., 20.))); ${MESS}`,
    more: (G, put, wool) => {
      // 前のあいた胴着と、肩に載った青菜と輪切り
      const vest = wool('#163d47', { folds: [.0022, .006, .006], lin: '#0a2126', kind: 'vest', spec: .3, paint: `float a = min(vG.x - 24., 72. - vG.x), hb = n2(q * 85.) + .6 * n2(q * 210.), z = smoothstep(3.4, 2.2, abs(a - 5.6 + .8 * n2(q * 30.))) * smoothstep(5.4, 7.2, vG.y) * smoothstep(9.9, 9.2, vG.y), ms = smoothstep(-.12, .22, hb * z + .30 * z - .16); c = mix(c, mix(vec3(.17, .125, .012), vec3(.062, .070, .012), smoothstep(-.3, .3, n2(q * 120. + 5.))), ms); cR = mix(cR, .4, ms); cS = mix(cS, .8, ms); hx += ms * .12 * n2(q * 160.); hy += ms * .12 * n2(q * 160. + 7.);` });
      put(new Piece(G, 'top').patch(120, 64, (s, t) => { const r = mix1(.1, 10.25, t), e = away(.080, r); return [24 + e + s * (48 - 2 * e), r, .0075 * smooth(s, 0, .012) * smooth(s, 1, .988) * smooth(t, 1, .97) + .0006]; }), vest);
      put(new Piece(G, 'robe').patch(40, 70, (s, t) => [mix1(33, 46, s), mix1(1, 12.6, t), .016 * smooth(s, 0, .04) * smooth(t, 1, .98) + .001]), vest);
      const slice = new Piece(G, 'top'); for (const [u, v, r] of [[18.4, 8.6, .013], [29.6, 8.6, .013]]) slice.disc(u, v, r, .009, .006); const green = new Piece(G, 'top'); for (const [u, v, r] of [[18.9, 7.5, .016], [28.9, 7.4, .016]]) green.disc(u, v, r, .009, .006); put(green, { color: '#6d7030', rough: .4, spec: .6, kind: 'slice', weave: 0, seed: 5, paint: 'c *= .85 + .2 * n2(q * 300.);' }); put(slice, { color: '#d9cf9a', rough: .45, spec: .6, kind: 'slice', weave: 0, seed: 3, paint: 'c *= .85 + .2 * n2(q * 300.);' });
    },
    keys: [[933, { c: [1563, 556, -.54], b: [-26, 6, 0], e: [1558, 484, -.50], h: [-30, 14, 0], r: [1418, 652, -.42], rh: [-.50, .82, .25, .6, .3, .7, .78, .6, 0, .7], rp: [-.2, -1, .25], l: [1600, 762, -.34], lh: [-.86, -.30, .32, -.2, .45, -.8, .42, .3, .1, .42], lp: [1, -.5, -.2], f: [0, -4, -1, 0, -2, 0, -20, -20, 0, 38, 0] }],
      [960, { c: [1610, 552, -.54], e: [1600, 482, -.50], r: [1470, 668, -.42] }], [978, { c: [1666, 550, -.54], e: [1652, 479, -.50], h: [-28, 8, 0], r: [1572, 706, -.36], rh: [-.80, -.20, .5, .4, .3, -.8, .3, .3, .1, .3], rp: [-.5, -1, -.2], l: [1702, 782, -.32], f: [0, -4, -1, 0, -1, 0, -20, 0, 0, 26, 0] }], [987, { c: [1688, 556, -.54], e: [1671, 479, -.50] }],
      [995, { c: [1722, 578, -.54], e: [1702, 477, -.50], h: [-30, 6, 4], f: [1, 10, 4, 3, 0, 0, 0, 0, 0, 58, 85] }], [1002, { c: [1738, 582, -.54], e: [1714, 474, -.50], h: [-30, 2, 4], f: [3, 14, 5, 4, 0, 0, 0, 0, 2, 66, 100] }], [1008, { c: [1764, 584, -.54], b: [-26, 0, 0], e: [1748, 456, -.50], h: [-26, -12, 5], f: [40, 18, 8, 7, 4, 0, 0, 0, 34, 28, 95] }], [1020, { c: [1808, 585, -.54], e: [1790, 455, -.50] }], [1027, { c: [1818, 590, -.54], e: [1802, 460, -.50], h: [-26, -14, 5] }]] },
  // 料理人
  { face: 5, glow: [1.80, 1.52, 1.12], nape: true, seed: 9.1, size: 1, w: .92, arm: .91, stand: true, flare: .80, chest: .84, collar: true, throat: .070, neck2: .90, thin: .80, cap: [1.10, -.012], reach: .04, waist: .87, belly: .87, setback: .018, weave: .35, creases: [.0020, .013, .016], top: '#eaeef4', sleeve: '#ecf0f6', cuff: [.056, .074], sleevePaint: 'c *= 1.12; cS = .1;', legs: '#0a0a0c', skin: '#a07866',
    topPaint: () => 'c *= 1.08;',
    drapes: (at, w) => {
      const C = 44, back = j => Math.PI + .75 + (TAU - 1.5) * j / C, tie = [.125, .134, .125, -.130, .170];
      return { apron: { cols: C, color: '#dadde1', lin: '#a4a6a8', folds: [.0010, .004, .004], edge: .0022, warm: 60, cut: [[0, .69], [.05, .72], [.10, .75], [.15, .775], [.20, .80], [.25, .82], [.30, .84], [.35, .86], [.40, .88], [.45, .90], [.50, .92], [.55, .94], [.60, .96], [.645, .98]],
        pin: n => Array.from({ length: C + 1 }, (_, j) => hoop(at(n).P, at(n).qP, tie, w, back(j))), bars: n => bars(at(n), w, .024, true),
        start: (i, j) => { const o = at(933); return add(hoop(o.P, o.qP, [.125, .134 + .008 * i, .125, -.130 - .004 * i, .170 + .006 * i], w, back(j)), [0, -.05 * i, 0]); } } };
    },
    more: (G, put, wool) => {
      const white = wool('#eaeef4', { folds: [.0008, .002, .002] }), sash = wool('#d8dade', { folds: [.0010, .002, .002] }), k = new Piece(G, 'top');
      for (const r of [9.0, 6.4, 4.55, 3.1]) k.disc(24 - away(.078, r), r, .0085, .001, .006).disc(24 + away(.078, r), r, .0085, .001, .006); put(k, { color: '#f2f0ec', rough: .45, spec: .8, kind: 'plain', weave: 0, seed: 3 });
      for (const [a, b, h] of [[1.66, 2.30, .0050], [1.98, 2.46, .0085]]) put(new Piece(G, 'top').patch(160, 14, (s, t) => [s * 48, mix1(a, b, t) + .05 * Math.sin(s * TAU * 2 + a), h * smooth(t, 0, .10) * smooth(t, 1, .90) + .0010 * Math.sin(t * 13 + 3 * Math.sin(s * 40 + a)) + .001]), sash);
      put(new Piece(G, 'top').disc(23.2, 1.95, .013, .010, .014), sash); for (const p of [[[21.5, 13], [21.1, 12.2], [20.9, 11], [20.9, 9.8]], [[21.7, 13], [22, 12.2], [22.2, 11.2], [22.1, 10.4]]]) put(strap(new Piece(G, 'apron'), p, .012, .009, 1, 10, 40), sash);
      for (const s of ['sl', 'sr']) put(new Piece(G, s).patch(60, 16, (a, t) => [a * 20, mix1(9.7, 12.0, t), .0045 * smooth(t, 0, .05) + .001]), white);
    },
    keys: [[933, { c: [1902, 378, 0.42], p: [1925, 662, 0.4], e: [1915, 262, 0.455], b: [-43, 0, 0], h: [-48, 4, 4], l: [1950, 576, .56], lh: [-.95, .08, .1, 0, 0, 1, .15, .7, .15, .15], lp: [.55, -1, 0], r: [1850, 588, .28], rh: [-.8, .05, .5, 0, .1, -1, .2, .6, .1, .2], rp: [-.1, -1, -.5], wl: [.22, .02], wr: [-.20, -.02], f: [2, 20, 5, 3, 1, 0, 20, 0, 1, 26, 34] }], [937, { c: [1851, 371, 0.42], p: [1875, 662, 0.398], e: [1842, 245, 0.445], l: [1856, 573, .56], r: [1756, 588, .28] }], [940, { c: [1806, 364, 0.42], p: [1828, 662, 0.397], e: [1784, 240, 0.44], l: [1785, 571, .56], r: [1682, 588, .28], wl: [.12, 0], wr: [-.10, 0] }],
      [946, { c: [1697, 366, 0.42], p: [1719, 663, 0.394], e: [1677, 249, 0.44], l: [1680, 577, .56], r: [1570, 588, .28], wl: [-.18, .02], wr: [.10, 0] }], [952, { c: [1578, 352, 0.42], p: [1600, 663, 0.39], e: [1557, 229, 0.445], l: [1585, 581, .56], r: [1448, 586, .28], wl: [-.08, 0], wr: [.02, 0] }], [958, { c: [1503, 341, 0.42], p: [1535, 664, 0.385], e: [1483, 216, 0.445], l: [1525, 583, .56], r: [1382, 586, .28], wl: [.04, 0], wr: [-.12, 0] }], [964, { c: [1460, 330, 0.42], p: [1499, 665, 0.379], e: [1446, 210, 0.45], b: [-43, 1, 0], h: [-48, 4, 4], l: [1508, 586, .56], r: [1342, 588, .26], wl: [.02, .02], wr: [-.04, 0] }],
      [968, { c: [1438, 342, 0.41], p: [1490, 676, 0.357], e: [1385, 222, 0.4], b: [-43, 6, 0], h: [-76, 6, 2], l: [1532, 590, .58], r: [1320, 594, .24] }], [972, { c: [1390, 367, 0.4], p: [1481, 691, 0.322], e: [1314, 250, 0.36], b: [-46, 12, 0], h: [-104, 10, 0], l: [1552, 612, .60], lh: [-.95, .05, .1, .1, .1, 1, .32, .6, .1, .32], r: [1301, 625, .20] }], [975, { c: [1348, 392, 0.37], p: [1474, 682, 0.297], e: [1283, 280, 0.325], b: [-55, 16, 0], h: [-113, 12, 0], l: [1470, 596, .52], lh: [-.95, .1, 0, .1, .2, 1, .30, .6, .12, .30], r: [1305, 636, .17], rp: [.3, -.6, -1] }], [978, { c: [1332, 390, 0.32], p: [1466, 662, 0.321], e: [1271, 283, 0.265], b: [-78, 16, 0], h: [-119, 10, 0], l: [1335, 545, .34], lh: [-.9, .15, -.2, .1, .5, .9, .1, .7, .1, .1], r: [1285, 610, .10] }],
      [979, { c: [1328, 389, 0.303], p: [1462, 656, 0.341], e: [1280, 272, 0.247], b: [-89, 16, 0], h: [-121, 9, 0], l: [1180, 540, .22], r: [1262, 520, .02] }], [980, { c: [1325, 387, 0.287], p: [1457, 650, 0.362], e: [1288, 261, 0.228], b: [-101, 16, 0], h: [-122, 8, 0], l: [1122, 537, .11], r: [1240, 482, -.03] }], [981, { c: [1321, 386, 0.27], p: [1453, 644, 0.382], e: [1297, 250, 0.21], b: [-112, 16, 0], h: [-124, 7, 0], l: [1092, 543, .02], lh: [-.8, .35, -.5, .2, .8, .5, .1, .5, .15, .1], lp: [.2, -1, .3], r: [1224, 466, -.06], rh: [-.85, .30, -.4, .2, .8, -.5, .15, .4, .15, .15] }], [983, { c: [1327, 383, 0.263], p: [1447, 645, 0.396], e: [1299, 245, 0.197], b: [-120, 16, 0], h: [-125, 6, 0], l: [1093, 524, 0], r: [1238, 462, -.06] }], [984, { c: [1330, 381, 0.26], p: [1444, 645, 0.403], e: [1300, 243, 0.19], b: [-124, 16, 0], h: [-126, 6, 0], l: [1100, 512, -.04], lh: [-.85, .10, -.5, .2, .9, .2, .15, .5, .12, .15], r: [1262, 474, -.05], rh: [-.70, -.60, -.3, .2, .6, -.6, .3, .4, .10, .25] }],
      [988, { c: [1338, 378, 0.26], p: [1431, 646, 0.392], e: [1303, 240, 0.2], b: [-129, 14, 0], h: [-123, 6, 0], l: [1147, 565, -.03], lh: [-.7, -.55, -.3, .2, .5, -.8, .3, .4, .08, .3], r: [1262, 545, 0] }], [991, { c: [1334, 369, 0.27], p: [1425, 647, 0.403], e: [1307, 236, 0.225], b: [-131, 10, 0], h: [-120, 5, 0], l: [1165, 625, .08], lh: [-.6, -.75, -.3, .2, .3, -.9, .4, .4, .05, .4], r: [1290, 620, .05] }], [995, { c: [1340, 360, 0.3], p: [1432, 652, 0.408], e: [1316, 232, 0.27], b: [-125, 7, 0], h: [-112, 5, 0], l: [1294, 716, .47], lh: [-.42, -.90, .10, -.9, .2, -.2, .74, .55, 0, .74], lp: [.1, 0, 1], r: [1330, 700, .08], rh: [-.03, -1, .05, -.9, .1, .2, .74, .55, 0, .74] }],
      [1000, { c: [1360, 353, 0.34], p: [1450, 662, 0.422], e: [1333, 222, 0.32], b: [-118, 5, 0], h: [-107, 5, 0], l: [1385, 766, .57], r: [1370, 750, .10] }], [1004, { c: [1385, 342, 0.38], p: [1475, 673, 0.437], e: [1355, 200, 0.365], b: [-108, 2, 0], h: [-101, 4, 0], l: [1460, 780, .63] }], [1006, { c: [1402, 336, 0.39], p: [1492, 680, 0.436], e: [1374, 189, 0.38], b: [-102, 1, 0], h: [-97, 4, 0], l: [1492, 788, .67], lp: [-.05, .15, 1], lh: [-.40, -.88, -.12, -.80, .45, -.1, .74, .55, 0, .74], r: [1400, 775, .14], rp: [.2, -.3, -1] }], [1008, { c: [1446, 320, 0.41], p: [1511, 689, 0.437], e: [1384, 185, 0.4], b: [-97, 0, 0], h: [-91, 4, 1], l: [1520, 791, .68] }],
      [1010, { c: [1472, 320, 0.42], p: [1531, 698, 0.433], e: [1422, 175, 0.425], b: [-85, 0, 0], h: [-77, 4, 2], l: [1535, 795, .67], r: [1410, 785, .16], f: [3, 24, 5, 3, 1, 0, 20, 0, 1, 28, 38] }], [1013, { c: [1492, 316, 0.42], p: [1550, 704, 0.424], e: [1448, 169, 0.435], b: [-76, 0, 0], h: [-66, 3, 3] }], [1015, { c: [1508, 313, 0.42], p: [1562, 709, 0.42], e: [1466, 163, 0.44], b: [-72, 0, 0], h: [-61, 3, 4], l: [1572, 805, .65], f: [3.6, 27, 6, 3.6, 1, 0, 20, 0, 1, 30, 42] }], [1020, { c: [1534, 315, 0.42], p: [1594, 720, 0.417], e: [1505, 155, 0.45], b: [-69, 0, 0], h: [-53, 3, 4], l: [1610, 816, .64], r: [1444, 786, .18] }],
      [1024, { c: [1551, 315, 0.42], p: [1613, 727, 0.412], e: [1531, 150, 0.456], b: [-65, 0, 0], h: [-49, 3, 4], l: [1664, 824, .63], r: [1458, 788, .18] }], [1027, { c: [1564, 315, 0.42], p: [1627, 732, 0.409], e: [1551, 147, 0.46], b: [-62, 0, 0], h: [-46, 3, 4], l: [1692, 828, .63], r: [1468, 790, .18], f: [4.4, 30, 6, 4, 1, 0, 20, 0, 1, 32, 46] }]] },
  // 給仕の3人
  ...[[[45, 430, -2.35], [12, 395, -2.28], [40, 532, -2.37], -142, [10, 560, -2.6], [-20, 560, -2.3]], [[168, 448, -3.5], [124, 419, -3.45], [203, 522, -3.54], -94, [112, 520, -3.42], [118, 522, -3.62]], [[1800, 440, -3.3], [1836, 412, -3.24], [1766, 510, -3.33], 94, [1862, 505, -3.40], [1866, 508, -3.20]]].map(([c, e, p, yaw, l, r], i) => {
    const d = Math.sign(yaw), F = [d * .8, -.5, .1], arm = { lh: [...F, 0, .5, -d, .4, .4, .05, .4], rh: [...F, 0, .5, d, .4, .4, .05, .4], lp: [-d * .3, -1, -.3 * d], rp: [-d * .3, -1, .3 * d] };
    return { face: 6, seed: 11 + i * 3.3, size: .94, w: .86, stand: true, flare: .98, top: '#d2c1a0', sleeve: '#d2c1a0', cuff: [.058, .076], robe: '#cfbd9b', skin: '#9d7059', scarf: true, feet: true,
      more: (G, put, wool) => put(new Piece(G, 'top').cord(Array.from({ length: 49 }, (_, j) => [j, 2.05 + .12 * Math.cos(j / 48 * TAU)]), .0075, .004, 9), wool('#5a4630', { folds: [.001, 0, 0] })),
      keys: [[933, { c, p, b: [yaw, 12, 0], e, h: [yaw, 34, 0], l, r, ...arm, f: NEUTRAL }], ...(i === 1 ? [[985, {}], [1010, { c: [58, 420, -3.5], e: [27, 388, -3.45], b: [-90, 5, 0], h: [-86, 12, 0] }], [1017, { c: [66, 420, -3.5], e: [38, 388, -3.45], b: [-84, 5, 0], h: [-78, 12, 0], r: [8, 470, -3.40] }], [1021, { r: [10, 448, -3.38], rh: [.2, .95, 0, 0, .1, 1, .3, .3, .1, .3] }], [1025, { c: [68, 420, -3.5], e: [42, 386, -3.45], h: [-72, 12, 0], r: [26, 430, -3.34], f: [2, 10, 4, 0, 0, 0, 0, 0, 0, 40, 60] }]] : i === 2 ? [[985, {}], [1000, { c: [1893, 425, -3.3], e: [1925, 390, -3.24], p: [1858, 514, -3.33], b: [88, 4, 0], h: [86, 16, 0], l: [1925, 512, -3.42], r: [1925, 515, -3.18] }], [1012, { c: [1898, 416, -3.3], e: [1926, 382, -3.24], p: [1868, 514, -3.33], r: [1912, 428, -3.16], rh: [.3, .92, 0, 0, .1, -1, .3, .3, .1, .3] }]] : []), [1027, {}]] };
  }),
];

/** 食堂を作る。draw 側は update(拍, 5人) のあと scene を描く */
window.makeHall = gl => {
  const scene = new THREE.Scene(), env = new THREE.Scene(); scene.background = new THREE.Color('#050504');
  // 環境光: うす暗い部屋、奥の3つの窓、手前の左上にある大きな柔らかい明かり
  env.add(new THREE.Mesh(new THREE.SphereGeometry(20, 48, 32), new THREE.ShaderMaterial({ side: THREE.BackSide, vertexShader: 'varying vec3 vD; void main() { vD = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: /* glsl */`varying vec3 vD; void main() { vec3 d = normalize(vD), c = mix(vec3(.10, .062, .038), vec3(.085, .080, .058), smoothstep(-.2, .25, d.y));
      for (int i = -1; i < 2; i++) { vec2 q = d.xy / max(-d.z, 1e-3) - vec2(float(i) * .42, .22); c += vec3(3.4, 3.1, 2.5) * step(d.z, 0.) * smoothstep(.13, .08, abs(q.x)) * smoothstep(.30, .24, abs(q.y)); }
      c += vec3(2.7, 2.6, 2.44) * smoothstep(.55, .95, dot(d, normalize(vec3(-.40, .78, .48)))); c += vec3(.42, .40, .37) * smoothstep(.3, 1., dot(d, normalize(vec3(.5, .35, .80)))); gl_FragColor = vec4(c, 1.); }` })));
  scene.environment = new THREE.PMREMGenerator(gl).fromScene(env, .02, .1, 50).texture; scene.environmentIntensity = .34;
  // 真ん中の窓の奥から差す日と、窓の並び全体からの明かり、手前からの柔らかい明かり
  const sun = new THREE.SpotLight('#ffe3b4', 4.1, 0, .42, .3, 0); sun.position.set(-.06, 5.5, -10.2); sun.target.position.set(0, .5, -2.6); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.radius = 3; sun.shadow.bias = -.0012; sun.shadow.normalBias = .03; Object.assign(sun.shadow.camera, { near: 3, far: 16 });
  const beam = new THREE.DirectionalLight('#fff0d2', 1.45); beam.position.set(-.3, 5.2, -6); beam.target.position.set(0, .6, -.4);
  const key = new THREE.DirectionalLight('#fff3e2', .95); key.position.set(-2.4, 7.4, 3.6); key.target.position.set(0, .9, -.6);
  for (const l of [beam, key]) { l.castShadow = true; l.shadow.mapSize.set(2048, 2048); l.shadow.radius = 7; l.shadow.bias = -.0005; l.shadow.normalBias = .008; Object.assign(l.shadow.camera, { left: -2.7, right: 2.7, top: 2.2, bottom: -2.2, near: 1, far: 14 }); }
  scene.add(sun, sun.target, beam, beam.target, key, key.target);
  room(scene); const T = table(scene);
  // 真ん中の窓から落ちる、ほこりに浮いた光の筋
  const haze = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 2.4), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, vertexShader: 'varying vec2 vQ; void main() { vQ = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: 'varying vec2 vQ; void main() { float x = (vQ.x - .5) * 2.4, y = vQ.y; gl_FragColor = vec4(vec3(.150, .130, .090) * (exp(-x * x / .15) + .28 * exp(-x * x / .55)) * smoothstep(0., .55, y) * smoothstep(1., .9, y), 1.); }' }));
  haze.position.set(-.06, 2.0, -1.75); scene.add(haze);
  // 頭にかぶる物は、頭と同じ位置と向きで動かす
  const wear = (...parts) => { const w = new THREE.Group(); for (const [geo, m, p = [0, 0, 0], q = [0, 0, 0]] of parts) { const o = new THREE.Mesh(geo, m); o.position.set(...p); o.rotation.set(...q); o.castShadow = o.receiveShadow = true; w.add(o); } scene.add(w); return w; };
  const lathe = (p, n = 72, pleats) => { const s = new THREE.LatheGeometry(p.map(([r, y]) => V2(r, y)), n); if (pleats) { const q = s.attributes.position; for (let i = 0; i < q.count; i++) { const x = q.getX(i), y = q.getY(i), z = q.getZ(i), a = Math.atan2(x, z), t = ((a / TAU + 1) * pleats) % 1, on = smooth(y, .094 + .016 * Math.sin(a * 2), .112 + .016 * Math.sin(a * 2)) * smooth(y, .232, .214) * mix1(.30, 1, smooth(Math.abs(a), .7, 1.7)), f = 1 + on * (.030 * (t - .5) - .075 * Math.exp(-(((t + .5) % 1 - .5) ** 2) / .0032)); q.setXYZ(i, x * f, y, z * f); } s.computeVertexNormals(); } return s; };
  const HAT = () => { const cap = lathe([[.0835, 0], [.0850, .002], [.0850, .03], [.0845, .075], [.0835, .088], [.0825, .10], [.0810, .115], [.0785, .14], [.0755, .17], [.0725, .20], [.0700, .216], [.0655, .226], [.052, .231], [0, .234]], 308, 22).scale(1.05, .85, 1.20), q = cap.attributes.position; for (let i = 0; i < q.count; i++) { const k = Math.max(0, 1 - q.getY(i) / .19); q.setZ(i, q.getZ(i) * (1 + .098 * k) - .0098 * k); } cap.computeVertexNormals(); return wear([cap, std(new THREE.Color('#e6ebf8').multiply(new THREE.Color(1.22, 1.29, 1.44)), .85, { side: THREE.DoubleSide }), [0, .012, .007], [-.64, 0, 0]]); };
  const BOWL = () => wear([lathe([[.113, 0], [.1145, .003], [.113, .012], [.105, .045], [.080, .074], [.066, .080], [.0665, .098], [.060, .100], [.058, .086], [0, .084], [0, .080], [.076, .070], [.100, .043], [.108, .004], [.113, 0]]), std('#84512f', .34, { side: THREE.DoubleSide }), [0, 0, 0]]);
  const SCARF = () => { const m = std('#b9aa8c', .85, { side: THREE.DoubleSide }), s = new THREE.SphereGeometry(1, 40, 28), p = s.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), f = 1 + .02 * Math.sin(y * 14 + x * 5); p.setXYZ(i, x * .090 * f, y * .092 * f, z * .106 * f); } s.computeVertexNormals(); const t = new THREE.SphereGeometry(1, 24, 20), q = t.attributes.position; for (let i = 0; i < q.count; i++) { const y = q.getY(i); q.setXYZ(i, q.getX(i) * (.030 + .018 * (1 - y) / 2) * (1 + .15 * Math.sin(q.getX(i) * 9)), y * .15, q.getZ(i) * .020); } t.computeVertexNormals(); return wear([s, m, [0, .046, -.026], [-.42, 0, 0]], [t, m, [.012, -.100, -.128], [.24, 0, .06]], [new THREE.SphereGeometry(.026, 16, 12), m, [.006, .018, -.128]]); };
  /** 顔にはりついた生地。ふちがちぎれた、でこぼこの1枚 */
  const PIE = () => {
    const n = 150, R = 56, v = [], c = [], ix = [], A = lin('#b99a83'), B = lin('#8d6c58'), wob = (x, y, f, p) => Math.sin(x * f + p + 1.7 * Math.sin(y * f * .61 + p)) * Math.sin(y * f * .87 - p + 1.3 * Math.sin(x * f * .53));
    for (let i = 0; i <= R; i++) for (let j = 0; j <= n; j++) {
      const a = j / n * TAU, s = i / R, k = 1 + .035 * Math.sin(a * 3 + 1) + .020 * Math.sin(a * 7 + 2) + .012 * Math.sin(a * 17) + .008 * Math.sin(a * 29 + 1), sq = (Math.abs(Math.cos(a)) ** 3.2 + Math.abs(Math.sin(a)) ** 3.2) ** (-1 / 3.2), x = Math.cos(a) * .052 * sq * k * s + .008, y = Math.sin(a) * .086 * sq * k * s - .004, b = .5 * wob(x, y, 95, 1) + .32 * wob(x, y, 210, 4) + .22 * wob(x, y, 470, 2);
      v.push(x, y - .030, .104 + .021 * Math.exp(-(x * x) / .0005 - ((y + .010) ** 2) / .0016) - 5.6 * x * x - 1.2 * y * y - .010 * smooth(s, .93, 1) + .0013 * b); const t = A.clone().lerp(B, clamp(.32 - .55 * b, 0, 1)); c.push(t.r, t.g, t.b);
      if (i < R && j < n) { const q = i * (n + 1) + j; ix.push(q, q + n + 1, q + 1, q + 1, q + n + 1, q + n + 2); }
    }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); g.setIndex(ix); g.computeVertexNormals(); return wear([g, std('#fff', .8, { vertexColors: true, side: THREE.DoubleSide })]);
  };
  const folk = CAST.map(L => {
    const play = act(L.keys, !L.scarf), memo = [], pose = n => memo[n] ||= figure(play(n), L), short = { color: '#0c0b0b', n: 0, k: 1, line: [L.face === 5 ? .066 : .070, L.face === 5 ? .063 : .068, L.face === 5 ? .054 : .058, .040, .026, .010, -.008, -.020, -.026, L.face === 5 ? -.070 : -.056, L.face === 5 ? -.095 : -.070], stubble: L.scarf ? 0 : 1, scalp: L.scarf ? 0 : .95 };
    const own = L.who === undefined && makeFace(L.face, short, FACE.KEYS[0]); if (own) { own.add(...ears(L.face)); own.userData.U.uHall.value = 1; if (L.glow) own.userData.U.uGlow.value.set(...L.glow); } const body = new Robed(scene, L, own || new THREE.Group(), pose);
    return { L, play, body, cap: L.face === 5 ? HAT() : L.scarf ? SCARF() : L.who === 4 ? BOWL() : L.who === 2 ? PIE() : null };
  });
  // 食卓に載せた足の裏。底は前と、斜めに切れたかかとの2枚。指が上からのぞく
  const outline = p => new THREE.Shape(new THREE.SplineCurve([...p, p[0]].map(([x, y]) => V2(x, y))).getPoints(90)), slab = (p, d) => new THREE.ExtrudeGeometry(outline(p), { depth: d, bevelSize: .0025, bevelThickness: .0025, bevelSegments: 2, curveSegments: 1 }), rubber = std('#1d1e1a', .75), strapHide = std('#1a0d08', .5), pink = std('#c08a80', .5);
  [[-1, .404, .115], [1, .514, -.08]].forEach(([d, x, tilt]) => {
    const f = new THREE.Group(), add3 = (geo, m, p = [0, 0, 0]) => { const o = new THREE.Mesh(geo, m); o.position.set(...p); o.castShadow = o.receiveShadow = true; f.add(o); };
    add3(slab([[-.028, .062], [0, .075], [.027, .060], [.025, .090], [.033, .125], [.041, .158], [.037, .190], [.020, .213], [-.004, .218], [-.027, .201], [-.040, .168], [-.041, .135], [-.034, .098]].map(([a, b]) => [a * -d, b]), .008), rubber); add3(slab([[0, 0], [.022, .006], [.031, .026], [.029, .050], [.001, .066], [-.031, .048], [-.032, .026], [-.022, .006]].map(([a, b]) => [a * -d, b]), .014), rubber);
    add3(slab([[0, .004], [.024, .012], [.030, .040], [.027, .085], [.038, .150], [.030, .196], [0, .210], [-.032, .180], [-.037, .130], [-.029, .080], [-.030, .035], [-.022, .010]].map(([a, b]) => [a * -d, b]), .030), strapHide, [0, 0, -.034]);
    [[.004, .224, .0150], [.026, .212, .0105], [.036, .196, .0098], [.041, .180, .0092]].forEach(([a, b, r]) => add3(new THREE.SphereGeometry(r, 20, 14), pink, [a * -d, b, -.016]));
    f.position.set(x, .737, .006); f.rotation.set(-.05, 0, -tilt); scene.add(f);
  });
  // 手に持つ物と、飛ぶ皿。[コマ, u, v, 奥行き, 上の向き]
  const path = keys => { const f = curve(keys.map(([n, u, v, z, ...up]) => ({ b: n, v: [...px(n, u, v, z), ...up] }))); return n => { const v = f(n); return [v.slice(0, 3), unit(v.slice(3))]; }; }, stand = (o, [p, up]) => { o.position.set(...p); const z = unit(cross([1, 0, 0], up)); o.quaternion.set(...qbasis(cross(up, z), up, z)); };
  const rest = [-.164, TOP, -.47], cup = T.goblet(rest, .88), cupAt = path([[933, 938, 577, -.68, .02, 1, -.42], [946, 941, 586, -.68, .02, 1, -.30], [952, 921, 612, -.63, 0, 1, -.08], [958, 890, 664, -.55, 0, 1, 0], [966, 869.1, 699.4, -.47, 0, 1, 0]]);
  const disc = T.plate(); disc.scale.setScalar(1.08); scene.add(disc); for (const o of disc.children) o.position.y = -.008; const discAt = path([[933, 1799, 582, .42, 0, 1, .06], [940, 1657, 568, .42, 0, 1, .06], [946, 1543, 572, .42, 0, 1, .06], [952, 1437, 574, .42, 0, 1, .06], [964, 1347, 586, .42, 0, 1, .06], [972, 1368, 602, .44, -.10, 1, -.05], [974, 1310, 588, .40, -.19, .98, -.10], [976, 1272, 573, .32, -.15, .97, -.20], [977, 1243, 566, .27, -.12, .95, -.28], [978, 1195, 555, .20, 0, .93, -.36], [979, 1097, 500, .06, .12, .9, -.42], [980, 1045, 484, -.06, .05, .85, -.52], [981.5, 1018, 462, -.20, 0, .78, -.62], [983, 991, 452, -.36, 0, .62, -.78], [984, 977, 447, -.46, 0, .42, -.9], [985.5, 962, 445, -.60, 0, .2, -1], [987, 951, 446, -.735, 0, 0, -1], [990, 950, 458, -.735, 0, .02, -1], [992, 951, 500, -.72, 0, .15, -1], [995, 958, 663, -.61, 0, .73, -.68], [997, 960, 697, -.56, -.037, .985, -.16], [999, 962, 702, -.54, .157, .978, -.12], [1001, 961, 700, -.53, .19, .98, 0], [1002, 957, 709, -.52, .155, .985, 0], [1003, 958, 714, -.51, .13, .99, -.03], [1004, 958, 718.5, -.50, .045, .989, -.13], [1005, 959, 718.5, -.50, .045, .989, -.13], [1006, 956, 722, -.50, .02, .99, -.12], [1008, 957, 725, -.50, .01, .99, -.08], [1012, 954.5, 735.8, -.50, 0, 1, 0]]);
  const bowlAt = curve([[933, .006, .100, .046, .26, .965, .03], [978, .006, .098, .042, .27, .96, 0], [1003, .006, .074, .015, .34, .93, -.12], [1012, .006, .070, -.028, .48, .80, -.34], [1018, .006, .075, -.033, .52, .75, -.41], [1027, .006, .075, -.033, .52, .75, -.41]].map(([b, ...v]) => ({ b, v })));
  const slice = T.mesh(new THREE.ExtrudeGeometry((() => { const s = new THREE.Shape(); s.moveTo(-.042, -.045); s.lineTo(.042, -.045); s.lineTo(.044, .025); s.bezierCurveTo(.055, .052, .012, .056, 0, .046); s.bezierCurveTo(-.012, .056, -.055, .052, -.044, .025); return s; })(), { depth: .014, bevelSize: .003, bevelThickness: .003, bevelSegments: 2 }), std('#f3e0a8', .8)), sliceAt = path([[933, 690, 662, -.47, .05, 1, -.15], [946, 688, 660, -.47, .05, 1, -.15], [954, 678, 648, -.47, .1, .7, -.7], [972, 660, 654, -.47, .1, .7, -.7], [983, 646, 656, -.47, .1, .8, -.6], [991, 642, 652, -.47, .05, .9, -.4], [1000, 646, 646, -.47, -.10, 1, -.2], [1010, 655, 648, -.47, -.10, 1, -.2], [1027, 634, 665, -.47, -.10, 1, -.2]]);
  const spoon = T.mesh(new THREE.CylinderGeometry(.0035, .0035, .13, 8), std('#b9854a', .5)), linenBox = std('#c9c5ba', .85); for (const [x, z, w] of [[-2.95, -3.15, .55], [3.32, -3.05, .7]]) { const o = T.mesh(new THREE.BoxGeometry(w, .17, .5), linenBox); o.position.set(x, .67, z); for (const s of [-1, 1]) T.mesh(new THREE.BoxGeometry(.05, .62, .4), std('#1b120a', .6)).position.set(x + s * w * .35, .31, z); }
  T.lump([.085, .10, .085], '#1c1c1a', '#33322e', .02, 2, { metalness: .5, roughness: .5 }).position.set(-2.95, .84, -3.2);
  chair(scene, -1.42, -.665, Math.PI / 2, .30, .35); chair(scene, .60, -1.25, 0, .34, .33); chair(scene, -.689, -1.25, 0, .36, .34); chair(scene, 1.44, -.70, -.5, .36, .35);
  return { scene, camera: b => camera(frameOf(b)), focus: b => dolly(frameOf(b))[0] + .9,
    update(b, crew, tan, rows) {
      const n = clamp(frameOf(b), 933, 1027);
      folk.forEach(f => {
        const s = f.play(n), o = figure(s, f.L), d = crew[f.L.who]; if (d) f.body.head = d.head; f.body.update(o, s.f, n); f.body.group.userData.far = f.body.head.userData.far = rows < 1000;
        if (d) { d.tone([1, 1, 1]); d.head.userData.U.uMess.value = f.L.who === 4 ? 1 : 0; d.head.userData.U.uHall.value = 1; d.head.userData.U.uFill.value = f.L.fill ?? .2; d.head.userData.U.uGlow.value.set(...f.L.glow); d.detail(.25 * 1725 / 3.6 * rows / 1076 * 1.4); const H2 = BODY.HAIR2[f.L.who]; if (H2 && !d.hair2) d.head.add(d.hair2 = makeHair(H2, FACE.KEYS[0])); const hair = d.hair2 || d.hair; d.hair.visible = hair === d.hair; hair.visible = true; hair.material.uniforms.uPx.value = 1.1 * tan * 2 / rows; hair.material.uniforms.uLit.value = .42; }
        if (f.cap) { f.cap.position.set(...o.HC); f.cap.quaternion.set(...o.qH); f.cap.scale.setScalar(f.L.size); if (f.L.who === 2) f.cap.visible = n >= 987; }
        if (f.L.who === 4) { const w = bowlAt(n); stand(f.cap, [add(o.HC, qrot(o.qH, w.slice(0, 3))), unit(w.slice(3))]); const h = o.hand[1], p = mad(mad(o.W[1], h.F, .075), h.N, .02); spoon.position.set(...p); spoon.quaternion.set(...qbasis([1, 0, 0], ...(u => [u, unit(cross([1, 0, 0], u))])(unit([.75, -.62, .2])))); spoon.position.x += .035; spoon.position.y -= .03; spoon.visible = n < 974; }
      });
      stand(cup, cupAt(Math.min(n, 966))); const [p, up] = discAt(Math.min(n, 1012)); stand(disc, [[p[0], Math.max(p[1], TOP + .012), p[2]], up]); disc.scale.setScalar(mix1(1.08, .985, smooth(n, 994, 1004)));  stand(slice, sliceAt(n)); slice.scale.setScalar(.74);
    } };
};
window.HALL = { FROM, TO, frameOf, CAST, act, figure, drape };
})();
