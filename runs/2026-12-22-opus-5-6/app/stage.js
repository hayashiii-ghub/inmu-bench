// 屋上の舞台。空・街・床・手すりを組み、5人を立たせ、レンズのぼけと色を足して1コマを描く。
(function () {
'use strict';
const { math } = DANCE, { add, clamp, qrot } = math, TAU = Math.PI * 2, KEY = new THREE.Vector3(-.2, .85, .5).normalize();   // 床の影は、ほぼ真上のくもり空から
let seed = 7; const rand = (a = 0, b = 1) => { seed = seed * 16807 % 2147483647; return a + (b - a) * seed / 2147483647; }, pick = a => a[rand(0, a.length) | 0];
const std = (color, roughness = .8, o) => new THREE.MeshStandardMaterial({ color, roughness, ...o });
const patch = (m, key, f) => { m.onBeforeCompile = f; m.customProgramCacheKey = () => key; return m; };

// ───── 空 ─────
const SKY = BODY.NOISE + /* glsl */`
float fbm(vec2 p) { float s = 0., a = .5; for (int i = 0; i < 6; i++) { s += a * n2(p); p = mat2(1.6, 1.2, -1.2, 1.6) * p + 3.1; a *= .5; } return s; }
vec3 sky(vec3 d) {
  float y = max(d.y, 0.); vec2 p = d.xz / (y + .13); p = vec2(p.x * .9 + p.y * .25, p.y * 1.5);
  float w = fbm(p * .35), c = fbm(p * .62 + w * 1.1), f = fbm(p * 1.9 + w * 2.), k = smoothstep(-.34, .42, c + .35 * f);
  vec3 col = mix(vec3(.475, .520, .560), vec3(.670, .652, .690), k * .62 + .30 * exp(-y * 7.)); col += .07 * smoothstep(.1, .6, c) * smoothstep(.0, .5, f + .2);
  return mix(col, vec3(.60, .605, .645), exp(-y * 16.) * .75);
}
`;
const dome = (extra = '') => new THREE.Mesh(new THREE.SphereGeometry(400, 48, 32), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, uniforms: { uK: { value: new THREE.Vector3(1, 1, 1) } },
  vertexShader: 'varying vec3 vD; void main() { vD = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
  fragmentShader: SKY + `varying vec3 vD; uniform vec3 uK; void main() { vec3 d = normalize(vD), c = sky(d); ${extra} gl_FragColor = vec4(c * uK, 1.); }` }));

// ───── 街（地面は屋上の床より 11m 下） ─────
const DOWN = -11;
function makeTown(stage) {
  const scene = new THREE.Group(); scene.matrixAutoUpdate = false; stage.add(scene);
  const WP = '#include <begin_vertex>\nvWp = (instanceMatrix * vec4(position, 1.)).xyz;';
  // 遠くの物は、空の映り込みで白っぽく浮かないようにする
  const DULL = ['#include <aomap_fragment>', 'reflectedLight.indirectSpecular *= .2; reflectedLight.directSpecular *= 0.;'];
  const wall = patch(std('#fff', .9), 'town', s => {
    s.vertexShader = 'varying vec3 vWp, vWn; varying float vId;\n' + s.vertexShader.replace('#include <begin_vertex>', WP + ' vWn = normalize(mat3(instanceMatrix) * normal); vId = float(gl_InstanceID);');
    s.fragmentShader = BODY.NOISE + 'varying vec3 vWp, vWn; varying float vId;\n' + s.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
      if (abs(vWn.y) < .3) {
        vec2 t = normalize(vec2(-vWn.z, vWn.x)), q = vec2(dot(vWp.xz, t), vWp.y + 11.), cw = vec2(2.3, 2.9), f = fract(q / cw) * cw; float r = h1(floor(q / cw) + vId);
        float win = step(.45, f.x) * step(f.x, 1.85) * step(.95, f.y) * step(f.y, 2.25) * step(.28, r); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.045, .055, .065) + .10 * step(.8, r), win * .9);
        diffuseColor.rgb *= (1. - .25 * step(f.y, .12)) * (.86 + .14 * n2(q * .7 + vId));
      } else diffuseColor.rgb *= .8 + .2 * n2(vWp.xz * .9 + vId);`).replace(...DULL);
  });
  const tile = patch(std('#fff', .72), 'roof', s => {
    s.vertexShader = 'varying vec3 vWp; varying vec2 vSl;\n' + s.vertexShader.replace('#include <begin_vertex>', WP + ' vSl = vec2(position.x * length(instanceMatrix[0].xyz), length(vec2(position.y * length(instanceMatrix[1].xyz), position.z * length(instanceMatrix[2].xyz))));');
    s.fragmentShader = BODY.NOISE + 'varying vec3 vWp; varying vec2 vSl;\n' + s.fragmentShader.replace('#include <color_fragment>', '#include <color_fragment>\ndiffuseColor.rgb *= (.78 + .22 * n2(vWp.xz * .5)) * (1. - .22 * smoothstep(.35, .5, abs(fract(vSl.x * 1.1) - .5)) - .16 * smoothstep(.3, .5, abs(fract(vSl.y * 1.6) - .5)));').replace(...DULL);
  });
  // 集合住宅: 明るい手すり壁と暗い奥まりが、階ごとにくり返す
  const flats = patch(std('#fff', .9), 'flats', s => {
    s.vertexShader = 'varying vec3 vWp, vWn;\n' + s.vertexShader.replace('#include <begin_vertex>', WP + ' vWn = normalize(mat3(instanceMatrix) * normal);');
    s.fragmentShader = BODY.NOISE + 'varying vec3 vWp, vWn;\n' + s.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
      vec2 t = normalize(vec2(-vWn.z, vWn.x) + 1e-5), q = vec2(dot(vWp.xz, t), vWp.y + 11.), cw = vec2(5.6, 2.95), f = fract(q / cw) * cw; float r = h1(floor(q / cw));
      float sill = smoothstep(1.05, .85, f.y) * smoothstep(-.02, .1, f.y), post = smoothstep(.42, .3, f.x), lamp = step(.55, r) * step(1.6, f.x) * step(f.x, 3.4) * step(1.2, f.y);
      diffuseColor.rgb = mix(vec3(.008, .011, .015) + vec3(.020, .025, .030) * lamp, vec3(.074, .092, .110), max(sill * (.6 + .4 * r), post * .4)) * step(abs(vWn.y), .3) + vec3(.03, .035, .04) * step(.3, abs(vWn.y));`).replace(...DULL);
  });
  const box = new THREE.BoxGeometry(1, 1, 1).translate(0, .5, 0), prism = new THREE.BufferGeometry();
  prism.setAttribute('position', new THREE.Float32BufferAttribute([-.5, 0, .5, .5, 0, .5, .5, 1, 0, -.5, 0, .5, .5, 1, 0, -.5, 1, 0, .5, 0, -.5, -.5, 0, -.5, -.5, 1, 0, .5, 0, -.5, -.5, 1, 0, .5, 1, 0, .5, 0, .5, .5, 0, -.5, .5, 1, 0, -.5, 0, -.5, -.5, 0, .5, -.5, 1, 0], 3)); prism.computeVertexNormals();
  const A = [], B = [], R = [], leaf = [], P = [], M = new THREE.Matrix4(), Q = new THREE.Quaternion(), V = (x, y, z) => new THREE.Vector3(x, y, z), UP = V(0, 1, 0);
  const put = (list, x, y, z, w, h, d, a, c) => list.push([M.compose(V(x, y, z), Q.setFromAxisAngle(UP, a), V(w, h, d)).clone(), new THREE.Color(c)]);
  /** 方位(度, 右が＋)と距離から置き場所を決める。方位は動画のカメラの位置（原点の約4m手前）から測ったもの */
  const at = (deg, d) => [Math.sin(deg * TAU / 360) * d, 4 - Math.cos(deg * TAU / 360) * d];
  const house = (x, z, a) => {
    const w = rand(7, 11), d = rand(6, 8.5), h = rand(4.6, 6); put(B, x, DOWN, z, w, h, d, a, pick(['#8f8b86', '#7d7f82', '#99928a', '#6f7174', '#857a70', '#a09a94']));
    put(R, x, DOWN + h, z, w + .9, rand(1.7, 2.6), d + 1.2, a, pick(['#4a4c52', '#565457', '#3f4248', '#5e5650', '#6a6a6c', '#4d4540']));
  };
  const tree = (x, z, top, r, n, tone = 1) => { const y = top - r * .9; for (let i = 0; i < n; i++) { const u = rand(-1, 1), t = rand(0, TAU), q = Math.sqrt(1 - u * u), k = Math.cbrt(rand(.35, 1)) * (1 + .22 * Math.sin(t * 3 + u * 5)), p = [q * Math.cos(t), u * .85, q * Math.sin(t)]; leaf.push([x + p[0] * r * k, y + p[1] * r * k, z + p[2] * r * k, p, rand(.55, .95), tone * (.45 + .55 * k) * rand(.75, 1.2)]); } };
  for (let gx = -30; gx <= 30; gx++) for (let gz = -30; gz <= 30; gz++) {
    const x = gx * 13 + rand(-2, 2), z = gz * 12 + rand(-2, 2), d = Math.hypot(x, z), az = Math.atan2(x, -z) * 360 / TAU; if (d < 24 || d > 400 || (Math.abs(az) < 34 && d < 96)) continue;
    const r = rand(); if (r < .13) tree(x, z, DOWN + rand(4, 7), rand(2.4, 3.6), 46, .8); else if (r < .17) put(B, x, DOWN, z, rand(9, 14), rand(6, 8.5), rand(8, 12), rand(-.3, .3), pick(['#74767a', '#85827e', '#66686c'])); else if (r < .93) house(x, z, pick([0, TAU / 4]) + .35 + rand(-.08, .08));
  }
  /** 動画のコマから読んだ [方位, 上端の仰角, 幅の角度]（度）と、決めた距離から建てる */
  const top = (e, d) => 1.5 + d * Math.tan(e * TAU / 360), wide = (w, d) => d * w * TAU / 360;
  const block = (az, e, w, d, c, dd = 9, a = 0) => { const [x, z] = at(az, d); put(B, x, DOWN, z, wide(w, d), top(e, d) - DOWN, dd, a - az * TAU / 360, c); };
  const gable = (az, e, w, d, a, c, r) => { const [x, z] = at(az, d), W = wide(w, d), h = top(e, d) - DOWN, rh = W * .26; put(B, x, DOWN, z, W, h - rh, W * 1.15, a, new THREE.Color(c).multiplyScalar(1.9)); put(R, x, DOWN + h - rh, z, W * 1.25, rh, W * 1.1, a + TAU / 4, new THREE.Color(r).multiplyScalar(rand(1.3, 2.8))); };
  // 左の集合住宅: 棟3つと、日を受けた塔
  const flat = (az, e, w, c, plain) => { const d = 321, [x, z] = at(az, d); put(plain ? P : A, x, DOWN, z, wide(w, d), top(e, d) - DOWN, plain ? 13 : 12, -az * TAU / 360, c); };
  flat(-31.2, 1.87, 8.05, '#fff'); flat(-25.3, 1.81, 1.6, '#fff'); flat(-24.33, 1.54, .46, '#fff'); flat(-23.95, 1.16, .42, '#fff'); flat(-26.63, 1.87, 1.10, new THREE.Color(1.3, 1.48, 1.7), 1); flat(-26.53, 2.64, 1.13, new THREE.Color(.66, .76, .92), 1); flat(-26.48, 2.98, .70, new THREE.Color(.95, 1.03, 1.18), 1);
  // 白い建物、奥の四角い建物、右の給水塔の列。[方位, 上端の仰角, 幅の角度, 距離, 色, 奥行き]
  for (const v of [[-27.04, -.53, 1.6, 120, '#7d7270'], [-19.38, .81, 2.1, 96, '#b9b6bd'], [-19.4, 0, 2.05, 90, '#5d5e66'], [-17.65, .48, 1.15, 95, '#aeabb0'], [-16.6, -.5, 3.2, 88, '#64666c'], [-10.46, .23, 1.45, 120, '#6b6164'], [-5.4, .03, 4.6, 140, '#70767e'], [-4.9, .22, 2.6, 143, '#7a8089'], [0, .77, 2.4, 160, '#85767a'], [-.6, 1.25, .66, 158, '#8a7c80'], [2.95, -.45, 3.6, 132, '#5f6064'], [2.64, .02, 1, 130, '#75696a'],
    [8.6, -1.0, 3.4, 230, '#666a72'], [12.6, -1.05, 3.6, 260, '#6c6e76'], [17.64, -.78, 3.3, 262, '#7c6f73'], [15.91, -.6, .5, 260, '#a39a9e'], [16.8, -.6, .5, 260, '#a39a9e'], [17.7, -.6, .5, 260, '#a39a9e'], [18.59, -.6, .5, 260, '#a39a9e'], [24.84, -.5, 1.1, 170, '#6e6166'], [27.6, -.72, 4, 180, '#72646a'], [23.96, -1.15, 3.1, 110, '#3c3f47'], [34, .1, 4, 140, '#6e7178'], [-38, .4, 3, 150, '#666a70'], [-46, .1, 4, 170, '#8a7472'], [-52, .3, 5, 150, '#6b6e74'], [41, -.4, 4, 180, '#8c7a78'], [47, -.2, 5, 170, '#70747c'], [53, .1, 4, 150, '#8a8486']]) block(...v);
  // 手すりごしに見える家
  for (const v of [[-7.6, -3.6, 5.2, 62, .35, '#8d8a83', '#46484d'], [-2.2, -3.9, 5.4, 56, -.12, '#7f7a72', '#3f4146'], [4.6, -3.7, 6.2, 58, .1, '#9a9488', '#55565a'], [10.6, -3.9, 5.6, 54, -.3, '#7d7a76', '#44464b'], [16, -4.1, 5, 52, .25, '#8b867e', '#4b4c50'], [1.4, -2.7, 4.4, 84, .5, '#75726e', '#4a4b50'], [8, -2.6, 4.2, 88, -.45, '#89857e', '#3d3f44'], [-5, -2.5, 4, 90, .8, '#6f6d6a', '#505156'], [13.4, -2.7, 4, 84, .1, '#7c7873', '#47484d'], [-12.4, -3.6, 4.6, 66, -.3, '#847f78', '#3e4045'], [21.5, -3.2, 4.6, 68, -.2, '#8a857d', '#4a4b50'], [-20, -5.6, 7, 40, .1, '#77787a', '#5c5f64'], [27, -4.4, 5.6, 50, .3, '#7f7b75', '#484a4f'], [18.8, -2.7, 4, 70, .15, '#8c8780', '#4c4b50'], [22.6, -2.5, 3.6, 78, -.5, '#7a766f', '#3c3d42'], [24.6, -3.6, 3.4, 58, .6, '#878178', '#515055']]) gable(...v);
  // 左下の平らな屋根と、白く光る縁
  block(-26.5, -5.83, 13, 34, '#a8a29e', 16); block(-22.5, -3.2, 2.6, 46, '#e2dfdd', 5); { const [x, z] = at(-25.3, 35.7); put(P, x, -2, z, 1.6, .22, .3, .45, new THREE.Color(5.5, 5.2, 5)); }
  // 木立と電柱
  for (const [az, e, w, d, n, tone] of [[-23.7, .92, 4.7, 60, 520], [-21.55, .97, 1.5, 61, 130], [-13.78, 1.05, 4.7, 52, 520], [-11.6, .83, 1.7, 53, 160], [-28.4, -.06, 2, 58, 150, .8], [-29.5, -2.4, 6, 52, 420, .25], [-25, -2.4, 5, 56, 380, .4], [-17, -2.6, 5.6, 42, 400, 1.35], [-19.6, -1.9, 4, 54, 260, .9], [21.8, -4.6, 4.6, 44, 300, 1.2], [26, -2.8, 5.6, 41, 380, 1.4], [31, -1.6, 7, 38, 340], [-38, -2.2, 9, 34, 420, .8], [39, -3, 8, 36, 380, .8], [-50, -2.6, 9, 34, 340, .8], [49, -3, 9, 38, 320, .8], [-60, 1.4, 11, 36, 320], [62, 1.2, 10, 36, 320]]) tree(...at(az, d), top(e, d), wide(w, d) / 2, n, tone);
  const pole = (az, e, d, w, arm) => { const [x, z] = at(az, d), y = top(e, d); put(P, x, DOWN, z, w, y - DOWN, w, 0, '#fff'); for (const [o, k] of [[.5, 1], [1.3, .8]]) if (arm) put(P, x, y - o, z, arm * k, .1, .1, rand(-.3, .3), '#fff'); };
  for (const v of [[22.2, 1.31, 104, .2, 1.4], [22.72, 1.24, 108, .18, 1.4], [23.41, 2.84, 72.6, .09, .7], [12.6, -.3, 130, .2, 1.2], [15.2, -.7, 170, .2, 1.4], [-4.8, .5, 140, .14, .9], [6.6, -.1, 150, .18, 1.1], [-41, 1.5, 70, .26, 1.6], [44, 1.6, 70, .26, 1.6]]) pole(...v);
  const inst = (geo, mat, list) => { const o = new THREE.InstancedMesh(geo, mat, list.length); list.forEach(([m, c], i) => { o.setMatrixAt(i, m); o.setColorAt(i, c); }); o.frustumCulled = false; scene.add(o); };
  wall.color.set('#d6d6da'); tile.color.set('#e0e0e4'); inst(box, flats, A); inst(box, wall, B); inst(prism, tile, R); inst(box, std('#55585e', .7), P);
  const ground = new THREE.Mesh(new THREE.CircleGeometry(420, 48), std('#4b4d4c', 1)); ground.rotation.x = -Math.PI / 2; ground.position.y = DOWN; scene.add(ground);
  // 葉のかたまり: 葉を描いた板を木の形に散らす
  const cv = document.createElement('canvas'); cv.width = cv.height = 128; const c = cv.getContext('2d');
  for (let i = 0; i < 260; i++) { const a = rand(0, TAU), r = Math.sqrt(rand()) * 57, l = 255 * rand(.55, 1) | 0; c.save(); c.translate(64 + Math.cos(a) * r, 64 + Math.sin(a) * r); c.rotate(rand(0, TAU)); c.fillStyle = `rgb(${l},${l},${l})`; c.beginPath(); c.ellipse(0, 0, 5.6, 2.8, 0, 0, TAU); c.fill(); c.restore(); }
  const lm = patch(std('#fff', .75, { map: new THREE.CanvasTexture(cv), alphaTest: .4, side: THREE.DoubleSide }), 'leaf', s => {
    s.vertexShader = 'attribute vec3 aD; varying vec3 vDir;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvDir = (viewMatrix * vec4(aD, 0.)).xyz;');
    s.fragmentShader = 'varying vec3 vDir;\n' + s.fragmentShader.replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\nnormal = normalize(vDir);').replace(...DULL);
  });
  const plane = new THREE.PlaneGeometry(1.5, 1.5), lo = new THREE.InstancedMesh(plane, lm, leaf.length), E = new THREE.Euler(); plane.setAttribute('aD', new THREE.InstancedBufferAttribute(new Float32Array(leaf.flatMap(l => l[3])), 3));
  leaf.forEach(([x, y, z, , s, t], i) => { lo.setMatrixAt(i, M.compose(V(x, y, z), Q.setFromEuler(E.set(rand(-.9, .9), rand(-.9, .9) + Math.atan2(x, z) + Math.PI, rand(0, TAU))), V(s, s, 1))); lo.setColorAt(i, new THREE.Color('#0c110a').lerp(new THREE.Color('#3a3d27'), rand() ** 1.3).multiplyScalar(t)); }); lo.frustumCulled = false; scene.add(lo);
  return scene;
}

// ───── 屋上 ─────
// 壁の内側の角。奥の3点は動画から割り出した位置
const ROOF = [[0, -4.08], [7.4, .14], [7.4, 9], [-7.4, 9], [-7.4, .14]], OCC = 45;
const occluders = { value: Array.from({ length: OCC * 2 }, () => new THREE.Vector4(0, -50, 0, 0)) };
/** 体（丸い棒の集まり）が空の光をさえぎる量。床と壁の影になる */
const SHADE = /* glsl */`
uniform vec4 uOcc[${OCC * 2}];
float shade(vec3 p, vec3 n) {
  float s = 0., k = 1.; const vec3 K = vec3(${KEY.toArray().map(v => v.toFixed(3))});
  for (int i = 0; i < ${OCC}; i++) {
    vec4 a = uOcc[2 * i], b = uOcc[2 * i + 1]; if (a.y < -9.) continue; vec3 d = b.xyz - a.xyz, r = p - a.xyz; float l = dot(d, d) + 1e-5, R = mix(a.w, b.w, .5), t = clamp(dot(r, d) / l, 0., 1.); vec3 v = a.xyz + d * t - p; float q = max(dot(v, v), R * R * .6);
    s += R * R / q * clamp(dot(v, n) / sqrt(q) + .12, 0., 1.) * (1. + 1.3 * sqrt(l) / (sqrt(q) + .25));
    // 主光の向きへ伸びる、輪かくのぼけた影
    float kd = dot(K, d), dr = dot(d, r), kr = dot(K, r), den = max(l - kd * kd, 1e-4), u = clamp((dr - kd * kr) / den, 0., 1.), w = max(0., kd * u - kr); float m = length(p + K * w - a.xyz - d * u), soft = .05 + .34 * w; k *= 1. - (1. - smoothstep(max(0., R - soft * .5), R + soft, m)) * min(1., R * 1.5 / soft);
  }
  return exp(-s * .60) * mix(.62, 1., k);
}
`;
const shaded = (m, key, body) => patch(m, key, s => {
  s.uniforms.uOcc = occluders; s.vertexShader = 'varying vec3 vWp, vWn;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvWp = (modelMatrix * vec4(position, 1.)).xyz; vWn = normalize(mat3(modelMatrix) * normal);');
  s.fragmentShader = 'varying vec3 vWp, vWn;\n' + SKY + SHADE + s.fragmentShader.replace('#include <color_fragment>', 'vec3 c = diffuseColor.rgb, P = vWp; float rough = roughness, gloss = 1., soak = 0.; vec2 bump = vec2(0.);' + body + '\ndiffuseColor.rgb = c;')
    .replace('#include <roughnessmap_fragment>', 'float roughnessFactor = rough;').replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\nnormal = normalize(normal + (viewMatrix * vec4(bump.x, 0., bump.y, 0.)).xyz);')
    .replace('#include <aomap_fragment>', 'float sh = shade(vWp, normalize(vWn)), dif = mix(sh, 1., soak); reflectedLight.indirectSpecular *= gloss; reflectedLight.indirectDiffuse *= dif; reflectedLight.directDiffuse *= dif; reflectedLight.indirectSpecular *= mix(.35, 1., sh); reflectedLight.directSpecular *= sh;');
});
const FLOOR = /* glsl */`
  vec2 q = mat2(.866, .5, -.5, .866) * P.xz; float big = fbm(P.xz * .55), mid = fbm(P.xz * 2.3 + 5.), fine = n2(P.xz * 90.), streak = fbm(q * vec2(.7, 6.));
  c = mix(vec3(.115, .205, .165), vec3(.205, .295, .250), smoothstep(-.5, .55, big * .7 + mid * .4 + streak * .35)); c *= 1. + .05 * fine;
  float r = floor(q.y), jx = abs(fract((q.x + 1.7 * h1(vec2(r, 3.))) / 3.6) - .5) * 3.6, jy = abs(fract(q.y) - .5), px = fwidth(q.y) + .0015, seam = max(1. - smoothstep(.004, .004 + px, .5 - jy), (1. - smoothstep(.003, .003 + px, 1.8 - jx)) * .7) * smoothstep(.09, .02, px);
  c = mix(c, vec3(.36, .44, .40), seam * .45); c *= 1. + .05 * (1. - smoothstep(.0, .05, .5 - jy));
  float dirt = smoothstep(.12, .5, fbm(P.xz * 1.3 + 9.)); c = mix(c, vec3(.13, .155, .14), dirt * .38); c = mix(c, vec3(.30, .35, .32), smoothstep(.25, .55, fbm(q * vec2(1.2, 9.) + 2.)) * .35);
  c *= vec3(.50, .64, .67); gloss = 2.9; soak = .55; rough = clamp(.36 + .20 * mid + .16 * dirt - .10 * smoothstep(0., .5, big), .18, .8); bump = vec2(n2(P.xz * 26.), n2(P.xz * 26. + 9.)) * .018 + vec2(n2(P.xz * 5.), n2(P.xz * 5. + 9.)) * .012;
`, WALL = /* glsl */`
  vec2 q = vec2(dot(P.xz, normalize(vec2(-vWn.z, vWn.x) + 1e-5)), P.y); c *= .92 + .16 * fbm(q * vec2(1.5, 5.)) + .05 * n2(q * 140.); c *= 1. - .22 * smoothstep(.12, 0., P.y) - .12 * smoothstep(.1, .6, fbm(vec2(q.x * 5., q.y * .5))); bump = vec2(n2(q * 60.), n2(q * 60. + 3.)) * .03;
`, SLAB = /* glsl */`
  vec2 q = P.xz; c *= .93 + .13 * fbm(q * 3.) + .06 * n2(q * 70.); c = mix(c, c * vec3(.62, .60, .58), .55 * smoothstep(.12, .55, fbm(q * 6. + 4.))); bump = vec2(n2(q * 50.), n2(q * 50. + 3.)) * .03;
`;
// 動画の手すりは、カメラとほぼ同じ高さにあって横一線に写る。人に合わせたカメラは約30cm高いので、奥の角から左右の端へ少しずつ上げて同じ見え方にする
const RISE = .0205;
function makeRoof(stage) {
  const scene = new THREE.Group(); stage.add(scene);
  const put = (g, geo, m, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); g.add(o); return o; };
  put(scene, new THREE.ShapeGeometry(new THREE.Shape(ROOF.map(([x, z]) => new THREE.Vector2(x, -z)))), shaded(std('#fff', .5), 'floor', FLOOR)).rotation.x = -Math.PI / 2;
  const wall = shaded(std('#46545e', .85), 'wall', WALL), slab = shaded(std('#bdbbc2', .85), 'slab', SLAB), strip = shaded(std('#b5a9a6', .8), 'slab', SLAB), rail = std('#8d827d', .42), base = std('#7a706b', .6), bars = [], posts = [];
  ROOF.forEach((a, i) => {
    const b = ROOF[(i + 1) % ROOF.length], L = Math.hypot(b[0] - a[0], b[1] - a[1]), g = new THREE.Group(); scene.add(g); g.position.set(a[0], 0, a[1]); g.rotation.y = -Math.atan2(b[1] - a[1], b[0] - a[0]);   // g の +x が壁沿い、-z が外側
    const slabAt = (w, h, d, m, x, y, z) => put(g, new THREE.BoxGeometry(w, h, d), m, x, y, z), lift = x => RISE * (i === 0 ? x : i === 4 ? L - x : Math.hypot(ROOF[1][0], ROOF[1][1] - ROOF[0][1])), pipe = (r, y, over, up = () => 0) => { put(g, new THREE.CylinderGeometry(r, r, L + over, 14), rail, L / 2, y + up(L / 2), -.15).rotation.z = Math.PI / 2 + Math.atan2(up(L) - up(0), L); };
    slabAt(L, .37, .2, wall, L / 2, .185, -.1); slabAt(L, .012, .05, strip, L / 2, .006, .02); slabAt(L + .14, .1, .3, slab, L / 2, .41, -.1); pipe(.0235, 1.16, .04, lift); pipe(.013, .545, .02);
    for (let x = .3; x < L; x += 1.4) posts.push([g, x, lift(x)]); for (let x = .05; x < L; x += .1) bars.push([g, x, lift(x)]);
  });
  const inst = (geo, m, list, y, tall) => { const o = new THREE.InstancedMesh(geo, m, list.length), M = new THREE.Matrix4(); list.forEach(([g, x, up], i) => { g.updateMatrix(); if (!tall) up = 0; o.setMatrixAt(i, M.makeTranslation(x, y + up / 2, -.15).scale(new THREE.Vector3(1, tall ? 1 + up / tall : 1, 1)).premultiply(g.matrix)); }); o.frustumCulled = false; scene.add(o); };
  inst(new THREE.CylinderGeometry(.0085, .0085, .61, 8), rail, bars, .85, .61); inst(new THREE.CylinderGeometry(.02, .02, .72, 12), rail, posts, .8, .72); inst(new THREE.CylinderGeometry(.034, .04, .05, 14), base, posts, .475);
  // 横顔のカットだけ、動画では手すりが全景の3倍ほど大きく写る。同じ手すりでは合わないので、近くに短いものを立てる
  const near = new THREE.Group(), slat = new THREE.CylinderGeometry(.020, .020, .7, 8), bar = std('#968681', .8), thin = std('#8a7a72', .8); put(near, new THREE.CylinderGeometry(.050, .050, 5, 12), bar, 0, 1.329, -1.12).rotation.z = Math.PI / 2; for (let x = -2.4; x < 2.4; x += .123) put(near, slat, thin, x, 1, -1.12);
  put(near, new THREE.PlaneGeometry(6, 1), new THREE.MeshBasicMaterial({ color: '#3a383d', transparent: true, opacity: .55, depthWrite: false, fog: false }), 0, .84, -1.3);
  stage.add(near); return [near, scene];
}

// ───── レンズ ─────
/** 画面いっぱいに1回描く */
const quad = (gl, frag, uniforms) => {
  const g = new THREE.BufferGeometry(), s = new THREE.Scene(), c = new THREE.Camera(); g.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 3, -1, 0, -1, 3, 0], 3));
  const q = new THREE.Mesh(g, new THREE.RawShaderMaterial({ glslVersion: THREE.GLSL3, depthTest: false, depthWrite: false, uniforms, vertexShader: 'in vec3 position; out vec2 uv; void main() { uv = position.xy * .5 + .5; gl_Position = vec4(position.xy, 0., 1.); }', fragmentShader: 'precision highp float; precision highp sampler2D; in vec2 uv; out vec4 o;\n' + frag })); q.frustumCulled = false; s.add(q);
  return target => { gl.setRenderTarget(target); gl.render(s, c); };
};
const VIEWZ = 'uniform sampler2D tD; uniform vec2 uClip, uRes, uTan; float vz(vec2 p) { float d = texture(tD, p).x; return uClip.x * uClip.y / (uClip.y - d * (uClip.y - uClip.x)); }\n';
/** すき間に落ちる柔らかい影 */
const AO = VIEWZ + /* glsl */`
vec3 pos(vec2 p) { return vec3((p * 2. - 1.) * uTan, 1.) * vz(p); }
void main() {
  vec3 P = pos(uv); if (P.z > 14.) { o = vec4(1.); return; } vec2 e = 1. / uRes; vec3 a = pos(uv + vec2(e.x, 0.)) - P, b = P - pos(uv - vec2(e.x, 0.)), c = pos(uv + vec2(0., e.y)) - P, d = P - pos(uv - vec2(0., e.y));
  vec3 n = normalize(cross(abs(c.z) < abs(d.z) ? c : d, abs(a.z) < abs(b.z) ? a : b)); float s = 0., phi = 6.2831853 * fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(.06711056, .00583715)))), R = .075, k = min(R / (P.z * uTan.y) * .5, .16);
  for (int i = 0; i < 14; i++) { float t = (float(i) + .5) / 14., r = t * t * .96 + .04, g = phi + float(i) * 2.399963; vec3 v = pos(uv + vec2(cos(g) * uTan.y / uTan.x, sin(g)) * r * k) - P; float l = length(v); s += max(0., dot(v, n) / (l + 1e-5) - .10) * smoothstep(R * 1.6, R * .3, l); }
  o = vec4(pow(clamp(1. - 1.7 * s / 14., 0., 1.), 1.25));
}`, SOFT = VIEWZ + /* glsl */`
uniform sampler2D tA; void main() { float z = vz(uv), s = 0., w = 0.; vec2 e = 1. / uRes; for (int y = -2; y <= 1; y++) for (int x = -2; x <= 1; x++) { vec2 q = uv + (vec2(x, y) + .5) * e; float g = exp(-abs(vz(q) - z) * 40. / z); s += texture(tA, q).x * g; w += g; } o = vec4(s / max(w, 1e-4)); }`;
const LENS = VIEWZ + /* glsl */`
uniform sampler2D tC, tA; uniform vec3 uLens; uniform vec4 uNear; uniform float uFront, uZoom;   // uLens [ピントの距離, ぼけの強さ(px・m), 最大の半径(px)]  uNear [ピントが合って見える幅(px), 標本の数, 全体のやわらかさ(正規分布の幅 px), すき間の影の濃さ]。uFront が 1 のときは、カメラの前を横切る人(45cm より手前。センターの肩がない右側は53cm)も大きくぼかす
float coc(float z, float x) { float k = uLens.y * (1. / uLens.x - 1. / z), e = mix(.45, .53, smoothstep(.45, .60, x)); if (uFront > 0. && z < e) return uLens.z * smoothstep(e, e - .03, z); return clamp(k - uNear.x, 0., uLens.z); }
vec3 pick(vec2 p, float m) { return min(textureLod(tC, p, m).rgb * mix(1., texture(tA, p).x, uNear.w), vec3(4.)); }
float h(vec2 p) { vec3 q = fract(vec3(p.xyx) * .1031); q += dot(q, q.yzx + 33.33); return fract((q.x + q.y) * q.z); }
void main() {
  float z = vz(uv), c = coc(z, uv.x), n = 1.; vec3 s = pick(uv, 0.); vec2 e = 1. / uRes;
  // 前を横切る人がいなければ、自分のぼけの2倍より遠い点は混ざらない。内側ほど密に拾って面積 r で重みをつけ、標本のすき間は縮めた画像で埋める
  float R = uFront > 0. ? uLens.z : min(uLens.z, c * 2.), N = clamp(R * 2., 24., uNear.y), d = R / N;
  if (R > .5) { s *= n = d * .125; float a = 6.2831853 * h(gl_FragCoord.xy); for (float i = .5; i < N; i++) { float r = i * d; vec2 q = uv + vec2(cos(a), sin(a)) * r * e; a += 2.399963; float w = vz(q), k = coc(w, q.x); if (w > z) k = min(k, c * 2.); s += mix(s / n, pick(q, max(0., log2(2. * r * d) * .5 - 1.)), smoothstep(r - 1., r + 1., k)) * r; n += r; } s /= n; }
  if (uZoom > 0.) { s = vec3(0.); for (float i = 0.; i < 28.; i++) s += textureLod(tC, vec2(.47, .60) + (uv - vec2(.47, .60)) * (1. - uZoom * (i + h(gl_FragCoord.xy)) / 28.), 1.5).rgb; s /= 28.; }   // 一気に引くズームのぶれ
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
  // 色: わずかに彩度を落とし、黒を締め、明るいところをなだらかに抑える
  float l = dot(s, vec3(.2126, .7152, .0722)); s = mix(vec3(l), s, .97) * 1.02; s = s * s / (s + .0055);   // 黒を締める
  s = mix(s, 1. - exp(-(s - .55) / .45) * .45, step(.55, s));
  vec2 v = uv - .5; s *= 1. - .30 * dot(v, v); s = mix(12.92 * s, 1.055 * pow(max(s, 1e-5), vec3(1. / 2.4)) - .055, step(.0031308, s));
  s += (h(gl_FragCoord.xy + uSeed) - .5) * .005; o = vec4(s, 1.);   // 空の色の段差を防ぐだけのざらつき。動画にはほとんどない
}`;
/** 拍ごとのぼけの強さ（画面の高さ720のときの px・m）。全体のやわらかさ(uNear の3番目、高さ1076のときの px)は、35コマで細かい模様の強さを動画と比べて決めた */
const BLUR = [[0, 5], [.7, 6], [1, 9], [1.6, 20], [4.04, 22], [4.05, 5], [8.03, 5], [8.04, 24], [9.66, 24], [9.67, 30], [11.5, 30], [11.51, 9], [19.56, 9], [19.57, 8], [27.8, 9], [27.84, 23], [28.18, 25], [28.4, 42], [31.82, 42], [31.83, 8], [60, 8]];

/** 横顔のカットの、手すりの上下のずれ [拍, m] */
const RAIL = [[27.84, .01], [28.545, .005], [29.063, .029], [29.58, .018], [30.1, .018], [30.61, .006], [31.83, .006]];
/** 引きの場面での肌の色合い。動画の顔の中央の色に合わせる */
const TAN = [[.77, .68, .65], [.76, .66, .61], [.80, .72, .74], [1.04, .96, .93], [.81, .74, .70]];
/** カットごとの人の明るさ */
const LIGHT = [[0, .77], [4.04, .77], [4.05, 1], [60, 1]];
/** 街だけは、塔・電柱・木立の位置から割り出したレンズで見せる。[拍, 画角の比, 左右の差(度), 上下の差(度)]。人の大きさに合わせたカメラのままだと、画面の端の建物が動画から大きくずれる */
const SKYLINE = [[0, 1, 0, 2], [4.04, 1, 0, 2], [4.05, 1, 0, 0], [9.66, 1, 0, 0], [9.67, 1, 0, -.9], [11.5, 1, 0, -.9], [11.51, 1, .25, .89], [13.32, 1, .25, .89], [16.43, 1.037, .19, .12], [18.64, 1.064, .5, .82], [19.56, 1.064, .5, .82], [19.57, 1, 0, 0], [21.18, 1, 0, 0], [21.19, .925, 0, 0], [22.19, .934, 0, 0], [23.52, .958, .14, -.08], [25.74, .996, .57, -.13], [27.83, 1.02, .7, -.13], [27.84, 1, 0, -.4], [28.25, 1, 0, -.5], [28.545, 1, 0, -.6], [29.063, 1, 0, -1.8], [29.58, 1, 0, -1.75], [30.1, 1, 0, -1.4], [30.61, 1, 0, -.96], [31.82, 1, 0, -.9],
  [31.83, .941, 1.86, 3.14], [31.94, .941, 1.86, 3.14], [33.27, .945, 1.3, 2.16], [33.6, .945, 1.3, 2.16], [33.61, .918, .18, -.05], [35.74, .918, .18, -.05], [35.75, .864, 1.35, .16], [36.82, .864, 1.33, .16], [38.59, .864, 1.12, -.44], [40.15, .864, 1.04, -.48], [42.14, .865, .94, .4], [43.91, .864, .91, .59], [47.46, .864, -.35, .69], [49.01, .9, .66, 1.74], [51.01, .879, -.69, 1.24], [51.92, .879, -.69, 1.24], [51.93, .952, .36, .68], [60, .952, .36, .68]];
const ramp = (T, b, i = 1) => { let k = 0; while (k < T.length - 2 && T[k + 1][0] <= b) k++; const [a, c] = [T[k], T[k + 1]]; return a[i] + (c[i] - a[i]) * clamp((b - a[0]) / (c[0] - a[0]), 0, 1); };

/** 舞台を作る。draw(拍, カメラ, つなぐか) で1コマ描く */
const EARS = [[1, .84, .80], [.73, .53, .43]].map(c => new THREE.Color(...c));   // 耳の色。最初の大写しでは、動画の耳は暗く赤い
window.makeStage = canvas => {
  const NEAR = .06, FAR = 900, gl = new THREE.WebGLRenderer({ canvas, antialias: false, powerPreference: 'high-performance' }), scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(32, 16 / 9, NEAR, FAR);
  gl.toneMapping = THREE.NoToneMapping; gl.shadowMap.enabled = true;
  // 曇り空の柔らかい影。radius が大きい光だけ、面の傾きに合わせて比べる深さを補正する。補正なしで広げると、斜めの面が自分の影で黒ずむ
  const PCF = 'vec2 radius = shadowRadius * texelSize;', chunk = THREE.ShaderChunk.shadowmap_pars_fragment, at = chunk.indexOf(PCF), end = chunk.indexOf(') * 0.2;', at) + 8;
  if (at > 0 && end > at) THREE.ShaderChunk.shadowmap_pars_fragment = chunk.slice(0, at) + PCF + `
    if (shadowRadius > 8.) {
      vec3 ax = dFdx(shadowCoord.xyz), ay = dFdy(shadowCoord.xyz); float det = ax.x * ay.y - ax.y * ay.x, phi = interleavedGradientNoise(gl_FragCoord.xy) * PI2; vec2 slope = abs(det) > 1e-14 ? vec2(ay.y * ax.z - ax.y * ay.z, ax.x * ay.z - ay.x * ax.z) / det : vec2(0.);
      shadow = 0.; for (int i = 0; i < 12; i++) { vec2 o = vogelDiskSample(i, 12, phi) * radius; shadow += texture(shadowMap, vec3(shadowCoord.xy + o, shadowCoord.z + clamp(dot(slope, o), -.006, .006))) / 12.; }
    } else {` + chunk.slice(at + PCF.length, end) + '}' + chunk.slice(end);
  // 環境光: 空＋床の照り返し＋カメラの上にある大きな柔らかい光（顔のつやになる）
  const env = new THREE.Scene(); env.add(dome('c = mix(vec3(.20, .22, .205), c * 1.1, smoothstep(-.06, .03, d.y)); c += vec3(2.6, 2.5, 2.5) * smoothstep(.90, .985, dot(d, normalize(vec3(-.22, .42, .88)))); c += vec3(1.1) * smoothstep(.93, .98, dot(d, normalize(vec3(.75, .45, .48))));'));
  scene.environment = new THREE.PMREMGenerator(gl).fromScene(env, .015, .1, 1000).texture; scene.environmentIntensity = .66; scene.fog = new THREE.FogExp2(new THREE.Color().setRGB(.58, .61, .65), .00045);
  const sky = dome('vec2 sp = d.xz / (max(d.y, 0.) + .16); float big = fbm(sp * vec2(1.7, 1.) + 2.), puff = fbm(sp * vec2(4.6, 2.6) + big * 1.5 + 7.), m = (big + .6 * puff) * mix(.25, 1., step(.9, uK.x)), high = smoothstep(.05, .30, d.y); c = c * vec3(1.035, 1.06, 1.135) * (1.02 + mix(.05, .20, high) * smoothstep(-.10, .40, m) - mix(.03, .10, high) * smoothstep(.05, -.45, m)); c *= mix(vec3(1.), vec3(.90, .97, 1.05), high * smoothstep(-.12, -.5, m));'); sky.renderOrder = -1; scene.add(sky); const town = makeTown(scene), cloth = Object.assign(document.createElement('canvas'), { width: 1408, height: 432 }), ink = cloth.getContext('2d'), kept = seed; ink.scale(32, 32);   // 横顔の大写しで後ろにぼけて見える街。1mを32画素で描く
const block = (x, y, w, h, c) => { ink.fillStyle = c; ink.fillRect(x, y, w, h); };
for (let i = 0; i < 1100; i++) { const v = (i / 1100) ** .75, z = .5 + 2.1 * v, x = rand(-1, 44), y = 13 * v, w = z * rand(.7, 2), h = z * rand(.45, 1);
  if (rand() < (v < .14 ? .62 : .22)) { ink.fillStyle = pick(['#4b565c', '#566067', '#434d50', '#5b5e5c']); ink.beginPath(); ink.ellipse(x, y + h * .6, w * .7, h * .8, 0, 0, 7); ink.fill(); continue; }
  block(x, y, w, h * 1.5, pick(['#aaa5aa', '#bdb8bb', '#8d888e', '#7b767e', '#a0978f', '#c6c2c4', '#6d6870'])); block(x - .08 * z, y, w + .16 * z, h * .38, pick(['#5a5560', '#4c4850', '#6a5a54', '#54606a', '#78685f'])); for (let k = 0; k < 3; k++) block(x + w * (.12 + .3 * k), y + h * .62, w * .16, h * .32, '#4a4750'); }
block(25.6, 8.2, 15, 5, '#958c81'); block(31.8, 7.5, 5, 1.5, '#c4bfba'); block(29.6, 7.6, 1.9, 1.5, '#3c3231'); block(37.2, 11.2, 3, 1.8, '#c2bfc2'); block(27.4, 11.9, 1.2, 1.2, '#aeb0b8'); seed = kept;
ink.globalCompositeOperation = 'destination-out'; const fade = ink.createLinearGradient(0, 0, 0, 1.1); fade.addColorStop(0, '#000'); fade.addColorStop(1, '#0000'); ink.fillStyle = fade; ink.fillRect(0, 0, 44, 1.1);
const haze = new THREE.Mesh(new THREE.PlaneGeometry(44, 13.5), new THREE.MeshBasicMaterial({ map: Object.assign(new THREE.CanvasTexture(cloth), { colorSpace: THREE.SRGBColorSpace }), transparent: true, depthWrite: false, fog: false })); haze.position.set(0, -5.85, -30); town.add(haze); const [near, roof] = makeRoof(scene);
  // 正面からの回り込む光。つやを作らない半球光を横に倒して使う
  const keys = [], fill = new THREE.HemisphereLight('#fff6f2', '#000'); fill.position.set(0, .12, 1); scene.add(fill);
  FACE.KEYS.forEach((dir, i) => {
    const l = keys[i] = new THREE.DirectionalLight('#fff4ea'), s = l.shadow; l.target.position.set(0, .9, -.6); l.position.copy(dir).multiplyScalar(9).add(l.target.position); l.castShadow = true;
    s.mapSize.set(2048, 2048); s.radius = 4; s.bias = -.0004; s.normalBias = .006; Object.assign(s.camera, { left: -3.6, right: 3.6, top: 2.6, bottom: -2.6, near: 2, far: 16 }); scene.add(l, l.target);
  });
  const crew = DANCE.CREW.map((_, i) => new Dancer(scene, i, FACE.KEYS[0])), hall = makeHall(gl);
  // 横顔のカットで手前を横切る人の、上着の外へ出したシャツのえり。大きくぼけるので、すぼまった筒で足りる
  const wing = new THREE.Mesh(new THREE.CylinderGeometry(.071, .104, .075, 24, 1, true).rotateX(.34), std('#d3a2a8', .8, { side: THREE.DoubleSide })); scene.add(wing); const [piping, piping3, piping4] = [1, 2, 3].map(i => crew[i].group.children.map(o => o.userData.tint).filter(c => c?.equals(new THREE.Color(BODY.LOOK[i].pipe))));

  const U = { tD: { value: null }, tC: { value: null }, tA: { value: null }, uClip: { value: new THREE.Vector2(NEAR, FAR) }, uRes: { value: new THREE.Vector2() }, uTan: { value: new THREE.Vector2() }, uLens: { value: new THREE.Vector3(3, 0, 1) }, uFront: { value: 0 }, uZoom: { value: 0 }, uNear: { value: new THREE.Vector4(.35, 52, 0, .85) }, uSeed: { value: 0 } }, raw = { ...U, tA: { value: null } }, across = { ...U, tM: { value: null } }, last = { ...U, tM: { value: null } };
  const passAO = quad(gl, AO, U), passSoft = quad(gl, SOFT, raw), passLens = quad(gl, LENS, U), passWide = quad(gl, WIDE, across), passFinish = quad(gl, FINISH, last); let main, ao, soft, lens, wide, aspect, rows;
  const develop = () => { passAO(ao); passSoft(soft); passLens(lens); passWide(wide); passFinish(null); };
  const fit = dpr => {
    const w = canvas.clientWidth || innerWidth, h = canvas.clientHeight || innerHeight, W = Math.round(w * dpr), H = Math.round(h * dpr), one = { type: THREE.UnsignedByteType, format: THREE.RedFormat, depthBuffer: false }; gl.setPixelRatio(1); gl.setSize(W, H, false); aspect = w / h; rows = H;
    for (const t of [main, ao, soft, lens, wide]) t?.dispose(); [lens, wide] = [0, 1].map(() => new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, depthBuffer: false })); across.tM.value = lens.texture; last.tM.value = wide.texture; main = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter, depthTexture: new THREE.DepthTexture(W, H, THREE.FloatType) }); ao = new THREE.WebGLRenderTarget(W, H, one); soft = new THREE.WebGLRenderTarget(W, H, one);
    U.tD.value = main.depthTexture; U.tC.value = main.texture; raw.tA.value = ao.texture; U.tA.value = soft.texture; U.uRes.value.set(W, H);
  };
  const V = new THREE.Vector3(), turn = (yaw, pitch) => new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(pitch * TAU / 360, yaw * TAU / 360, 0, 'YXZ')), shift = s => new THREE.Matrix4().makeTranslation(...cam.position.toArray().map(v => v * s));
  return {
    fit, gl, scene, crew, hall,
    /** view は [x, y, z, 左右の向き, 上下の向き, 16:9での縦の画角]。横が狭い画面では、16:9 の横幅が収まるように画角を広げる */
    draw(b, view, linked) {
      U.uZoom.value = linked ? 0 : .5 * Math.max(0, 1 - Math.abs(b - 36.01) / .05); const inHall = b >= HALL.FROM; if (inHall && !linked) view = hall.camera(b); const side = near.visible = !linked && b >= 27.84 && b < 31.83;
      crew[2].head.userData.U.uFar.value = b < 4.05 ? 0 : 1; for (const e of crew[2].ears) { e.material.color.set(FACE.FACES[2].skin).multiply(b < 4.05 ? EARS[1] : EARS[0]); if (side) e.material.color.b *= 1.16; }
      const occ = occluders.value, solo = !linked && b >= 8.04 && b < 11.51, star = b >= 8.04 && b < 9.67 ? 1 : b >= 9.67 && b < 11.51 ? 3 : 2; let o = 0, focus = 3;
      cam.position.set(view[0], view[1], view[2]); cam.rotation.set(view[4] * TAU / 360, view[3] * TAU / 360, 0, 'YXZ'); cam.aspect = aspect; cam.fov = Math.atan(Math.tan(view[5] * TAU / 720) * Math.max(1, 16 / 9 / aspect)) * 720 / TAU; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
      const tan = Math.tan(cam.fov * TAU / 720); U.uTan.value.set(tan * aspect, tan); U.uSeed.value = b * 97 % 61; U.uFront.value = 0;
      if (inHall) {
        hall.update(b, crew, tan, rows); U.uNear.value.set(.35, 52, .5 * rows / 1076, .85); U.uLens.value.set(linked ? 4 : hall.focus(b), 7 * rows / 720, 5 * rows / 720);
        gl.setRenderTarget(main); gl.render(hall.scene, cam); develop(); return;
      }
      const [zoom, yaw, pitch] = linked ? [1, 0, 0] : [1, 2, 3].map(i => ramp(SKYLINE, b, i)); town.matrix.copy(shift(1)).multiply(turn(view[3], view[4])).scale(V.set(zoom, zoom, 1)).multiply(turn(view[3] + yaw, view[4] + pitch).invert()).multiply(shift(-1)); town.matrixWorldNeedsUpdate = true;
      roof.visible = !side; haze.visible = side; near.position.y = ramp(RAIL, b); sky.material.uniforms.uK.value.set(...(side ? [.81, .79, .80] : linked || b >= 8.04 ? [1, 1, 1] : b < 4.05 ? [.9, .94, .93] : [1.24, 1.14, 1.12])); const first = !linked && b < 4.05; scene.fog.density = side ? .017 : first ? .011 : solo ? .0042 : .00045; scene.fog.color.setRGB(...(side ? [.166, .160, .178] : first ? [.050, .062, .060] : [.58, .61, .65]));   // 最初のカットの街は、動画では暗く沈んで見える
      crew.forEach((d, i) => {
        const on = d.group.visible = linked || i === 2 || !(solo && star === 3 && i === 4) && b >= DANCE.SHOTS[1][0][0] && (i || !side), p = DANCE.pose(b, i, linked), put = (a, c, r) => { occ[o++].set(a[0], on ? a[1] : -50, a[2], r); occ[o++].set(...c, r); };   // 動画の最初のカットに映るのはセンターだけ
        d.head.userData.U.uMess.value = d.head.userData.U.uHall.value = 0; d.update(p, DANCE.pose(Math.max(0, b - .15), i, linked), DANCE.face(b, i)); if (i === 3 && !solo) d.head.userData.U.uScalp.value.x = side ? .68 : .90; if (i === 2 && !linked && b < 4.05) d.tone([.84, .72, .63], [.72, .60, .52], .12, [.6, .85, .92], [.95, 1.15, 1.25]); else if (i === 2 && !linked && b < 8.04) d.tone(TAN[i], undefined, .16, [.7, 1.5, 1.5]); else if (near.visible) d.tone(i === 3 ? [1.1, .93, .86] : [.87, .74, .80], i === 3 ? [1.1, .92, .84] : [.95, .71, .66], i === 2 ? .40 : i === 3 ? .6 : 0, i === 2 ? [.24, 1.42, 1.11] : i === 1 ? [2, 2.6, 2.4] : undefined); else if (solo && i === star) d.tone([1, .95, .82], i === 1 ? [1.28, 1.20, 1.16] : [.42, .36, .30], undefined, i === 1 ? [.8, .8, 1.3] : [.8, 1.4, 1.7], i === 1 ? [.80, .90, 1.0] : [.72, .66, .80]); else if (solo) d.tone([1, .95, .82], [1, 1, 1.12]); else d.tone(i === 1 && b >= 35.75 && b < 51.93 ? [.95, .89, .87] : i === 2 && b >= 11.51 && b < 19.57 ? [.73, .62, .66] : i === 2 && b >= 35.75 && b < 51.93 ? [.82, .76, .82] : TAN[i], undefined, i === 2 ? .16 : 0, i === 2 ? [.5, .80, .78] : undefined);
        put(p.P, p.C, .15); put(p.HC, p.N, .1); put(p.E[0], p.W[0], .05); for (const j of [0, 1]) { put(p.J[j], p.K[j], .085); put(p.K[j], p.A[j], .062); put(add(p.A[j], qrot(p.qT[j], [0, -.045, -.04])), add(p.A[j], qrot(p.qT[j], [0, -.045, .15])), .042); }
        const z = -V.set(...p.HC).applyMatrix4(cam.matrixWorldInverse).z; d.detail(z > .1 ? .25 / (z * tan) * rows / 2 : 400); d.hair.material.uniforms.uPx.value = 1.1 * tan * 2 / rows; d.hair.material.uniforms.uLit.value = near.visible ? .4 : 1; d.hair.visible = true; if (d.hair2) d.hair2.visible = false; if (i === star) focus = z + .30; else if (side && Math.abs(z - .4) < .4) U.uFront.value = 1;
      });
      wing.visible = side; piping.forEach(c => c.set(solo ? '#a8713c' : side ? '#a04a1c' : BODY.LOOK[1].pipe)); piping3.forEach(c => c.set(b < 4.05 ? '#f2fbff' : '#93a6d4')); piping4.forEach(c => c.set(solo ? '#3b3839' : BODY.LOOK[3].pipe)); if (side) { const p = DANCE.pose(b, 1, false), at = add(p.N, qrot(p.qC, [0, .044, .016])); wing.position.set(...at); wing.quaternion.set(...p.qC); }
      for (const l of keys) l.shadow.radius = linked || !solo && !side && b >= 4.05 ? 13 : 4;
      const blur = (linked ? 4 : ramp(BLUR, b)) * rows / 720, k = linked ? 1 : ramp(LIGHT, b); keys[0].intensity = (2.3 - 1.5 * side) * k * (solo ? .5 : 1); keys[1].intensity = (1.8 + .5 * side) * k; fill.intensity = .55 * k; scene.environmentIntensity = .52 * k;
      if (side) { U.uNear.value.set(15 * rows / 720, 56, 2.4 * rows / 1076, .70); U.uLens.value.set(focus - .30, blur, 64 * rows / 720); } else { U.uNear.value.set(.35, 52, (solo ? star === 1 ? 2.1 : 1.6 : b < 4.05 ? 1 : 1.35) * rows / 1076, .85); U.uLens.value.set(Math.max(.3, focus), blur, Math.min(26 * rows / 720, blur * .5)); }
      gl.setRenderTarget(main); gl.render(scene, cam); develop();
    },
  };
};
})();
