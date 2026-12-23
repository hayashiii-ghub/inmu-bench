// 服・手・靴・髪。骨格から粗い格子を作って GPU へ渡し、なめらかな曲面・しわ・縫い目に仕上げる。
(function () {
'use strict';
const { CREW, math } = DANCE, { add, sub, mul, mad, dot, cross, len, unit, clamp, smooth, qrot, qinv, qlerp, qmul, qax } = math, TAU = Math.PI * 2, mix = (a, b, t) => typeof a === 'number' ? a + (b - a) * t : math.mix(a, b, t);
const COLS = 64, col = c => new THREE.Color(c);

// ───── 衣装（画面の左から5人） ─────
const LOOK = [
  { suit: '#08201d', sheen: '#143029', velvet: 1, lin: '#060a09', pipe: '#a9a898', shirt: '#08080a', gloss: .5, pants: '#050a0a', skin: '#a3786a', scale: 1.12, eye: -.019, leg: 0.93 },
  { suit: '#1d060c', sheen: '#3c1a22', velvet: 1, lin: '#0d0406', pipe: '#a8927a', shirt: '#a07c80', gloss: .50, pants: '#12060a', skin: '#ad7a6c', scale: 1.11, eye: -.034, leg: 0.92 },
  { suit: '#04265a', sheen: '#123f7c', shine: .30, velvet: 0, lin: '#04060b', pipe: '#dfe3ec', shirt: '#d5d4e0', nape: .006, gloss: .72, pants: '#03204c', skin: '#b18073', scale: 1.035, eye: -.021, leg: .86 },
  { suit: '#05060a', sheen: '#1d212a', velvet: 0, lin: '#040406', pipe: '#6d6861', shirt: '#480b18', gloss: .40, pants: '#040407', skin: '#ac7c66', scale: 1.145, eye: .002, leg: 0.93 },
  { suit: '#c0b8b0', sheen: '#d3ccc2', velvet: 0, lin: '#83775f', pipe: '#1a2026', shirt: '#021f30', gloss: .5, pants: '#c0b9b1', skin: '#a87c6d', scale: 1.145, eye: -.034, leg: 0.92 },
];
const SLEEVE = [[-.15, .008, .008], [-.13, .036, .034], [-.04, .052, .051], [.12, .057, .058], [.45, .053, .055], [.74, .051, .053], [.82, .050, .053], [.89, .049, .053], [.96, .0485, .053], [1.04, .048, .0525], [1.11, .047, .052], [1.18, .046, .051], [1.26, .045, .049], [1.6, .0425, .0445], [1.86, .0425, .044], [1.925, .0428, .0442], [1.93, .039, .040], [1.8, .036, .037]];
const LEG = [[-.16, .04, .05], [-.05, .092, .118], [.10, .101, .120], [.23, .100, .115], [.38, .096, .108], [.70, .084, .092], [.82, .079, .088], [.90, .0765, .0855], [.97, .075, .084], [1.04, .0735, .083], [1.11, .072, .0815], [1.18, .0705, .080], [1.26, .069, .0785], [1.55, .064, .072], [1.80, .060, .069], [1.905, .060, .070], [1.91, .056, .066], [1.8, .051, .060]];
const FINGERS = [[.03, .3, .044, .027, .022], [.0105, .08, .048, .031, .023], [-.0095, -.12, .045, .029, .023], [-.0285, -.32, .035, .022, .02]];   // [付け根の横位置, 開く角度, 3つの節の長さ]

const NOISE = /* glsl */`
float h1(vec2 p) { vec3 q = fract(vec3(p.xyx) * .1031); q += dot(q, q.yzx + 33.33); return fract((q.x + q.y) * q.z); }
float n2(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(h1(i), h1(i + vec2(1, 0)), f.x), mix(h1(i + vec2(0, 1)), h1(i + vec2(1, 1)), f.x), f.y) * 2. - 1.; }
`;
/** しわの高さ(m)。布が縮んだ向きに直角な、谷の鋭いひだが寄る。st は元の寸法からの [横の伸び, 縦の伸び, ずれ] */
const FOLDS = NOISE + /* glsl */`
uniform vec4 uW;   // ゆるい波, 縮みのひだ, ずれのひだ, 種
float valley(vec2 p) { float n = n2(p); return sqrt(n * n + .012) * 2. - .9; }
float folds(vec2 q, vec3 st) {
  vec2 w = q + .010 * vec2(n2(q * 21. + uW.w), n2(q * 19. + uW.w + 7.));
  float cu = smoothstep(.02, .42, -st.x), cv = smoothstep(.02, .42, -st.y) * (1. - .75 * smoothstep(.42, .70, -st.y)), sh = smoothstep(.05, .55, abs(st.z)), g = st.z < 0. ? -1. : 1.;
  return uW.x * (n2(q * vec2(13., 7.) + uW.w) + .5 * n2(w * vec2(31., 15.) + uW.w))
    + uW.y * (cv * valley(vec2(w.y * 34. + 1.2 * n2(q * 9.), w.x * 9. + uW.w)) + cu * valley(vec2(w.x * 34., w.y * 7. + uW.w)))
    + uW.z * sh * valley(vec2((w.x * g - w.y) * 24., (w.x * g + w.y) * 5. + uW.w));
}
`;
const SHEET = FOLDS + /* glsl */`
uniform highp sampler2D uGrid; uniform vec4 uAt;   // 先頭の行, 輪の数, 列の数, 閉じていれば1
attribute vec3 aP, aN, aR; attribute vec2 aQ;      // [列, 輪, 高さ] / 面に沿った法線 / 元の寸法 / 布の上の位置(m)
varying vec3 vU, vV, vW, vSt, vG; varying vec2 vQ; varying float vFlat, vCut;   // vCut は格子の4つ目の値。正の所を消すかは塗り側が決める
vec4 cr(float t) { return vec4(((-.5 * t + 1.) * t - .5) * t, (1.5 * t - 2.5) * t * t + 1., ((-1.5 * t + 2.) * t + .5) * t, (.5 * t - .5) * t * t); }
vec4 dr(float t) { return vec4((-1.5 * t + 2.) * t - .5, (4.5 * t - 5.) * t, (-4.5 * t + 4.) * t + .5, (1.5 * t - 1.) * t); }
vec4 cell(ivec2 c) { ivec2 n = ivec2(uAt.z, uAt.y); c.x = uAt.w > .5 ? (c.x + n.x) % n.x : uAt.w > 0. ? c.x + (c.x < 0 ? n.x : c.x > n.x ? -n.x : 0) : clamp(c.x, 0, n.x); return texelFetch(uGrid, ivec2(c.x, clamp(c.y, 0, n.y - 1) + int(uAt.x)), 0); }
void sheet(out vec3 P, out vec3 n) {
  vec2 i = floor(aP.xy), f = aP.xy - i; vec4 a = cr(f.x), b = cr(f.y), da = dr(f.x), db = dr(f.y); vec3 U = vec3(0.), V = vec3(0.); P = vec3(0.); vCut = 0.;
  for (int y = 0; y < 4; y++) for (int x = 0; x < 4; x++) { vec4 q = cell(ivec2(i) + ivec2(x - 1, y - 1)); P += q.xyz * a[x] * b[y]; U += q.xyz * da[x] * b[y]; V += q.xyz * a[x] * db[y]; vCut += q.w * a[x] * b[y]; }
  float lu = max(length(U), 1e-6), lv = max(length(V), 1e-6); U /= lu; V /= lv; vec3 N = cross(U, V); float l = length(N); N = l > 1e-4 ? N / l : vec3(0., 1., 0.);
  vSt = vec3(lu / aR.x - 1., lv / aR.y - 1., dot(U, V) - aR.z); vFlat = uAt.w > 0. ? smoothstep(0., .03, min(abs(aP.x), uAt.z - aP.x) * aR.x - (1. - uAt.w) * .02) : 1.; P += N * (aP.z + vFlat * folds(aQ, vSt));   // 筒の合わせ目は左右で模様が食い違うので、しわを消して閉じる
  vU = U; vV = V; vQ = aQ; vG = aP; n = normalize(U * aN.x + V * aN.y + N * aN.z);
}
`;

/** 大写しの2人の、上着のえり元の動き(mm)。輪7〜12の、4列ごとの [左右, 上下, 前後]。8.3秒と9.0秒の飾り線の画素から解いた */
const LAPEL = { 1: [[[12, 32, -19], [0, 9, -3], [-6, -1, 4], [-2, -2, 3], [0, -1, 1], [0, 1, 0], [0, 2, 0], [2, 0, -2], [7, -4, -3], [14, -10, -7], [22, -15, -12], [25, -1, -24], [17, 26, -30]], [[23, 57, -35], [0, 8, -2], [-10, -3, 8], [-2, -2, 5], [1, 1, 2], [-1, 4, 1], [0, 5, -1], [4, 1, -3], [12, -6, -6], [24, -16, -12], [38, -24, -21], [40, -26, -24], [24, 22, -34]], [[33, 62, -40], [4, -5, 3], [-8, -10, 11], [-1, -2, 5], [0, 6, 1], [-3, 11, 0], [-2, 10, -2], [4, 4, -4], [14, -6, -9], [28, -17, -15], [40, -24, -22], [36, -23, -20], [23, 18, -30]], [[45, 52, -41], [9, -16, 7], [2, -7, 6], [-1, 8, 1], [-6, 21, -1], [-7, 22, -1], [-4, 17, -2], [4, 8, -5], [14, -3, -9], [25, -12, -15], [33, -17, -19], [34, -12, -23], [24, 12, -26]], [[46, 44, -39], [24, 9, -11], [18, 18, -11], [4, 25, -7], [-12, 39, -4], [-12, 33, -2], [-7, 23, -3], [2, 13, -5], [11, 3, -9], [20, -5, -13], [24, -7, -16], [25, -4, -18], [22, 0, -18]], [[46, 42, -39], [43, 54, -40], [32, 53, -33], [12, 45, -19], [-9, 47, -8], [-15, 42, -3], [-10, 31, -3], [-1, 18, -5], [8, 9, -8], [13, 4, -11], [15, 3, -12], [16, 0, -12], [18, -11, -9]]],
  3: [[[-20, 27, -37], [-20, 6, -28], [-16, -14, -11], [-11, -13, -6], [-6, -7, -3], [-3, -3, -2], [-2, -1, -1], [-4, -2, -1], [-7, -6, -1], [-7, -9, -1], [-7, -3, -5], [-9, 22, -20], [-18, 40, -34]], [[-31, 12, -42], [-35, -26, -29], [-30, -28, -20], [-20, -22, -12], [-12, -13, -7], [-7, -5, -4], [-4, -1, -3], [-6, -2, -2], [-11, -8, -2], [-12, -14, -2], [-12, -11, -6], [-22, 4, -23], [-38, 44, -51]], [[-31, -6, -34], [-44, -46, -28], [-39, -39, -25], [-28, -29, -17], [-17, -17, -10], [-10, -7, -6], [-6, 0, -4], [-6, 2, -4], [-10, -4, -3], [-12, -14, -2], [-13, -24, -2], [-24, -21, -14], [-47, 32, -51]], [[-30, -20, -26], [-49, -46, -32], [-43, -44, -26], [-33, -33, -20], [-21, -20, -13], [-12, -8, -8], [-6, 2, -6], [-4, 8, -5], [-7, 7, -6], [-14, -7, -6], [-18, -30, -2], [-22, -44, -2], [-59, 18, -50]], [[-24, -28, -16], [-41, -41, -25], [-42, -43, -25], [-35, -35, -21], [-25, -22, -16], [-14, -8, -10], [-6, 5, -7], [-3, 15, -6], [-5, 20, -9], [-21, 9, -15], [-35, -9, -17], [-36, -26, -13], [-59, 19, -46]], [[-16, -32, -6], [-31, -36, -17], [-39, -39, -23], [-37, -35, -23], [-28, -24, -18], [-16, -9, -12], [-6, 7, -8], [-2, 20, -8], [-9, 28, -14], [-30, 29, -26], [-53, 34, -41], [-62, 34, -47], [-59, 29, -46]]] };
/** 同じ2人の、シャツのえりの折り山(m)。横→前。最後は全体の [横ずれ, 向き(rad)] */
const FOLD = { 1: [[.083, .1821, -.03], [.0642, .1458, .0115], [.0476, .1154, .0412], [.0413, .1017, .0731], [-.0071, -.115]], 3: [[.0679, .1487, -.0247], [.0622, .1309, .0197], [.0523, .115, .0515], [.0467, .1077, .0668], [-.0015, -.052]] };

/** 手を頭のうしろに組むと、肩の布が首へ寄り、上えりの先が下がる。4.2秒の飾り線の画素から解いた [前の端からの列, 輪, 横(m), 縦(m)] を、上着の輪7〜12へ広げた表 */
const TUG = Array.from({ length: 6 }, (_, m) => Array.from({ length: 25 }, (_, j) => [[2.77, 9.37, -.0035, 0], [1.55, 9.93, .0022, .0013], [4.43, 10.57, -.0004, -.0349], [5.92, 11.09, -.0043, -.0106], [5.78, 11.57, -.0043, .0416], [3.18, 8.08, -.0069, -.0004], [4.05, 7.92, -.0008, .0046], [5.32, 8.09, -.0124, -.0074], [7.04, 8.33, -.0212, .0024], [9, 11.3, -.0295, .0380]].reduce((a, [u, r, x, y]) => { const f = Math.exp(-(((j - u) / 1.7) ** 2) - (((m + 7 - r) / .75) ** 2)); return [a[0] + x * f, a[1] + y * f]; }, [0, 0])));

/** 踊り手ひとり分の格子。帯ごとに 輪×列 の点を持つ */
class Grid {
  constructor(defs) {
    this.s = {}; let row = 0;
    for (const [k, [rings, cols, sq = 2, open = false]] of Object.entries(defs)) { if (cols + open > COLS) throw new Error(`格子 ${k} の列 ${cols} が表の幅 ${COLS} を超えている`); this.s[k] = { row, rings, cols, e: 2 / sq, open }; row += rings; }
    this.a = new Float32Array(COLS * row * 4); this.tex = new THREE.DataTexture(this.a, COLS, row, THREE.RGBAFormat, THREE.FloatType);
  }
  put(k, i, j, p) { this.a.set(p, ((this.s[k].row + i) * COLS + j) * 4); }
  get(k, i, j) { const o = ((this.s[k].row + i) * COLS + j) * 4; return [this.a[o], this.a[o + 1], this.a[o + 2]]; }
  /** 中心 c、横の半軸 ax、前の半軸 az の輪。gap は前の開き、turn は列の始まる向き（角度） */
  ring(k, i, c, ax, az, gap = 0, turn = 0) {
    const { row, cols, e, open } = this.s[k], a = this.a; let o = (row + i) * COLS * 4;
    for (let j = 0; j < cols + (open ? 1 : 0); j++, o += 4) {
      const t = turn + gap + (TAU - 2 * gap) * j / cols, s = Math.sin(t), d = Math.cos(t), x = Math.sign(s) * Math.abs(s) ** e, z = Math.sign(d) * Math.abs(d) ** e;
      a[o] = c[0] + ax[0] * x + az[0] * z; a[o + 1] = c[1] + ax[1] * x + az[1] * z; a[o + 2] = c[2] + ax[2] * x + az[2] * z;
    }
  }
  /** a→b→c と曲がる手足。n は曲がる面の法線、prof は [位置(0=a 1=b 2=c), 横の半径, 曲がる側の半径]、R は関節の丸み */
  limb(k, a, b, c, n, prof, R, w = 1) {
    const u = sub(b, a), v = sub(c, b), l1 = len(u), l2 = len(v), d1 = mul(u, 1 / l1), d2 = mul(v, 1 / l2), sharp = Math.min(.42, .5 * (1 - dot(d1, d2)));
    prof.forEach(([t, rx, rz], i) => {
      let o, d, pad = 0;
      if (t <= 1 - R) { o = mad(a, d1, t * l1); d = d1; } else if (t >= 1 + R) { o = mad(b, d2, (t - 1) * l2); d = d2; }
      else { const m = (t - 1 + R) / (2 * R); o = add(add(mul(mad(b, d1, -R * l1), (1 - m) ** 2), mul(b, 2 * m * (1 - m))), mul(mad(b, d2, R * l2), m * m)); d = unit(mix(d1, d2, m)); pad = sharp * 4 * m * (1 - m) * rz; }
      const out = cross(n, d); this.ring(k, i, mad(o, out, pad * w), mul(n, rx * w), mul(out, (rz - pad * .8) * w));
      // 深く曲げると内側の輪どうしが突き抜けるので、関節の二等分面で止める
      if (sharp > .25 && t !== 1) { const q = unit(add(d1, d2)), g = t < 1 ? -1 : 1, m = .004 + .02 * Math.abs(t - 1); for (let j = this.s[k].cols; j--;) { const p = this.get(k, i, j), s = dot(sub(p, b), q) * g; if (s < m) this.put(k, i, j, mad(p, q, (m - s) * g)); } }
    });
  }
  /** 今の形を「元の寸法」として覚える */
  keep() {
    for (const [k, s] of Object.entries(this.s)) {
      s.per = []; s.arc = [0];
      for (let i = 0; i < s.rings; i++) { let l = 0, m = 0; for (let j = 0; j < s.cols; j++) { l += len(sub(this.get(k, i, s.open ? j + 1 : (j + 1) % s.cols), this.get(k, i, j))); if (i) m += len(sub(this.get(k, i, j), this.get(k, i - 1, j))); } s.per.push(l / s.cols); if (i) s.arc.push(s.arc[i - 1] + m / s.cols); }
    }
    this.rest = this.a.slice();
  }
  /** 元の形の上の点 (列 u, 輪 r)。[位置, 横の接線, 縦の接線] */
  at(k, u, r) {
    const { row, rings, cols, open } = this.s[k], i = Math.floor(u), j = Math.floor(r), f = u - i, g = r - j;
    const w = t => [((-.5 * t + 1) * t - .5) * t, (1.5 * t - 2.5) * t * t + 1, ((-1.5 * t + 2) * t + .5) * t, (.5 * t - .5) * t * t], d = t => [(-1.5 * t + 2) * t - .5, (4.5 * t - 5) * t, (-4.5 * t + 4) * t + .5, (1.5 * t - 1) * t];
    const a = w(f), b = w(g), da = d(f), db = d(g), P = [0, 0, 0], U = [0, 0, 0], V = [0, 0, 0];
    for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) {
      const m = i + x - 1, c = k === 'shirt' ? m + (m < 0 ? cols : m > cols ? -cols : 0) : open ? clamp(m, 0, cols) : ((i + x - 1) % cols + cols) % cols, o = ((row + clamp(j + y - 1, 0, rings - 1)) * COLS + c) * 4;
      for (let m = 0; m < 3; m++) { const q = this.rest[o + m]; P[m] += q * a[x] * b[y]; U[m] += q * da[x] * b[y]; V[m] += q * a[x] * db[y]; }
    }
    return [P, U, V];
  }
}

/** 格子に沿う部品。頂点は [列, 輪, 面からの高さ] で持ち、形は GPU が決める */
class Piece {
  constructor(grid, k) { this.g = grid; this.k = k; this.s = grid.s[k]; this.v = { aP: [], aN: [], aR: [], aQ: [] }; this.ix = []; this.trim = []; this.low = []; this.n = 0; }
  size(u, r) { const [, U, V] = this.g.at(this.k, u, r), a = len(U) || 1e-5, b = len(V) || 1e-5; return [a, b, dot(U, V) / (a * b)]; }
  vert(u, r, h, n) {
    const { per, arc, rings, cols } = this.s, i = clamp(Math.floor(r), 0, rings - 2), f = r - i, m = this.size(u, r);
    this.v.aP.push(u, r, h); this.v.aN.push(...n); this.v.aR.push(Math.max(m[0], 1e-4), Math.max(m[1], 1e-4), m[2]); this.v.aQ.push((u - cols / 2) * mix(per[i], per[i + 1], f), mix(arc[i], arc[i + 1], f)); return this.n++;
  }
  /** 胸の基準点から見た [横, 高さ](m) にある、前がわの面の上の点 */
  find([x, y]) {
    const p = (u, r) => this.g.at(this.k, u, r), last = this.s.rings - 1; let best = 9, u = 0, r = 0;
    for (let i = 0; i <= 13; i += .5) for (let j = 2; j <= last; j += .25) { const [q] = p(i, j), d = Math.hypot(q[0] - x, q[1] - 1.41 - y); if (d < best) { best = d; u = i; r = j; } }
    for (let i = 0; i < 8; i++) { const [q, U, V] = p(u, r), a = x - q[0], b = y + 1.41 - q[1], D = U[0] * V[1] - U[1] * V[0]; if (Math.abs(D) < 1e-7) break; u = clamp(u + clamp((a * V[1] - b * V[0]) / D, -.5, .5), 0, 13); r = clamp(r + clamp((U[0] * b - U[1] * a) / D, -.4, .4), 0, last); }
    return [u, r];
  }
  /** 帯全体 */
  all(nu, nr) { const { cols, rings } = this.s; return this.patch(nu, nr, (s, t) => [s * cols, t * (rings - 1), 0], true); }
  /** 0〜1 の2変数で書いた面 */
  patch(n, m, f, flat) {
    const at = this.n, P = this.v.aP;
    for (let j = 0; j <= m; j++) for (let i = 0; i <= n; i++) {
      const s = i / n, t = j / m, p = f(s, t); let N = [0, 0, 1];
      if (!flat) { const [a, b] = this.size(p[0], p[1]), e = .002, q = (x, y) => { const v = f(clamp(x, 0, 1), clamp(y, 0, 1)); return [v[0] * a, v[1] * b, v[2]]; }; N = cross(sub(q(s + e, t), q(s - e, t)), sub(q(s, t + e), q(s, t - e))); N = len(N) > 1e-12 ? unit(N) : [0, 0, 1]; if (N[2] < 0) N = mul(N, -1); }
      this.vert(p[0], p[1], p[2], N);
    }
    // 表は (列, 輪) の順で決まる。左右を裏返して作った面でも表がそろうよう、三角形ごとに並べる
    const w = n + 1; for (const [list, d] of [[this.ix, 1], [this.low, n % 2 || m % 2 ? 1 : 2]]) for (let j = 0; j < m; j += d) for (let i = 0; i < n; i += d) { const k = at + j * w + i; for (const [a, b, c] of [[k, k + d, k + d * w], [k + d, k + d * w + d, k + d * w]]) list.push(...((P[b * 3] - P[a * 3]) * (P[c * 3 + 1] - P[a * 3 + 1]) < (P[b * 3 + 1] - P[a * 3 + 1]) * (P[c * 3] - P[a * 3]) ? [a, c, b] : [a, b, c])); }
    return this;
  }
  /** 折れ線に沿う丸ひも。点は [列, 輪] か [列, 輪, 高さ] */
  cord(pts, rad, h, S = 7) {
    pts = pts.map(([u, r, z = h]) => [u, r, z]); const line = []; for (let i = 0; i < pts.length - 1; i++) { const [a, b] = [pts[i], pts[i + 1]], [mu, mv] = this.size((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), n = Math.max(1, Math.ceil(Math.hypot((b[0] - a[0]) * mu, (b[1] - a[1]) * mv) / .008)); for (let k = 0; k < n; k++) line.push(mix(a, b, k / n)); } line.push(pts.at(-1));
    const at = this.n;
    line.forEach((p, i) => {
      const [mu, mv] = this.size(p[0], p[1]), a = line[Math.max(0, i - 1)], b = line[Math.min(line.length - 1, i + 1)]; let d = [(b[0] - a[0]) * mu, (b[1] - a[1]) * mv]; const l = Math.hypot(...d) || 1; d = [d[0] / l, d[1] / l];
      for (let j = 0; j <= S; j++) { const t = j / S * TAU, x = Math.cos(t), z = Math.sin(t); this.vert(p[0] - d[1] * x * rad / mu, p[1] + d[0] * x * rad / mv, p[2] + z * rad, [-d[1] * x, d[0] * x, z]); if (i < line.length - 1 && j < S) { const k = at + i * (S + 1) + j; this.trim.push(k, k + 1, k + S + 1, k + 1, k + S + 2, k + S + 1); } }
    });
    return this;
  }
  /** 丸いボタン */
  disc(u, r, rad, h, tall = .003) {
    const [mu, mv] = this.size(u, r), at = this.n, prof = [[0, .55, 0, 1], [.55, .55, 0, 1], [.72, 1, -.6, .8], [.92, .9, .7, .7], [1, .4, 1, .1], [1, -.6, 1, 0]], S = 18;
    prof.forEach(([q, z, nx, nz], i) => { for (let j = 0; j <= S; j++) { const t = j / S * TAU, x = Math.cos(t), y = Math.sin(t); this.vert(u + x * q * rad / mu, r + y * q * rad / mv, h + z * tall, unit([x * nx, y * nx, nz])); if (i < prof.length - 1 && j < S) { const k = at + i * (S + 1) + j; this.trim.push(k, k + S + 1, k + 1, k + 1, k + S + 1, k + S + 2); } } });
    return this;
  }
  geometry() { const g = new THREE.BufferGeometry(); for (const [k, v] of Object.entries(this.v)) g.setAttribute(k, new THREE.Float32BufferAttribute(v, k === 'aQ' ? 2 : 3)); g.setAttribute('position', g.attributes.aP); return FACE.layered(g, this.ix, this.trim, this.low); }
}

// ───── 布と肌の質感 ─────
const DYE = /* glsl */`
varying vec3 vU, vV, vW, vSt, vG; varying vec2 vQ; varying float vFlat, vCut;
uniform vec3 uCol, uLin, uSheen; uniform float uPull; uniform vec4 uFab;   // 粗さ, 織り目の深さ, ビロードなら1, つやの強さ
vec3 cN; float cR, cAO = 1., cS = 1.;
float line(float d, float w) { d /= w; return exp(-d * d); }
vec3 dye() {
  vec3 U = normalize(vU), V = normalize(vV), n = normalize(vW), c = uCol; vec2 q = vQ; const float e = .0016; float px = length(fwidth(q));
  float h = folds(q, vSt) * vFlat, hx = (folds(q + vec2(e, 0.), vSt) * vFlat - h) / e, hy = (folds(q + vec2(0., e), vSt) * vFlat - h) / e;
  float amp = uW.x * 1.5 + uW.y * (smoothstep(.02, .42, -vSt.y) + smoothstep(.02, .42, -vSt.x)) + uW.z * smoothstep(.05, .55, abs(vSt.z));
  cAO = 1. - .42 * smoothstep(0., 1., -h / (amp + 1e-5) + .1) * smoothstep(0., .006, amp); cR = uFab.x; cS = uFab.w;
  float near = smoothstep(.0011, .00025, px), w = n2(q * vec2(1500., 1500.)), t = sin((q.x + q.y) * 5200.) * near;
  c *= 1. + .05 * n2(q * 60.) + .09 * w * near + .05 * t; hx += (w * .10 + t * .05) * uFab.y * near * 2.; hy += n2(q * 1500. + 40.) * .10 * uFab.y * near * 2.;
  float lining = 1.;
  PAINT
  n = normalize(n - U * hx - V * hy); if (!gl_FrontFacing) { n = -n; c = mix(c, uLin, lining); cR = .5; }
  cN = n; return c;
}
`;
const inject = (m, { vertex, fragment, uniforms, light = '', key }) => {
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, uniforms);
    s.vertexShader = vertex + (fragment ? s.vertexShader.replace('#include <beginnormal_vertex>', 'vec3 objectNormal, at; sheet(at, objectNormal);') : s.vertexShader).replace('#include <begin_vertex>', (fragment ? '' : 'vec3 objectNormal, at; sheet(at, objectNormal);') + 'vec3 transformed = at; vU = (viewMatrix * vec4(vU, 0.)).xyz; vV = (viewMatrix * vec4(vV, 0.)).xyz; vW = (viewMatrix * vec4(objectNormal, 0.)).xyz;');
    if (fragment) s.fragmentShader = s.fragmentShader.replace('void main() {', fragment + '\nvoid main() {').replace('#include <map_fragment>', 'diffuseColor.rgb = dye();').replace('#include <roughnessmap_fragment>', 'float roughnessFactor = cR;')
      .replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\nnormal = cN; nonPerturbedNormal = normal;')
      .replace('#include <aomap_fragment>', 'reflectedLight.indirectDiffuse *= cAO; reflectedLight.indirectSpecular *= cAO * cS; reflectedLight.directSpecular *= cS; reflectedLight.directDiffuse *= mix(1., cAO, .6);\n' + light);
  };
  m.customProgramCacheKey = () => key; return m;
};
const DEPTH = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, side: THREE.DoubleSide });
/** 格子の部品を1枚の布にする */
function cloth(group, piece, L, o) {
  const { g, s } = piece, u = { uGrid: { value: g.tex }, uAt: { value: new THREE.Vector4(s.row, s.rings, s.cols, s.open ? piece.k === 'shirt' ? .25 : 0 : 1) }, uW: { value: new THREE.Vector4(...(o.folds || [0, 0, 0]), o.seed || 1) }, uCol: { value: col(o.color) }, uLin: { value: col(o.lin || o.color) }, uSheen: { value: col(o.sheen || '#000') }, uPull: o.pull || { value: 0 }, uFab: { value: new THREE.Vector4(o.rough ?? .8, o.weave ?? 1, o.velvet || 0, o.spec ?? .5) } };
  const m = inject(new THREE.MeshStandardMaterial({ side: THREE.DoubleSide }), {
    vertex: SHEET, uniforms: u, key: 'cloth:' + (o.rim ? 'rim:' : '') + (o.fill || '') + (o.kind || ''), fragment: FOLDS + DYE.replace('PAINT', o.paint || ''),
    light: o.skin ? FACE.SKIN : `{ float f = 1. - abs(dot(normal, normalize(vViewPosition))); reflectedLight.indirectDiffuse += uSheen * cAO * mix(.05, .42, uFab.z) * f * f * f; reflectedLight.directDiffuse *= mix(1., .35 + .9 * f, uFab.z); reflectedLight.indirectDiffuse *= mix(1., .5 + .7 * f, uFab.z); ${o.fill ? `reflectedLight.directDiffuse += diffuseColor.rgb * ${o.fill.toFixed(3)} * smoothstep(-.1, 1., dot(normal, normalize((viewMatrix * vec4(.8, 0., .6, 0.)).xyz))) * cAO;` : ''} ${o.rim ? 'reflectedLight.directDiffuse += (diffuseColor.rgb * .8 + .10) * vec3(1., .82, .58) * .85 * f * f * f * f * smoothstep(-.35, .5, dot(normal, (viewMatrix * vec4(0., 1., 0., 0.)).xyz)) * cAO;' : ''} }`,
  });
  const o3 = new THREE.Mesh(piece.geometry(), m); o3.frustumCulled = false; o3.receiveShadow = true; o3.userData.fab = u.uFab.value; o3.userData.tint = u.uCol.value; o3.userData.k = piece.k; o3.userData.lin = u.uLin.value; FACE.layer(o3, group); group.add(o3);
  if (o.shadow !== false) { o3.castShadow = true; o3.customDepthMaterial = inject(DEPTH.clone(), { vertex: SHEET, uniforms: u, key: 'cloth-depth' }); }
  return o3;
}

// ───── 手。23本の丸い棒をなめらかにつないだ形 ─────
const HAND = /* glsl */`
uniform vec4 uB[46]; uniform vec3 uD[5]; uniform mat4 uH; uniform float uFlat;   // 面の向きを測る幅は uFlat。 棒の両端と太さ, 爪の向き, 手の座標へ直す行列
float sm(float a, float b, float k) { float h = max(k - abs(a - b), 0.) / k; return min(a, b) - h * h * k * .25; }
float cap(vec3 p, int i) { vec4 a = uB[2 * i], b = uB[2 * i + 1]; vec3 d = b.xyz - a.xyz; float t = clamp(dot(p - a.xyz, d) / dot(d, d), 0., 1.); return length(p - a.xyz - d * t) - mix(a.w, b.w, t); }
float hand(vec3 p) {
  float d = cap(p, 0); for (int i = 1; i < 8; i++) d = sm(d, cap(p, i), .013);
  for (int f = 0; f < 5; f++) { float a = cap(p, 8 + 3 * f), e = sm(a, sm(cap(p, 9 + 3 * f), cap(p, 10 + 3 * f), .004), .005); d = sm(sm(d, a, f == 4 ? .014 : .008), e, .0022); }
  return d;
}
vec3 grad(vec3 p, float e) { const vec2 k = vec2(1., -1.); return normalize(k.xyy * hand(p + k.xyy * e) + k.yyx * hand(p + k.yyx * e) + k.yxy * hand(p + k.yxy * e) + k.xxx * hand(p + k.xxx * e)); }
`;
const HANDPAINT = NOISE + HAND + /* glsl */`
uniform vec3 uCol, uHead; varying vec3 vP; vec3 cN; float cR, cAO, cS;
vec3 dye() {
  vec3 p = vP, n = grad(p, uFlat), q = (uH * vec4(p, 1.)).xyz, c = uCol; cAO = 0.; for (int i = 1; i <= 3; i++) { float h = .0022 * float(i * i); cAO += clamp(hand(p + n * h) / h, 0., 1.) / 3.; } cAO = mix(.25, 1., cAO); if (uFlat > .001) { cAO = mix(cAO, 1., .85); c *= mix(vec3(.50, .42, .36), vec3(1.42, 1.50, 1.52), smoothstep(-.75, .95, n.y)); }
  vec3 nl = mat3(uH) * n; float palm = smoothstep(-.2, .6, nl.z);
  c = mix(c, c * vec3(1.10, .98, .97), palm); c *= 1. + .07 * n2(q.xy * 60.) + .05 * n2(q.xz * 240.);
  cR = .5; cS = 1.; float tip = 0.;
  for (int f = 0; f < 5; f++) {
    vec4 a = uB[2 * (10 + 3 * f)], b = uB[2 * (10 + 3 * f) + 1], k = uB[2 * (9 + 3 * f)]; vec3 d = normalize(b.xyz - a.xyz), o = normalize(uD[f] - d * dot(uD[f], d)), s = cross(d, o), v = p - b.xyz;
    float x = dot(v, d), y = dot(v, s), z = dot(v, o), w = b.w; tip = max(tip, exp(-dot(v, v) / 1.6e-4));
    // 爪: 先の節の背がわ
    float e = max(abs(y) / (w * .74), abs(x + w * .10) / (w * 1.02)), nail = smoothstep(1.02, .94, pow(pow(abs(y) / (w * .74), 3.) + pow(abs(x + w * .1) / (w * 1.02), 3.), .333)) * step(w * .35, z), own = smoothstep(.0030, .0012, abs(cap(p, 10 + 3 * f))); nail *= own;
    c = mix(c, vec3(.60, .36, .31) * (1. + .3 * smoothstep(.55, .9, (x + w * .1) / (w * 1.02))), nail * .8); c *= 1. - .35 * exp(-pow((e - 1.) / .09, 2.)) * step(w * .3, z) * own; cR = mix(cR, .26, nail);
    // 関節のしわと赤み
    for (int j = 0; j < 2; j++) { vec4 m = j == 0 ? a : k; vec3 r = p - m.xyz; float u = dot(r, d), g = exp(-dot(r, r) / (m.w * m.w * 2.2)); c = mix(c, c * vec3(1.04, .86, .83), g * .5); n = normalize(n + d * exp(-u * u / 2.2e-6) * step(0., dot(r, o)) * g * .22 * sin(u * 2400.) * (1. - palm)); }
  }
  c = mix(c, c * vec3(1.08, .82, .80), tip * .6);
  n = normalize(n + .05 * vec3(n2(q.xy * 900.), n2(q.yz * 900.), n2(q.zx * 900.))); { float sh = smoothstep(.090, .190, length(p - uHead)); cAO *= mix(.35, 1., sh); c *= mix(vec3(.60, .46, .40), vec3(1.), sh); } cN = normalize((viewMatrix * vec4(n, 0.)).xyz); return c;
}
`;
const HANDGEO = (() => {
  const R = 9, S = 18, W = S + 1, v = [], ix = [], low = [];
  for (let c = 0; c < 23; c++) for (let i = 0; i <= R; i++) for (let j = 0; j <= S; j++) { v.push(c, i / R, j / S); if (i < R && j < S) for (const [list, d, e] of [[ix, 1, 1], [low, 3, 2]]) if (i % d + j % e === 0) { const k = (c * (R + 1) + i) * W + j; list.push(k, k + e, k + d * W, k + e, k + d * W + e, k + d * W); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); return FACE.layered(g, ix, [], low);
})();
const HANDVERT = HAND + /* glsl */`
varying vec3 vP;
vec3 skinAt(vec3 k) {
  int c = int(k.x + .5); vec4 a = uB[2 * c], b = uB[2 * c + 1]; vec3 d = normalize(b.xyz - a.xyz), x = normalize(abs(d.y) < .9 ? cross(d, vec3(0., 1., 0.)) : cross(d, vec3(1., 0., 0.))), y = cross(d, x);
  float t = k.y * 1.44 - .22, s = clamp(t, 0., 1.), o = (t - s) / .22, r = mix(a.w, b.w, s), w = sqrt(max(0., 1. - o * o)), f = k.z * 6.2831853;
  vec3 p = mix(a.xyz, b.xyz, s) + (x * cos(f) + y * sin(f)) * r * max(w, .02) + d * o * r;
  for (int i = 0; i < 3; i++) p -= grad(p, .0008) * hand(p); return p;
}
`;
class Hand {
  constructor(group, color) {
    this.tint = col(color); this.B = Array.from({ length: 46 }, () => new THREE.Vector4()); this.D = Array.from({ length: 5 }, () => new THREE.Vector3()); this.H = new THREE.Matrix4(); this.shade = new THREE.Vector3(); this.flat = { value: .0005 };
    const uniforms = { uB: { value: this.B }, uD: { value: this.D }, uH: { value: this.H }, uCol: { value: this.tint }, uHead: { value: this.shade }, uFlat: this.flat };
    const fix = (m, frag, key) => { m.onBeforeCompile = s => { Object.assign(s.uniforms, uniforms);
      s.vertexShader = HANDVERT + s.vertexShader.replace('#include <beginnormal_vertex>', 'vP = skinAt(position); vec3 objectNormal = grad(vP, .0005);').replace('#include <begin_vertex>', frag ? 'vec3 transformed = vP;' : 'vec3 transformed = skinAt(position); transformed -= grad(transformed, .001) * .0022;');
      if (frag) s.fragmentShader = s.fragmentShader.replace('void main() {', frag + '\nvoid main() {').replace('#include <map_fragment>', 'diffuseColor.rgb = dye();').replace('#include <roughnessmap_fragment>', 'float roughnessFactor = cR;').replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\nnormal = cN; nonPerturbedNormal = normal;').replace('#include <aomap_fragment>', 'reflectedLight.indirectDiffuse *= cAO; reflectedLight.indirectSpecular *= cAO * cAO; reflectedLight.directDiffuse *= mix(1., cAO, .6); reflectedLight.directSpecular *= cAO;\n' + FACE.SKIN);
    }; m.customProgramCacheKey = () => key; return m; };
    const o = new THREE.Mesh(HANDGEO, fix(new THREE.MeshStandardMaterial(), HANDPAINT, 'hand')); o.customDepthMaterial = fix(new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking }), null, 'hand-depth'); o.frustumCulled = false; o.castShadow = o.receiveShadow = true; FACE.layer(o, group); group.add(o);
  }
  update(W, E, h, k = .83) {
    const { F, T, N, curl, thumb, spread, bend = 0 } = h, at = (f, t, n = 0) => add(add(mad(W, F, f * k), mul(T, t * k)), mul(N, n * k)); let i = 0;
    const bar = (a, ra, b, rb) => { this.B[i++].set(...a, ra * k); this.B[i++].set(...b, rb * k); };
    const arm = unit(sub(E, W)), side = unit(mad(T, arm, -dot(T, arm))); for (const o of [.009, -.009]) bar(add(mad(W, arm, .085), mul(side, o)), .0205, at(.004, o * .9), .0186);
    FINGERS.forEach(([off], j) => bar(at(.012, off * .55), .0135, at(.086, off * .98, -.002), [.0118, .0122, .0114, .0104][j]));
    bar(at(.016, .017, .008), .0155, at(.046, .024, .010), .0145); bar(at(.014, -.02, .006), .0145, at(.062, -.027, .004), .0125);
    FINGERS.forEach(([off, fan, ...bones], j) => {
      const f = unit(mad(F, T, Math.sin(fan * spread))), R = [[.0107, .0099, .0092, .0082], [.0110, .0101, .0094, .0084], [.0104, .0096, .0088, .0079], [.0094, .0085, .0078, .0070]][j]; const curl = j ? h.curl : h.index ?? h.curl; let p = at(.090, off, -.001), a = curl * .06 + bend;
      bones.forEach((l, m) => { a += curl * [1.42, 1.75, 1.05][m]; const d = add(mul(f, Math.cos(a)), mul(N, Math.sin(a))), q = mad(p, d, (m === 2 ? l - .006 : l) * k); bar(p, R[m], q, R[m + 1]); p = q; if (m === 2) this.D[j].set(...sub(mul(f, Math.sin(a)), mul(N, Math.cos(a)))); });
    });
    const D = (f, a, n) => unit(add(add(mul(F, f), mul(T, a)), mul(N, n))), fold = curl * (1 - thumb), up = smooth(thumb, .35, 1);
    const d = [[D(.74, .6, .32), D(.75, .35, .6), D(.2, 1, .02)], [D(.9, .36, .28), D(.55, -.55, .65), D(.04, 1, -.12)], [D(.96, .22, .2), D(.2, -.95, .3), D(-.22, 1, -.26)]].map(([a, b, c]) => unit(mix(mix(a, b, fold), c, up)));
    let p = at(.014, .016, .005); [[.040, .0158, .0126], [.029, .0122, .0114], [.017, .0114, .0102]].forEach(([l, a, b], m) => { const q = mad(p, d[m], l * k); bar(p, a, q, b); p = q; });
    const back = unit(mix(mul(N, -1), mad(mul(F, -.75), N, -.35), up)); this.D[4].set(...unit(mad(back, d[2], -dot(back, d[2]))));
    this.H.set(...F, -dot(F, W), ...T, -dot(T, W), ...N, -dot(N, W), 0, 0, 0, 1);
  }
}

// ───── 靴 ─────
const SHOE = (() => {
  const rows = [[.224, .001, -.077, -.074], [.218, .016, -.087, -.062], [.195, .031, -.0892, -.048], [.155, .0425, -.0895, -.034], [.110, .0455, -.0895, -.016], [.065, .041, -.0875, .003], [.028, .0365, -.077, .027], [-.010, .0350, -.064, .045], [-.045, .0345, -.057, .052], [-.070, .031, -.055, .048], [-.086, .021, -.053, .030], [-.093, .001, -.030, -.026]];
  const S = 28, M = 5, v = [], ix = [], cr = (a, b, c, d, t) => .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3), N = (rows.length - 1) * M;
  for (let i = 0; i <= N; i++) { const k = Math.min(rows.length - 2, Math.floor(i / M)), t = i / M - k, r = rows[k].map((_, m) => cr(rows[Math.max(0, k - 1)][m], rows[k][m], rows[k + 1][m], rows[Math.min(rows.length - 1, k + 2)][m], t)), c = (r[2] + r[3]) / 2, h = Math.max(.002, (r[3] - r[2]) / 2);
    for (let j = 0; j <= S; j++) { const a = j / S * TAU, x = Math.sin(a), y = Math.cos(a), e = y < 0 ? .55 : .92; v.push(Math.sign(x) * Math.abs(x) ** .85 * r[1] * (1 - .16 * Math.max(0, y)), c + Math.sign(y) * Math.abs(y) ** e * h, r[0]); if (i < N && j < S) { const q = i * (S + 1) + j; ix.push(q, q + 1, q + S + 1, q + 1, q + S + 2, q + S + 1); } } }
  const up = new THREE.BufferGeometry(); up.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); up.setIndex(ix); up.computeVertexNormals();
  // 靴底とかかと
  const out = (z0, z1, g) => { const s = new THREE.Shape(), p = []; for (const [z, w] of rows) if (z >= z0 - .02 && z <= z1 + .02) p.push([Math.min(z1, Math.max(z0, z * 1.01)), w + g]); p.forEach(([z, w], i) => s[i ? 'lineTo' : 'moveTo'](w, z)); [...p].reverse().forEach(([z, w]) => s.lineTo(-w, z)); return s; };
  const slab = (z0, z1, g, y0, h) => { const e = new THREE.ExtrudeGeometry(out(z0, z1, g), { depth: h - .003, bevelSize: .0012, bevelThickness: .0015, bevelSegments: 2, curveSegments: 4 }); e.rotateX(Math.PI / 2); e.translate(0, y0 + h - .0015, 0); return e; };
  const shaft = new THREE.CylinderGeometry(.0355, .0358, .125, 28, 1, true); shaft.scale(1, 1, 1.28); shaft.translate(0, .034, -.024);
  return { up, shaft, slab, heel: slab(-.090, -.028, -.0035, -.0895, .036) };
})();

// ───── 髪 ─────
const el = (p, c, r) => { const x = p[0] - c[0], y = p[1] - c[1], z = p[2] - c[2], a = Math.hypot(x / r[0], y / r[1], z / r[2]), b = Math.hypot(x / r[0] ** 2, y / r[1] ** 2, z / r[2] ** 2); return a * (a - 1) / Math.max(b, 1e-4); };
const melt = (a, b, k) => { const h = Math.max(k - Math.abs(a - b), 0) / k; return Math.min(a, b) - h * h * k * .25; };
/** 頭皮の形。face.js の頭のうしろ・ひたい・顔の中ほどと同じ式 */
const scalp = p => { const d = melt(melt(el(p, [0, .037, -.0165], [.0765, .0755, .0825]), el(p, [0, .041, .0235], [.0665, .052, .0705]), .03), el(p, [0, -.031, .0265], [.0635, .06, .0625]), .035), t = clamp((-.025 - p[1]) / .041, 0, 1); return melt(d, melt(el(p, [0, -.004, -.036], [.064, .052, .056]), Math.hypot(p[0], p[1] + .025 + .041 * t, p[2] + .036) - mix(.050, .047, t), .015), .02); };
const slope = p => { const e = .001; return unit([scalp([p[0] + e, p[1], p[2]]) - scalp([p[0] - e, p[1], p[2]]), scalp([p[0], p[1] + e, p[2]]) - scalp([p[0], p[1] - e, p[2]]), scalp([p[0], p[1], p[2] + e]) - scalp([p[0], p[1], p[2] - e])]); };
const ANG = FACE.ANG;
const lineAt = ({ line: h, ang: A = ANG, skew = 0 }, a) => { a = Math.abs(a + skew * smooth(Math.abs(a), 64, 46)); let i = 0; while (i < 9 && A[i + 1] < a) i++; return mix(h[i], h[i + 1], (a - A[i]) / (A[i + 1] - A[i])); };
let seed = 11; const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647, bell = () => (rnd() + rnd() + rnd()) * 2 / 3 - 1;
/** つむじ c から外へ、頭皮に沿って流れる向き。turn は渦の角度 */
const flow = (p, n, turn = 0, c = [0, .11, -.045]) => { let d = sub(p, c); d = unit(mad(d, n, -dot(d, n))); return turn ? add(mul(d, Math.cos(turn)), mul(cross(n, d), Math.sin(turn))) : d; };
/** 毛先のそろった長めの髪。part で左右に分け、前は hem、えりあしは nape の高さまで頭の丸みに沿って落ちる */
const bob = (part, hem, nape, lift, wave, back = .3, fall = 0) => (p, n, a, y) => {
  const u = Math.abs(a), s = Math.sign(p[0] - part + .014 * bell()) || 1, f = smooth(n[1], .12, .50) * smooth(p[2], -.075, -.030), low = typeof hem === 'function' ? hem(u) : mix(hem, nape, smooth(u, 75, 130)), arc = .0755 * Math.asin(clamp((y - .035) / .0755, -1, 1)) + .035 - low;
  const v = lift * (.6 + .8 * rnd());
  return [Math.max(.02, arc) * (.80 + .26 * rnd()), add(add(mul(flow(p, n), 1 - .92 * f), mul(n, .12 + .10 * f)), [s * (2 - fall) * f, (.1 - fall) * f, -back * f]), q => 2 + 9 * smooth(Math.abs(q[0] - part), .006, .036) + 16 * smooth(Math.abs(q[0]), .030, .052) + 20 * (1 - f), wave, q => v * mix(1.15, .80, smooth(q[1], .02, .09)) * mix(.45, 1, smooth(q[1], -.115, -.045)), .60];
};
/** 髪型。style は根元ごとの [長さ, 向き, 重さ, うねり, 浮き] */
const HAIR = [
  { color: '#0a090a', n: 14000, k: 12, clump: .60, tufts: 420, wide: .00046, line: [.080, .068, .050, .026, .004, -.008, -.014, .008, -.030, -.060, -.080], style: bob(.004, -.084, -.124, .020, .0048, .05) },
  { color: '#22140f', n: 21000, k: 14, clump: .50, tufts: 620, wide: .00032, edge: .006, skew: 3, ang: [0, 10, 18, 30, 42, 50, 58, 68, 80, 120, 180], line: [.0715, .0710, .0660, .0525, .0425, .0320, .0170, .0030, -.0130, -.046, -.074],
    // 額で左右に分け、横は耳の上をうしろへ流す
    style: (p, n, a, y) => { const u = Math.abs(a), z = rnd() < .45, thick = .5 + .5 * rnd(), s = p[0] < -.026 + .012 * bell() ? -1 : 1, t = smooth(y, .01, .08), f = smooth(p[2], .015, .055) * t, e = smooth(u, 48, 80) * smooth(y, .095, .05), L = mix(mix(mix(.026, .056, t), s > 0 ? .066 : .046, f), .040, e);
      return [L * (.62 + .5 * rnd()) * (z ? 1.1 : 1), add(add(add(mul(flow(p, n, .2), (1 - f) * (1 - e)), mul(z ? [s * .8, -.15, .55] : [s * .85, .34, .42], f)), [0, -.75 * e, -.55 * e]), mul(n, mix(.30, .60, t) * (1 - .6 * e))), 8 + 7 * f, .0070, q => { const top = smooth(q[1], .055, .100), k = (q[0] + .010) / (q[0] > -.010 ? .064 : .050); return .004 + (mix(.0125 * t, .004 + .021 * Math.exp(-k * k), top) + .004) * thick; }, .40]; } },
  { color: '#0b090a', n: 20000, k: 8, clump: .56, tufts: 1000, taper: 1, floor: .80, rear: 1, wide: .00042, edge: .008, gloss: 2.4, skew: 9, ang: [0, 9, 21, 33, 40, 46, 54, 66, 73, 79, 180], line: [.0750, .0735, .0715, .0635, .0610, .0510, .0330, .0245, .0200, -.0220, -.080],
    // 横は刈り上げ、上は立ち、前髪は短くばらけて踊り手の右へ流れる
    style: (p, n, a, y) => { const t = smooth(y, .025, .085), bk = smooth(-p[2], .015, .075) * smooth(y, -.060, .015), u = Math.abs(a), f = smooth(u, 60, 46) * smooth(y - lineAt(HAIR[2], a), .024, .004), e = smooth(u, 45, 54) * smooth(u, 80, 68) * smooth(y, .085, .05), w = y > .098 && p[2] > -.02 && rnd() < .06 ? 1 : 0, r = 1 - .42 * smooth(Math.abs(p[0]), .018, .066), hang = f > .3 && rnd() < .25 + .55 * smooth(Math.sin(a * .41 + 1.3) + Math.sin(a * .23), -.2, .9), sd = smooth(u, 56, 78) * smooth(u, 150, 125) * smooth(Math.abs(p[0]), .020, .045), k = .4 + .6 * rnd(), stray = sd > 0 && rnd() < .14, jag = 1 + (.26 * Math.sin(a * .34 + 1.1) * Math.sin(a * .19 + .5) + .16 * Math.sin(a * .83)) * smooth(u, 42, 24);   // 前髪は束ごとに長さがちがう
      if (rnd() < .72 * smooth(Math.abs(a + 9), 32, 42) * smooth(Math.abs(a + 9), 72, 62) * smooth(y - lineAt(HAIR[2], a), .034, .006)) return [0];   // こめかみはまばらで、肌が透ける
      return [(mix(mix(mix(.010, .036, t), .025 * jag * (.7 + .5 * rnd()), f), .010, e) + .020 * bk) * (.7 + .15 * bk + (.5 - .3 * bk) * rnd()) * (hang ? .85 : 1), hang ? add(mul(n, .20), [bell() * .35 - .30, -.9, .20]) : add(add(flow(p, n, .10), mul(n, mix(.20, .60, t) * (1 - .4 * bk) + .35 * f + w * .7)), [bell() * mix(.10, .45, f) - .34 * f, .10 * f - .7 * e - .45 * bk, bell() * .08 - .25 * e]), mix(4, 5, t) + 2 * f, .0012 + .0030 * f, sd > 0 ? q => .0018 + (.0030 + mix(.0165 * t * r + .018 * bk, (.0125 + .0030 * smooth(q[1], .075, .100)) * smooth(q[1], -.035, .012), sd)) * k : hang ? .0012 + .0030 * k : .0018 + (.0030 + .0165 * t * r + .018 * bk) * k + .004 * f + w * .006, stray ? .30 : w ? .2 : .6 - .35 * f]; } },
  { color: '#2b2723', n: 0, k: 1, line: [.063, .062, .055, .040, .026, .010, -.008, -.020, -.026, -.056, -.070], stubble: 1, scalp: .90 },   // 丸刈り。毛は描かず、頭皮の濃さだけで見せる
  { color: '#0f0b0b', n: 15000, k: 8, clump: .60, tufts: 700, taper: 1, wide: .00044, edge: .0065, ang: [0, 12, 24, 36, 48, 60, 70, 78, 108, 130, 180], line: [.0711, .0703, .0682, .0640, .0490, .0150, -.0040, -.0170, -.028, -.058, -.072],
    style: (p, n, a, y) => { const t = smooth(n[1], .10, .85), f = smooth(Math.abs(a), 60, 30) * smooth(y - .070, .022, .002), r = 1 - .20 * smooth(Math.abs(p[0]), .012, .062); return [mix(mix(.009, .036, t), .026, f) * r * (.70 + .5 * rnd()), add(add(flow(p, n, -.35), mul(n, mix(.2, .5, t) + .45 * f)), [.35 * f + bell() * .22, .45 * f, 0]), mix(4, 5, t), .001, .0025 + (.004 + .0155 * mix(.45 * smooth(y, .005, .045), 1, t) * r) * (.5 + .5 * rnd()), .5]; } },
];
/** 食堂での髪。屋上とは整え方がちがう人の分 */
const HAIR2 = [
  { ...HAIR[0], color: '#12181d', n: 17000, clump: .55, tufts: 620, sweep: 1.6, wide: .00040, near: .2, rim: [.012, .016, .020], line: [.080, .072, .058, .036, .010, -.006, -.014, .000, -.030, -.060, -.080],
    // 前の毛束は分け目から顔の両わきへ落ちる
    style: (p, n, a, y) => { const [l, d, g, w, v, f] = bob(.012, u => u < 60 ? mix(.004, -.072, (u / 60) ** 1.2) : -.040 - .032 * smooth(u, 80, 60) - .080 * smooth(u, 98, 128), 0, .006, .0030, -.36, 1.10)(p, n, a, y), t = smooth(Math.abs(a), 100, 40); return [l, add(d, [0, 0, .15 * t]), g, w, v, f * .5]; } },
  { ...HAIR[1], skew: 0, ang: undefined, color: '#150d07', rim: [.62, .38, .16], sweep: 4, n: 15000, k: 9, clump: .72, tufts: 420, line: [.068, .051, .014, -.005, -.018, -.026, -.030, -.031, -.034, -.060, -.072],
    style: (p, n, a, y) => { const u = Math.abs(a), t = smooth(n[1], .05, .85), s = p[0] < .026 + .01 * bell() ? -1 : 1, f = smooth(u, 84, 48) * smooth(y - .058, .040, .008); return [mix(mix(.013, .042, t), .044, f) * (.75 + .4 * rnd()), add(add(mul(flow(p, n, .25), 1 - f), mul(n, mix(.22, .5, t) + .35 * f)), [s * .95 * f + bell() * .10, .75 * f - .5 * (1 - t), -.35 * f]), mix(5, 6, t) - 2 * f, .002, .003 + (.004 + .015 * t) * (.4 + .6 * rnd()), .5]; } },
  { ...HAIR[2], gloss: 1, skew: 0, edge: .005, ang: undefined, floor: .22, color: '#252622', n: 13000, k: 6, clump: .50, line: [.069, .061, .034, -.002, -.030, -.044, -.048, -.046, -.038, -.060, -.074],
    style: (p, n, a, y) => { const t = smooth(n[1], .05, .9), f = smooth(Math.abs(a), 60, 30) * smooth(y - .050, .026, .002), r = 1 - .36 * smooth(Math.abs(p[0]), .026, .068); return [mix(.009, .024 * r, t) * (.75 + .45 * rnd()), add(add(flow(p, n, .15), mul(n, .55)), [bell() * .25, -.15 * f, .25 * f]), 6, .001, .003 + (.003 + .014 * t * r) * (.5 + .5 * rnd()), .5]; } },
  { ...HAIR[3], color: '#26251f', scalp: 1, line: [.071, .069, .054, .026, .002, -.012, -.018, -.022, -.026, -.056, -.070] },
  { ...HAIR[4], ang: undefined, clump: .72, tufts: 260, line: [.067, .068, .060, .014, .000, -.015, -.026, -.028, -.030, -.058, -.072],
    // 横は刈り上げ。前髪は束になって前へとがり、器のふちの下からはみ出す。器の中は短い
    style: (p, n, a, y) => { const f = smooth(Math.abs(a), 58, 40) * smooth(y, .052, .064) * smooth(p[2], .005, .035); return [mix(.008, .040, f) * (.65 + .6 * rnd()), add(add(flow(p, n, .1), mul(n, .5 + .6 * f)), [bell() * .30 * f, .28 * f, .55 * f]), 4 - 2 * f, .0012, .002 + (.003 + .016 * f) * (.3 + .7 * rnd()), .5 - .4 * f]; } },
];
/** 横顔の大写しだけで使うセンターの髪。厚みは動画4コマの輪かく、生えぎわは534コマの画素から読んだ。もみあげからこめかみは短く刈ってあり、上へ向かって長くなる */
const HAIR3 = { ...HAIR[2], gloss: 1, skew: 0, n: 30000, k: 10, clump: .50, tufts: 1100, taper: 0, wide: .00034, edge: .0055, scalp: .92, rim: [.012, .013, .017], ang: [0, 26, 33, 38, 47, 51, 56, 66, 96, 122, 180], line: [.0730, .0680, .0560, .0330, .0215, .0080, -.0120, -.0105, .0040, -.049, -.071],
  style: (p, n, a, y) => {
    const u = Math.abs(a), rim = (y - lineAt(HAIR3, a)) / Math.hypot(1, (lineAt(HAIR3, u + 2) - lineAt(HAIR3, Math.max(0, u - 2))) / .0054), edge = smooth(y - lineAt(HAIR3, a), 0, .026), side = smooth(u, 28, 42) * smooth(u, 118, 98), fade = side * Math.max(smooth(y, .070, .022), 1 - edge), bk = smooth(u, 96, 128), f = smooth(u, 40, 26) * smooth(y, .096, .080), low = bk * smooth(y, -.010, -.050), r = rnd(), far = f > .5 && a > 7, hang = f > .5 && rnd() < .3, thin = Math.max(.78 * side * smooth(u, 66, 58) * smooth(rim, .022, .003), .62 * bk * smooth(rim, .024, .002));
    if (u > 63 && u < 100 && rim < .014 || rnd() < Math.max(.62 * smooth(u, 22, 30) * smooth(u, 52, 45) * smooth(rim, .013, .001), fade > .6 ? mix(.80, .45, smooth(u, 56, 66)) : 0, smooth(u, 40, 26) * (1 - edge) * .6, thin)) return [0];   // 刈り上げと前の生えぎわは、まばらで肌が透ける
    const L = mix(mix(mix(mix(.040, .019, side), .036, bk), .0060, fade), .012, low) * mix(1, .60, f) * (.60 + .65 * rnd()), cap = Math.max(0, rim) * .80 + .004 + .056 * (1 - Math.max(smooth(u, 17, 27) * smooth(u, 66, 54), bk));
    const thick = mix(mix(mix(.0165, .0095, side), .0235, bk), .0110, f) * (1 - .8 * fade);
    const down = [bell() * .10, -1, -.18], d = add(add(flow(p, n, .08), mul(n, .35 * (1 - side) + .10)), [bell() * .12, 0, 0]);
    return [Math.min(L, cap), add(mul(d, 1 - Math.max(fade, low)), add(mul(down, Math.max(fade, low) + .25 * side), mul(far ? add(mul(n, .10), [bell() * .2 - .25, -1.1, .18]) : add(mul(n, .28), [bell() * .35 - .10, hang ? -.85 : -.28, .42]), f))), mix(mix(5, 8, side), 16, f), .0014, q => thick * (.10 + .90 * Math.sqrt(r)) * mix(.10, 1, u > 96 ? smooth(q[1], -.092, .015) : smooth(q[1], .022, .078)), .45 * (1 - f), mix(1, .24, Math.max(fade, bk * smooth(rim, .024, .003)))];
  } };
/** 大写しの2人の髪。生えぎわは、動画の画素を頭の表面へ戻して取った。2人目は毛先が波打ち、前髪は額にかからず踊り手の右へ流れる */
const SOLO = {
  1: { ...HAIR[1], skew: 0, color: '#291812', n: 26000, k: 14, clump: .78, tufts: 430, wide: .00030, edge: .0045, gloss: 1.6, ang: [0, 15, 22, 27, 38, 47, 54, 61, 78, 112, 180], line: [.0700, .0668, .0600, .0480, .0385, .0160, -.0120, -.0270, .0060, -.045, -.074],
    style: (p, n, a, y) => { const u = Math.abs(a), t = smooth(y, .01, .08), f = smooth(p[2], .015, .055) * t * smooth(u, 40, 24), e = smooth(u, 18, 38) * smooth(y, .098, .055), g = smooth(u, 44, 52) * smooth(u, 76, 68) * smooth(y, .036, .010), L = mix(mix(mix(.036, .058, t), .046, Math.max(f, e * .6)), .020, g); return [L * (.62 + .5 * rnd()), add(add(add(mul(flow(p, n, .2), (1 - f) * (1 - e)), mul([-.75, .30, .40], f)), mul([0, mix(-.45, -.95, g), mix(-.80, -.25, g)], e)), mul(n, mix(.34, .80, t) * (1 - .55 * e))), 8 + 5 * f, .060, mix(.005 + (.006 + .018 * t) * rnd() + .005 * f, .0085, g), .35]; } },
  3: { ...HAIR[3], scalp: .60, ang: [0, 8, 33, 40, 46, 52, 58, 65, 80, 115, 180], line: [.0615, .0665, .0680, .0645, .0490, .0250, .0170, .0130, .0160, -.052, -.070] },
};
const HAIRMAT = (H, key, U) => new THREE.ShaderMaterial({
  side: THREE.DoubleSide, uniforms: { uCol: { value: col(H.color) }, uGloss: { value: H.gloss || 1 }, uKey: { value: key }, uPx: { value: .001 }, uWide: { value: 1 }, uLit: { value: 1 }, uRim: { value: new THREE.Vector3(...(H.rim || [.055, .038, .018])) }, ...U },
  vertexShader: (U ? '#define WORN\n' + FACE.HEAD + 'float collar(vec3 p) { float t = clamp((-.030 - p.y) / .042, 0., 1.4); return (length(vec2(p.x, p.z + mix(.010, .0225, t)) / vec2(mix(.061, .0686, t), mix(.0455, .068, t))) - 1.) * .055; }\n' : '') + /* glsl */`
attribute vec3 aT, aN; attribute vec4 aS; varying vec3 vGlow; uniform float uPx, uWide, uGloss; varying vec3 vT, vN, vV; varying vec2 vS;
void main() {
  vec3 at = position;
#ifdef WORN
  for (int i = 0; i < 2; i++) at += aN * (aS.w * mix(1., .52, smoothstep(.050, .108, at.y)) * mix(1., .84, smoothstep(.045, .005, at.y) * smoothstep(-.010, -.045, at.z)) * mix(1., 1.42, smoothstep(-.014, -.046, at.y)) * smoothstep(-.079, -.047, at.y) - min(head(at), at.y < -.012 ? collar(at) : 1.));   // 毛を生やす計算の頭は、横顔の大写しの顔よりこめかみで約10mm内側にある。今の顔から同じ高さまで押し出す
  float fr = smoothstep(.030, .078, at.z) * smoothstep(.104, .080, at.y); vGlow = vec3(.0075, .0085, .0115) + fr * vec3(.018, .010, .009) + smoothstep(.072, .046, at.y) * (1. - fr) * vec3(.013, .0095, .0085);   // 髪を透ける光。前とこめかみは茶色く見える
#else
  vGlow = step(1.5, uGloss) * (vec3(.0080, .0090, .0120) * smoothstep(.050, .105, at.y) + smoothstep(.045, .080, at.z) * smoothstep(.100, .080, at.y) * vec3(.010, .006, .005) + exp(-dot(at.xy - vec2(-.056, .100), at.xy - vec2(-.056, .100)) / .0008) * smoothstep(-.03, .02, at.z) * vec3(.046, .032, .034));
#endif
  vec4 v = modelViewMatrix * vec4(at, 1.); mat3 m = mat3(modelViewMatrix); vT = normalize(m * aT); vN = normalize(m * aN); vV = normalize(-v.xyz); vS = aS.yz;
  vec3 s = cross(vT, vV); s /= max(length(s), 1e-4); v.xyz += s * aS.x * max(uWide * length(m[0]), uPx * -v.z * .5 / max(abs(aS.x), 1e-6) * step(.0001, abs(aS.x))); gl_Position = projectionMatrix * v;
}`,
  fragmentShader: /* glsl */`
uniform vec3 uCol, uKey, uRim; uniform float uLit, uGloss; varying vec3 vGlow; varying vec3 vT, vN, vV; varying vec2 vS;
void main() {
  vec3 T = normalize(vT), N = normalize(vN), V = normalize(vV), L = normalize((viewMatrix * vec4(uKey, 0.)).xyz), up = normalize((viewMatrix * vec4(0., 1., 0., 0.)).xyz);
  float root = mix(.28, 1., smoothstep(0., .55, vS.x)), tl = dot(T, L), tv = dot(T, V), wrap = clamp((dot(N, L) + .35) / 1.35, 0., 1.), sky = .5 + .5 * dot(N, up);
  float d = sqrt(max(0., 1. - tl * tl)) * wrap, a = tl * tv; float s1 = max(0., sqrt(max(0., 1. - tl * tl)) * sqrt(max(0., 1. - tv * tv)) - a), sh = .06 * (vS.y - .5);
  float hi = pow(clamp(s1 + sh, 0., 1.), 42.) * .015 + pow(clamp(s1 - .03 + sh, 0., 1.), 9.) * .010 * (.4 + 1.2 * vS.y); float gl = mix(1., uGloss, smoothstep(.55, .92, sky)); hi *= gl;
  vec3 c = uCol * (.6 + .8 * vS.y); gl_FragColor = vec4((c * (1.5 * d + .75 * sky) + (vec3(1., .95, .92) * hi * wrap + mix(uCol, vec3(.45, .5, .56), .5) * .006 * gl * sky * sqrt(max(0., 1. - pow(dot(T, up), 2.)))) ) * root * uLit, 1.); float rim = 1. - abs(dot(N, V)); gl_FragColor.rgb += (1. - uLit) * (.35 * uCol + uRim) * rim * rim * rim * smoothstep(-.1, .7, dot(N, up)) * root * (.5 + vS.y) + vGlow * root * (.12 + 2.6 * vS.y * vS.y * vS.y);
}`,
});
function makeHair(H, key, U) {
  const pos = [], tan = [], nor = [], str = [], ix = [], roots = [], G = Math.PI * (3 - Math.sqrt(5));
  const grow = (p, n) => {
    const a = Math.atan2(p[0], p[2]) * 360 / TAU, [L, d0, grav, wave, lift, flat = 0, thin = 1] = H.style(p, n, a, p[1]), ds = L / H.k, pull = typeof grav === 'function' ? grav : () => grav, puff = typeof lift === 'function' ? q => lift(q) * Math.min(1, s1 * 6) : () => lift * Math.min(1, s1 * 2.2), ph = rnd() * 9, out = [p]; if (!L) return null; out.thin = thin; let d = unit(d0), q = p, s1 = 0;
    for (let i = 1; i <= H.k; i++) {
      const s = s1 = i / H.k; d = unit(add(d, [wave * 60 * Math.sin(ph + s * 7) * ds * 8, -pull(q) * ds, wave * 60 * Math.cos(ph * 1.7 + s * 6) * ds * 8 - (H.sweep || 0) * ds])); q = mad(q, d, ds);
      const c = scalp(q), m = .0012 + puff(q) * (H.taper ? mix(H.floor ?? .22, 1, Math.max(smooth(q[1], .035, .095), (H.rear || 0) * smooth(-q[2], .02, .07))) : 1); if (c < m || flat) q = mad(q, slope(q), (m - c) * (c < m ? 1 : flat * smooth(q[1], -.080, -.045))); out.push(q);
    }
    return out;
  };
  const root = i => { const y = 1 - 2 * (i + .5) / (H.n * 1.75), r = Math.sqrt(1 - y * y), J = 1.6 / Math.sqrt(H.n), d = unit([Math.cos(i * G) * r + bell() * J, y + bell() * J, Math.sin(i * G) * r + bell() * J]), o = [0, .035, 0]; let t = .12; for (let k = 0; k < 8; k++) t -= scalp(mad(o, d, t)); return mad(o, d, t); };
  const ok = p => p[1] > lineAt(H, Math.atan2(p[0], p[2]) * 360 / TAU) + bell() * (H.edge || .0035);
  const all = Array.from({ length: Math.floor(H.n * 1.75) }, (_, i) => i).sort(() => rnd() - .5);
  const lead = []; for (const i of all) { if (lead.length >= H.tufts) break; const p = root(i); const w = ok(p) && grow(p, slope(p)); if (w) lead.push([p, w, rnd()]); }
  let n = 0;
  for (const i of all) {
    const p = root(i); if (!ok(p)) continue; const N = slope(p); let path = grow(p, N), tone = rnd(); if (!path) continue; const wide = H.wide * path.thin;
    if (H.clump) { const cl = H.clump * (H.taper ? mix(.35, 1, smooth(p[1], .045, .095)) : 1); let b = lead[0], m = 9; for (const l of lead) { const x = l[0][0] - p[0], y = l[0][1] - p[1], z = l[0][2] - p[2], q = x * x + y * y + z * z; if (q < m) { m = q; b = l; } } tone = tone * .4 + b[2] * .6; path = path.map((q, k) => { const s = k / H.k; return mix(q, add(b[1][k], mul(sub(p, b[0]), 1 - .85 * s)), cl * smooth(s, 0, .8)); }); }
    const r = tone, at = n;
    path.forEach((q, k) => {
      const s = k / H.k, t = unit(sub(path[Math.min(k + 1, H.k)], path[Math.max(k - 1, 0)])), c = scalp(q), nn = c < (H.near || .03) ? slope(q) : N, w = wide * (1 - .92 * s ** 2.4);
      for (const g of [-1, 1]) { pos.push(...q); tan.push(...t); nor.push(...nn); str.push(g * w, s, r, c); n++; }
      if (k < H.k) ix.push(at + 2 * k, at + 2 * k + 1, at + 2 * k + 2, at + 2 * k + 1, at + 2 * k + 3, at + 2 * k + 2);
    });
  }
  const g = new THREE.BufferGeometry(); for (const [k, v, d] of [['position', pos, 3], ['aT', tan, 3], ['aN', nor, 3], ['aS', str, 4]]) g.setAttribute(k, new THREE.Float32BufferAttribute(v, d)); g.setIndex(ix);
  const o = new THREE.Mesh(g, HAIRMAT(H, key, U)); o.frustumCulled = false; o.userData.count = ix.length; return o;
}

/** 耳。輪かくの中を縁・溝・くぼみの高さで彫る */
const bump = (x, w) => Math.exp(-((x / w) ** 2)), off = (P, x, y) => Math.min(...P.slice(1).map(([c, d], i) => { const [a, b] = P[i], t = clamp(((x - a) * (c - a) + (y - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2), 0, 1); return Math.hypot(x - a - (c - a) * t, y - b - (d - b) * t); }));
/** 輪かく rim(角度) の中を R×S に割り、高さ H と明るさ shade で彫る。表と裏の2枚 */
const earMesh = (R, S, rim, H, shade) => {
  const v = [], tone = [], ix = [];
  for (const f of [1, -1]) { const at = v.length / 3; for (let i = 0; i <= R; i++) for (let j = 0; j <= S; j++) { const r = i / R, t = j / S * TAU, [X, Y] = rim(t), x = X * r, y = Y * r, h = H(r, t, x, y); v.push(f > 0 ? h + .004 : h * .45 + .004 - .0042 * Math.sqrt(Math.max(0, 1 - r * r)) - .0004, y, x); const k0 = f > 0 ? shade(r, t, x, y) : .7; tone.push(...(k0.length ? k0 : [k0, k0 * k0, k0 * k0])); if (i < R && j < S) { const k = at + i * (S + 1) + j, q = [k, k + S + 1, k + 1, k + 1, k + S + 1, k + S + 2]; ix.push(...(f > 0 ? q.reverse() : q)); } } }
  const o = new THREE.BufferGeometry(); o.setAttribute('color', new THREE.Float32BufferAttribute(tone, 3)); o.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); o.setIndex(ix); o.computeVertexNormals(); return o;
};
const EAR = (() => {
  const g = bump;
  const rim = t => { const c = Math.cos(t), s = Math.sin(t); return [c * (c > 0 ? .0135 : .019) * (1 - .22 * Math.max(0, -s)) - .002 * s, s * (s > 0 ? .031 : .033)]; };   // x=前後（−が後ろ）, y=上下
  const Y1 = [[.0030, -.0175], [-.0050, -.0130], [-.0092, -.0040], [-.0085, .0070], [-.0045, .0185]], Y2 = [[-.0085, .0070], [.0010, .0118], [.0085, .0118]], root = [[.0125, .0035], [.0020, .0005]];   // 内側のY字の山と、くぼみを上下に分ける山
  const hole = (x, y) => Math.exp(-(Math.hypot((x - .0035) / .0088, (y + .0015) / .0118) ** 4)), lip = (r, t) => g(r - .79, .065) * smooth(-Math.cos(t), -.55, .15) * (1 - smooth(-Math.sin(t), .5, .85));
  const H = (r, t, x, y) => { const back = smooth(-Math.cos(t), -.75, .1), up = Math.sin(t), lobe = smooth(-up, .62, .92);
    return .0048 * g(r - .92, .065) * Math.max(back, smooth(up, .3, .8)) * (1 - lobe) - .0030 * lip(r, t) + .0048 * Math.max(g(off(Y1, x, y), .0031), .8 * g(off(Y2, x, y), .0026)) - .0125 * hole(x, y) + .0024 * g(off(root, x, y), .0022) + .0062 * g(Math.hypot(x - .0120, y + .0065), .0044) + .0036 * g(Math.hypot(x - .0045, y + .0168), .0036) + .003 * lobe * g(r - .75, .3) + .006 * (r * r) * back; };
  return earMesh(30, 88, rim, H, (r, t, x, y) => 1 - .66 * hole(x, y) * (1 - g(Math.hypot(x - .0120, y + .0065), .0044)) - .34 * lip(r, t));
})();
/** 横顔の大写しだけで使う耳。みぞと山の位置 [前後, 上下] は、動画の耳の画素を耳の面へ移して読んだ。前のふちはほおの面に沿って沈み、継ぎ目を見せない */
const EAR3 = (() => {
  const g = bump, rim = t => { const c = Math.cos(t), s = Math.sin(t); return [c * (c > 0 ? .0205 : .019) * (1 - (c > 0 ? .12 : .20) * Math.max(0, -s)) - .002 * s, s * (s > 0 ? .030 : .033)]; };
  const Y1 = [[-.0045, -.0125], [-.0081, -.0084], [-.0097, -.0021], [-.0089, .0054], [-.0054, .0114], [-.0017, .0170]], Y2 = [[-.0050, .0100], [.0030, .0100]], shell = [[.0015, .0015], [-.0045, -.0040]];   // 山
  const front = [[.0012, .0254], [.0042, .0212], [.0061, .0158], [.0066, .0090], [.0042, .0037]], fold = [[-.0033, .0075], [.0040, .0062]], hole = [[.0079, -.0002], [.0050, -.0052], [.0050, -.0108], [.0055, -.0163]], root = [[.0148, -.0166], [.0096, -.0320]];   // みぞ
  const back = t => smooth(-Math.cos(t), -.75, .1), lobe = t => smooth(-Math.sin(t), .62, .92), lip = (r, t) => g(r - .66, .14) * smooth(-Math.cos(t), -.35, .25) * (1 - smooth(-Math.sin(t), .45, .85)), bowl = (x, y) => Math.exp(-(Math.hypot((x - .0005) / .0085, (y + .0055) / .0100) ** 4)), deep = y => mix(.0012, .0018, smooth(-y, .006, .015));
  const T = [[0, 0, 0.15, 0.164, 0.088], [0, 1, 0.19, 0.137, 0.112], [0, 2, -0.635, -0.635, -0.575], [0, 3, -0.206, -0.095, -0.054], [0, 4, -0.051, -0.221, -0.297], [1, 0, 0.12, 0.133, 0.114], [1, 1, -0.756, -0.932, -0.916], [1, 2, 0.007, 0.22, 0.288], [1, 3, -0.974, -0.85, -1.01], [2, 0, -0.556, -0.793, -0.883], [2, 1, 0.122, 0.218, 0.29], [2, 2, -0.068, -0.154, -0.149], [3, 0, 0.284, 0.354, 0.391], [3, 1, 0.231, 0.324, 0.18], [4, 0, 0.081, 0.163, 0.339]];   // 明るさのむら。動画の5コマで、耳の面の位置ごとに測った比を、横と縦の4次式にした
  return earMesh(46, 128, rim, (r, t, x, y) => { const F = .84 * x - .0011, up = Math.sin(t);
    return .5 * (F + Math.sqrt(F * F + 9e-6)) - .0110 * smooth(r, .80, 1) * smooth(Math.cos(t), -.12, .36) + .0030 * g(r - .95, .10) * Math.max(back(t), smooth(up, .3, .8)) * (1 - lobe(t)) - .0020 * lip(r, t) + .0024 * Math.max(g(off(Y1, x, y), .0036), .5 * g(off(Y2, x, y), .0030)) + .0014 * g(off(shell, x, y), .0034) - .0020 * g(off(front, x, y), .0014) - .0006 * g(off(fold, x, y), .0014) - .0036 * bowl(x, y) - .0044 * g(off(hole, x, y), deep(y)) + .0012 * g(Math.hypot(x - .0120, y + .0095), .0050) + .003 * lobe(t) * g(r - .75, .3) + .006 * r * r * back(t); },
    (r, t, x, y) => { const k = (1 - .80 * g(off(hole, x, y), deep(y))) * (1 - .42 * g(off(front, x, y), .0013)) * (1 - .10 * g(off(fold, x, y), .0014)) * (1 - .22 * lip(r, t)) * (1 - .10 * bowl(x, y)) * (1 - .26 * g(off(root, x, y), .0018)); return [1, 2, 2].map((p, c) => k ** p * Math.exp(T.reduce((v, row) => v + row[c + 2] * (x / .02) ** row[0] * (y / .03) ** row[1], 0))); });
})();

const fitEar = (e, s, A) => { const k = A.ear || 1, [x, y] = A.earTurn || [-.28, -.46]; e.position.set(s * (A.earX || .0738), -.0150 - (A.earY || 0), -.0130 + (A.earZ || 0)); e.scale.set(s * k, .98 * k, (A.earW || 1.18) * k); e.rotation.set(x, s * y, s * -.06, 'YXZ'); };
const ears = i => [1, -1].map(s => { const e = new THREE.Mesh(EAR, FACE.earMat(i)); fitEar(e, s, FACE.FACES[i]); e.castShadow = e.receiveShadow = true; e.material.side = THREE.DoubleSide; return e; });

const place = (o, p, q) => { o.position.set(...p); if (q) o.quaternion.set(...q); };
/** 横顔の大写しだけで着る、腕を下ろした上着。えりと飾り線は、動画8コマの画素から解いた位置(cm、胸の基準点から [横, 高さ, 前])。本人の右。左は反転する */
const BUST = (() => {
  // 輪 [高さ, 前後, 横の半幅, 奥行きの半分, うしろを高くする傾き, 前の開き(角度)]
  const RING = [[-.30, 0, .188, .140, 0, .10], [-.24, 0, .190, .144, 0, .12], [-.17, 0, .197, .148, 0, .14], [-.10, 0, .206, .149, 0, .16], [-.05, 0, .213, .145, .02, .18], [-.01, 0, .218, .139, .05, .20], [.025, 0, .219, .132, .10, .24], [.054, -.002, .212, .120, .18, .30], [.077, -.005, .191, .111, .23, .38], [.096, -.008, .160, .104, .28, .50], [.110, -.010, .124, .097, .31, .66], [.127, -.012, .098, .090, .32, .85], [.140, -.012, .083, .084, .32, 1.05]];
  const roll = [[-1.4, -30, 14.6], [-1.6, -17, 15.4], [-2.0, -9, 15.4], [-2.4, -4, 14.8], [-3.0, -.5, 13.7], [-3.6, 2.2, 12.6], [-3.8, 4.6, 10.8], [-4.2, 7, 9.1], [-4.9, 9.2, 7], [-5.8, 11.3, 4.7]], top = [[-5.8, 11.3, 4.7], [-7, 13.1, 2.6], [-7.9, 14.7, 1], [-7.8, 15.2, -.4], [-6.6, 15.6, -2.2], [-5, 15.9, -4.4], [-2.8, 16, -6.3], [0, 16.1, -7]];
  // 面が通る点と、その上に重なる布の厚み(cm)
  const mark = [[-10.9, 14.6, .5, .5], [-10.0, 12.0, 1.5, .5], [-9.1, 9.5, 2.3, .6], [-7.1, 8.8, 4.8, .6], [-8.2, 7.7, 4.5, .6], [-6.5, 4.7, 8.1, .6], [-5.6, 2.2, 11.2, .6], [-4.7, -.4, 13.9, .5], [-8.2, 6.1, 6.9, .1], [-10.6, 5.6, 9.9, .1], [-13.3, 7.2, 9.3, .1]];
  const along = (P, t, m) => { let i = 0; while (i < P.length - 2 && m(P[i + 1]) < t) i++; const a = m(P[i]), b = m(P[i + 1]); return mix(P[i], P[i + 1], clamp((t - a) / (b - a), 0, 1)); };
  // 左右で、肩の形と、えりの折り山の寄り方がちがう。dy・da は輪ごとの高さと横幅の差(cm)、pw は角の丸み。動画の輪かくから解いた
  const half = (wide, shift, lift, sink, dy, da, pw) => {
    const line = roll.map(([x, y, z]) => [x + shift * smooth(y, 14, 3), y, z - sink * smooth(y, 12, 5)]), rim = [line.at(-1), ...top.slice(1)], run = [0]; rim.forEach((p, i) => i && run.push(run[i - 1] + len(sub(p, rim[i - 1]))));
    const S = RING.map(([y, z, a, d, tilt, g], i) => Array.from({ length: 25 }, (_, j) => { const t = j / 24, f = g + (Math.PI - g) * t * (.5 + .5 * t), c = Math.cos(f), Z = Math.sign(c) * Math.abs(c) ** .8 * (c < 0 ? mix(1, .72, smooth(i, 2, 7)) : 1); return [-(a + (da[i] || 0) / 100 + wide * smooth(i, 11, 8)) * Math.sin(f) ** pw, y + (dy[i - 8] || 0) / 100 + lift * smooth(i, 4, 8) - tilt * d * Z, z + d * Z].map(v => v * 100); }));
    // 前の端は折り山、上の端は首まわりの線に合わせ、内がわへなだらかに消す
    const side = S.map((r, i) => sub(i > 11 ? rim[0] : along(line, [-30, -24, -17, -10, -5, -1.4, 1.6, 4, 6, 7.7, 9.2, 10.3][i], p => p[1]), r[0])), up = S[12].map((p, j) => sub(along(rim.map((q, i) => [...q, run[i]]), run.at(-1) * (j / 24) ** .85, q => q[3]).slice(0, 3), p));
    S.forEach((r, i) => r.forEach((p, j) => { const v = [0, 0, 0, 0, 0, 0, 0, 0, .02, .06, .18, .5, 1][i], u = 1 - smooth(j, 0, 9); r[j] = add(add(p, mul(sub(side[i], mul(up[0], v)), u)), mul(up[j], v)); }));
    const near = p => { let b = [9e9]; S.forEach((r, i) => r.forEach((q, j) => { const d = len(sub(p, q)); if (d < b[0]) b = [d, i, j]; })); return b; };
    for (let k = 0; k < 6; k++) { const D = mark.map(([x, y, z, h]) => { const [, i, j] = near([x, y, z]), i0 = clamp(i, 1, 11), j0 = clamp(j, 1, 23), n = unit(cross(sub(S[i0 + 1][j0], S[i0 - 1][j0]), sub(S[i0][j0 + 1], S[i0][j0 - 1]))), o = n[2] < 0 ? mul(n, -1) : n, e = sub(sub([x, y, z], mul(o, h)), S[i][j]); return [S[i][j], mul(o, dot(e, o))]; });
      S.forEach((r, i) => i < 12 && r.forEach((p, j) => { let w = .2, d = [0, 0, 0]; for (const [q, e] of D) { const g = Math.exp(-(len(sub(p, q)) ** 2) / 14); w += g; d = mad(d, e, g); } r[j] = mad(p, d, smooth(j, 0, 2.5) / w); })); }
    return S.map(r => r.map(p => mul(p, .01)));
  }, L = half(.010, 1.5, .005, 1.2, [1.5, .34, -.55, -2.1], [0, 0, 0, -1.7, -3.9, -5.6, -5.6, -4.3, -3.8, -.9, -1.3], .98), R = half(-.008, 0, 0, 0, [.43, -.26, -.86], [0, 0, 0, -.1, -.3, -.5, -.5, -.7, -.8], .8);
  return R.map((r, i) => [...L[i].map(([x, y, z]) => [-x, y, z]), ...r.slice(0, -1).reverse()]);
})();
/** 寸法を測るための、まっすぐ立った姿勢 */
const STAND = (() => { const I = [0, 0, 0, 1], C = [0, 1.41, 0], S = [[.19, 1.431, 0], [-.19, 1.431, 0]], o = { P: [0, .937, 0], qP: I, C, qC: I, S, E: [], W: [], An: [], J: [], K: [], A: [], Ln: [], N: [0, 1.455, -.012], qH: I, HC: [0, 1.655, .012] };
  [1, -1].forEach((g, j) => { o.E.push(add(S[j], [g * .06, -.283, -.01])); o.W.push(add(o.E[j], [g * .03, -.267, .02])); o.An.push([1, 0, 0]); o.J.push([g * .095, .937, 0]); o.K.push([g * .1, .5, .01]); o.A.push([g * .105, .09, 0]); o.Ln.push([-1, 0, 0]); }); return o; })();

/** 点をなめらかに結ぶ線の上の、s(0〜1) の所 */
const thread = (P, s) => { const t = s * (P.length - 1), k = Math.min(P.length - 2, Math.floor(t)), f = t - k, q = i => P[clamp(i, 0, P.length - 1)]; return [0, 1, 2].map(m => { const a = q(k - 1)[m], b = q(k)[m], c = q(k + 1)[m], d = q(k + 2)[m]; return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3); }); };
/** 横顔の大写しのシャツ(cm)。線は動画6コマの画素から解いた */
const SHIRT = [
  // 手前: えり、前立て
  [[[0, 18.2, -6.6], [-2.6, 18.1, -6], [-4.7, 17.9, -4.2], [-6.3, 17.6, -1.9], [-7.5, 17.2, 0], [-7.3, 16.6, 0.7], [-7, 16.1, 1], [-6.3, 15.3, 1.7], [-5.6, 14.6, 2.5], [-4.6, 13.5, 3.4], [-3.6, 12.6, 4.6], [-2.8, 11.7, 5.9], [-2.2, 10.8, 7.3]], [[0, 14.8, -6.8], [-2.9, 14.7, -6.2], [-5.3, 14.6, -4.4], [-7, 14.4, -1.8], [-8, 14, -0.1], [-8.2, 13.5, 0.5], [-8.6, 13.2, 1.5], [-8.2, 12.3, 2.1], [-7.5, 11.1, 2.9], [-6.6, 9.8, 3.9], [-5.5, 8.5, 5.1], [-5, 6.8, 7], [-4.4, 5.2, 8.7]], 0.5, 0.2],
  [[[-3.4, 11, 6.8], [-1.2, 10.1, 7.3], [-0.1, 9, 6.7], [0.1, 7.9, 6.3], [0, 6.2, 6.5], [-0.4, 5.5, 7.3], [-0.5, 4.9, 8.2], [0, 3.6, 9.1], [0.4, 1.6, 10], [0.6, -1, 10.8], [0.6, -5, 11.8]], [[-5.4, 9.8, 3.2], [-5.2, 9.1, 4], [-5.2, 8.4, 4.8], [-5.3, 7.7, 5.8], [-5.3, 6.7, 6.6], [-5.2, 5.8, 7.5], [-5, 5, 8.2], [-4.9, 3.5, 9.5], [-4.8, 1.7, 11], [-4.5, -1, 12.2], [-4, -5, 13.2]], 1, 0.15],
  // 奥: えりのかげになる首の肌、その縁からえりの折り山と前立ての外の縁まで張った1枚（上は内がわのかげの色）、折れて外へ出る羽根、かげになる身ごろ
  [[[4.6, 14.2, -1], [4.4, 13.2, -.4], [4.2, 12.4, .2], [3.8, 11.2, 1.3], [3.7, 10.8, 1.7], [3.4, 10.1, 2.3], [3.2, 9.4, 2.8], [2.9, 8.5, 3.4], [2.6, 7.7, 3.9], [2.4, 7.1, 4.3], [2.2, 6.4, 4.9], [1.8, 5, 5.9], [1.3, 3.6, 7.2], [1, 2.4, 8.2], [.1, -1, 10], [-.4, -5, 11]], [[6.3, 14.2, .6], [6, 13.2, 1.2], [5.7, 12.4, 1.7], [5.15, 11.2, 2.4], [4.95, 10.8, 2.7], [4.7, 10.1, 3], [4.4, 9.4, 3.3], [4, 8.5, 3.8], [3.7, 7.7, 4.3], [3.45, 7.1, 4.7], [3.2, 6.4, 5.2], [2.75, 5, 6.2], [2, 3.6, 7.4], [1.4, 2.4, 8.2], [.4, -1, 9.8], [0, -5, 10.8]], 0, .04, [.150, .046, .033]],
  [[[6.3, 14.2, .6], [6, 13.2, 1.2], [5.7, 12.4, 1.7], [5.15, 11.2, 2.4], [4.95, 10.8, 2.7], [4.7, 10.1, 3], [4.4, 9.4, 3.3], [4, 8.5, 3.8], [3.7, 7.7, 4.3], [3.45, 7.1, 4.7], [3.2, 6.4, 5.2], [2.75, 5, 6.2], [2, 3.6, 7.4], [1.4, 2.4, 8.3], [.2, -1, 10], [-.4, -5, 11]], [[5.6, 14.6, 2.5], [4.7, 13.4, 4.2], [3.9, 12.4, 5.9], [3.9, 11.1, 6.7], [4.2, 10.7, 6.6], [3.8, 10, 6.6], [3.3, 9.3, 6.7], [3, 8.5, 7.2], [3.1, 7.7, 8.1], [3.4, 7.2, 8.1], [3.7, 6.4, 8.2], [3.7, 4.9, 8.7], [3.4, 3.5, 9.4], [2.9, 2, 10.2], [2, -.6, 11], [1.3, -5, 12]], 0, .1, [.46, .36, .33], [.55, .515, .575]],
  [[[5.6, 14.6, 2.5], [4.7, 13.4, 4.2], [3.9, 12.4, 5.9], [3.9, 11.1, 6.7], [4.2, 10.7, 6.6], [3.8, 10, 6.6], [3.3, 9.3, 6.7], [3, 8.5, 7.2], [3.1, 7.7, 8.1]], [[8, 13.4, 0], [7, 12.2, 2.2], [6.1, 11.2, 4.2], [5.6, 10.4, 5.3], [5.5, 9.9, 5.6], [5.2, 9.3, 5.9], [4.7, 8.8, 6.2], [4.1, 8.2, 6.9], [3.4, 7.6, 7.9]], .25, .12],
  [[[3.3, 7.4, 7], [2.8, 5, 7.3], [2.2, 2.5, 8], [1.6, -.5, 9.2], [1, -5, 10.4]], [[6.2, 7.6, 4], [5.7, 4.3, 7.1], [5.3, 2.3, 9], [4.6, -.5, 10.6], [3.8, -5, 11.8]], .3, .1, [.44, .41, .47]],
];
/** 横顔の大写しの上えり: 外の縁から折り山までを張った面。列は奥から首のうしろを回って手前の切れ込みまで */
const NAPE = (() => {
  const K = [[-9.1, 9.5, 2.3], [-9.6, 10.7, 1.9], [-10.1, 12, 1.5], [-10.6, 13.4, 1], [-10.7, 14.4, .1], [-9.8, 14.5, -1.8], [-7.6, 14.4, -5], [-4.4, 14.3, -7.8], [0, 14.3, -9], [4.4, 14.3, -7.8], [7.6, 14.4, -5], [9.8, 14.5, -1.8], [10.7, 14.4, .1]], J = [[-5.8, 11.3, 4.7], [-6.4, 12.3, 3.7], [-7, 13.3, 2.7], [-7.7, 14.6, 1.5], [-8, 15.7, .1], [-7.2, 16.3, -1.9], [-5.4, 16.7, -4.3], [-3, 16.8, -6.4], [0, 16.9, -7.3], [3, 16.8, -6.4], [5.4, 16.7, -4.3], [7.2, 16.3, -1.9], [8, 15.7, .1]];
  return [[-9.1, 9.5, 2.3], [-8.1, 9.1, 3.6], [-7.1, 8.8, 4.8], [-6.4, 10, 4.8], [-5.8, 11.3, 4.7]].map((f, i) => Array.from({ length: 33 }, (_, m) => {
    const j = 32 - m, s = j / 32, t = i / 4, k = thread(K, s), q = thread(J, s), d = sub(thread(K, Math.min(1, s + .02)), thread(K, Math.max(0, s - .02))), n = unit(cross(sub(q, k), d)), o = dot(n, [k[0], 4, k[2] + 1]) < 0 ? -1 : 1;
    return mul(mad(add(mix(k, q, t), mul(sub(f, mix(K[0], J[0], t)), 1 - smooth(j, 0, 6))), n, o * .35 * Math.sin(Math.PI * t) * smooth(j, 0, 5)), .01);
  }));
})();
// 上えりの下になる身ごろは、えりの内がわへ沈める
{ const S = NAPE.slice(0, 5).flatMap((r, i) => r.map((p, j) => { const n = unit(cross(sub(r[Math.min(32, j + 1)], r[Math.max(0, j - 1)]), sub(NAPE[Math.min(4, i + 1)][j], NAPE[Math.max(0, i - 1)][j]))); return [p, dot(n, [p[0], 0, p[2]]) < 0 ? mul(n, -1) : n]; }));
  for (const r of BUST.slice(9)) for (let j = 12; j < 44; j++) for (let k = 0; k < 2; k++) { let b = 9, q; for (const c of S) { const d = len(sub(r[j], c[0])); if (d < b) { b = d; q = c; } } const d = dot(sub(r[j], q[0]), q[1]); if (b < .03 && d > -.006) r[j] = mad(r[j], q[1], -.006 - d); } }
/** 奥の肩を far 度うしろへ折り、手前の肩を up(cm) 上げる。v は胸の座標 */
const tuck = (v, [far, up]) => {
  const [x, y, z] = mul(v, 100), h = clamp(y, -4, 20), x0 = (h < 7.6 ? 4.8 + .42 * (h + .4) : Math.max(5.2, 8.2 - .5 * (h - 7.6))) - 4.8 * (far / 84) ** 2 * clamp((h + 5) / 10, 0, 1), t = clamp((h + .4) / 15, 0, .75), z0 = 13.9 - 24 * t + 10.6 * t * t;
  if (far && x > x0) { const a = far * Math.PI / 180 * smooth(x, x0, x0 + (h < 8.5 ? 3 : 1)), c = Math.cos(a), s = Math.sin(a); return [x0 + (x - x0) * c + (z - z0) * s, y, z0 - (x - x0) * s + (z - z0) * c].map(k => k / 100); }
  return up && x < -9 ? [(x < -14 ? -14 + (x + 14) * (1 - .1 * up) : x) / 100, v[1] + up / 400 * smooth(-x, 9, 19) * smooth(y, -8, 6), v[2]] : v;
};

window.Dancer = class {
  constructor(scene, i, key) {
    const L = this.look = { ...LOOK[i], neck: col(LOOK[i].skin).multiply(new THREE.Color(.92, .86, .76)).multiplyScalar(i === 1 ? .6 : 1) }, g = this.group = new THREE.Group(); this.me = CREW[i]; scene.add(g);
    const G = this.g = new Grid({ jacket: [13, 48, 2.5, true], sl: [18, 20], sr: [18, 20], hip: [8, 32, 2.4], ll: [LEG.length, 20], lr: [LEG.length, 20], shirt: [10, 40, 2.5, true], skin: [9, 28], cl: [5, 16], cr: [5, 16], ...(i === 2 && { bust: [13, 48, 2.5, true], nape: [5, 32, 2, true] }) });
    this.shape(STAND, STAND); G.keep();
    const suit = { color: L.suit, lin: L.lin, sheen: L.sheen, velvet: L.velvet, rough: L.velvet ? .9 : .78, spec: L.shine || (L.velvet ? .06 : .10), seed: i * 3.1 + 1 }, trim = { color: L.pipe, rough: .62, spec: .3, kind: 'cord', weave: 1.5, shadow: false, seed: suit.seed };
    const J = [.0014, .0056, .0055], add2 = (o, x) => ({ ...o, ...x });
    // 上着: 身ごろ・下えり・上えり・ポケットふた・縁のひも・ボタン。横は左の前端→背中→右の前端
    const both = f => { f(x => x * 48); f(x => 48 - x * 48); };
    cloth(g, new Piece(G, 'jacket').all(170, 92), L, add2(suit, { folds: J, kind: 'jacket', paint: `
      lining = smoothstep(9.6, 8.8, vG.y); float side = min(abs(vG.x - 12.9), abs(vG.x - 35.1)) * .022, mid = abs(vG.x - 24.) * .021; float s = max(line(side, .0012) * step(vG.y, 8.), .35 * line(mid, .0012) * step(vG.y, 10.4)), vent = smoothstep(1.35, 1.25, vG.y) * smoothstep(.0026, .0004, mid - .0042 * (1.35 - vG.y)); c *= 1. - .45 * s; c *= 1. - .82 * vent; cAO *= (1. - .3 * line(side, .004) * step(vG.y, 8.)) * (1. - .6 * vent);` }));
    const lapel = new Piece(G, 'jacket'), cords = new Piece(G, 'jacket'), flap = new Piece(G, 'jacket'), buttons = new Piece(G, 'jacket'), at = p => lapel.find([p[0] * this.me.w / 1.06, p[1]]);
    const along = (pts, t) => { const k = Math.min(pts.length - 2, Math.floor(t * (pts.length - 1))); return mix(pts[k], pts[k + 1], t * (pts.length - 1) - k); }, thick = (c, h) => h * smooth(c, 0, .1) * smooth(c, 1, .975) + .0003;
    // 下えりの外の縁（下のボタンから上へ）→ 切れ込み → 上えりの角 → 首のうしろ
    const edge = [[.0665, -.243], [.088, -.182], [.108, -.126], [.121, -.090], [.1300, -.049], [.1372, -.004], [.1405, .030], [.1410, .050]].map(at), notch = at([.113, .0645]), corner = at([.1238, .0830]), up1 = at([.106, .098]), up2 = at([.0895, .1085]), tail = [[13, 11.45], [16, 11.0], [20, 10.5], [24, 10.2]], gorge = [0, at([.0735, .070])[1]], r0 = edge[0][1];
    const rim = [gorge, notch, corner, up1, up2, ...tail], neck = [gorge, [0, 11.2], [0, 12], [3, 12], [6, 12], [10, 12], [14, 12], [19, 12], [24, 12]], yoke = [[.1418, .0440], [.158, .0355], [.1735, .0280], [.192, .0360], [.2110, .0430]].map(at);
    both(X => {
      const m = ([u, r, h]) => [X(u / 48), r, ...(h === undefined ? [] : [h])];
      lapel.patch(12, 40, (c, t) => { const o = along(edge, t), i = [0, mix(r0, gorge[1], t)], p = mix(i, o, c); return m([p[0], p[1], thick(c, .0055) * smooth(t, 0, .05)]); });
      lapel.patch(56, 9, (s, t) => { const p = mix(along(rim, s), along(neck, s), t); return m([p[0], p[1], .0062 * smooth(t, 0, .06) + .005 * smooth(t, .7, 1) * smooth(s, .12, .4) + .0003]); });
      cords.cord([[.12, r0 - .5, .0008], ...edge, notch, corner, up1, up2, ...tail].map(m), .0011, .0050); cords.cord(yoke.map(m), .0011, .0012);
      const fl = (a, b) => m([mix(6.6, 11.4, a), mix(mix(2.62, 2.35, 1 - Math.abs(2 * a - 1)) - .25 * a, 3.42, b), .0032 * smooth(b, 0, .05) * smooth(a, 0, .04) * smooth(a, 1, .96) + .0004]);
      flap.patch(14, 9, fl); cords.cord([[0, 1], [1, 1], [1, 0], [.5, 0], [0, 0], [0, 1]].map(([a, b]) => { const p = fl(a, b); return [p[0], p[1], .0036]; }), .0013, .0036);
    });
    { const y = [[13.2, 8.75], [15.0, 8.20], [16.7, 7.62], [18.4, 7.74], [20.6, 7.82], [21.6, 7.74], [22.6, 7.84], [24, 8.02]]; cords.cord([...y, ...y.slice(0, -1).reverse().map(([u, r]) => [48 - u, r])], .0015, .0012); }
    buttons.disc(47.1, r0 - .35, .0105, .0006, .0042).disc(47.1, r0 - 1.5, .0105, .0006, .0042);
    cloth(g, lapel, L, add2(suit, { folds: J, kind: 'suit', lin: L.suit })); cloth(g, flap, L, add2(suit, { folds: J, kind: 'suit', shadow: false })); cloth(g, cords, L, add2(trim, { folds: J })); cloth(g, buttons, L, { folds: J, color: '#121214', rough: .32, spec: 1, kind: 'plain', weave: 0, shadow: false, seed: suit.seed });
    // そで
    this.arms = ['sl', 'sr'].map((k, j) => {
      const F = [.0016, .0105, .006], arm = cloth(g, new Piece(G, k).all(44, 120), L, add2(suit, { folds: F, seed: suit.seed + j * 5 + 2, kind: 'sleeve', paint: 'float inn = smoothstep(2.1, 1.6, vG.y) * step(uLin.b, uLin.r * 8.); c = mix(c, uLin, inn); cAO *= 1. - .8 * inn;' }));
      const c = new Piece(G, k), z = 13.75; c.cord(Array.from({ length: 41 }, (_, m) => { const a = m / 40, d = Math.abs(a - .5) * 2; return [a * 20, z - .55 * smooth(d, .72, 1)]; }), .0010, .0009); cloth(g, c, L, add2(trim, { folds: F, seed: suit.seed + j * 5 + 2 }));
      const b = new Piece(G, k); for (const m of [14.05, 14.3, 14.55]) b.disc(1.2, m, .0062, .0004, .003); cloth(g, b, L, { folds: F, color: '#121214', rough: .32, spec: 1, kind: 'plain', weave: 0, shadow: false, seed: suit.seed + j * 5 + 2 }); return arm;
    });
    // ズボンとベルト
    const pants = { color: L.pants, sheen: L.sheen, rough: .8, spec: .09, seed: i * 2.3 + 4, velvet: L.velvet * .6 };
    cloth(g, new Piece(G, 'hip').all(72, 42), L, add2(pants, { folds: [.0014, .008, .006], kind: 'hip', paint: `float fly = abs(vG.x > 16. ? vG.x - 32. : vG.x) * .029, pk = abs((vG.x > 16. ? 32. - vG.x : vG.x) - 6.6 - (6.6 - vG.y) * .62) * .028; c *= 1. - .4 * line(fly - .0005, .0011) * step(1.5, vG.y) - .4 * line(pk, .0011) * step(3.4, vG.y) * step(vG.y, 6.5);` }));
    ['ll', 'lr'].forEach((k, j) => cloth(g, new Piece(G, k).all(48, 132), L, add2(pants, { folds: [.0019, .0115, .006], seed: pants.seed + j * 7, kind: 'suit' })));
    const belt = new Piece(G, 'hip').patch(96, 5, (s, t) => [s * 32, mix(5.52, 6.62, t), .0052 * smooth(t, 0, .1) * smooth(t, 1, .9) + .0005]), buckle = new Piece(G, 'hip'), bx = .86;
    cloth(g, belt, L, { color: '#060506', rough: .5, spec: .28, kind: 'plain', weave: .2, seed: 3 });
    buckle.cord([[-bx, 5.50], [bx, 5.50], [bx, 6.64], [-bx, 6.64], [-bx, 5.50]].map(([x, y]) => [x + 32, y]), .0023, .0078, 9).cord([[31.1, 6.07], [32.2, 6.07]], .0011, .0085); cloth(g, buckle, L, { color: '#a9a8a4', rough: .34, spec: 1.1, kind: 'metal', weave: 0, shadow: false, seed: 3 }).material.metalness = .9;
    // シャツ: 身ごろ・前立て・ボタン・そで口
    const shirt = { color: L.shirt, sheen: L.shirt, rough: L.gloss, weave: i === 2 ? .3 : 1, spec: i ? L.gloss < .4 ? 1.1 : .3 : .05, seed: i * 1.7 + 9 }, SF = [.0034, .0125, .0100]; this.pull = { value: 0 };
    cloth(g, new Piece(G, 'shirt').all(120, 70), L, add2(shirt, { folds: SF, kind: 'shirt', pull: this.pull, paint: 'float dr = n2(q * vec2(30., 3.2) + 4.); hx += .26 * (n2((q + vec2(e, 0.)) * vec2(30., 3.2) + 4.) - dr) / (e * 30.) * smoothstep(8., 2., vG.y); if (!gl_FrontFacing) cAO *= .5; if (uPull > 0.) { float sg = vG.x < 20. ? 1. : -1., wx = (vG.x < 20. ? vG.x : 40. - vG.x) * .0233, sd = uPull * smoothstep(.03, .12, wx); vec2 fp = vec2(wx * .90 - q.y * .43, wx * .43 + q.y * .90), fk = vec2(74., 8.); float fd = n2(fp * fk + sg * 3.), fx = (n2((fp + vec2(e, 0.)) * fk + sg * 3.) - fd) / (e * 74.); hx += sg * sd * 1.5 * fx; hy -= sd * .7 * fx; c *= 1. - sd * .42 * smoothstep(.15, -.75, fd); c *= 1. - .55 * uPull * smoothstep(.095, .165, wx); }' }));
    cloth(g, new Piece(G, 'shirt').patch(6, 60, (s, t) => [(s - .5) * 1.12, t * 4.9, .0016 * smooth(s, 0, .12) * smooth(s, 1, .88) * smooth(t, 1, .96) + .0004]), L, add2(shirt, { folds: SF, kind: 'plain', shadow: false }));
    const sb = new Piece(G, 'shirt'); for (const r of [1.07, 1.72, 2.55, 4.35]) sb.disc(0, r, .0050, .0014, .0016); cloth(g, sb, L, { folds: SF, seed: shirt.seed, color: L.shirt === '#eff0f5' ? '#e9e6df' : L.shirt, rough: .3, spec: 1.4, kind: 'plain', weave: 0, shadow: false });
    ['cl', 'cr'].forEach(k => { cloth(g, new Piece(G, k).all(36, 24), L, add2(shirt, { folds: [.0008, .002, .001], kind: 'plain', lin: L.shirt })); const b = new Piece(G, k); b.disc(3.2, 1.7, .0055, .0004, .002); cloth(g, b, L, { color: L.shirt, rough: .3, spec: 1.4, kind: 'plain', weave: 0, shadow: false }); });
    this.chest = new THREE.Group(); g.add(this.chest); this.lapel = LAPEL[i]?.map(r => new THREE.CatmullRomCurve3(r.map(v => new THREE.Vector3(...v).multiplyScalar(.001)), false, 'catmullrom', .5).getPoints(48).map(v => v.toArray())); this.lean = FOLD[i]?.[4]; this.collar(L, FOLD[i]);
    if (G.s.bust) {
      const n0 = g.children.length, P = () => new Piece(G, 'bust'), flat = P().all(170, 110), lap2 = P(), cord2 = P(), F = [.0009, 0, 0], nape = new Piece(G, 'nape').all(96, 12);
      // [列の向き, 下えりの外の縁(下から先まで), 肩の飾り線]
      for (const [X, edge, yoke] of [
        [u => 48 - u, [[1.1, 3], [1.2, 4], [1.3, 5], [1.42, 6.1], [1.55, 6.6], [1.75, 7.05], [2.05, 7.6], [2.42, 8.1], [2.85, 8.55], [3.28, 9.02], [3.93, 9.57], [4.45, 9.9], [3, 10.45]], [[6.5, 7.78], [6.2, 7.88], [5.85, 7.93], [5.45, 7.9], [5.04, 7.74], [4.54, 7.68], [4.05, 8.2], [3.6, 8.69]]],
        [u => u, [[3.6, 3], [3.8, 4], [3.95, 5], [4.1, 5.9], [4.08, 6.5], [4.08, 7.02], [4.2, 7.45], [4.3, 7.9], [4.38, 8.5], [4.45, 8.9], [4.88, 9.38], [5.25, 10.45], [4.6, 11.2]], [[4.37, 8.5], [4.76, 8], [5.07, 7.66], [5.31, 7.42], [6, 7.55], [6.73, 7.68]]]]) {
        const m = ([u, r, h]) => [X(u), r, ...(h === undefined ? [] : [h])];
        lap2.patch(14, 60, (c, t) => { const p = mix([0, mix(edge[0][1], 12, t)], along(edge, t), c); return m([p[0], p[1], thick(c, .0055)]); });
        cord2.cord(edge.map(m), X(0) ? .00095 : .0007, .0050); cord2.cord(yoke.map(m), .00105, .0011);
      }
      // 手前の身ごろのしわ: [幅(cm), [右の前端からの列, 輪, 濃さ(＋は明るい)], …]。541コマの画素から読んだ
      const crease = (w, ...P) => `{ float cm = 9., ck = 0.; ${P.slice(1).map(([x, y, k], i) => { const [a, b, j] = P[i], X = (x - a) * 2, Y = (y - b) * 3, f = v => v.toFixed(4); return `{ vec2 cd = vec2(${f(X)}, ${f(Y)}), cq = cp - vec2(${f(a * 2)}, ${f(b * 3)}); float ct = clamp(dot(cq, cd) / ${f(X * X + Y * Y)}, 0., 1.), cl = length(cq - cd * ct); if (cl < cm) { cm = cl; ck = mix(${f(j)}, ${f(k)}, ct); } }`; }).join(' ')} c *= exp(ck * line(cm, ${w.toFixed(3)})); }`;
      const worn = [[.75, [13.5, 7.03, -.5], [10.67, 7.69, -.6], [8.14, 7.48, -.9], [6.46, 7.07, -1.1], [5.68, 6.64, -1.5], [5.27, 6.25, -1.7], [5.15, 5.6, -1.5]], [.45, [13.95, 7.12, .5], [12.26, 7.74, .6], [9.19, 7.80, .6], [7.6, 7.75, .1]], [.6, [13.4, 7.95, .25], [11.8, 8.5, .35], [10.2, 8.7, .1]], [.4, [9.4, 6.55, .3], [7.28, 6.48, .3]], [.45, [9.4, 6.38, -.3], [7.08, 6.25, -.4], [6.01, 6.1, -.3]], [.4, [8.8, 6.02, -.25], [6.9, 5.9, -.35]],
        [.6, [1.35, 3, -.5], [1.55, 5, -.7], [1.7, 6.1, -.8], [1.85, 6.6, -.8], [2.1, 7.05, -.7], [2.5, 7.6, -.4]], [.6, [9.9, 10.95, -.5], [8.45, 10.7, -.6], [7.5, 10.45, -.3]]].map(a => crease(...a)).join(' ');
      const rim2 = new Piece(G, 'nape').cord([[32, 2], [32, 1], [32, .15], [31.6, 0], ...Array.from({ length: 16 }, (_, i) => [30 - i * 2, 0])], .00095, .0004);
      const lin = '#071f3c', color = '#b4b4d2'; cloth(g, flat, L, add2(suit, { folds: F, kind: 'bust', lin, paint: `if (vG.x > 24.) { vec2 cp = vec2((48. - vG.x) * 2., vG.y * 3.); ${worn} }` })); cloth(g, lap2, L, add2(suit, { folds: F, kind: 'suit', lin })); cloth(g, nape, L, add2(suit, { folds: F, kind: 'nape', lin })); cloth(g, rim2, L, add2(trim, { folds: F, color })); cloth(g, cord2, L, add2(trim, { folds: F, color }));
      // シャツ: 首がわの縁 I から外がわの縁 O へ張った布。[I, O, ふくらみ, 厚み(cm), 色]
      this.linen = [SHIRT.slice(0, 2), SHIRT.slice(2)].map(part => {
      const v = [], tone = [], ix = [], n = 96, k = 28; for (const [I, O, puff, h, c0 = [.55, .515, .575], c1 = c0] of part) {
        const at = v.length / 3; for (let i = 0; i <= n; i++) { const s = i / n, a = thread(I, s), b = thread(O, s), d = sub(thread(I, Math.min(1, s + .02)), thread(I, Math.max(0, s - .02))), q = unit(cross(d, sub(b, a))), N = dot(q, [(a[0] + b[0]) / 2, 2, (a[2] + b[2]) / 2 + 3]) < 0 ? mul(q, -1) : q;
          for (let j = 0; j <= k; j++) { const t = j / k, w = (1 - Math.abs(2 * t - 1)) ** 1.6, e = (t < .5 ? h : -h) * Math.sqrt(Math.min(1, w * 14)) + puff * Math.min(1, s * 5) * Math.sin(Math.PI * Math.sqrt(w)); v.push(...mul(mad(mix(a, b, w), N, e), .01)); tone.push(...mix(c0, c1, smooth(s, .35, .62))); if (i < n && j < k) { const o = at + i * (k + 1) + j; ix.push(o, o + 1, o + k + 1, o + 1, o + k + 2, o + k + 1); } } } }
      const q = new THREE.BufferGeometry(); q.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); q.setAttribute('color', new THREE.Float32BufferAttribute(tone, 3)); q.setIndex(ix); q.computeVertexNormals();
      const mat = this.fold.material.clone(); mat.color.set('#dfe1e7'); mat.vertexColors = true; const m = new THREE.Mesh(q, mat); m.castShadow = m.receiveShadow = true; g.add(m); return m; });
      this.swap = [[...g.children.slice(0, n0).filter(o => /^(jacket|shirt)$/.test(o.userData.k)), this.chest], g.children.slice(n0)];
    }
    // 肌: 首と胸もと
    const throat = cloth(g, new Piece(G, 'skin').all(64, 60), L, { color: L.neck, rough: .5, spec: 1, folds: [.0004, .0016, .0006], kind: 'skin', skin: true, weave: 0, seed: i + 2, paint: `
      float a = (vG.x > 14. ? 28. - vG.x : vG.x) / 14.; c *= .92 + .07 * n2(q * 90.) + .05 * n2(q * 400.); c = mix(c, c * vec3(1.05, .84, .78), .5 * line(a, .16) * smoothstep(4.5, 2., vG.y));
      float cord = line(a - mix(.075, .30, smoothstep(4., 6.6, vG.y)), .055) * smoothstep(3.6, 4.4, vG.y) * smoothstep(7.6, 6.6, vG.y), clav = line(vG.y - 3.55 - a * 1.1, .28) * smoothstep(.04, .12, a) * smoothstep(.5, .3, a), st = line(a, .022) * smoothstep(3.6, 2.4, vG.y);
      float sg = vG.x > 14. ? -1. : 1.; hx += sg * -.55 * cord * (a - mix(.075, .30, smoothstep(4., 6.6, vG.y))) / .055 + sg * .35 * st * a / .022; hy += -.45 * clav * (vG.y - 3.55 - a * 1.1) / .28; cAO *= 1. - .3 * st; float close = step(.0005, uFab.y); cAO *= mix(1., .34, smoothstep(5.0, 7.3, vG.y) * smoothstep(mix(.62, .42, close), mix(.30, .18, close), a)); cR = .46;
      float back = 1. - abs(vG.x - 14.) / 14.; c = mix(c, vec3(${col(HAIR[i].color).toArray().map(v => (v * 1.3).toFixed(4))}), ${[.93, .8, .95, .55, .93][i]} * mix(smoothstep(5.2, 6.1, vG.y + 2.4 * (back - .80)) * smoothstep(.66, .80, back), smoothstep(-.20, .30, vG.y - 7. - 5. * (.76 - back)), close));` }); this.throat = throat.userData.fab;
    this.hands = [new Hand(g, L.skin), new Hand(g, L.skin)];
    this.L = L; this.cotton = g.children.filter(o => o.userData.k === 'shirt').map(o => [o.userData.fab, o.userData.fab.w]); const dyed = g.children.map(o => o.userData).filter(u => u.fab?.w === suit.spec); this.suit = dyed.map(u => u.fab); this.suit0 = this.suit.map(f => f.w); this.dye = dyed.filter(u => u.tint.equals(col(L.suit))).map(u => u.tint); this.dye0 = this.dye.map(c => c.clone());
    const H = HAIR[i]; this.head = makeFace(i, H, key, HAIR2[i], i === 2 ? HAIR3 : SOLO[i] || H); this.head.scale.setScalar(L.scale); g.add(this.head); this.head.add(this.hair = makeHair(H, key)); if (i === 2 || SOLO[i]?.n) { const at = seed; this.head.add(this.hair3 = i === 2 ? makeHair(HAIR3, key, this.head.userData.U) : makeHair(SOLO[i], key)); this.hair3.visible = false; seed = at; }
    this.skins = [this.head.userData.U.uSkin.value, throat.userData.tint, ...this.hands.map(h => h.tint)]; this.skin0 = this.skins.map(c => c.clone());
    if (i) this.head.add(...(this.ears = ears(i)));
    const leather = new THREE.MeshPhysicalMaterial({ color: '#030304', roughness: .24, specularIntensity: .45 }), rubber = new THREE.MeshPhysicalMaterial({ color: '#030303', roughness: .8, specularIntensity: .3 });
    this.shoes = [0, 1].map(() => { const s = new THREE.Group(); for (const [a, m] of [[SHOE.up, leather], [SHOE.shaft, leather], [SHOE.heel, rubber]]) { const o = new THREE.Mesh(a, m); o.castShadow = o.receiveShadow = true; s.add(o); } g.add(s); return s; });
  }
  /** シャツのえり。折り山 F から外へ折れて先のとがる羽根 E と、首に沿う台 B。点は胸の基準点から、うしろの中央→横→前 */
  collar(L, solo) {
    const geo = (F, E, B, tip, r) => {
    const run = thread;
    const out = s => { const a = run(F, Math.max(0, s - .02)), b = run(F, Math.min(1, s + .02)), d = unit(sub(b, a)); return unit(cross(d, unit(sub(run(E, s), run(F, s))))); };
    const v = [], ix = [], sheet = (n, m, f, sides = [1, -1]) => { for (const g of sides) { const at = v.length / 3; for (let i = 0; i <= n; i++) for (let j = 0; j <= m; j++) { const p = f(i / n, j / m); v.push(g * p[0], p[1], p[2]); if (i < n && j < m) { const k = at + i * (m + 1) + j, q = [k, k + m + 1, k + 1, k + 1, k + m + 1, k + m + 2]; ix.push(...(g > 0 ? q.reverse() : q)); } } } };
    // 羽根: 表をたどって縁で裏へ回る。折り山はふっくら丸い
    sheet(64, 40, (s, t) => { const k = 1 - Math.abs(2 * t - 1), side = t < .5 ? 1 : -1, wave = .0016 * Math.sin(s * 9 + 1) * k; return mad(mix(run(F, s), run(E, s), k), out(s), .0052 * (1 - Math.exp(-k * 9)) * (1 - .55 * k) + wave + side * .0010 * Math.min(1, (1 - k) * 12) * Math.min(1, (1 - s) * 40 + .2)); });
    // 台: 前の端はボタンの付いた丸い持ち出しになる
    sheet(72, 24, (s, t) => { const k = 1 - Math.abs(2 * t - 1), e = Math.sin(TAU / 4 * Math.max(0, s - .8) / .2), u = Math.min(1, s / .8), y = mix(k, .5 + (k - .5) * Math.sqrt(Math.max(0, 1 - e * e)), smooth(e, 0, .2)); return mad(add(mix(run(F, u), run(B, u), y), mul(tip, e)), out(u), -.0006 - (t < .5 ? 0 : .0016)); });
    const z = unit(cross(sub(B[B.length - 1], F[F.length - 1]), tip)), at = add(mix(F[F.length - 1], B[B.length - 1], .5), mul(tip, .45)); sheet(20, 6, (s, t) => mad(add(at, mul(add(mul(unit(tip), Math.cos(s * TAU)), mul(cross(z, unit(tip)), Math.sin(s * TAU))), t * r)), z, -.0010 * Math.sqrt(1 - t ** 6) * (r ? 1 : 0) - .0002 + .0005 * smooth(t, .75, .55)), [-1]);   // ボタン。動画では本人の右側だけ
    const q = new THREE.BufferGeometry(); q.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); q.setIndex(ix); q.computeVertexNormals(); return q; }, back = [[[0, .160, -.074], [.040, .157, -.062]], [[0, .116, -.088], [.050, .113, -.072]], [[0, .122, -.070], [.042, .120, -.057]]], shape = (F, E, B, tip = [-.0010, -.004, .0010], r = 0) => geo(...[F, E, B].map((v, i) => [...back[i], ...v]), tip, r);
    // ふだん・腕を前へ出したとき・手を頭のうしろに組んだとき
    const q = shape([[.0615, .149, -.020], [.0640, .132, .018], [.0565, .110, .046], [.0462, .090, .062]], [[.0775, .102, -.018], [.0860, .085, .026], [.0862, .067, .054], [.0800, .050, .073]], [[.0610, .112, -.016], [.0620, .096, .022], [.0515, .075, .055], [.0355, .054, .0770]]);
    const cap = [[[.0600, .157, -.020], [.0628, .149, .015], [.0575, .130, .043], [.0470, .109, .062]], [[.0690, .122, -.018], [.0668, .114, .026], [.0672, .090, .052], [.0668, .063, .076]], [[.0590, .122, -.016], [.0600, .114, .020], [.0560, .086, .058], [.0385, .070, .084]]];
    const alt = [shape([[.0615, .146, -.020], [.0650, .126, .018], [.0530, .100, .058], [.0170, .064, .080]], [[.0775, .100, -.018], [.0835, .082, .026], [.0700, .058, .070], [.0420, .023, .098]], [[.0625, .110, -.016], [.0645, .090, .022], [.0490, .066, .060], [.0120, .036, .086]]),
      shape(...cap, [-.0130, -.0100, .0060], .0048), ...(solo ? [shape(...cap.map(S => S.map((v, k) => add(v, sub(solo[k], cap[0][k])))))] : [])].map(g => g.attributes);
    q.morphAttributes = { position: alt.map(a => a.position), normal: alt.map(a => a.normal) };
    const o = this.fold = new THREE.Mesh(q, new THREE.MeshPhysicalMaterial({ color: L.shirt, roughness: L.gloss, specularIntensity: L.shirt === LOOK[0].shirt ? .1 : 1, side: THREE.DoubleSide })); o.castShadow = o.receiveShadow = true; this.chest.add(o);
  }
  /** 骨格 p から格子を作る。q は少し前の骨格（上着のすそが遅れてついてくる） */
  shape(p, q) {
    const w = this.me.w, G = this.g, X = (f, a) => qrot(f, [a * w, 0, 0]), Z = (f, d) => qrot(f, [0, 0, d * w]), hip = y => add(p.P, qrot(p.qP, [0, y, 0])), rib = (y, z = 0) => add(p.C, qrot(p.qC, [0, y, z])), M = hip(.2), qM = qlerp(p.qP, p.qC, .5);
    const sh = mul(add(p.S[0], p.S[1]), .5), sx = unit(sub(p.S[0], p.S[1])), Yc = qrot(p.qC, [0, 1, 0]), fw = qrot(p.qC, [0, 0, 1]);
    const shut = p.shut || 0, near = Math.max(shut, [0, 1].reduce((a, j) => a + smooth(dot(sub(p.W[j], p.S[j]), fw), .12, .42) / 2, 0)), high = (1 - .9 * near) * [0, 1].reduce((a, j) => a + Math.max(smooth(dot(sub(p.E[j], p.S[j]), qrot(p.qC, [0, 1, 0])), -.05, .17), .12 * smooth(Math.abs(dot(sub(p.W[j], p.S[j]), sx)), .14, .42) * smooth(p.W[j][1] - p.S[j][1], -.36, -.12)) / 2, 0);   // ひじを上げると前が開く。腕を横へ開いただけではほとんど開かない
    // 腕を上げると上着ごと持ち上がる。前かがみでは前身ごろが体から離れて垂れ、逆さまでは前が左右へ落ちる
    const raise = [0, 1].reduce((a, j) => a + smooth(dot(sub(p.E[j], p.S[j]), qrot(p.qC, [0, 1, 0])), -.14, .04) / 2, 0), bow = smooth(-fw[1], .12, .5), Y = qrot(p.qP, [0, 1, 0]), inv = smooth(-Y[1], -.25, .6);
    // 手を頭のうしろへ回したときだけ、首まわりを残して肩先と前身ごろが持ち上がる。ほかは、えりも肩と一緒に上がる
    const cap = raise * (1 - near), lift = cap * Math.max(0, dot(sub(sh, p.C), Yc) - this.me.sh), up = mad(sub(sh, p.C), Yc, -lift); this.sink = .020 * cap; this.up = up; if (this.fold) { const m = this.fold.morphTargetInfluences; m[0] = near; m[1] = this.pull.value = cap; if (p.solo) m[1] = 0; if (this.lapel) { m[2] = +p.solo; const [x, a] = p.solo ? this.lean : [0, 0]; this.fold.position.x = x; this.fold.rotation.y = a; } }   // 腕を前へ出すと、胸がせばまってえり元が閉じる
    // [中心, 向き, 横の半幅, 奥行きの半分, 前の開き(角度), ひじを上げたときに足す開き, うしろを高く前を低くする傾き]
    const flare = mix([.095, .061, .015, -.011, .015], [.308, .271, .215, .149, .05], p.hang ?? 1), shutUp = mix([.354, .363, .393, .345, .306, .184, .100, .100, .140, .106], [.056, -.055, -.018, .028, .062, .024, .036, .087, .112, .106], p.hang ?? 1);   // 手を頭のうしろに組むと、上着は肩から下がってすそが広がり、前の縁は首からまっすぐ下りる。胸を張る2つ目のカットのセンターは、すそがあまり広がらない
    [[hip(.13), p.qP, .178 + .050 * high, .13, .47, .57], [M, qM, .182 + .040 * high, .135, .33, .66], [rib(-.2), p.qC, .194 + .022 * high, .139, .33, .57], [rib(-.12), p.qC, .206 + .006 * high, .141, .315, .445], [rib(-.05), p.qC, .213, .134, .32, .28], [add(rib(.026), mul(up, .3)), p.qC, .216 - .012 * high, .125, .305, .155], [add(rib(.049), mul(up, .8)), p.qC, .207 - .02 * high, .112, .32, .05, .25], [add(rib(.065), up), p.qC, .166 - .012 * high, .100, .43, .03, .22], [add(rib(.087), mul(up, .8)), p.qC, .105, .092, .80, 0, .3], [add(rib(.104), mul(up, .5)), p.qC, .0755, .0815, 1.1, 0, .3]]
      .forEach(([c, f, a0, d, g, h, tilt = 0], i, _, a = a0 * (1 + cap * (flare[i] || 0))) => G.ring('jacket', i + 3, mad(c, qrot(f, [0, 1, 0]), raise * [.092, .080, .056, .032, .012, 0, 0, 0, 0, 0][i]), i < 5 || i > 7 ? X(f, a) : mul(sx, a * w), mul(qrot(f, [0, -tilt, 1]), d * w), g * (1 - shut * [.6, .6, .6, .55, .5, .45, .4, .3, .2, .1][i]) + h * high - cap * ([0, 0, 0, 0, 0, .07, .02, .05, .15, .10][i] + shutUp[i]) + (near - shut) * [0, .04, -.02, -.08, -.16, -.13, 0, 0, 0, 0][i] + inv * [.62, .62, .55, .45, .30, .12, 0, 0, 0, 0][i]));
    if (cap > .002) for (let i = 7; i < 13; i++) for (let j = 0; j <= 48; j++) { const v = G.get('jacket', i, j), t = sub(v, p.C), x = Math.abs(dot(t, sx)) / w, m = i - 7, o = smooth(x, .10, .18), f = smooth(dot(t, fw), .01, .07) * [.4, .8, 1, 1, 1, 1][m]; const [gx, gy] = G.s.bust ? TUG[m][Math.min(j, 48 - j)] : [0, 0]; G.put('jacket', i, j, mad(mad(v, sx, cap * gx * Math.sign(dot(t, sx))), Yc, cap * (gy + [.045, .045, .030, .012, .006, 0][m] * o + .030 * f * smooth(x, .08, .14)) + lift * Math.max(f, [0, .4, .9, 1, .9, .5][m] * o) - (m ? this.sink : 0) * (1 - Math.max(f, smooth(x, .11, .15))))); }
    if (p.solo) this.lapel.forEach((r, k) => r.forEach((v, j) => G.put('jacket', k + 7, j, add(G.get('jacket', k + 7, j), qrot(p.qC, v)))));
    // すそ: 腰の輪からぶら下がる。逆さまになると重力でめくれ、太ももに当たると上に乗る
    const k = .35 + .55 * inv, down = add(mul(Y, k - 1), [0, -k, 0]), c3 = hip(.13 + .092 * raise), lag = sub(add(q.P, qrot(q.qP, [0, -.12, 0])), hip(-.12)), slow = Math.min(1, .07 / (len(lag) || 1));
    const Xp = qrot(p.qP, [1, 0, 0]), Zp = qrot(p.qP, [0, 0, 1]);
    for (let i = 0; i < 3; i++) for (let j = 0; j <= 48; j++) {
      const b = G.get('jacket', 3, j), o = unit(sub(b, c3)), rim = Math.min(j, 48 - j), l = [.235, .157, .078][i] * (1 - [.15, .05, 0][i] * smooth(rim, 5, 0) ** 2), fr = clamp(dot(o, Zp), 0, 1), open = Math.max(near * (.2 + .8 * bow), high * mix(.04, .42, p.hang ?? 1)) * (1 - inv); let v = add(mad(b, unit(add(mad(down, o, .2 + .4 * inv), add(mul(Xp, Math.sign(dot(o, Xp)) * (open * (.22 + .75 * fr) + .10 * smooth(rim, 9, 0) * (1 - inv))), mul(Zp, open * .3 * fr)))), l), mul(lag, slow * [.85, .5, .18][i]));
      if (inv < .5) for (const n of [0, 1]) { const t = sub(p.K[n], p.J[n]), m = clamp(dot(sub(v, p.J[n]), t) / dot(t, t), 0, 1), e = mad(p.J[n], t, m), r = sub(v, e), R = .104 * w; if (len(r) < R) v = mad(e, unit(r), R); }
      G.put('jacket', i, j, v);
    }
    [[hip(.112), p.qP, .124, .094, 0], [hip(.150), qM, .154, .114, 0], [rib(-.2), p.qC, .150, .114, 0], [rib(-.13), p.qC, .162, .117, 0], [rib(-.08), p.qC, .170, .115, 0], [rib(-.045), p.qC, .168, .108, .001], [rib(-.01), p.qC, .148, .096, .045], [rib(.025), p.qC, .115, .083, .20], [rib(.05), p.qC, .083, .071, .43], [rib(.07 + .018 * cap), p.qC, .069, .067, .72]].forEach(([c, f, a, d, g], i) => G.ring('shirt', i, c, X(f, a), Z(f, d), g * (1 - .75 * near) * (1 - (i > 8 ? .22 : .40) * cap)));
    for (const [i, k] of [[9, .024], [8, .008]]) for (let j = 0; j <= 40; j++) { const v = G.get('shirt', i, j), m = Math.min(j, 40 - j); if (m < 7) G.put('shirt', i, j, mad(v, Yc, -k * cap * smooth(m, 7, 0))); }   // えりぐりは前へ向けて下がる
    [[-.125, .010, .012], [-.108, .062, .050], [-.078, .104, .078], [-.035, .140, .102], [.015, .153, .112], [.06, .149, .112], [.105, .137, .106], [.135, .127, .095]].forEach(([y, a, d], i) => G.ring('hip', i, hip(y), X(p.qP, a), Z(p.qP, d)));
    if (this.throat) this.throat.y = p.shut ? .001 : 0;   // 肌では織り目を使わないので、横顔の大写しの印にする
    if (G.s.bust && (p === STAND || p.shut)) [['bust', BUST], ['nape', NAPE]].forEach(([k, S]) => S.forEach((r, i) => r.forEach((v, j) => G.put(k, i, j, add(p.C, qrot(p.qC, p.tuck ? tuck(v, p.tuck) : v))))));
    const nk = (.5 + w / 2) * (p.shut ? .86 : 1), T = add(p.HC, qrot(p.qH, [0, -.072, -.014])), nx = qrot(qlerp(p.qC, p.qH, .5), [1, 0, 0]), nd = unit(sub(T, p.N)), nz = unit(cross(nx, nd));
    [[rib(-.17), .15, .108], [rib(-.1), .158, .107], [rib(-.05), .148, .098], [rib(-.01), .122, .083], [rib(.024), .086, .07]].forEach(([c, a, d], i) => G.ring('skin', i, c, X(p.qC, a * (p.shut ? .6 : 1)), Z(p.qC, d)));
    [[mad(p.N, nd, .022), .0665, .064], [mix(p.N, T, .55), .0655, .0645], [T, .066, .066], [add(p.HC, qrot(p.qH, [0, -.03, -.014])), .05, .055]].forEach(([c, a, d], i) => { const [e, side] = p.shut ? [[.006, 0], [.0105, .003], [.0085, .009], [-.004, .016]][i] : [(this.look.nape || 0) * [0, .7, 1, 0][i], 0]; G.ring('skin', i + 5, mad(c, nz, -e), mul(nx, a * nk + side), mul(nz, d * nk + e)); });
    if (p.tuck?.[0]) for (let i = 0; i < 5; i++) for (let c = 0; c < 28; c++) G.put('skin', i, c, add(p.C, qrot(p.qC, tuck(qrot(qinv(p.qC), sub(G.get('skin', i, c), p.C)), [p.tuck[0], 0]))));
    [1, -1].forEach((g, j) => {
      const slip = smooth(dot(sub(p.S[j], p.W[j]), fw), .04, .10);
      G.limb(j ? 'sr' : 'sl', add(p.S[j], qrot(p.qC, [-g * .010, -.024, 0])), p.E[j], mad(p.W[j], unit(sub(p.W[j], p.E[j])), -.034 * slip), p.An[j], SLEEVE, .24, p.solo ? w * 1.18 : w); if (j && p.tuck?.[1]) { const o = [0, 5, 10, 15].reduce((v, c) => mad(v, G.get('sr', 0, c), .25), [0, 0, 0]), a = unit(sub(p.S[1], p.E[1])); for (let c = 0; c < 20; c++) G.put('sr', 0, c, mad(o, a, .02)); } G.limb(j ? 'lr' : 'll', p.J[j], p.K[j], p.A[j], p.Ln[j], LEG, .19, w * this.look.leg);
      const f = unit(sub(p.W[j], p.E[j])), x = unit(mad(p.An[j], f, -dot(p.An[j], f))), y = cross(x, f); [[-.075, .033, .0315], [-.03, .034, .032], [.008, .0345, .0325], [.0095, .032, .030], [-.02, .030, .028]].forEach(([o, a, b], i) => G.ring(j ? 'cr' : 'cl', i, mad(p.W[j], f, o - .024 * slip + (p.solo ? .017 : 0)), mul(x, p.solo ? a * 1.26 : a), mul(y, p.solo ? b * 1.26 : b)));
    });
    // 股ともものつけ根: 相手の面に近いところほど外へふくらませ、境目の折れ線をなくす
    const iq = qinv(p.qP), axis = [0, 1].map(j => sub(p.K[j], p.J[j])), swell = (v, from, d) => { const h = clamp(1 - Math.abs(d) / .08, 0, 1); return mad(v, unit(sub(v, from)), .022 * h * h); };
    const thigh = v => Math.min(...axis.map((t, j) => { const m = clamp(dot(sub(v, p.J[j]), t) / dot(t, t), 0, 1); return len(sub(v, mad(p.J[j], t, m))) - .106 * w * this.look.leg * (1 - .14 * m); }));
    const seat = v => { const q = qrot(iq, sub(v, p.P)), y = q[1] - .03; return (Math.hypot(q[0] / (.157 * w), y / (y < 0 ? .155 : .6), q[2] / (.112 * w)) - 1) * .11; };
    for (let i = 1; i < 5; i++) for (let c = 0; c < 32; c++) { const v = G.get('hip', i, c); G.put('hip', i, c, swell(v, hip(.03), thigh(v))); }
    ['ll', 'lr'].forEach((k, j) => { for (let i = 1; i < 6; i++) for (let c = 0; c < 20; c++) { const v = G.get(k, i, c); G.put(k, i, c, swell(v, mad(p.J[j], axis[j], LEG[i][0]), seat(v))); } });
  }
  update(p, q, face) {
    if (p.tuck?.[0]) { const Q = qmul(p.qC, qmul(qax(1, p.tuck[0]), qinv(p.qC))), o = add(p.C, qrot(p.qC, [.08, .08, .04])), turn = L => [add(o, qrot(Q, sub(L[0], o))), L[1]]; p = { ...p, S: turn(p.S), E: turn(p.E), W: turn(p.W), An: [qrot(Q, p.An[0]), p.An[1]] }; }
    if (p.tuck?.[1]) { const h = p.tuck[1] / 100, up = (v, k, m) => [v[0], add(v[1], qrot(p.qC, [h * m, h * k, -h * m * .7]))]; p = { ...p, S: up(p.S, 1.7, .6), E: up(p.E, 2.7, 0) }; }
    if (this.head.parent !== this.group) { this.group.add(this.head); this.head.scale.setScalar(this.look.scale); }   // 食堂から戻ったとき
    this.shape(p, q); this.g.tex.needsUpdate = true; const w = this.me.w; if (this.g.s.bust) this.arms.forEach((o, j) => o.userData.lin.set(j && p.tuck?.[1] || this.pull.value > .2 ? '#082a5c' : '#04060b'));   // 腕を上げると、黒く隠しているそでの付け根も見える
    [0, 1].forEach(j => { const back = dot(sub(p.W[j], p.HC), qrot(p.qH, [0, 0, 1])) < .03; this.hands[j].shade.set(p.HC[0], back && !p.solo ? p.HC[1] : 99, p.HC[2]); if (this.lapel) { this.cotton.forEach(([f, w]) => f.w = p.solo ? .10 : w); this.fold.material.roughness = p.solo ? .9 : this.L.gloss; this.fold.material.specularIntensity = p.solo ? .12 : 1; } this.hands[j].flat.value = p.solo ? .016 : .0005; /* 手首を深く曲げた大写しでは、棒のつなぎ目が渦に見えるので、面の向きを広い幅でならす */ this.hands[j].update(p.W[j], p.E[j], p.hand[j], .83 + .13 * smooth(dot(sub(p.S[j], p.W[j]), qrot(p.qC, [0, 0, 1])), .04, .10)); place(this.shoes[j], p.A[j], p.qT[j]); });
    const A = this.head.userData.face; this.near(!!(p.shut && A.side || p.solo && A.solo));
    place(this.head, add(p.HC, qrot(p.qH, [0, this.look.eye, 0])), p.qH); this.head.userData.set(...face);
    if (this.swap) { this.swap.forEach((list, k) => list.forEach(o => o.visible = !p.shut !== !!k)); this.linen.forEach((m, k) => place(m, k && p.tuck ? add(p.C, qrot(p.qC, [-.017 * (p.tuck[0] / 84) ** 2, 0, 0])) : p.C, p.qC)); }
    place(this.chest, mad(p.C, this.up, .5), p.qC); this.chest.position.y -= .022 + this.sink; this.chest.scale.set(w, 1, w);
  }
  /** 横顔・大写し用の髪と耳に替える */
  near(side) { const A = this.head.userData.face; if (side === this.head.userData.side) return; this.head.userData.side = side; if (this.hair3) { [this.hair, this.hair3] = [this.hair3, this.hair]; this.hair3.visible = false; } this.ears?.forEach((e, k) => { fitEar(e, 1 - 2 * k, side ? { ...A, ...A.side, ...A.solo } : A); e.geometry = side ? EAR3 : EAR; }); }
  /** カットに合わせて、肌の色合い（顔・それ以外）と上着のつやを変える */
  tone(skin, rest = skin, shine, dye = [1, 1, 1], hand = rest) { this.dye.forEach((c, k) => { c.copy(this.dye0[k]); c.r *= dye[0]; c.g *= dye[1]; c.b *= dye[2]; }); this.skins.forEach((c, k) => { const t = k > 1 ? hand : k ? rest : skin; c.copy(this.skin0[k]); c.r *= t[0]; c.g *= t[1]; c.b *= t[2]; }); this.suit.forEach((f, k) => f.w = shine || this.suit0[k]); }
  /** 遠い頭は髪の本数を減らし、そのぶん太くする */
  detail(px) { this.group.userData.far = this.head.userData.far = px < 150; const u = this.hair.material.uniforms, f = clamp(px / 150, .4, 1); this.hair.geometry.setDrawRange(0, Math.floor(this.hair.userData.count * f / 6) * 6); u.uWide.value = 1 / Math.sqrt(f); }
};
window.BODY = { BUST, NAPE, SHIRT, LOOK, HAIR, HAIR2, NOISE, LEG, SHOE, ears, Grid, Piece, Hand, cloth, makeHair };
})();
