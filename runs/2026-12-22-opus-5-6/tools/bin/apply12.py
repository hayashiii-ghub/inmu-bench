exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({'face.js':[
 ("n = mix(mix(2.6, 4., flat), mix(2., 3., flat), smoothstep(-.038, -.085, p.y));","n = mix(mix(3.4, 4., flat), mix(2., 3., flat), smoothstep(-.034, -.085, p.y));"),
 ("float k = heel * min(t, 1.), zc","float k = heel * smoothstep(0., 1., t), zc"),
 ("* mix(.55, 1., shine);","* mix(.34, 1., shine);"),
 ("c = mix(c, mix(scalp, uHair * .8, 1. - uScalp.y), sc * uScalp.x);","c = mix(c, mix(scalp, uHair * .8, 1. - uScalp.y) * mix(1., .55, uHall), sc * mix(uScalp.x, 1., .7 * uHall));"),
 ("browT: 1, stubble: .12, shine: .45,","browT: 1, stubble: .12, shine: .2,"),
 ],
 'body.js':[
 ("(m - c) * (c < m ? 1 : flat)","(m - c) * (c < m ? 1 : flat * smooth(q[1], -.080, -.045))"),
 # 人1: 真ん中で分け、顔の横に沿って落ち、えりの所で内へ入る
 ("""style: (p, n, a, y) => { const s = Math.sign(p[0] - .006) || 1, f = smooth(Math.abs(a), 80, 30) * smooth(y, .02, .06); return [mix(.112, .108, f) * (.90 + .16 * rnd()), add(add(flow(p, n), mul(n, .10 + .45 * f)), [s * (1.5 + 1.2 * smooth(Math.abs(p[0]), .02, 0)) * f, .20 * f, .05 * f]), 16 - 3 * f, .0030, .005 + .012 * rnd()]; } },""",
  """style: (p, n, a, y) => { const s = Math.sign(p[0] - .006) || 1, f = smooth(Math.abs(a), 80, 30) * smooth(y, .02, .06); return [mix(.150, .158, f) * (.86 + .20 * rnd()), add(add(flow(p, n), mul(n, .15 + .35 * f)), [s * (1.0 + 1.0 * smooth(Math.abs(p[0]), .02, 0)) * f, .15 * f, .05 * f]), 22, .0030, .010 + .014 * rnd(), .30]; } },"""),
 # 人5: 丸い頭の形に沿う短い髪
 ("""style: (p, n, a, y) => { const t = smooth(y, .025, .085), f = smooth(Math.abs(a), 60, 30) * smooth(y - .066, .022, .002); return [mix(mix(.008, .040, t), .036, f) * (.75 + .4 * rnd()), add(add(flow(p, n, -.35), mul(n, mix(.2, .5, t) + .45 * f)), [.35 * f + bell() * .12, .45 * f, 0]), mix(4, 5, t), .001, .002 + (.004 + .0165 * t) * (.4 + .6 * rnd()), .5]; } },
];""",
  """style: (p, n, a, y) => { const t = smooth(n[1], .10, .85), f = smooth(Math.abs(a), 60, 30) * smooth(y - .066, .022, .002); return [mix(mix(.009, .036, t), .030, f) * (.75 + .4 * rnd()), add(add(flow(p, n, -.35), mul(n, mix(.2, .5, t) + .45 * f)), [.35 * f + bell() * .16, .45 * f, 0]), mix(4, 5, t), .001, .0025 + (.004 + .0165 * t) * (.4 + .6 * rnd()), .5]; } },
];
/** 食堂での髪。屋上とは整え方がちがう人の分 */
const HAIR2 = [
  { ...HAIR[0], clump: .22, line: [.082, .074, .060, .038, .004, -.028, -.045, .012, .012, -.055, -.080],
    style: (p, n, a, y) => { const s = Math.sign(p[0] - .014) || 1, f = smooth(Math.abs(a), 80, 30) * smooth(y, .02, .06); return [mix(.112, .118, f) * (.92 + .12 * rnd()), add(add(flow(p, n), mul(n, .10 + .30 * f)), [s * (1.0 + 1.0 * smooth(Math.abs(p[0] - .014), .02, 0)) * f, .15 * f, .05 * f]), 22, .0012, .007 + .009 * rnd(), .45]; } },
  { ...HAIR[1], color: '#35200f', n: 15000, k: 9, clump: .5, line: [.070, .066, .056, .040, .022, .006, -.006, .022, .024, -.036, -.055],
    style: (p, n, a, y) => { const u = Math.abs(a), t = smooth(n[1], .05, .85), s = p[0] < .026 + .01 * bell() ? -1 : 1, f = smooth(u, 62, 30) * smooth(y - .064, .034, .004); return [mix(mix(.013, .042, t), .046, f) * (.75 + .4 * rnd()), add(add(flow(p, n, .25), mul(n, mix(.22, .5, t) + .35 * f)), [s * .55 * f + bell() * .10, .40 * f - .5 * (1 - t), .05 * f]), mix(5, 6, t) + 3 * f, .002, .003 + (.004 + .015 * t) * (.4 + .6 * rnd()), .5]; } },
  { ...HAIR[2], n: 13000, k: 6, clump: .35, line: [.064, .063, .056, .042, .022, .000, -.018, .012, .016, -.050, -.072],
    style: (p, n, a, y) => { const t = smooth(n[1], .05, .9), f = smooth(Math.abs(a), 70, 30) * smooth(y - .062, .030, .002); return [mix(.009, .026, t) * (.8 + .35 * rnd()), add(add(flow(p, n, .15), mul(n, .45)), [bell() * .15, -.15 * f, .25 * f]), 6, .001, .003 + (.003 + .013 * t) * (.5 + .5 * rnd()), .5]; } },
];"""),
 ("window.BODY = { LOOK, HAIR,","window.BODY = { LOOK, HAIR, HAIR2,"),
 ("float hi = pow(clamp(s1 + sh, 0., 1.), 42.) * .05 + pow(clamp(s1 - .03 + sh, 0., 1.), 9.) * .055","float hi = pow(clamp(s1 + sh, 0., 1.), 42.) * .035 + pow(clamp(s1 - .03 + sh, 0., 1.), 9.) * .030"),
 ],
 'stage.js':[("d.hair.material.uniforms.uLit.value = 1;","d.hair.material.uniforms.uLit.value = 1; d.hair.visible = true; if (d.hair2) d.hair2.visible = false;")],
 'hall.js':[
 ("d.hair.material.uniforms.uPx.value = 1.1 * tan * 2 / rows; d.hair.material.uniforms.uLit.value = .42; }",
  "const H2 = BODY.HAIR2[f.L.who]; if (H2 && !d.hair2) d.head.add(d.hair2 = makeHair(H2, FACE.KEYS[0])); const hair = d.hair2 || d.hair; d.hair.visible = hair === d.hair; hair.visible = true; hair.material.uniforms.uPx.value = 1.1 * tan * 2 / rows; hair.material.uniforms.uLit.value = .42; }"),
 # 動画から読んだ体と頭の向きは「カメラから見た向き」なので、画面の端の人ほど世界の向きへ直す
 ("const act = keys => {\n","const act = (keys, seen) => {\n  const face = (n, a, p) => seen ? [a[0] + Math.atan2(-p[0], dolly(n)[0] - p[2]) * 360 / TAU, a[1], a[2]] : a;\n"),
 ("for (const m of 'celrp') if (k[m]) s[m] = px(n, ...k[m]); return [n, s]; })","for (const m of 'celrp') if (k[m]) s[m] = px(n, ...k[m]); return [n, { ...s, b: face(n, s.b, s.c), h: face(n, s.h, s.e) }]; })"),
 ("const play = act(L.keys),","const play = act(L.keys, !L.scarf),"),
 # 生地: 額からあごまでの、角の丸い四角
 ("A = lin('#a98a72'), B = lin('#6f5340')","A = lin('#b99a83'), B = lin('#8d6c58')"),
 ("x = Math.cos(a) * .058 * k * s + .006, y = Math.sin(a) * .092 * k * s,","sq = (Math.abs(Math.cos(a)) ** 3.2 + Math.abs(Math.sin(a)) ** 3.2) ** (-1 / 3.2), x = Math.cos(a) * .052 * sq * k * s + .008, y = Math.sin(a) * .086 * sq * k * s - .004,"),
 ("k = 1 + .045 * Math.sin(a * 3 + 1) + .035 * Math.sin(a * 7 + 2) + .028 * Math.sin(a * 17) + .022 * Math.sin(a * 29 + 1),","k = 1 + .035 * Math.sin(a * 3 + 1) + .020 * Math.sin(a * 7 + 2) + .012 * Math.sin(a * 17) + .008 * Math.sin(a * 29 + 1),"),
 (".0022 * b); const t = A.clone()",".0013 * b); const t = A.clone()"),
 ("[1000, { c: [1385, 306, .34], p: [1448, 753, .33], b: [-102, 2, 0], e: [1344, 192, .38], h: [-100, 5, 0],","[1000, { c: [1385, 306, .34], p: [1448, 753, .33], b: [-112, 2, 0], e: [1344, 192, .38], h: [-122, 5, 0],"),
 ("b: [-86, 2, 0], e: [1380, 187, .42], h: [-84, 5, 0],","b: [-90, 2, 0], e: [1380, 187, .42], h: [-96, 5, 0],"),
 ]})
