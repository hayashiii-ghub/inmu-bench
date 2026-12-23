# えり・飾り線・シャツの前立てとしわ・ベルト・場面ごとの色とぼかし
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({
'body.js': [
 # 下えり: 24.0秒と4.2秒の画素から
 ("const edge = [[.080, -.235], [.100, -.18], [.119, -.11], [.131, -.044], [.1385, .008], [.1415, .052]].map(at)", "const edge = [[.0665, -.243], [.088, -.182], [.108, -.126], [.121, -.090], [.1300, -.049], [.1372, -.004], [.1405, .030], [.1410, .050]].map(at)"),
 ("yoke = [[.1425, .0355], [.158, .027], [.171, .0188], [.189, .029], [.2064, .0377]].map(at)", "yoke = [[.1418, .0440], [.158, .0355], [.1735, .0280], [.192, .0360], [.2110, .0430]].map(at)"),
 ("cords.cord([[.15, r0 - .7, .0008], [.15, r0 - .1, .002], ...edge,", "cords.cord([[.12, r0 - .5, .0008], ...edge,"),
 # シャツのえり
 ("    const geo = k0 => {\n    const F = [[0, .160, -.074], [.040, .157, -.062], [.0615, .146, -.020], [.0650, .126, .018], [.0600 - .007 * k0, .100, .050 + .008 * k0], [.0430 - .026 * k0, .068 - .004 * k0, .068 + .012 * k0]];\n    const E = [[0, .116, -.088], [.050, .113, -.072], [.0775, .100, -.018], [.0835, .082, .026], [.0800 - .010 * k0, .058, .060 + .010 * k0], [.0660 - .024 * k0, .031 - .008 * k0, .084 + .014 * k0]], B = [[0, .122, -.070], [.042, .120, -.057], [.0625, .110, -.016], [.0645, .090, .022], [.0560 - .007 * k0, .066, .052 + .008 * k0], [.0360 - .024 * k0, .040 - .004 * k0, .076 + .010 * k0]];",
  "    const geo = (F, E, B) => {"),
 ("return q; }, q = geo(0), shut = geo(1).attributes; q.morphAttributes = { position: [shut.position], normal: [shut.normal] };",
  """return q; }, back = [[[0, .160, -.074], [.040, .157, -.062]], [[0, .116, -.088], [.050, .113, -.072]], [[0, .122, -.070], [.042, .120, -.057]]], shape = (...S) => geo(...S.map((v, i) => [...back[i], ...v]));
    // ふだん・腕を前へ出したとき・手を頭のうしろに組んだとき
    const q = shape([[.0615, .149, -.020], [.0640, .132, .018], [.0565, .110, .046], [.0462, .090, .062]], [[.0775, .102, -.018], [.0860, .085, .026], [.0862, .067, .054], [.0800, .050, .073]], [[.0610, .112, -.016], [.0620, .096, .022], [.0515, .075, .055], [.0355, .054, .0770]]);
    const alt = [shape([[.0615, .146, -.020], [.0650, .126, .018], [.0530, .100, .058], [.0170, .064, .080]], [[.0775, .100, -.018], [.0835, .082, .026], [.0700, .058, .070], [.0420, .023, .098]], [[.0625, .110, -.016], [.0645, .090, .022], [.0490, .066, .060], [.0120, .036, .086]]),
      shape([[.0600, .157, -.020], [.0628, .149, .015], [.0575, .130, .043], [.0470, .109, .062]], [[.0690, .122, -.018], [.0668, .114, .026], [.0672, .090, .052], [.0668, .063, .076]], [[.0590, .122, -.016], [.0600, .114, .020], [.0490, .099, .052], [.0341, .082, .078]])].map(g => g.attributes);
    q.morphAttributes = { position: alt.map(a => a.position), normal: alt.map(a => a.normal) };"""),
 ("if (this.fold) this.fold.morphTargetInfluences[0] = near;", "if (this.fold) { const m = this.fold.morphTargetInfluences; m[0] = near; m[1] = this.pull.value = cap; }"),
 ("[rib(-.045), p.qC, .168, .108, .004], [rib(-.01), p.qC, .148, .096, .07],", "[rib(-.045), p.qC, .168, .108, .001], [rib(-.01), p.qC, .148, .096, .045],"),
 ("[rib(.07), p.qC, .069, .067, .72]].forEach", "[rib(.07 + .018 * cap), p.qC, .069, .067, .72]].forEach"),
 ("X(f, a), Z(f, d), g * (1 - .75 * near)));", "X(f, a), Z(f, d), g * (1 - .75 * near) * (1 - .40 * cap)));\n    for (const [i, k] of [[9, .024], [8, .008]]) for (let j = 0; j <= 40; j++) { const v = G.get('shirt', i, j), m = Math.min(j, 40 - j); if (m < 7) G.put('shirt', i, j, mad(v, Yc, -k * cap * smooth(m, 7, 0))); }   // えりぐりは前へ向けて下がる"),
 # シャツ: 中央の前立て、ベルトの中央へ集まるしわ
 ("SF = [.0034, .0125, .0100];", "SF = [.0034, .0125, .0100]; this.pull = { value: 0 };"),
 ("smoothstep(8., 2., vG.y); if (!gl_FrontFacing) cAO *= .5;' }));", """smoothstep(8., 2., vG.y); if (!gl_FrontFacing) cAO *= .5;
      if (uPull > 0.) { float sg = vG.x < 20. ? 1. : -1., wx = (vG.x < 20. ? vG.x : 40. - vG.x) * .0233, sd = uPull * smoothstep(.03, .12, wx); vec2 fp = vec2(wx * .90 - q.y * .43, wx * .43 + q.y * .90), fk = vec2(74., 8.); float fd = n2(fp * fk + sg * 3.), fx = (n2((fp + vec2(e, 0.)) * fk + sg * 3.) - fd) / (e * 74.); hx += sg * sd * 1.5 * fx; hy -= sd * .7 * fx; c *= 1. - sd * .42 * smoothstep(.15, -.75, fd); c *= 1. - .55 * uPull * smoothstep(.095, .165, wx); }' }));""".replace('\n      ', ' ')),
 ("patch(6, 60, (s, t) => [s * 1.75, t * 5.0, .0022 * smooth(s, 0, .12) * smooth(s, 1, .88) + .0003])", "patch(6, 60, (s, t) => [(s - .5) * 1.12, t * 4.9, .0016 * smooth(s, 0, .12) * smooth(s, 1, .88) * smooth(t, 1, .96) + .0004])"),
 ("vec4 cell(ivec2 c) { ivec2 n = ivec2(uAt.z, uAt.y); c.x = uAt.w > .5 ? (c.x + n.x) % n.x : clamp(c.x, 0, n.x);", "vec4 cell(ivec2 c) { ivec2 n = ivec2(uAt.z, uAt.y); c.x = uAt.w > .5 ? (c.x + n.x) % n.x : uAt.w > 0. ? c.x + (c.x < 0 ? n.x : c.x > n.x ? -n.x : 0) : clamp(c.x, 0, n.x);"),
 ("vFlat = uAt.w > .5 ? smoothstep(0., .03, min(aP.x, uAt.z - aP.x) * aR.x) : 1.;", "vFlat = uAt.w > 0. ? smoothstep(0., .03, min(abs(aP.x), uAt.z - aP.x) * aR.x - (1. - uAt.w) * .02) : 1.;"),
 ("s.open ? 0 : 1) }, uW:", "s.open ? piece.k === 'shirt' ? .25 : 0 : 1) }, uW:"),
 ("const c = open ? clamp(i + x - 1, 0, cols) :", "const m = i + x - 1, c = k === 'shirt' ? m + (m < 0 ? cols : m > cols ? -cols : 0) : open ? clamp(m, 0, cols) :"),
 ("for (const r of [.5, 1.35, 2.2, 3.05, 3.9]) sb.disc(.85, r, .0056, .002, .0019);", "for (const r of [1.07, 1.72, 2.55, 4.35]) sb.disc(0, r, .0050, .0014, .0016);"),
 # ベルトは黒革。中央は銀の枠
 ("cloth(g, belt, L, { color: '#0c0b0d', rough: .38, spec: 1,", "cloth(g, belt, L, { color: '#060506', rough: .5, spec: .28,"),
 ("[-bx, 6.64], [-bx, 5.50]].map(([x, y]) => [x + 32, y]), .0015, .0078, 9)", "[-bx, 6.64], [-bx, 5.50]].map(([x, y]) => [x + 32, y]), .0023, .0078, 9)"),
 ("{ color: '#77797d', rough: .34, spec: 1.1, kind: 'metal'", "{ color: '#a9a8a4', rough: .34, spec: 1.1, kind: 'metal'"),
 ("shirt: '#dfe1e7', nape: .006, gloss: .72, pants: '#04265a'", "shirt: '#d5d4e0', nape: .006, gloss: .72, pants: '#03204c'"),
 ("const mat = this.fold.material.clone(); mat.vertexColors = true;", "const mat = this.fold.material.clone(); mat.color.set('#dfe1e7'); mat.vertexColors = true;"),
 # しわの強さを布へ渡す
 ("uniform vec3 uCol, uLin, uSheen; uniform vec4 uFab;", "uniform vec3 uCol, uLin, uSheen; uniform float uPull; uniform vec4 uFab;"),
 ("uSheen: { value: col(o.sheen || '#000') }, uFab:", "uSheen: { value: col(o.sheen || '#000') }, uPull: o.pull || { value: 0 }, uFab:"),
 ("kind: 'shirt', paint: 'float dr", "kind: 'shirt', pull: this.pull, paint: 'float dr"),
 ("tone(skin, rest = skin, shine, dye = [1, 1, 1]) {", "tone(skin, rest = skin, shine, dye = [1, 1, 1], hand = rest) {"),
 ("const t = k ? rest : skin;", "const t = k > 1 ? hand : k ? rest : skin;"),
],
'stage.js': [
 ("const BLUR = [[0, 6], [.6, 8], [1.4, 34], [4.04, 34], [4.05, 7], [8.03, 7],", "const BLUR = [[0, 5], [.7, 6], [1, 9], [1.6, 20], [4.04, 22], [4.05, 5], [8.03, 5],"),
 ("const LIGHT = [[0, .72], [4.04, .72],", "const LIGHT = [[0, .77], [4.04, .77],"),
 ("(side ? [.81, .79, .80] : [1, 1, 1])); scene.fog.density", "(side ? [.81, .79, .80] : linked || b >= 8.04 ? [1, 1, 1] : b < 4.05 ? [.9, .94, .93] : [1.24, 1.14, 1.12])); scene.fog.density"),
 ("if (i === 2 && !linked && b < 4.05) d.tone([.84, .72, .63], [1, 1, 1], .30);", "if (i === 2 && !linked && b < 4.05) d.tone([.84, .72, .63], [.72, .60, .52], .12, [.6, .85, .92], [.95, 1.15, 1.25]); else if (i === 2 && !linked && b < 8.04) d.tone(TAN[i], undefined, .16, [.7, 1.5, 1.5]);"),
 ("const SKYLINE = [[0, 1, 0, 0], [11.5, 1, 0, 0],", "const SKYLINE = [[0, 1, 0, 2], [4.04, 1, 0, 2], [4.05, 1, 0, 0], [11.5, 1, 0, 0],"),
 ("scene.fog.density = side ? .017 : .00045; scene.fog.color.setRGB(...(side ? [.166, .160, .178] : [.58, .61, .65]));", "const first = !linked && b < 4.05; scene.fog.density = side ? .017 : first ? .011 : .00045; scene.fog.color.setRGB(...(side ? [.166, .160, .178] : first ? [.050, .062, .060] : [.58, .61, .65]));   // 最初のカットの街は、動画では暗く沈んで見える"),
 ("TAN[i], undefined, i === 2 ? .30 : 0);", "TAN[i], undefined, i === 2 ? .16 : 0, i === 2 ? [.5, .80, .78] : undefined);"),
],
})
