exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({
'dance.js':[
 ("  for (const a of ['aL', 'aR']) if (s[a][2] < -.04) { s[a] = [s[a][0] - deep * smooth(-s[a][2], .04, .1), ...s[a].slice(1)]; if (deep > .04) s[a].splice(3, 3, 1, -.15, .55); }",
  "  for (const a of ['aL', 'aR']) if (s[a][2] < -.04) s[a] = deep > .04 ? [...add(s[a], GRIP[i][a]), 1, ...GRIP[i][a].slice(3), ...s[a].slice(9)] : [s[a][0] - deep * smooth(-s[a][2], .04, .1), ...s[a].slice(1)];"),
 ("大写しの2人はひじが前へ出る\n","大写しの2人は GRIP で合わせる\n"),
 ("/** 拍 b のときの i 番目の踊り手の全身。",
  "// 大写しの2人の、動画の画面位置に合わせた手首のずれ [外, 上, 前]、ひじの張る向き [上, 前]、指先の向き\nconst GRIP = { 1: { aL: [-.062, .015, .066, -1.53, -1.15, -1, -.02, -.24], aR: [.030, -.011, .060, .13, -.60, -.9, 0, -.42] }, 3: { aL: [.040, .008, .099, -2.26, -.17, -.9, 0, -.42], aR: [-.043, .029, .055, -2.06, -1.09, -1, -.02, -.24] } };\n\n/** 拍 b のときの i 番目の踊り手の全身。"),
],
'body.js':[
 ("    // 腕を上げると、えりの外側の肩先だけが盛り上がる。えりと首まわりは形を保って少し下がる\n    this.sink = .014 * raise; this.up = up;\n    if (lift + raise > .002) for (let i = 7; i < 13; i++) for (let j = 0; j <= 48; j++) { const v = G.get('jacket', i, j), x = Math.abs(dot(sub(v, p.C), sx)) / w, m = i - 7; G.put('jacket', i, j, mad(v, Yc, (raise * [.045, .045, .030, .012, .006, 0][m] + lift * [0, .4, .9, 1, .9, .5][m]) * smooth(x, .11, .17) - (m ? this.sink : 0) * (1 - smooth(x, .11, .15)))); }",
  "    // 手を頭のうしろへ回すと、肩先が盛り上がり、前身ごろがえりごと持ち上がる。首まわりは少し下がる\n    const cap = raise * (1 - near); this.sink = .020 * cap; this.up = up;\n    if (lift + cap > .002) for (let i = 7; i < 13; i++) for (let j = 0; j <= 48; j++) { const v = G.get('jacket', i, j), t = sub(v, p.C), x = Math.abs(dot(t, sx)) / w, m = i - 7, o = smooth(x, .10, .18), f = smooth(dot(t, fw), .01, .07) * [.5, 1, 1, .9, .3, 0][m]; G.put('jacket', i, j, mad(v, Yc, cap * ([.045, .045, .030, .012, .006, 0][m] * o + .030 * f * smooth(x, .08, .14)) + lift * Math.max(f, [0, .4, .9, 1, .9, .5][m] * o) - (m ? this.sink : 0) * (1 - Math.max(f, smooth(x, .11, .15))))); }"),
],
'stage.js':[
 ("crew[3].head.userData.U.uScalp.value.x = solo ? .32 : .62;","crew[3].head.userData.U.uScalp.value.x = solo ? .60 : .90;"),
 ("c *= vec3(.40, .62, .64);","c *= vec3(.50, .64, .67);"),
 ("seam * .34","seam * .45"),
 ("exp(-s * 1.05)","exp(-s * .60)"),
],
'hall.js':[],
})
