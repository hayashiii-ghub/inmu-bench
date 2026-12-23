# 手を頭のうしろに組んだとき、肩の布が首へ寄って、上えりの先が下がる
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({
'body.js': [
 # 首に沿う上えりは、裏も表と同じ布
 ("  PAINT\n  n = normalize(n - U * hx - V * hy); if (!gl_FrontFacing) { n = -n; c = uLin; cR = .5; }", "  float lining = 1.;\n  PAINT\n  n = normalize(n - U * hx - V * hy); if (!gl_FrontFacing) { n = -n; c = mix(c, uLin, lining); cR = .5; }"),
 ("kind: 'jacket', paint: `\n      float side =", "kind: 'jacket', paint: `\n      lining = smoothstep(9.6, 8.8, vG.y); float side ="),
 ("cloth(g, lapel, L, add2(suit, { folds: J, kind: 'suit' }));", "cloth(g, lapel, L, add2(suit, { folds: J, kind: 'suit', lin: L.suit }));"),
 # そでの付け根は、ふだん裏地の色で隠してある。手を組むと見えるので表の色にする
 ("    ['sl', 'sr'].forEach((k, j) => {\n      const F = [.0016, .0105, .006]; cloth(g, new Piece(G, k).all(44, 120)", "    this.arms = ['sl', 'sr'].map((k, j) => {\n      const F = [.0016, .0105, .006], arm = cloth(g, new Piece(G, k).all(44, 120)"),
 ("kind: 'plain', weave: 0, shadow: false, seed: suit.seed + j * 5 + 2 });\n    });", "kind: 'plain', weave: 0, shadow: false, seed: suit.seed + j * 5 + 2 }); return arm;\n    });"),
 (" const arm = this.g.s.bust && this.group.children.find(o => o.userData.k === 'sr'); if (arm) arm.userData.lin.set(p.tuck?.[1] ? '#082a5c' : '#04060b');   // 腕を横へ上げたときは、黒く隠しているそでの付け根も見える", ""),
 ("this.shape(p, q); this.g.tex.needsUpdate = true; const w = this.me.w;", "this.shape(p, q); this.g.tex.needsUpdate = true; const w = this.me.w; if (this.g.s.bust) this.arms.forEach((o, j) => o.userData.lin.set(j && p.tuck?.[1] || this.pull.value > .2 ? '#082a5c' : '#04060b'));   // 腕を上げると、黒く隠しているそでの付け根も見える"),
 ("/** 踊り手ひとり分の格子。帯ごとに 輪×列 の点を持つ */", """/** 手を頭のうしろに組むと、肩の布が首へ寄り、上えりの先が下がる。4.2秒の飾り線の画素から解いた [前の端からの列, 輪, 横(m), 縦(m)] を、上着の輪7〜12へ広げた表 */
const TUG = Array.from({ length: 6 }, (_, m) => Array.from({ length: 25 }, (_, j) => TUGS.reduce((a, [u, r, x, y]) => { const f = Math.exp(-(((j - u) / 1.7) ** 2) - (((m + 7 - r) / .75) ** 2)); return [a[0] + x * f, a[1] + y * f]; }, [0, 0])));

/** 踊り手ひとり分の格子。帯ごとに 輪×列 の点を持つ */""".replace('TUGS', '[[2.77, 9.37, -.0035, 0], [1.55, 9.93, .0022, .0013], [4.43, 10.57, -.0004, -.0349], [5.92, 11.09, -.0043, -.0106], [5.78, 11.57, -.0043, .0416], [3.18, 8.08, -.0069, -.0004], [4.05, 7.92, -.0008, .0046], [5.32, 8.09, -.0124, -.0074], [7.04, 8.33, -.0212, .0024], [9, 11.3, -.0295, .0380]]')),
 ("G.put('jacket', i, j, mad(v, Yc, cap * ([.045,", "const [gx, gy] = G.s.bust ? TUG[m][Math.min(j, 48 - j)] : [0, 0]; G.put('jacket', i, j, mad(mad(v, sx, cap * gx * Math.sign(dot(t, sx))), Yc, cap * (gy + [.045,"),
 ("* o + .030 * f * smooth(x, .08, .14)) + lift", "* o + .030 * f * smooth(x, .08, .14)) + lift"),
 ("Math.max(near * (.2 + .8 * bow), high * .42) * (1 - inv);", "Math.max(near * (.2 + .8 * bow), high * mix(.04, .42, p.hang ?? 1)) * (1 - inv);"),
]})
