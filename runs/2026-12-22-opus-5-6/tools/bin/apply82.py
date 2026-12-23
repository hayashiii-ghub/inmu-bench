exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({
'face.js':[
 # 口と目のふちを1画素でなじませる
 ("vec3 m = mouthEdge(p.x);\n  if (abs(p.x) < m.z && p.y < m.x && p.y > m.y && p.z > .06 && gapH > .0008) { vec3 c = inside(p - d * .045, d); hRim = 0.; hAO = smoothstep(0., .0040, m.x - p.y) * smoothstep(0., .0025, p.y - m.y) * .75 + .25; return c; }",
  "vec3 m = mouthEdge(p.x);\n  // 口と目のふちは、内側の色を1画素の幅で肌へなじませる\n  float aa = max(fpx, .00006), cov = 0., mi = p.z > .06 && gapH > .0008 && abs(p.x) < m.z ? min(m.x - p.y, p.y - m.y) : -1.; vec3 cI = vec3(0.), nI = vec3(0.), sI = vec3(0.);\n  if (mi > -aa) { cov = smoothstep(-aa, aa, mi); cI = inside(p - d * .045, d); hAO = smoothstep(0., .0040, m.x - p.y) * smoothstep(0., .0025, p.y - m.y) * .75 + .25; }"),
 ("  if (in_ > 0.) { hRim = 0.; return eyeball(p, d, side, e, lid); }",
  "  if (in_ > -aa) { cov = smoothstep(-aa, aa, in_); cI = eyeball(p, d, side, e, lid); }\n  if (cov > .99) { hRim = 0.; return cI; } nI = hN; sI = vec3(hR, hAO, hSpec); hGlow *= cov;"),
 (" + soft * .05); hN = normalize(hN + pore * .13 * (1. - .6 * lips) + soft * .06);\n  return c;",
  " + soft * .05); hN = normalize(hN + pore * .13 * (1. - .6 * lips) + soft * .06);\n  if (cov > 0.) { c = mix(c, cI, cov); hN = normalize(mix(hN, nI, cov)); hR = mix(hR, sI.x, cov); hAO = mix(hAO, sI.y, cov); hSpec = mix(hSpec, sI.z, cov); hCoat *= 1. - cov; hRim *= 1. - cov; }\n  return c;"),
 # 食堂の口の中と歯
 ("vec3(1.02, .95, .88) * mix(1., 1.5, uHall)","vec3(1.02, .95, .88) * mix(1., .95, uHall)"),
 ("vec3 col = vec3(.030, .007, .006); float th = jaw,","vec3 col = vec3(.030, .007, .006) * mix(1., 1.9, uHall); float th = jaw,"),
 # 食堂の目: 白目と、上まぶたの影
 (" * mix(.24, 1., shine) * mix(1., .5, uHall);"," * mix(.24, 1., shine); white = mix(white, vec3(.200, .140, .115) * mix(1., .5, smoothstep(.36, .92, abs(e.x + .04))), uHall);"),
 ("smoothstep(-.0002, .0046, lid.x - e.y)) * mix(.66,","smoothstep(-.0002, mix(.0046, .0030, uHall), lid.x - e.y)) * mix(.66,"),
 ("return mix(col * mix(.5, 1., shine), vec3(.070, .042, .031), .5 * uHall);","return mix(col * mix(mix(.5, 1., shine), 1., uHall), vec3(.060, .036, .027), .25 * uHall);"),
 ("mix(vec3(.010, .007, .007), vec3(.050, .029, .021), uHall), lash * mix(1., .75, uHall))","mix(vec3(.010, .007, .007), vec3(.030, .017, .012), uHall), lash * mix(1., .90, uHall))"),
 # 食堂のまゆ
 ("mix(vec3(.016, .011, .010), vec3(.030, .019, .014), uHall), clamp(bm * browD * mix(1., .85, uHall)","mix(vec3(.016, .011, .010), vec3(.024, .015, .011), uHall), clamp(bm * browD * mix(1., 1.05, uHall)"),
 # 丸刈りの頭は、食堂では粒を立てず、生えぎわをはっきり
 ("smoothstep(-.016, .017, hy + .006 * (big - .5)), uScalp.y);","smoothstep(-.016, .017, (hy + .006 * (big - .5)) * mix(1., 2.4, uHall)), uScalp.y);"),
 ("smoothstep(.30, .80, hair)); c = mix(c, mix(scalp,","mix(smoothstep(.30, .80, hair), .30, uHall * uScalp.y)); c = mix(c, mix(scalp,"),
 # 食堂だけの顔つきと髪
 ("window.makeFace = (i, hair) => {\n  const A = FACES[i],","window.makeFace = (i, hair, key, hallHair = hair) => {\n  const A = FACES[i], B = { ...A, ...A.hall },"),
 ("  head.userData = { U, face: A, set(...v) { const thin = 1 - .30 * (v[10] || 0); for (const k of ['lipU', 'lipD']) U.F.value[NAMES.indexOf(k)] = A[k] * thin;",
  "  const look = [[A, hair], [B, hallHair]].map(([X, h]) => ({ X, line: h.line, hair: col(h.color), lip: col(X.lip), scalp: new THREE.Vector2(h.scalp ?? 1, h.stubble ?? 0) }));\n  head.userData = { U, face: A, set(...v) {\n    const on = U.uHall.value > 0, { X, ...t } = look[+on], thin = 1 - .30 * (v[10] || 0); NAMES.forEach((k, j) => U.F.value[j] = X[k] * (k === 'lipU' || k === 'lipD' ? thin : 1)); U.H.value = t.line; U.uHair.value = t.hair; U.uLip.value = t.lip; U.uScalp.value = t.scalp;\n    if (on) v[9] = (v[9] || 0) * (1 + (X.open ?? .2)) - (X.open ?? .2);   // 食堂の顔は小さく写るので、目をふだんより開けて描く\n   "),
 # 食堂での顔つき（屋上の数字との差だけ）
 ("lip: '#7e4843' },","lip: '#7e4843', hall: { open: .30 } },"),
 ("moles: [[.045, -.054, .0009], [.053, -.012, .0012], [.028, -.039, .0009], [.024, -.035, .0007]] },","moles: [[.045, -.054, .0009], [.053, -.012, .0012], [.028, -.039, .0009], [.024, -.035, .0007]], hall: { open: .45, browT: 1.5 } },"),
 ("[.048, -.072, .0006], [.039, -.086, .0007]] },","[.048, -.072, .0006], [.039, -.086, .0007]], hall: { open: .45, brow0: .0130, brow1: .0172, brow2: .0130, browT: 1.5, lip: '#84503f' } },"),
 ("[-.004, .057, .0007], [.040, .042, .0007]] },","[-.004, .057, .0007], [.040, .042, .0007]], hall: { open: .14, browT: 1.6, browD: 1.1 } },"),
 ("shine: 0.2, skin: '#986e65', lip: '#7e4a46' },","shine: 0.2, skin: '#986e65', lip: '#7e4a46', hall: { open: .12, brow0: .0128, brow1: .0170, brow2: .0112, browT: 1.5 } },"),
],
'body.js':[
 ("this.head = makeFace(i, H, key);","this.head = makeFace(i, H, key, HAIR2[i]);"),
 # 爪は、その指の先の節の面だけに塗る
 (" * step(w * .35, z);\n    c = mix(c, vec3(.60, .36, .31)"," * step(w * .35, z), own = smoothstep(.0030, .0012, abs(cap(p, 10 + 3 * f))); nail *= own;\n    c = mix(c, vec3(.60, .36, .31)"),
 ("c *= 1. - .35 * exp(-pow((e - 1.) / .09, 2.)) * step(w * .3, z);","c *= 1. - .35 * exp(-pow((e - 1.) / .09, 2.)) * step(w * .3, z) * own;"),
 # 影用の手は少しやせさせる（粗い面の影が自分に落ちて、まだらになるため）
 ("frag ? 'vec3 transformed = vP;' : 'vec3 transformed = skinAt(position);'","frag ? 'vec3 transformed = vP;' : 'vec3 transformed = skinAt(position); transformed -= grad(transformed, .001) * .0022;'"),
 # つけ根だけを曲げられるようにする（指をのばしたまま、こぶしの角から下へ向ける形）
 ("const { F, T, N, curl, thumb, spread } = h, at","const { F, T, N, curl, thumb, spread, bend = 0 } = h, at"),
 ("a = curl * .06;\n","a = curl * .06 + bend;\n"),
 # 食堂の髪
 ("  { ...HAIR[1], color: '#20150c', rim: [.30, .17, .060], sweep: 4, n: 15000, k: 9, clump: .72, tufts: 420, line: [.068, .064, .044, .018, -.004, -.018, -.025, -.028, -.032, -.060, -.072],",
  "  { ...HAIR[1], color: '#150d07', rim: [.62, .38, .16], sweep: 4, n: 15000, k: 9, clump: .72, tufts: 420, line: [.063, .046, .010, -.006, -.018, -.026, -.030, -.031, -.034, -.060, -.072],"),
 ("line: [.072, .070, .060, .042, .024, .006, -.010, -.021, -.028, -.060, -.074],\n    style: (p, n, a, y) => { const t = smooth(n[1], .05, .9), f = smooth(Math.abs(a), 70, 30) * smooth(y - .068, .026, .002); return [mix(.009, .022, t) * (.8 + .35 * rnd()), add(add(flow(p, n, .15), mul(n, .45)), [bell() * .15, -.15 * f, .25 * f]), 6, .001, .003 + (.003 + .013 * t) * (.5 + .5 * rnd()), .5]; } },\n  ,",
  "line: [.066, .058, .034, .014, -.004, -.016, -.022, -.024, -.028, -.060, -.074],\n    style: (p, n, a, y) => { const t = smooth(n[1], .05, .9), f = smooth(Math.abs(a), 60, 30) * smooth(y - .050, .026, .002), r = 1 - .50 * smooth(Math.abs(p[0]), .026, .068); return [mix(.009, .024 * r, t) * (.75 + .45 * rnd()), add(add(flow(p, n, .15), mul(n, .55)), [bell() * .25, -.15 * f, .25 * f]), 6, .001, .003 + (.003 + .014 * t * r) * (.5 + .5 * rnd()), .5]; } },\n  { ...HAIR[3], color: '#231f1a', scalp: 1, line: [.071, .069, .054, .026, .002, -.012, -.018, -.022, -.026, -.056, -.070] },\n "),
 ("line: [.063, .064, .046, .022, .000, -.016, -.023, -.026, -.028, -.058, -.072], style: (p, n, a, y) => { const h = HAIR[4].style(p, n, a, y), t = smooth(n[1], .3, .9); return [h[0] * mix(1, .45, t), h[1], h[2], h[3], h[4] * mix(1, .35, t), h[5]]; } },   // 器の中に収まる分だけ短い",
  "clump: .72, tufts: 260, line: [.067, .068, .060, .014, .000, -.015, -.026, -.028, -.030, -.058, -.072],\n    // 横は刈り上げ。前髪は束になって前へとがり、器のふちの下からはみ出す。器の中は短い\n    style: (p, n, a, y) => { const f = smooth(Math.abs(a), 58, 40) * smooth(y, .052, .064) * smooth(p[2], .005, .035); return [mix(.008, .040, f) * (.65 + .6 * rnd()), add(add(flow(p, n, .1), mul(n, .5 + .6 * f)), [bell() * .30 * f, .28 * f, .55 * f]), 4 - 2 * f, .0012, .002 + (.003 + .016 * f) * (.3 + .7 * rnd()), .5 - .4 * f]; } },"),
],
})
