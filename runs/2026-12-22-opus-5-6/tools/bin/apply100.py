# 正面の顔: 口の形・歯・舌・くちびる・目・まゆ・ひげの影・ひたいの光・前髪
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({
'face.js': [
 # あご先と下あごの継ぎ目をなだらかに
 ("mix(.022, .012, step(.003, chinZ)));", "mix(.022, .012, step(.003, chinZ)) + chinS);"),
 # 口角のとがった開き口
 ("o = pow(max(1. - pow(u, 2.3), 0.), .62), t = mix(", "o = mix(pow(max(1. - pow(u, 2.3), 0.), .62), pow(max(1. - u * u * u, 0.), 1.15), keen), t = mix("),
 ("v = (mouthY + corner - p.y) / H, D = max((pow(u, 2.3) + pow(v, 1.613) - 1.) / length(vec2(2.3 * pow(u, 1.3) / m.z, 1.613 * pow(v, .613) / H)), 0.);", "v = max((mouthY + corner - p.y) / H, .03 * keen), a = mix(2.3, 3., keen), b = mix(1.613, .87, keen), D = max((pow(u, a) + pow(v, b) - 1.) / length(vec2(a * pow(u, a - 1.) / m.z, b * pow(v, b - 1.) / H)), 0.);"),
 ("lipY = mix(lipY, mouthY - D * smoothstep(0., .35, v), big);", "lipY = mix(lipY, mouthY - D * mix(1., .80, keen) * smoothstep(0., .35, v), big);"),
 # 歯と舌
 ("vec3 inside(vec3 o, vec3 d) {", "float star = 0.;   // センターの正面だけ1。大写しがあるので、目・歯・まゆを細かく描く\nvec3 inside(vec3 o, vec3 d) {"),
 ("? mouthY - .0020 + .0070 * agape", "? mouthY - .0020 - .0034 * star * smoothstep(-.002, .003, lift) + .0070 * agape"),
 ("mouthY - .0018 - .40 * max(gapH - .011, 0.)", "mouthY - .0018 - mix(.40, .80, star) * max(gapH - .011, 0.)"),
 ("mix(mouthY - .0098 + .021 * jaw, tip - .0080, close)", "mix(mouthY - .0098 + .021 * jaw, tip - .0080, max(close, star))"),
 ("mix(smoothstep(-.16, mix(.06, .16, close), edge), 1., .8 * uHall) * mix(1., .5, smoothstep(.012, .03, ax))", "mix(smoothstep(mix(-.16, -.05, star), mix(.06, .16, close), edge), 1., .8 * uHall) * mix(1., .5, smoothstep(.012, .03, ax)) * mix(1., k == 0 ? .30 : .55, star * smoothstep(.0085, .0150, ax) * smoothstep(.012, .017, gapH)) * mix(1., 1.30, star) * mix(1., .10, star * smoothstep(.0120, .0175, ax))"),
 ("if (D > 0.) { float t = (-B - sqrt(D)) / A; vec3 h = m + n * t; col = mix(vec3(.36, .115, .115), vec3(.40, .180, .215), close)", "if (D > 0. && star * pucker < .3) { float t = (-B - sqrt(D)) / A; vec3 h = m + n * t; col = mix(mix(vec3(.36, .115, .115), vec3(.33, .105, .125), star), vec3(.40, .180, .215), close)"),
 # 目
 ("float iris = 1. - smoothstep(.0057, .0064, r), pup", "r /= 1. + .13 * star; white *= mix(1., .72, star); float iris = 1. - smoothstep(.0057, .0064, r), pup"),
 ("smoothstep(.0026, .0007, up) * step(0., up + .0004)", "smoothstep(mix(.0026, .0025, star), mix(.0007, .0009, star), up) * step(0., up + .0004)"),
 ("away = close * step(0., vLoc.x);", "away = close * step(0., vLoc.x); star = (1. - close) * (1. - uHall) * step(.9, shine);"),
 # まゆ
 ("eyeX browR sock conv close browL chinS'", "eyeX browR sock conv close browL chinS browS lidY keen'"),
 ("vec3 a = normalize(toHead * vec3(-.56, .17, .80)), b = normalize(toHead * vec3(.56, .17, .80));", "vec3 a = normalize(toHead * vec3(-.56, mix(.17, -.12, star), .80)), b = normalize(toHead * vec3(.56, mix(.17, -.12, star), .80));"),
 ("line = -.0017 + (.0009 + eyeT) * v", "line = lidY - .0017 + (.0009 + eyeT) * v"),
 (".35 * g(length(q.xy - vec2(.020, .019)), .008)", "mix(.35, .10, star) * g(length(q.xy - vec2(.020, .019)), .008)"),
 ("out_ * smoothstep(mix(.0012, .0017, close), .0002, lo)", "out_ * smoothstep(mix(mix(.0012, .0024, star), .0017, close), .0002, lo)"),
 ("browL: .0500, chinS: 0, brow0", "browL: .0500, chinS: 0, browS: .0105, lidY: 0, keen: 0, brow0"),
 ("(q.x - mix(.0105, .0050, close)) /", "(q.x - mix(browS, .0050, close)) /"),
 (".0012, smoothstep(.55, 1., t)) * mix(1., .70, close);", ".0012, smoothstep(mix(.55, .80, star), 1., t)) * mix(1., .70, close) * mix(1., 1.25, star * smoothstep(.30, .65, t));"),
 ("* smoothstep(-.05, .24, bt + .10 * v) * smoothstep(1.0, .74, bt)", "* smoothstep(-.05, mix(.24, .40, star), bt + mix(.10, .02, star) * v) * smoothstep(1.0, mix(.74, .88, star), bt)"),
 ("(.92 + mix(.45, .16, close) * (bh - .42))", "(.92 + mix(.45, .16, close) * (bh - .42)) * mix(1., .55, star * smoothstep(-.2, 1.2, v))"),
 # くちびるの縦じわと色、鼻の穴、ひたいの光
 ("vec3 lc = uLip * (.80 + .34 * noise(", "vec3 lc = uLip * (mix(.80, .91, star) + mix(.34, .10, star) * noise("),
 ("mix(vec3(.80, .74, .72), vec3(.94, .84, .66), close) : vec3(1.))", "mix(mix(vec3(.80, .74, .72), vec3(.66, .56, .56), star), vec3(.94, .84, .66), close) : vec3(1.))"),
 ("smoothstep(.0046, .0022, length((vec2(q.x, r.y) - vec2(.0092 + .10 * (r.y - noseY), noseY + .0012)) * vec2(.92, 1.75)))", "smoothstep(.0046, .0022, length((vec2(q.x, r.y) - vec2(.0092 + .10 * (r.y - noseY), noseY + .0012)) * mix(vec2(.92, 1.75), vec2(.80, 1.35), star)))"),
 (".34 * g(length((q.xy - vec2(.020, .040)) * vec2(.7, 1.)), .020)", "mix(.34 * g(length((q.xy - vec2(.020, .040)) * vec2(.7, 1.)), .020), .50 * g(length((q.xy - vec2(.0275, .045)) * vec2(1.3, .70)), .016), star)"),
 ("hCR = mix(.23, .34, smoothstep(.024, .018, al2));", "hCR = mix(mix(.23, .34, smoothstep(.024, .018, al2)), .55, star * smoothstep(.012, .028, r.y));"),
 ("hall: { open: .45, faceW: 1.03,", "hall: { open: .45, browP: .58, browS: .0105, lidY: 0, keen: 0, faceW: 1.03,"),
 ("clamp(oil, 0., 1.) * hAO * hAO * shine *", "clamp(oil, 0., 1.) * hAO * hAO * shine * (1. - .85 * star * g(length((q.xy - vec2(.031, .013)) * vec2(.8, 1.)), .011)) *"),
 # ひげの影は鼻の下の左右と口のわきに濃く、あごは薄い
 ("stubble * max(jawz * .85, lipz * 1.2) * (.70 + .5 * hair));", "stubble * max(jawz * .85, lipz * 1.2) * (.70 + .5 * hair) * (1. - star)); { float mid2 = (mouthY + noseY) * .5; c = mix(c, c * vec3(.56, .54, .52), star * stubble * step(.05, r.z) * min(1., g(length((vec2(q.x, r.y) - vec2(.0150, mid2 + .0005)) * vec2(.72, 1.)), .0080) + .75 * g(length(vec2(q.x, r.y) - vec2(mouthW + .0055, mouthY + .0030)), .0085) + .22 * jawz) * (.82 + .30 * hair)); c *= mix(vec3(1.), vec3(.94, .97, .92), star * jawz); }"),
 (".30 * g(length(q.xy - vec2(0., chinY + .012)), .014);", "mix(.30, .08, star) * g(length(q.xy - vec2(0., chinY + .012)), .014);"),
 ("mix(1., mix(1.22, .86, shine), smoothstep(-.06, -.10, r.y))", "mix(1., mix(mix(1.22, .86, shine), 1.10, star), smoothstep(-.06, -.10, r.y)); c *= mix(vec3(1.), vec3(.92, 1.03, 1.16), star * smoothstep(-.05, -.09, r.y))"),
 # くちびるは口角へ向けて細くなり、口角の外へ短いすじが続く
 ("top = mouthY + lipU * bow * pow(max(1. - pow(u, 2.2), 0.), .8), bot = mouthY - lipD * mix(pow(max(1. - pow(u, 2.4), 0.), .62),", "top = mouthY + lipU * bow * pow(max(1. - pow(u, 2.2), 0.), mix(.8, 1.05, star)), bot = mouthY - lipD * mix(pow(max(1. - pow(u, 2.4), 0.), mix(.62, 1.15, star)),"),
 ("  // 食堂で口のまわりに付いたたれ", "  c *= mix(vec3(1.), vec3(.42, .32, .30), star * thin(length(max(vec2(abs(p.x) - m.z - .0050, 0.), 0.)) + abs(p.y - mouthY - corner + .10 * max(abs(p.x) - m.z, 0.)), .0008) * smoothstep(-.0030, .0005, abs(p.x) - m.z) * step(.06, r.z));\n  // 食堂で口のまわりに付いたたれ"),
 # センターの正面の値。食堂と横顔は今までの値のまま
 ("brow0: 0.018, brow1: 0.0234, brow2: 0.0168, browT: 1.50, browD: 1.35, shine: 1, stubble: .55, skin: '#b18073', lip: '#a35a59', side: {", "brow0: .0165, brow1: .0225, brow2: .0108, browP: .70, browS: .0065, lidY: -.0026, keen: 1, browT: 1.10, browD: 1.08, shine: 1, stubble: 1, skin: '#b18073', lip: '#9c4d54', side: { browP: .58, browS: .0105, lidY: 0, keen: 0, stubble: .55,"),
],
'body.js': [
 # 頭のうしろに回した手は、頭のかげで暗くなる
 ("uniform vec3 uCol; varying vec3 vP; vec3 cN;", "uniform vec3 uCol, uHead; varying vec3 vP; vec3 cN;"),
 ("n2(q.zx * 900.))); cN = normalize((viewMatrix", "n2(q.zx * 900.))); { float sh = smoothstep(.090, .190, length(p - uHead)); cAO *= mix(.35, 1., sh); c *= mix(vec3(.60, .46, .40), vec3(1.), sh); } cN = normalize((viewMatrix"),
 ("this.H = new THREE.Matrix4();\n", "this.H = new THREE.Matrix4(); this.shade = new THREE.Vector3();\n"),
 ("uCol: { value: this.tint } };\n    const fix", "uCol: { value: this.tint }, uHead: { value: this.shade } };\n    const fix"),
 ("[0, 1].forEach(j => { this.hands[j].update(", "[0, 1].forEach(j => { const back = dot(sub(p.W[j], p.HC), qrot(p.qH, [0, 0, 1])) < .03; this.hands[j].shade.set(p.HC[0], back ? p.HC[1] : 99, p.HC[2]); this.hands[j].update("),
 ("line: [.073, .070, .061, .030, .008, -.006, -.018, -.025, -.030, -.066, -.080]", "gloss: 2.4, ang: [0, 30, 46, 51, 58, 69, 76, 82, 108, 130, 180], line: [.073, .072, .067, .054, .031, .020, .000, -.022, -.030, -.066, -.080]"),
 ("{ ...HAIR[2], floor: .22,", "{ ...HAIR[2], gloss: 1, ang: undefined, floor: .22,"),
 ("const HAIR3 = { ...HAIR[2],", "const HAIR3 = { ...HAIR[2], gloss: 1,"),
 ("f = smooth(u, 50, 34) * smooth(y - .07, .024, .004), e = smooth(u, 34, 48) * smooth(u, 74, 60) * smooth(y, .085, .05)", "f = smooth(u, 60, 46) * smooth(y - .07, .024, .004), e = smooth(u, 45, 54) * smooth(u, 80, 68) * smooth(y, .085, .05)"),
 ("r = 1 - .42 * smooth(Math.abs(p[0]), .018, .066), jag", "r = 1 - .42 * smooth(Math.abs(p[0]), .018, .066), hang = f > .4 && rnd() < .38, sd = smooth(u, 56, 78) * smooth(u, 150, 125) * smooth(Math.abs(p[0]), .020, .045), k = .4 + .6 * rnd(), stray = sd > 0 && rnd() < .14, jag"),
 (".0018 + (.0030 + .0165 * t * r + .018 * bk) * (.4 + .6 * rnd()) + .004 * f + w * .006, w ?", "sd > 0 ? q => .0018 + (.0030 + mix(.0165 * t * r + .018 * bk, (.0195 - .0040 * smooth(q[1], .098, .122)) * smooth(q[1], -.035, .012), sd)) * k : .0018 + (.0030 + .0165 * t * r + .018 * bk) * k + .004 * f + w * .006, stray ? .08 : w ?"),   # 横の厚みは高さで決まる。動画の正面の輪かくから読んだ
 ("(.7 + .15 * bk + (.5 - .3 * bk) * rnd()), add(add(flow(p, n, .10),", "(.7 + .15 * bk + (.5 - .3 * bk) * rnd()) * (hang ? 1.15 : 1), hang ? add(mul(n, .30), [bell() * .35 - .12, -.9, .30]) : add(add(flow(p, n, .10),"),
 ("uniforms: { uCol: { value: col(H.color) },", "uniforms: { uCol: { value: col(H.color) }, uGloss: { value: H.gloss || 1 },"),
 ("  vGlow = vec3(0.);", "  vGlow = step(1.5, uGloss) * (vec3(.0080, .0090, .0120) * smoothstep(.050, .105, at.y) + smoothstep(.045, .080, at.z) * smoothstep(.100, .080, at.y) * vec3(.020, .012, .010));"),
 ("uniform float uPx, uWide; varying vec3 vT", "uniform float uPx, uWide, uGloss; varying vec3 vT"),
 ("uniform vec3 uCol, uKey, uRim; uniform float uLit;", "uniform vec3 uCol, uKey, uRim; uniform float uLit, uGloss;"),
 ("* .010 * (.4 + 1.2 * vS.y);", "* .010 * (.4 + 1.2 * vS.y); float gl = mix(1., uGloss, smoothstep(.55, .92, sky)); hi *= gl;"),
 (", .5) * .006 * sky *", ", .5) * .006 * gl * sky *"),
],
})
