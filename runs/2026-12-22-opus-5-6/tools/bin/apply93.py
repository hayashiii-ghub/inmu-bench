# 横顔の大写しだけで使う、センターの髪・まゆ・目・口の細部
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({
'body.js': [
 ("const HAIRMAT = (H, key) =>", """/** 横顔の大写しだけで使うセンターの髪。厚みは動画4コマの輪かく、生えぎわは534コマの画素から読んだ。もみあげからこめかみは短く刈ってあり、上へ向かって長くなる */
const HAIR3 = { ...HAIR[2], n: 30000, k: 10, clump: .50, tufts: 1100, taper: 0, wide: .00034, edge: .0055, scalp: .92, rim: [.012, .013, .017], ang: [0, 26, 33, 38, 47, 51, 56, 66, 96, 122, 180], line: [.0730, .0680, .0560, .0330, .0215, .0080, -.0120, -.0105, .0040, -.049, -.071],
  style: (p, n, a, y) => {
    const u = Math.abs(a), rim = (y - lineAt(HAIR3, a)) / Math.hypot(1, (lineAt(HAIR3, u + 2) - lineAt(HAIR3, Math.max(0, u - 2))) / .0054), edge = smooth(y - lineAt(HAIR3, a), 0, .026), side = smooth(u, 28, 42) * smooth(u, 118, 98), fade = side * Math.max(smooth(y, .070, .022), 1 - edge), bk = smooth(u, 96, 128), f = smooth(u, 40, 26) * smooth(y, .096, .080), low = bk * smooth(y, -.010, -.050), r = rnd(), far = f > .5 && a > 7, hang = f > .5 && rnd() < .3, thin = Math.max(.78 * side * smooth(u, 66, 58) * smooth(rim, .022, .003), .62 * bk * smooth(rim, .024, .002));
    if (u > 63 && u < 100 && rim < .014 || rnd() < Math.max(.62 * smooth(u, 22, 30) * smooth(u, 52, 45) * smooth(rim, .013, .001), fade > .6 ? mix(.80, .45, smooth(u, 56, 66)) : 0, smooth(u, 40, 26) * (1 - edge) * .6, thin)) return [0];   // 刈り上げと前の生えぎわは、まばらで肌が透ける
    const L = mix(mix(mix(mix(.040, .019, side), .036, bk), .0060, fade), .012, low) * mix(1, .60, f) * (.60 + .65 * rnd()), cap = Math.max(0, rim) * .80 + .004 + .056 * (1 - Math.max(smooth(u, 17, 27) * smooth(u, 66, 54), bk));
    const thick = mix(mix(mix(.0165, .0095, side), .0235, bk), .0110, f) * (1 - .8 * fade);
    const down = [bell() * .10, -1, -.18], d = add(add(flow(p, n, .08), mul(n, .35 * (1 - side) + .10)), [bell() * .12, 0, 0]);
    return [Math.min(L, cap), add(mul(d, 1 - Math.max(fade, low)), add(mul(down, Math.max(fade, low) + .25 * side), mul(far ? add(mul(n, .10), [bell() * .2 - .25, -1.1, .18]) : add(mul(n, .28), [bell() * .35 - .10, hang ? -.85 : -.28, .42]), f))), mix(mix(5, 8, side), 16, f), .0014, q => thick * (.10 + .90 * Math.sqrt(r)) * mix(.10, 1, u > 96 ? smooth(q[1], -.092, .015) : smooth(q[1], .022, .078)), .45 * (1 - f), mix(1, .24, Math.max(fade, bk * smooth(rim, .024, .003)))];
  } };
const HAIRMAT = (H, key, U) =>"""),
 # 毛を生やす計算の頭は、横顔の大写しの顔よりこめかみで約10mm内側にある。今の顔の表面から同じ高さになるまで、毛を押し出す
 ("uRim: { value: new THREE.Vector3(...(H.rim || [.055, .038, .018])) } },\n  vertexShader: /* glsl */`\nattribute vec3 aT, aN; attribute vec3 aS;", "uRim: { value: new THREE.Vector3(...(H.rim || [.055, .038, .018])) }, ...U },\n  vertexShader: (U ? '#define WORN\\n' + FACE.HEAD + 'float collar(vec3 p) { float t = clamp((-.030 - p.y) / .042, 0., 1.4); return (length(vec2(p.x, p.z + mix(.010, .0225, t)) / vec2(mix(.061, .0686, t), mix(.0455, .068, t))) - 1.) * .055; }\\n' : '') + /* glsl */`\nattribute vec3 aT, aN; attribute vec4 aS;"),
 ("  vec4 v = modelViewMatrix * vec4(position, 1.); mat3 m = mat3(modelViewMatrix);", "  vec3 at = position;\n#ifdef WORN\n  for (int i = 0; i < 2; i++) at += aN * (aS.w * mix(1., .52, smoothstep(.050, .108, at.y)) * mix(1., .84, smoothstep(.045, .005, at.y) * smoothstep(-.010, -.045, at.z)) * mix(1., 1.42, smoothstep(-.014, -.046, at.y)) * smoothstep(-.079, -.047, at.y) - min(head(at), at.y < -.012 ? collar(at) : 1.));   // 毛を生やす計算の頭は、横顔の大写しの顔よりこめかみで約10mm内側にある。今の顔から同じ高さまで押し出す\n  float fr = smoothstep(.030, .078, at.z) * smoothstep(.104, .080, at.y); vGlow = vec3(.0075, .0085, .0115) + fr * vec3(.018, .010, .009) + smoothstep(.072, .046, at.y) * (1. - fr) * vec3(.013, .0095, .0085);   // 髪を透ける光。前とこめかみは茶色く見える\n#else\n  vGlow = vec3(0.);\n#endif\n  vec4 v = modelViewMatrix * vec4(at, 1.); mat3 m = mat3(modelViewMatrix);"),
 ("attribute vec3 aT, aN; attribute vec4 aS;", "attribute vec3 aT, aN; attribute vec4 aS; varying vec3 vGlow;"), ("uniform vec3 uCol, uKey, uRim; uniform float uLit;", "uniform vec3 uCol, uKey, uRim; uniform float uLit; varying vec3 vGlow;"),
 ("smoothstep(-.1, .7, dot(N, up)) * root * (.5 + vS.y);\n}`", "smoothstep(-.1, .7, dot(N, up)) * root * (.5 + vS.y) + vGlow * root * (.12 + 2.6 * vS.y * vS.y * vS.y);\n}`"),
 ("function makeHair(H, key) {", "function makeHair(H, key, U) {"),
 ("const ok = p => p[1] > lineAt(H.line, Math.atan2", "const ok = p => p[1] > lineAt(H, Math.atan2"),
 ("const lineAt = (H, a) => { a = Math.abs(a); let i = 0; while (i < 9 && ANG[i + 1] < a) i++; return mix(H[i], H[i + 1], (a - ANG[i]) / (ANG[i + 1] - ANG[i])); };", "const lineAt = ({ line: h, ang: A = ANG }, a) => { a = Math.abs(a); let i = 0; while (i < 9 && A[i + 1] < a) i++; return mix(h[i], h[i + 1], (a - A[i]) / (A[i + 1] - A[i])); };"),
 ("const s = k / H.k, t = unit(sub(path[Math.min(k + 1, H.k)], path[Math.max(k - 1, 0)])), nn = scalp(q) < (H.near || .03) ? slope(q) : N,", "const s = k / H.k, t = unit(sub(path[Math.min(k + 1, H.k)], path[Math.max(k - 1, 0)])), c = scalp(q), nn = c < (H.near || .03) ? slope(q) : N,"),
 ("[L, d0, grav, wave, lift, flat = 0] = H.style(p, n, a, p[1]),", "[L, d0, grav, wave, lift, flat = 0, thin = 1] = H.style(p, n, a, p[1]),"), ("ph = rnd() * 9, out = [p]; if (!L) return null;", "ph = rnd() * 9, out = [p]; if (!L) return null; out.thin = thin;"),
 ("let path = grow(p, N), tone = rnd(); if (!path) continue;", "let path = grow(p, N), tone = rnd(); if (!path) continue; const wide = H.wide * path.thin;"), ("w = H.wide * (1 - .92 * s ** 2.4);", "w = wide * (1 - .92 * s ** 2.4);"),
 ("str.push(g * w, s, r); n++;", "str.push(g * w, s, r, c); n++;"),
 ("for (const [k, v] of [['position', pos], ['aT', tan], ['aN', nor], ['aS', str]]) g.setAttribute(k, new THREE.Float32BufferAttribute(v, 3));", "for (const [k, v, d] of [['position', pos, 3], ['aT', tan, 3], ['aN', nor, 3], ['aS', str, 4]]) g.setAttribute(k, new THREE.Float32BufferAttribute(v, d));"),
 ("new THREE.Mesh(g, HAIRMAT(H, key));", "new THREE.Mesh(g, HAIRMAT(H, key, U));"),
 ("this.head = makeFace(i, H, key, HAIR2[i]);", "this.head = makeFace(i, H, key, HAIR2[i], i === 2 ? HAIR3 : H);"),
 ("this.head.add(this.hair = makeHair(H, key));", "this.head.add(this.hair = makeHair(H, key)); if (i === 2) { const at = seed; this.head.add(this.hair3 = makeHair(HAIR3, key, this.head.userData.U)); this.hair3.visible = false; seed = at; }"),
 ("this.head.userData.side = side; ", "this.head.userData.side = side; if (this.hair3) { [this.hair, this.hair3] = [this.hair3, this.hair]; this.hair3.visible = false; } "),
],
})
