exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({
'body.js': [
# ── この場面だけの上着の形 ──
 ("/** 寸法を測るための、まっすぐ立った姿勢 */", """/** 横顔の大写しだけで着る、腕を下ろした上着。えりと飾り線は、動画8コマの画素から解いた位置(cm、胸の基準点から [横, 高さ, 前])。本人の右。左は反転する */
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
/** 寸法を測るための、まっすぐ立った姿勢 */"""),
 ("cl: [5, 16], cr: [5, 16] });", "cl: [5, 16], cr: [5, 16], ...(i === 2 && { bust: [13, 48, 2.5, true], nape: [5, 32, 2, true] }) });"),
 ("    const nk = .5 + w / 2, T = add(p.HC,", "    if (G.s.bust && (p === STAND || p.shut)) [['bust', BUST], ['nape', NAPE]].forEach(([k, S]) => S.forEach((r, i) => r.forEach((v, j) => G.put(k, i, j, add(p.C, qrot(p.qC, p.tuck ? tuck(v, p.tuck) : v))))));\n    const nk = .5 + w / 2, T = add(p.HC,"),
# ── その面の上に、えり・飾り線・シャツを作る ──
 ("    this.chest = new THREE.Group(); g.add(this.chest); this.collar(L);\n", """    this.chest = new THREE.Group(); g.add(this.chest); this.collar(L);
    if (G.s.bust) {
      const n0 = g.children.length, P = () => new Piece(G, 'bust'), flat = P().all(170, 110), lap2 = P(), cord2 = P(), F = [.0009, 0, 0], nape = new Piece(G, 'nape').all(96, 12);
      // [列の向き, 下えりの外の縁(下から先まで), 肩の飾り線]
      for (const [X, edge, yoke] of [
        [u => 48 - u, [[1, 3], [1.1, 4], [1.2, 5], [1.35, 6.1], [1.5, 6.6], [1.66, 6.99], [1.92, 7.55], [2.28, 8.04], [2.73, 8.48], [3.2, 8.93], [3.8, 9.4], [4.2, 9.7]], [[6.1, 7.85], [5.78, 7.98], [5.45, 8.1], [5.08, 8], [4.72, 7.84], [4.25, 7.75], [3.85, 8.2], [3.46, 8.68]]],
        [u => u, [[2.2, 3], [2.4, 4], [2.6, 5], [2.86, 5.9], [2.93, 6.4], [3.04, 6.95], [3.17, 7.45], [3.37, 7.96], [3.72, 8.5], [4.35, 9.06], [5.05, 9.5], [4.25, 10.26], [3.3, 11.1]], [[3.9, 8.72], [4, 8.42], [4.05, 8], [4.13, 7.68], [4.7, 7.9], [5.33, 8.13]]]]) {
        const m = ([u, r, h]) => [X(u), r, ...(h === undefined ? [] : [h])];
        lap2.patch(14, 60, (c, t) => { const p = mix([0, mix(edge[0][1], 12, t)], along(edge, t), c); return m([p[0], p[1], thick(c, .0055)]); });
        cord2.cord(edge.map(m), .00095, .0050); cord2.cord(yoke.map(m), .00105, .0011);
      }
      const rim2 = new Piece(G, 'nape').cord([[0, 2], [0, 1], [0, .15], [.4, 0], ...Array.from({ length: 16 }, (_, i) => [i * 2 + 2, 0])], .00095, .0004);
      cloth(g, flat, L, add2(suit, { folds: F, kind: 'bust' })); cloth(g, lap2, L, add2(suit, { folds: F, kind: 'suit' })); cloth(g, nape, L, add2(suit, { folds: F, kind: 'nape' })); cloth(g, rim2, L, add2(trim, { folds: F })); cloth(g, cord2, L, add2(trim, { folds: F }));
      // シャツ: 首がわの縁 I から外がわの縁 O へ張った布。[I, O, ふくらみ, 厚み(cm), 色]
      const v = [], tone = [], ix = [], n = 96, k = 28; for (const [I, O, puff, h, c = [1, 1, 1]] of SHIRT) {
        const at = v.length / 3; for (let i = 0; i <= n; i++) { const s = i / n, a = thread(I, s), b = thread(O, s), d = sub(thread(I, Math.min(1, s + .02)), thread(I, Math.max(0, s - .02))), q = unit(cross(d, sub(b, a))), N = dot(q, [(a[0] + b[0]) / 2, 2, (a[2] + b[2]) / 2 + 3]) < 0 ? mul(q, -1) : q;
          for (let j = 0; j <= k; j++) { const t = j / k, w = (1 - Math.abs(2 * t - 1)) ** 1.6, e = (t < .5 ? h : -h) * Math.sqrt(Math.min(1, w * 14)) + puff * Math.sin(Math.PI * Math.sqrt(w)); v.push(...mul(mad(mix(a, b, w), N, e), .01)); tone.push(...c); if (i < n && j < k) { const o = at + i * (k + 1) + j; ix.push(o, o + 1, o + k + 1, o + 1, o + k + 2, o + k + 1); } } } }
      const q = new THREE.BufferGeometry(); q.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); q.setAttribute('color', new THREE.Float32BufferAttribute(tone, 3)); q.setIndex(ix); q.computeVertexNormals();
      const mat = this.fold.material.clone(); mat.vertexColors = true; this.linen = new THREE.Mesh(q, mat); this.linen.castShadow = this.linen.receiveShadow = true; g.add(this.linen);
      this.swap = [[...g.children.slice(0, n0).filter(o => /^(jacket|shirt)$/.test(o.userData.k)), this.chest], g.children.slice(n0)];
    }
"""),
 ("o3.userData.tint = u.uCol.value;", "o3.userData.tint = u.uCol.value; o3.userData.k = piece.k;"),
 ("    const run = (P, s) => { const t = s * (P.length - 1), k = Math.min(P.length - 2, Math.floor(t)), f = t - k, q = i => P[clamp(i, 0, P.length - 1)]; return [0, 1, 2].map(m => { const a = q(k - 1)[m], b = q(k)[m], c = q(k + 1)[m], d = q(k + 2)[m]; return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3); }); };\n", "    const run = thread;\n"),
 ("window.Dancer = class {", """/** 点をなめらかに結ぶ線の上の、s(0〜1) の所 */
const thread = (P, s) => { const t = s * (P.length - 1), k = Math.min(P.length - 2, Math.floor(t)), f = t - k, q = i => P[clamp(i, 0, P.length - 1)]; return [0, 1, 2].map(m => { const a = q(k - 1)[m], b = q(k)[m], c = q(k + 1)[m], d = q(k + 2)[m]; return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3); }); };
/** 横顔の大写しのシャツ(cm)。線は動画6コマの画素から解いた */
const SHIRT = [
  // 手前: えり、前立て
  [[[0, 18.2, -6.6], [-2.6, 18.1, -6], [-4.7, 17.9, -4.2], [-6.3, 17.6, -1.9], [-7.5, 17.2, 0], [-7.3, 16.6, .7], [-7, 16.1, 1], [-6.3, 15.3, 1.7], [-5.6, 14.6, 2.5], [-4.6, 13.5, 3.4], [-3.6, 12.6, 4.6], [-2.8, 11.7, 5.9], [-2.2, 10.8, 7.3]], [[0, 14.8, -7], [-2.9, 14.7, -6.2], [-5.3, 14.6, -4.4], [-7.2, 14.4, -2], [-8.3, 14.2, 0], [-8.6, 13.9, .9], [-8.7, 13.3, 1.6], [-8.2, 12.3, 2.2], [-7.6, 11.2, 3], [-7, 10, 4], [-6.4, 8.7, 5.4], [-5.6, 7, 7.3], [-4.5, 5.2, 8.9]], .5, .2],
  [[[-3.4, 11, 6.8], [-1.2, 10.1, 7.3], [-.1, 9, 6.7], [.1, 7.9, 6.3], [0, 6.2, 6.5], [-.4, 5.5, 7.3], [-.5, 4.9, 8.2], [0, 3.6, 9.1], [.4, 1.6, 10], [.6, -1, 10.8], [.6, -5, 11.8]], [[-6.6, 10, 4.2], [-6.4, 9.3, 4.8], [-6.2, 8.6, 5.4], [-6, 7.9, 6], [-5.9, 6.9, 6.9], [-5.7, 6, 7.8], [-5.6, 5.2, 8.6], [-5.4, 3.8, 9.8], [-5.1, 1.8, 11.2], [-4.6, -1, 12.4], [-4, -5, 13.4]], 1, .15],
  // 奥: えりの内がわ、折れて外へ出る羽根、開いた前立て、かげになる身ごろ
  [[[5.6, 14.6, 2.5], [4.7, 13.4, 4.2], [3.9, 12.4, 5.9], [3.9, 11.1, 6.7], [4.2, 10.7, 6.6], [3.8, 10, 6.6], [3.3, 9.3, 6.7], [3, 8.5, 7.2], [3.1, 7.7, 8.1]], [[5, 11.6, 2], [4.2, 10.6, 3.4], [3.6, 9.8, 4.4], [3.4, 8.9, 4.9], [3.3, 8.4, 5.2], [3.1, 7.9, 5.6], [2.9, 7.6, 6], [2.9, 7.5, 6.6], [3, 7.4, 7.6]], 0, .08, [.62, .46, .41]],
  [[[5.6, 14.6, 2.5], [4.7, 13.4, 4.2], [3.9, 12.4, 5.9], [3.9, 11.1, 6.7], [4.2, 10.7, 6.6], [3.8, 10, 6.6], [3.3, 9.3, 6.7], [3, 8.5, 7.2], [3.1, 7.7, 8.1]], [[8, 13.4, 0], [7, 12.2, 2.2], [6.1, 11.2, 4.2], [5.6, 10.4, 5.3], [5.5, 9.9, 5.6], [5.2, 9.3, 5.9], [4.7, 8.8, 6.2], [4.1, 8.2, 6.9], [3.4, 7.6, 7.9]], .4, .15],
  [[[4.4, 10.4, 2.6], [4.1, 9.4, 3.2], [3.2, 7.1, 4.7], [2.5, 5, 6.2], [1.6, 3.3, 7.7], [.8, 1.6, 8.9], [.1, -1, 10], [-.4, -5, 11]], [[3, 8.6, 7.6], [2.7, 7.7, 8.8], [3.1, 6.9, 9.4], [3.4, 5.2, 9.7], [3.2, 3.9, 9.9], [2.7, 2, 10.3], [2, -.6, 11.1], [1.3, -5, 12.1]], .5, .15],
  [[[3.2, 7, 7.4], [3.4, 5, 8], [3, 2.5, 8.6], [2.4, -.5, 9.6], [1.6, -5, 10.6]], [[6.4, 7.4, 5.4], [5.8, 5, 8], [5.4, 2.5, 9.4], [4.6, -.5, 10.8], [3.8, -5, 12]], .3, .1],
];
/** 横顔の大写しの上えり: 外の縁から折り山までを張った面。列は手前の切れ込みから首のうしろを回って奥まで */
const NAPE = (() => {
  const K = [[-9.1, 9.5, 2.3], [-9.6, 10.7, 1.9], [-10.1, 12, 1.5], [-10.6, 13.4, 1], [-10.7, 14.4, .1], [-9.8, 14.5, -1.8], [-7.6, 14.4, -5], [-4.4, 14.3, -7.8], [0, 14.3, -9], [4.4, 14.3, -7.8], [7.6, 14.4, -5], [9.8, 14.5, -1.8], [10.7, 14.4, .1]], J = [[-5.8, 11.3, 4.7], [-6.4, 12.3, 3.7], [-7, 13.3, 2.7], [-7.7, 14.6, 1.5], [-8, 15.7, .1], [-7.2, 16.3, -1.9], [-5.4, 16.7, -4.3], [-3, 16.8, -6.4], [0, 16.9, -7.3], [3, 16.8, -6.4], [5.4, 16.7, -4.3], [7.2, 16.3, -1.9], [8, 15.7, .1]];
  return [[-9.1, 9.5, 2.3], [-8.1, 9.1, 3.6], [-7.1, 8.8, 4.8], [-6.4, 10, 4.8], [-5.8, 11.3, 4.7]].map((f, i) => Array.from({ length: 33 }, (_, j) => {
    const s = j / 32, t = i / 4, k = thread(K, s), q = thread(J, s), d = sub(thread(K, Math.min(1, s + .02)), thread(K, Math.max(0, s - .02))), n = unit(cross(sub(q, k), d)), o = dot(n, [k[0], 4, k[2] + 1]) < 0 ? -1 : 1;
    return mul(mad(add(mix(k, q, t), mul(sub(f, mix(K[0], J[0], t)), 1 - smooth(j, 0, 6))), n, o * .35 * Math.sin(Math.PI * t) * smooth(j, 0, 5)), .01);
  }));
})();
/** 奥の肩を far 度うしろへ折り、手前の肩を up(cm) 上げる。v は胸の座標 */
const tuck = (v, [far, up]) => {
  const [x, y, z] = mul(v, 100), h = clamp(y, -4, 20), x0 = h < 7.6 ? 4.8 + .42 * (h + .4) : Math.max(5.2, 8.2 - .5 * (h - 7.6)), t = clamp((h + .4) / 15, 0, .75), z0 = 13.9 - 24 * t + 10.6 * t * t;
  if (far && x > x0) { const a = far * Math.PI / 180 * smooth(x, x0, x0 + 3), c = Math.cos(a), s = Math.sin(a); return [x0 + (x - x0) * c + (z - z0) * s, y, z0 - (x - x0) * s + (z - z0) * c].map(k => k / 100); }
  return up && x < -9 ? [v[0], v[1] + up / 100 * smooth(-x, 9, 19) * smooth(y, -8, 6), v[2]] : v;
};

window.Dancer = class {"""),
 ("    place(this.chest, mad(p.C, this.up, .5), p.qC);", "    if (this.swap) { this.swap.forEach((list, k) => list.forEach(o => o.visible = !p.shut !== !!k)); place(this.linen, p.C, p.qC); }\n    place(this.chest, mad(p.C, this.up, .5), p.qC);"),
 ("window.BODY = { LOOK,", "window.BODY = { BUST, LOOK,"),
 ("  update(p, q, face) {\n", "  update(p, q, face) {\n    if (p.tuck?.[0]) { const Q = qmul(p.qC, qmul(qax(1, p.tuck[0]), qinv(p.qC))), o = add(p.C, qrot(p.qC, [.08, .08, .04])), turn = L => [add(o, qrot(Q, sub(L[0], o))), L[1]]; p = { ...p, S: turn(p.S), E: turn(p.E), W: turn(p.W), An: [qrot(Q, p.An[0]), p.An[1]] }; }\n"),
 ("const e = (this.look.nape || 0) * [0, .7, 1, 0][i];", "const e = p.shut ? [.006, .0105, .0105, .002][i] : (this.look.nape || 0) * [0, .7, 1, 0][i];"),
 ("qrot, qinv, qlerp } = math, TAU", "qrot, qinv, qlerp, qmul, qax } = math, TAU"),
],
'dance.js': [
 ("// ───── 骨格 ─────", """// 横顔のカットのセンターの上半身。上着の線の画素から解いた [拍, 左右, 前傾, かしげ, 頭のずれ x, y, z(mm), 手前の手首 外, 上, 前(cm), 奥の肩の折れ(度), 手前の肩の上がり(cm)]
const SIDE = curve([[27.84, 73, 14, 6, 70, 4, 46, 12, -50, 4, 0, 0], [28.028, 68, 14.9, 6.9, 63, 4, 47, 18, -46, -4, 0, 0], [28.25, 42, 18, 10, 14, 0, 34, 30, -34, -18, 60, 0.5], [28.545, 14.1, 19.1, 12.6, -29, -4, 18, 40, -24, -20, 84, 0.9], [28.8, 13.1, 8.7, 7.5, -27.0, 15.5, -12.5, 37.0, -31.0, -12.0, 30, 0.5], [29.063, 12.2, -1.7, 2.5, -25, 35, -43, 34, -38, -4, 0, 0], [29.58, 34.7, 1.9, 1.3, -4, 32, -36, 32, -40, 6, 0, 0], [30.097, 34.1, -2.3, 2.8, -3, 35, -20, 31, -41, 6, 0, 0], [30.614, 35.9, -4.1, -3.2, 2, 39, -48, 32, -40, 8, 0, 0], [31.132, 35, -6.1, 1, 4, 27, -29, 31, -41, 6, 0, 0], [31.353, 35.9, -7.2, -1.6, 15, 33, -41, 31, -41, 6, 0, 0], [31.83, 36, -7, -2, 15, 33, -41, 31, -41, 6, 0, 0]].map(([b, ...v]) => ({ b, v })));

// ───── 骨格 ─────"""),
 ("  wide:  [[.24, -.27, .10], [1, -.35, -.3], [.1, -.5, 1], [0, 1, .3], .4, .1, 0],   // 横顔の大写し。ひじを張って前へ出す", "  hang:  [[.31, -.41, .06], [1, -.2, -.6], [.1, -1, .2], [0, .2, 1], .4, .1, 0],   // 横顔の大写し。腕を外へ開いて下ろす"),
 ("{ s.aL = s.aR = ARMS.wide.flat(); s.shut = 1; s.f += 8 - 7 * smooth(b, 28.55, 29.4); s.c = [-8, 0, 0]; s.r = [0, 2, 0]; }   // 横顔の大写し。胸は、はじめ真横、途中からこちらへ向く", "{ const [f, lean, tilt, nx, ny, nz, hx, hy, hz, far, up] = SIDE(b), hand = [hx, hy, hz]; s.aL = ARMS.hang.flat(); s.aR = [...mul(hand, .01), ...s.aL.slice(3)]; s.f = f; s.c = [0, lean, tilt]; s.r = [0, 0, 0]; s.neck = [nx / 1000, ny / 1000, nz / 1000]; s.tuck = [Math.max(0, far), up]; }"),
 ("shut: s.shut || 0,", "shut: s.neck ? 1 : 0,"),
 ("  for (const j of [0, 1]) if ((j ? s.R : s.L)[1] < .02) {", "  if (!s.neck) for (const j of [0, 1]) if ((j ? s.R : s.L)[1] < .02) {"),
 ("if (s.look) o.qH = qlerp(o.qH, euler(...s.look.slice(1)), clamp(s.look[0], 0, 1));\n  o.HC = add(add(o.N, qrot(qlerp(qC, o.qH, .5), [0, .085, .012])), qrot(o.qH, [0, .115, .012]));", "if (s.look) o.qH = qlerp(o.qH, euler(...s.look.slice(1)), clamp(s.look[0], 0, 1));\n  o.HC = add(add(o.N, qrot(qlerp(qC, o.qH, .5), [0, .085, .012])), qrot(o.qH, [0, .115, .012])); if (s.neck) { o.HC = add(o.HC, s.neck); o.tuck = s.tuck; }"),
],
})
