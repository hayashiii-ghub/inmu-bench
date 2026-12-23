exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({ 'body.js': [
 ("sheet = (n, m, f) => { for (const g of [1, -1]) {", "sheet = (n, m, f, sides = [1, -1]) => { for (const g of sides) {"),
 ("    const geo = (F, E, B) => {\n", "    const geo = (F, E, B, tip, r) => {\n"),
 ("mul([-.0010, -.004, .0010], e)), out(u), -.0006 - (t < .5 ? 0 : .0016)); });\n",
  "mul(tip, e)), out(u), -.0006 - (t < .5 ? 0 : .0016)); });\n    const z = unit(cross(sub(B[B.length - 1], F[F.length - 1]), tip)), at = add(mix(F[F.length - 1], B[B.length - 1], .5), mul(tip, .45)); sheet(20, 6, (s, t) => mad(add(at, mul(add(mul(unit(tip), Math.cos(s * TAU)), mul(cross(z, unit(tip)), Math.sin(s * TAU))), t * r)), z, -.0010 * Math.sqrt(1 - t ** 6) * (r ? 1 : 0) - .0002 + .0005 * smooth(t, .75, .55)), [-1]);   // ボタン。動画では本人の右側だけ\n"),
 ("shape = (...S) => geo(...S.map((v, i) => [...back[i], ...v]));", "shape = (F, E, B, tip = [-.0010, -.004, .0010], r = 0) => geo(...[F, E, B].map((v, i) => [...back[i], ...v]), tip, r);"),
 ("[[.0590, .122, -.016], [.0600, .114, .020], [.0490, .099, .052], [.0341, .082, .078]]];", "[[.0590, .122, -.016], [.0600, .114, .020], [.0560, .086, .058], [.0385, .070, .084]]];"),
 ("e = Math.max(0, s - .9) / .1, u = Math.min(1, s / .9), y = mix(k,", "e = Math.sin(TAU / 4 * Math.max(0, s - .8) / .2), u = Math.min(1, s / .8), y = mix(k,"),
 ("shape(...cap), ...(solo", "shape(...cap, [-.0130, -.0100, .0060], .0048), ...(solo"),
] })
edits({ 'body.js': [("skew * smooth(Math.abs(a), 82, 62)", "skew * smooth(Math.abs(a), 64, 46)")],
 'face.js': [
 ("uSkew * smoothstep(1.431, 1.082, ha))", "uSkew * smoothstep(1.117, .803, ha))"),
 ("  c *= mix(vec3(1.), vec3(.34, .19, .15), star * uFar", "  float sb = atan(q.x, r.z), rt = step(0., p.x); sb = star * smoothstep(-.06, .06, sb - mix(1.09 + .10 * smoothstep(.004, .014, r.y), .94, rt) - .18 * smoothstep(-.003, -.021, r.y)) * smoothstep(-.007, .005, r.y + mix(.016, .022, rt)) * smoothstep(1.66, 1.52, sb) * mix(1., .66, uFar) * (.94 + .3 * (noise(vec3(p.xz * 700., p.y * 180.)) - .5)); c = mix(c, uHair * mix(.25, .9, uFar), clamp(sb, 0., 1.)); sc = max(sc, sb);   // もみあげ。毛の根元の面は顔の面より1cmほど内側で、植えた毛は顔に埋まるので、顔の面に描く\n  c *= mix(vec3(1.), vec3(.34, .19, .15), star * uFar"),
] })
