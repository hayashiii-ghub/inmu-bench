p='/private/tmp/claude-501/s/787324840394/scratchpad/bin/apply92.py'; s=open(p).read()
key="const ears = i => [1, -1].map(s => { const e = new THREE.Mesh(EAR, FACE.earMat(i)); fitEar(e, s, FACE.FACES[i]);\"),"
assert s.count(key)==1 and 'earMesh' not in s
add='\n # 耳の面を組み立てる所を、2つの耳で使い回せるように分ける\n'+r''' ("const EAR = (() => {\n  const R = 30, S = 88, v = [], tone = [], ix = [], g = (x, w) => Math.exp(-((x / w) ** 2)), off = (P, x, y) => Math.min(...P.slice(1).map(([c, d], i) => { const [a, b] = P[i], t = clamp(((x - a) * (c - a) + (y - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2), 0, 1); return Math.hypot(x - a - (c - a) * t, y - b - (d - b) * t); }));\n",
  """const bump = (x, w) => Math.exp(-((x / w) ** 2)), off = (P, x, y) => Math.min(...P.slice(1).map(([c, d], i) => { const [a, b] = P[i], t = clamp(((x - a) * (c - a) + (y - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2), 0, 1); return Math.hypot(x - a - (c - a) * t, y - b - (d - b) * t); }));
/** 輪かく rim(角度) の中を R×S に割り、高さ H と明るさ shade で彫る。表と裏の2枚 */
const earMesh = (R, S, rim, H, shade) => {
  const v = [], tone = [], ix = [];
  for (const f of [1, -1]) { const at = v.length / 3; for (let i = 0; i <= R; i++) for (let j = 0; j <= S; j++) { const r = i / R, t = j / S * TAU, [X, Y] = rim(t), x = X * r, y = Y * r, h = H(r, t, x, y); v.push(f > 0 ? h + .004 : h * .45 + .004 - .0042 * Math.sqrt(Math.max(0, 1 - r * r)) - .0004, y, x); const dark = f > 0 ? shade(r, t, x, y) : .7; tone.push(dark, dark * dark, dark * dark); if (i < R && j < S) { const k = at + i * (S + 1) + j, q = [k, k + S + 1, k + 1, k + 1, k + S + 1, k + S + 2]; ix.push(...(f > 0 ? q.reverse() : q)); } } }
  const o = new THREE.BufferGeometry(); o.setAttribute('color', new THREE.Float32BufferAttribute(tone, 3)); o.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); o.setIndex(ix); o.computeVertexNormals(); return o;
};
const EAR = (() => {
  const g = bump;
"""),
 ("""  for (const f of [1, -1]) { const at = v.length / 3; for (let i = 0; i <= R; i++) for (let j = 0; j <= S; j++) { const r = i / R, t = j / S * TAU, [X, Y] = rim(t), x = X * r, y = Y * r, h = H(r, t, x, y); v.push(f > 0 ? h + .004 : h * .45 + .004 - .0042 * Math.sqrt(Math.max(0, 1 - r * r)) - .0004, y, x); const dark = f > 0 ? 1 - .66 * hole(x, y) * (1 - g(Math.hypot(x - .0120, y + .0065), .0044)) - .34 * lip(r, t) : .7; tone.push(dark, dark * dark, dark * dark); if (i < R && j < S) { const k = at + i * (S + 1) + j, q = [k, k + S + 1, k + 1, k + 1, k + S + 1, k + S + 2]; ix.push(...(f > 0 ? q.reverse() : q)); } } }
  const o = new THREE.BufferGeometry(); o.setAttribute('color', new THREE.Float32BufferAttribute(tone, 3)); o.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); o.setIndex(ix); o.computeVertexNormals(); return o;
})();
""", """  return earMesh(30, 88, rim, H, (r, t, x, y) => 1 - .66 * hole(x, y) * (1 - g(Math.hypot(x - .0120, y + .0065), .0044)) - .34 * lip(r, t));
})();
/** 横顔の大写しだけで使う耳。みぞと山の位置 [前後, 上下] は、動画の耳の画素を耳の面へ移して読んだ。前のふちはほおの面に沿って沈み、継ぎ目を見せない */
const EAR3 = (() => {
  const g = bump, rim = t => { const c = Math.cos(t), s = Math.sin(t); return [c * (c > 0 ? .0205 : .019) * (1 - .12 * Math.max(0, -s)) - .002 * s, s * (s > 0 ? .031 : .033)]; };
  const Y1 = [[-.0029, -.0137], [-.0071, -.0091], [-.0088, .0017], [-.0057, .0109], [-.0006, .0195]], Y2 = [[-.0050, .0100], [.0045, .0105]], shell = [[.0030, .0028], [-.0041, -.0050]];   // 山
  const front = [[.0059, .0250], [.0076, .0141], [.0061, .0030]], fold = [[-.0033, .0075], [.0057, .0058]], hole = [[.0094, .0010], [.0066, -.0070], [.0074, -.0145], [.0086, -.0172]], root = [[.0162, -.0171], [.0114, -.0335]];   // みぞ
  const back = t => smooth(-Math.cos(t), -.75, .1), lobe = t => smooth(-Math.sin(t), .62, .92), lip = (r, t) => g(r - .79, .065) * smooth(-Math.cos(t), -.55, .15) * (1 - smooth(-Math.sin(t), .5, .85)), bowl = (x, y) => Math.exp(-(Math.hypot((x - .0005) / .0085, (y + .0055) / .0100) ** 4)), deep = y => mix(.0013, .0019, smooth(-y, .006, .015));
  return earMesh(46, 128, rim, (r, t, x, y) => { const F = .84 * x - .0011, up = Math.sin(t);
    return .5 * (F + Math.sqrt(F * F + 9e-6)) - .0085 * smooth(r, .80, 1) * smooth(Math.cos(t), .10, .40) + .0048 * g(r - .92, .065) * Math.max(back(t), smooth(up, .3, .8)) * (1 - lobe(t)) - .0030 * lip(r, t) + .0042 * Math.max(g(off(Y1, x, y), .0028), .7 * g(off(Y2, x, y), .0024)) + .0018 * g(off(shell, x, y), .0028) - .0024 * g(off(front, x, y), .0013) - .0014 * g(off(fold, x, y), .0012) - .0045 * bowl(x, y) - .0050 * g(off(hole, x, y), deep(y)) + .0016 * g(Math.hypot(x - .0126, y + .0100), .0050) + .003 * lobe(t) * g(r - .75, .3) + .006 * r * r * back(t); },
    (r, t, x, y) => (1 - .80 * g(off(hole, x, y), deep(y))) * (1 - .40 * g(off(front, x, y), .0012)) * (1 - .24 * g(off(fold, x, y), .0012)) * (1 - .34 * lip(r, t)) * (1 - .10 * bowl(x, y)) * (1 - .28 * g(off(root, x, y), .0015)));
})();
"""),
 ("const ANG = [0, 28, 42, 54, 62, 70, 78, 84, 108, 130, 180]", "const ANG = FACE.ANG"),'''
s=s.replace(key,key+add)
a="this.ears?.forEach((e, k) => fitEar(e, 1 - 2 * k, side ? { ...A, ...A.side } : A)); }"
assert s.count(a)==1; s=s.replace(a,"this.ears?.forEach((e, k) => { fitEar(e, 1 - 2 * k, side ? { ...A, ...A.side } : A); e.geometry = side ? EAR3 : EAR; }); }")
open(p,'w').write(s)
# ───── 髪
p='/private/tmp/claude-501/s/787324840394/scratchpad/bin/apply93.py'; s=open(p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:110]); s=s.replace(a,b)
i=s.index("/** 横顔の大写しだけで使うセンターの髪"); j=s.index("const HAIRMAT = (H, key) =>\"\"\"")
s=s[:i]+"""/** 横顔の大写しだけで使うセンターの髪。厚みは動画4コマの輪かく、生えぎわは534コマの画素から読んだ。もみあげからこめかみは短く刈ってあり、上へ向かって長くなる */
const HAIR3 = { ...HAIR[2], n: 30000, k: 10, clump: .50, tufts: 1100, taper: 0, wide: .00034, edge: .003, scalp: .92, rim: [.012, .013, .017], ang: [0, 18, 28, 34, 41, 50, 53, 60, 66, 86, 180], line: [.0695, .0695, .0625, .0475, .0330, .0255, .0060, -.0135, .0060, .0155, -.068],
  style: (p, n, a, y) => {
    const u = Math.abs(a), side = smooth(u, 36, 50) * smooth(u, 118, 98), fade = side * smooth(y, .070, .022), bk = smooth(u, 96, 128), f = smooth(u, 46, 32) * smooth(y, .096, .080), low = bk * smooth(y, .000, -.045), r = rnd();
    if (fade > .6 && rnd() < .25) return [0];
    const L = mix(mix(mix(mix(.040, .019, side), .036, bk), .0065, fade), .012, low) * mix(1, .62, f) * (.60 + .65 * rnd());
    const thick = mix(mix(mix(.0165, .0095, side), .0235, bk), .0110, f);
    const down = [bell() * .10, -1, -.18], d = add(add(flow(p, n, .08), mul(n, .35 * (1 - side) + .10)), [bell() * .12, 0, 0]);
    return [L, add(mul(d, 1 - Math.max(fade, low)), add(mul(down, Math.max(fade, low) + .35 * side), mul(add(mul(n, .40), [bell() * .35 - .10, .10, .55]), f))), mix(mix(5, 8, side), 16, f), .0014, q => thick * (.10 + .90 * Math.sqrt(r)) * mix(.10, 1, u > 96 ? smooth(q[1], -.070, .030) : smooth(q[1], .022, .078)), .45 * (1 - f)];
  } };
"""+s[j:]
rep("const HAIRMAT = (H, key) =>\"\"\"),","""const HAIRMAT = (H, key, U) =>\"\"\"),
 # 毛を生やす計算の頭は、横顔の大写しの顔よりこめかみで約10mm内側にある。今の顔の表面から同じ高さになるまで、毛を押し出す
 ("uRim: { value: new THREE.Vector3(...(H.rim || [.055, .038, .018])) } },\\n  vertexShader: /* glsl */`\\nattribute vec3 aT, aN; attribute vec3 aS;", "uRim: { value: new THREE.Vector3(...(H.rim || [.055, .038, .018])) }, ...U },\\n  vertexShader: (U ? '#define WORN\\\\n' + FACE.HEAD : '') + /* glsl */`\\nattribute vec3 aT, aN; attribute vec4 aS;"),
 ("  vec4 v = modelViewMatrix * vec4(position, 1.); mat3 m = mat3(modelViewMatrix);", "  vec3 at = position;\\n#ifdef WORN\\n  for (int i = 0; i < 2; i++) at += aN * (aS.w - head(at));   // 毛を生やす計算の頭は、横顔の大写しの顔よりこめかみで約10mm内側にある。今の顔から同じ高さまで押し出す\\n#endif\\n  vec4 v = modelViewMatrix * vec4(at, 1.); mat3 m = mat3(modelViewMatrix);"),
 ("function makeHair(H, key) {", "function makeHair(H, key, U) {"),
 ("const ok = p => p[1] > lineAt(H.line, Math.atan2", "const ok = p => p[1] > lineAt(H, Math.atan2"),
 ("const lineAt = (H, a) => { a = Math.abs(a); let i = 0; while (i < 9 && ANG[i + 1] < a) i++; return mix(H[i], H[i + 1], (a - ANG[i]) / (ANG[i + 1] - ANG[i])); };", "const lineAt = ({ line: h, ang: A = ANG }, a) => { a = Math.abs(a); let i = 0; while (i < 9 && A[i + 1] < a) i++; return mix(h[i], h[i + 1], (a - A[i]) / (A[i + 1] - A[i])); };"),
 ("const s = k / H.k, t = unit(sub(path[Math.min(k + 1, H.k)], path[Math.max(k - 1, 0)])), nn = scalp(q) < (H.near || .03) ? slope(q) : N,", "const s = k / H.k, t = unit(sub(path[Math.min(k + 1, H.k)], path[Math.max(k - 1, 0)])), c = scalp(q), nn = c < (H.near || .03) ? slope(q) : N,"),
 ("str.push(g * w, s, r); n++;", "str.push(g * w, s, r, c); n++;"),
 ("for (const [k, v] of [['position', pos], ['aT', tan], ['aN', nor], ['aS', str]]) g.setAttribute(k, new THREE.Float32BufferAttribute(v, 3));", "for (const [k, v, d] of [['position', pos, 3], ['aT', tan, 3], ['aN', nor, 3], ['aS', str, 4]]) g.setAttribute(k, new THREE.Float32BufferAttribute(v, d));"),
 ("new THREE.Mesh(g, HAIRMAT(H, key));", "new THREE.Mesh(g, HAIRMAT(H, key, U));"),""")
rep("this.hair3 = makeHair(HAIR3, key)","this.hair3 = makeHair(HAIR3, key, this.head.userData.U)")
open(p,'w').write(s)
