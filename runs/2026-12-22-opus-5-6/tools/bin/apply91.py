exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({
'body.js': [
 ("cAO *= mix(1., .34, smoothstep(5.0, 7.3, vG.y) * smoothstep(.62, .30, a)); cR = .46;", "float close = step(.0005, uFab.y); cAO *= mix(1., .34, smoothstep(5.0, 7.3, vG.y) * smoothstep(mix(.62, .42, close), mix(.30, .18, close), a)); cR = .46;"),
 ("smoothstep(5.2, 6.1, vG.y + 2.4 * (back - .80)) * smoothstep(.66, .80, back));` });", "mix(smoothstep(5.2, 6.1, vG.y + 2.4 * (back - .80)) * smoothstep(.66, .80, back), smoothstep(-.20, .30, vG.y - 7. - 5. * (.76 - back)), close));` }); this.throat = throat.userData.fab;"),
 ("    const nk = .5 + w / 2,", "    if (this.throat) this.throat.y = p.shut ? .001 : 0;   // 肌では織り目を使わないので、横顔の大写しの印にする\n    const nk = .5 + w / 2,"),
 ("    this.suit = g.children.map(o => o.userData.fab).filter(f => f?.w === suit.spec);", "    const dyed = g.children.map(o => o.userData).filter(u => u.fab?.w === suit.spec); this.suit = dyed.map(u => u.fab); this.dye = dyed.filter(u => u.tint.equals(col(L.suit))).map(u => u.tint); this.dye0 = this.dye.map(c => c.clone());"),
 ("o3.userData.tint = u.uCol.value;", "o3.userData.tint = u.uCol.value; o3.userData.lin = u.uLin.value;"),
 ("  tone(skin, rest = skin, shine) {", "  tone(skin, rest = skin, shine, dye = [1, 1, 1]) { this.dye.forEach((c, k) => { c.copy(this.dye0[k]); c.r *= dye[0]; c.g *= dye[1]; c.b *= dye[2]; });"),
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
      const mat = this.fold.material.clone(); mat.vertexColors = true; const m = new THREE.Mesh(q, mat); m.castShadow = m.receiveShadow = true; g.add(m); return m; });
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

window.Dancer = class {"""),
 ("    place(this.chest, mad(p.C, this.up, .5), p.qC);", "    if (this.swap) { this.swap.forEach((list, k) => list.forEach(o => o.visible = !p.shut !== !!k)); this.linen.forEach((m, k) => place(m, k && p.tuck ? add(p.C, qrot(p.qC, [-.017 * (p.tuck[0] / 84) ** 2, 0, 0])) : p.C, p.qC)); }\n    place(this.chest, mad(p.C, this.up, .5), p.qC);"),
 ("window.BODY = { LOOK,", "window.BODY = { BUST, NAPE, SHIRT, LOOK,"),
 ("  update(p, q, face) {\n", "  update(p, q, face) {\n    if (p.tuck?.[0]) { const Q = qmul(p.qC, qmul(qax(1, p.tuck[0]), qinv(p.qC))), o = add(p.C, qrot(p.qC, [.08, .08, .04])), turn = L => [add(o, qrot(Q, sub(L[0], o))), L[1]]; p = { ...p, S: turn(p.S), E: turn(p.E), W: turn(p.W), An: [qrot(Q, p.An[0]), p.An[1]] }; } const arm = this.g.s.bust && this.group.children.find(o => o.userData.k === 'sr'); if (arm) arm.userData.lin.set(p.tuck?.[1] ? '#082a5c' : '#04060b');   // 腕を横へ上げたときは、黒く隠しているそでの付け根も見える\n    if (p.tuck?.[1]) { const h = p.tuck[1] / 100, up = (v, k, m) => [v[0], add(v[1], qrot(p.qC, [h * m, h * k, -h * m * .7]))]; p = { ...p, S: up(p.S, 1.7, .6), E: up(p.E, 2.7, 0) }; }\n"),
 ("SLEEVE, .24, w); G.limb(", "SLEEVE, .24, w); if (j && p.tuck?.[1]) { const o = [0, 5, 10, 15].reduce((v, c) => mad(v, G.get('sr', 0, c), .25), [0, 0, 0]), a = unit(sub(p.S[1], p.E[1])); for (let c = 0; c < 20; c++) G.put('sr', 0, c, mad(o, a, .02)); } G.limb("),
 ("kind: 'sleeve', paint: 'float inn = smoothstep(2.1, 1.6, vG.y);", "kind: 'sleeve', paint: 'float inn = smoothstep(2.1, 1.6, vG.y) * step(uLin.b, uLin.r * 8.);"),
 ("    [1, -1].forEach((g, j) => {\n      const slip =", "    if (p.tuck?.[0]) for (let i = 0; i < 5; i++) for (let c = 0; c < 28; c++) G.put('skin', i, c, add(p.C, qrot(p.qC, tuck(qrot(qinv(p.qC), sub(G.get('skin', i, c), p.C)), [p.tuck[0], 0]))));\n    [1, -1].forEach((g, j) => {\n      const slip ="),
 ("const e = (this.look.nape || 0) * [0, .7, 1, 0][i]; G.ring('skin', i + 5, mad(c, nz, -e), mul(nx, a * nk),", "const [e, side] = p.shut ? [[.006, 0], [.0105, .003], [.0085, .009], [-.004, .016]][i] : [(this.look.nape || 0) * [0, .7, 1, 0][i], 0]; G.ring('skin', i + 5, mad(c, nz, -e), mul(nx, a * nk + side),"),
 ("G.ring('skin', i, c, X(p.qC, a), Z(p.qC, d)));", "G.ring('skin', i, c, X(p.qC, a * (p.shut ? .6 : 1)), Z(p.qC, d)));"),
 ("qrot, qinv, qlerp } = math, TAU", "qrot, qinv, qlerp, qmul, qax } = math, TAU"),
],
'dance.js': [
 ("// ───── 骨格 ─────", """// 横顔のカットのセンターの上半身。上着の線の画素から解いた [拍, 左右, 前傾, かしげ, 頭のずれ x, y, z(mm), 手前の手首 外, 上, 前(cm), 奥の肩の折れ(度), 手前の肩の上がり(cm)]
const SIDE = curve([[27.84, 80, 13, 4, 70, 4, 46, 12, -50, 4, 30, 0], [28.028, 68, 14.9, 6.9, 63, 4, 47, 18, -46, -4, 34, 0], [28.176, 60, 14, 5.5, 0, 0, 0, 26, -41, -12, 60, 2], [28.25, 50, 17, 9, 14, 0, 34, 30, -38, -16, 80, 3], [28.32, 36, 20, 12, 0, 0, 0, 31, -39, -16, 82, 3.5], [28.545, 14.1, 19.1, 12.6, -29, -4, 18, 32, -40, -16, 84, 4], [28.8, 13.1, 8.7, 7.5, -27.0, 15.5, -12.5, 33, -39, -8, 68, 4], [29.063, 12.2, -1.7, 2.5, -25, 35, -43, 34, -38, -4, 0, 0], [29.58, 34.7, 1.9, 1.3, -4, 32, -36, 32, -40, 6, 0, 0], [30.097, 34.1, -2.3, 2.8, -3, 35, -20, 31, -41, 6, 0, 0], [30.614, 35.9, -4.1, -3.2, 2, 39, -48, 32, -40, 8, 0, 0], [31.132, 35, -6.1, 1, 4, 27, -29, 31, -41, 6, 0, 0], [31.353, 35.9, -7.2, -1.6, 15, 33, -41, 31, -41, 6, 0, 0], [31.83, 36, -7, -2, 15, 33, -41, 31, -41, 6, 0, 0]].map(([b, ...v]) => ({ b, v })));

// ───── 骨格 ─────"""),
 ("  wide:  [[.24, -.27, .10], [1, -.35, -.3], [.1, -.5, 1], [0, 1, .3], .4, .1, 0],   // 横顔の大写し。ひじを張って前へ出す", "  hang:  [[.31, -.41, .06], [1, -.2, -.6], [.1, -1, .2], [0, .2, 1], .4, .1, 0],   // 横顔の大写し。腕を外へ開いて下ろす"),
 ("{ s.aL = s.aR = ARMS.wide.flat(); s.shut = 1; s.f += 8 - 7 * smooth(b, 28.55, 29.4); s.c = [-8, 0, 0]; s.r = [0, 2, 0]; }   // 横顔の大写し。胸は、はじめ真横、途中からこちらへ向く", "{ const [f, lean, tilt, nx, ny, nz, hx, hy, hz, far, up] = SIDE(b), hand = [hx, hy, hz]; s.aL = ARMS.hang.flat(); s.aR = [...mul(hand, .01), ...s.aL.slice(3)]; s.f = f; s.c = [0, lean, tilt]; s.r = [0, 0, 0]; s.neck = [nx / 1000, ny / 1000, nz / 1000]; s.tuck = [Math.max(0, far), up]; }"),
 ("shut: s.shut || 0,", "shut: s.neck ? 1 : 0,"),
 ("  for (const j of [0, 1]) if ((j ? s.R : s.L)[1] < .02) {", "  if (!s.neck) for (const j of [0, 1]) if ((j ? s.R : s.L)[1] < .02) {"),
 ("if (s.look) o.qH = qlerp(o.qH, euler(...s.look.slice(1)), clamp(s.look[0], 0, 1));\n  o.HC = add(add(o.N, qrot(qlerp(qC, o.qH, .5), [0, .085, .012])), qrot(o.qH, [0, .115, .012]));", "if (s.look) o.qH = qlerp(o.qH, euler(...s.look.slice(1)), clamp(s.look[0], 0, 1));\n  o.HC = add(add(o.N, qrot(qlerp(qC, o.qH, .5), [0, .085, .012])), qrot(o.qH, [0, .115, .012])); if (s.neck) { o.HC = add(o.HC, s.neck); o.tuck = s.tuck; }"),
],
})
