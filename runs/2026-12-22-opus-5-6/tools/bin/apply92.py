# 横顔の大写し(16.75〜18.55秒)だけで使う、センターの顔・耳
import json, os
S = '/private/tmp/claude-501/s/787324840394/scratchpad/'
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
J = json.load(open('/private/tmp/claude-501/s/787324840394/scratchpad/shot/facefit.json')); F = J['F']; E = J['ear']
F.update(bridge=.62, eyeD=.0029, eyeU=.0043, noseY=-.0396, upturn=.0010, brow0=.0172, brow1=.0205, brow2=.0178)   # まゆは、合わせた目印が濃い所の下寄りだったので、拡大して測り直した高さにする
side = 'side: { ' + ', '.join(f'{k}: {round(v, 4)}' for k, v in F.items()) + ', ' + 'groove: .0025, browR: .010, sock: .002, conv: .317, close: 1' + f', crease: .15, shine: .72, brown: 1, browT: 1.12, browD: .88, lip: \'#9a5c66\', moles: [[-.0046, -.0425, .0011], [.0096, -.009, .0010], [-.008, .051, .0007], [.036, .036, .0006], [.048, -.072, .0006], [.039, -.086, .0007]], earY: {round(E[0],4)}, earZ: {round(E[1],4)}, ear: {round(E[2],3)}, earW: {round(E[3],3)}, earX: {round(E[6],4)}, earTurn: [{round(E[5],3)}, {round(E[4],3)}] }}'
K = json.load(open('/private/tmp/claude-501/s/787324840394/scratchpad/shot/tint.json'))
TINT = ' + '.join('vec3(' + ', '.join(f'{v:.3f}' for v in r) + ')' + m for r, m in zip(K, ['', ' * t.x', ' * t.y', ' * t.x * t.x', ' * t.x * t.y', ' * t.y * t.y']))
EP = S+'shot/eartint.json'; EARTONE = json.dumps([[i, j, *row] for (i, j), row in zip([(i, j) for i in range(5) for j in range(5 - i)], json.load(open(EP)))]) if os.path.exists(EP) else '[]'
edits({
'face.js': [
 ("vec2 lidEdge(float u, float shut) {", "float away = 0.;   // 横顔で、輪かくのきわに見える奥の目を塗るあいだだけ1。奥の目は目尻が隠れ、開いて見える\nvec2 lidEdge(float u, float shut) {"),
 ("  vec3 p = skew(vLoc), r = rest(p), d", "  away = close * step(0., vLoc.x);\n  vec3 p = skew(vLoc), r = rest(p), d"),
 ("vec3 col = mix(white, mix(ic, vec3(.003), pup), iris)", "ic = mix(ic, vec3(.090, .027, .0135), .75 * close); vec3 col = mix(white, mix(ic, mix(vec3(.003), vec3(.070, .0220, .0115), close), pup), iris)"),
 ("  // まつ毛とまぶたの縁\n", "  // まつ毛とまぶたの縁\n  c *= 1. + close * .34 * g(e.y - lid.y + .0021, .0011) * g(e.x + .15, .62) * step(.06, p.z);   // 下まぶたの明るい帯\n"),
 ("lip: col(X.lip), scalp:", "lip: col(X.lip), mole: Array.from({ length: 8 }, (_, k) => new THREE.Vector3(...(X.moles?.[k] || [0, 0, 0]))), scalp:"), ("U.uScalp.value = t.scalp;", "U.uScalp.value = t.scalp; U.uMole.value = t.mole;"),
 ("c = mix(c, lc, lips * mix(.58, .84, shine));", "lips *= 1. - .85 * close * (1. - pucker) * smoothstep(.50, .98, uu) * step(r.y, mouthY + corner); c = mix(c, lc, lips * mix(.58, .84, shine));"),
 ("bm = smoothstep(1.45, .30, abs(v + .10))", "bm = smoothstep(mix(1.45, 1.85, close), mix(.30, .05, close), abs(v + .10))"),
 ("c = mix(c, mix(vec3(.016, .011, .010), vec3(.032, .021, .015), uHall), clamp(bm", "c = mix(c, mix(vec3(.016, .011, .010) + close * vec3(.020, .011, .009), vec3(.032, .021, .015), uHall), clamp(bm"),
 ("c = mix(c, vec3(.30, .13, .11), .5 * out_ * smoothstep(.0012, .0002, lo) * step(-.0004, lo)); }", "c = mix(c, mix(vec3(.30, .13, .11), vec3(.16, .052, .042), close), mix(.5, .8, close) * out_ * smoothstep(mix(.0012, .0017, close), .0002, lo) * step(-.0004, lo)); }"),
 (".62 * mix(.25, 1., shine) * g(length((q.xy - vec2(.0142, .0035))", ".62 * (1. - .85 * close) * mix(.25, 1., shine) * g(length((q.xy - vec2(.0142, .0035))"),
 ("c *= mix(vec3(1.), vec3(.10, .05, .045), nos);", "c *= mix(vec3(1.), mix(vec3(.10, .05, .045), vec3(.36, .22, .19), close), nos);"),
 ("c *= mix(vec3(1.), vec3(.80, .70, .62), .7 * smoothstep(noseY + .0050,", "c *= mix(vec3(1.), mix(vec3(.80, .70, .62), vec3(.94, .72, .64), close * smoothstep(noseY - .0085, noseY - .0035, r.y)), .7 * smoothstep(noseY + .0050,"),
 ("vec3(.0525 * jawW, -.056 + jawY, .004)", "vec3(.0525 * jawW, -.056 + jawY, .004 + .022 * close)"), ("zc = .010 + .040 * k;", "zc = .010 + .040 * k + .012 * close;"),
 ("float hy = r.y - hairY(atan(q.x, r.z)) +", "float ha = atan(q.x, r.z), hs = close * (hairY(ha + .035) - hairY(max(ha - .035, 0.))) / (.07 * length(q.xz)), hy = (r.y - hairY(ha)) / sqrt(1. + hs * hs) +"),
 ("bot = mouthY - lipD * pow(max(1. - pow(u, 2.4), 0.), .62);", "bot = mouthY - lipD * mix(pow(max(1. - pow(u, 2.4), 0.), .62), pow(max(1. - pow(u, 1.8), 0.), .85), close * pucker);"),
 ("r.x = p.x * mix(1., mouthW / m.z, mw);", "r.x = p.x * mix(1., mouthW / m.z, mw); r.y = mouthY + (r.y - mouthY) * mix(1., mix(.52, .70, smoothstep(-.003, .003, r.y - mouthY)), close * pucker * mw);   // すぼめたくちびるは厚くなる"),
 ("r.z -= (pucker * .0125 - smile * .0035)", "r.z -= (pucker * .0125 * (1. + close * mix(-.26, .30, smoothstep(-.005, .003, r.y - mouthY))) - smile * .0035)"),
 ("heel brown browP boxy upturn cheekT'.split", "heel brown browP boxy upturn cheekT eyeZ maskZ foreZ oval ramus groove ridge eyeX browR sock conv close'.split"),
 ("upturn: 0, cheekT: 0,", "upturn: 0, cheekT: 0, eyeZ: 0, maskZ: 0, foreZ: 0, oval: 0, ramus: 0, groove: 0, ridge: 0, eyeX: 0, browR: 0, sock: 0, conv: 0, close: 0,"),
 ("EYE = vec3(.032, 0., .0752); const float EYER = .0122, EYEW = .0146;   // 目の中心・玉の半径・切れ長の半分", "EYE0 = vec3(.032, 0., .0752); const float EYER = .0122, EYEW = .0146;   // 目の中心・玉の半径・切れ長の半分\n#define EYE (EYE0 + vec3(eyeX, 0., eyeZ))"),
 ("smoothstep(-.012, -.070, p.y));\n", "smoothstep(-.012, -.070, p.y)); n = mix(n, 1.9, oval);\n"),
 ("p.z > zc ? .0925 - zc", "p.z > zc ? .0925 + maskZ - zc"),
 ("vec3(0., .041, .0235), vec3(.0665, .052, .0705 +", "vec3(0., .041, .0235), vec3(.0665, .052, .0705 + foreZ +"),
 ("vec3(.001, .0205, .0868), vec3(.05, .0195, .0655)", "vec3(.001, .0205, .0868 + ridge - browR), vec3(.05, .0195, .0655 + ridge - browR)"),
 (".0072 * browZ, .0062), .02);", ".0072 * browZ + browR, .0062 + browR), .02);"),
 ("vec3(.0335, .0040, .1045), vec3(.0225", "vec3(.0335, .0040, .1045 + sock), vec3(.0225"),
 (".045 - .012 * k)", "max(.045 - .012 * k - ramus, .012))"),
 ("  return line + vec2(mix(a, -b * .75, shut), -b);", "  float z = 1. - mix(.70, .15, away) * close * smoothstep(-.5, .7, v); a *= z; b *= z;   // 横顔の大写しでは笑って目を細め、目尻へ向けてくさび形に細くなる\n  return line + vec2(mix(a, -b * .75, shut), -b);"),
 ("mix(c, mouthY + lift - gapH, mix(t, o, smoothstep(.001, .004, gapH))), w);", "mix(c, mouthY + lift - gapH, mix(t, mix(o, pow(max(1. - u * u, 0.), 1.3), close), smoothstep(.001, .004, gapH))), w);"),
 ("big = smoothstep(.004, .014, gapH);", "big = smoothstep(.004, .014, gapH) * (1. - close);"),
 ("gz = normalize(vec3(uB.z, uB.w, 1.));", "gz = normalize(vec3(uB.z - side * conv, uB.w, 1.));"),
 ("  // 鼻: すじ", "  d += groove * g(seg(q.xy, vec2(noseW + .0045, noseY + .012), vec2(mouthW + .0070, mouthY - .002)), .0075) * step(.05, q.z);   // 鼻の横から口の横へのくぼみ\n  // 鼻: すじ"),
# ここから、横顔の大写し(close)だけの見た目
 ("  d = sm(d, el(b, vec3(0., chinY + .0190, .0755 + chinZ)", "  d = sm(d, el(b, vec3(0., chinY + .0190, .0755 + chinZ)"),
 ("vec3(.90, .84, .72), mix(.25, 1., shine) * smoothstep(-.045,", "vec3(.90, .84, .72), mix(mix(.25, 1., shine), .15, close) * smoothstep(-.045,"),
 ("mix(uHair * 1.2, uHair * 2.6 + vec3(.016, .013, .009),", "mix(uHair * 1.2 + close * vec3(.020, .010, .008), uHair * 2.6 + vec3(.016, .013, .009) + close * vec3(.030, .015, .012),"),
 ("d += .020 * smoothstep(0., .0035,", "d += .020 * (1. - close) * smoothstep(0., .0035,"),   # 掘ると、斜めから見たとき奥のくちびるのふちが頂点の粗さでぎざぎざになる。中は光線で描くので、平らでよい
 ("  // くちびる\n  float mu =", "  if (close > 0.) d = sx(d, -el(b, vec3(.0790, -.0155, .0060), vec3(.0170, .0150, .0120)), .003);   // 耳のくぼみの下\n  // くちびる\n  float mu ="),
 ("    vec3 col = vec3(.030, .007, .006) * mix(1., 1.2, uHall);".strip(), "vec3 col = mix(vec3(.030, .007, .006) * mix(1., 1.2, uHall), mix(vec3(.022, .005, .005), vec3(.055, .009, .008), smoothstep(.5, .85, smile)), close); col = mix(col, mix(vec3(.045, .008, .007), vec3(.240, .098, .112), smoothstep(.012, .002, abs(o.x))), close * smoothstep(.2, .6, pucker)); float up = close * smoothstep(.6, .9, smile), agape = close * smoothstep(.0240, .0270, gapH);"),
 (" - .0060 * smile - .0010 * pow(ax / .02, 2.)", " - .0060 * smile + .0130 * up - .0085 * agape - .0010 * pow(ax / .02, 2.)"),
 ("mouthY - .0098 + .021 * jaw, s =", "mix(mouthY - .0098 + .021 * jaw, tip - .0080, close), s ="), ("mouthY - .0020 + .010 * pucker +", "mouthY - .0020 + .0070 * agape + .010 * pucker +"), ("(.0005 * pow(abs(w - .5) * 2., 4.) + (ax", "(mix(.0005, .0014, close) * pow(abs(w - .5) * 2., 4.) + (ax"), ("mix(smoothstep(-.16, .06, edge), 1., .8 * uHall)", "mix(smoothstep(-.16, mix(.06, .16, close), edge), 1., .8 * uHall)"),
 ("vec3(1.02, .95, .88) * mix(1., .95, uHall)", "mix(vec3(1.02, .95, .88), vec3(.95, .76, .70), close) * mix(1., .95, uHall)"),
 ("mouthY - .0128 + .0045 * smile, .0650 + .0050 * smile), r = vec3(.0188, .0106, .0255)", "mouthY - .0128 + .0045 * smile + .0090 * max(up, close * smoothstep(.25, .45, smile)) - .0045 * agape, .0650 + .0050 * smile), r = vec3(.0188, .0106, .0255) * (1. + .12 * up)"),
 ("col = vec3(.36, .115, .115) * smoothstep(-.9, .95, h.z)", "col = mix(vec3(.36, .115, .115), vec3(.40, .180, .215), close) * smoothstep(-.9, .95, h.z)"),
 ("smoothstep(.0030, .0058, r)) * (.90 + .2 *", "smoothstep(.0030, .0058, r)) * mix(vec3(1.), vec3(1.35, 1., 1.), close) * (.90 + .2 *"),
 ("* mix(.20, 1., smoothstep(-.0002, mix(.0046, .0030, uHall), lid.x - e.y))", "* mix(mix(.20, .60, close), 1., smoothstep(-.0002, mix(.0046, .0030, uHall), lid.x - e.y))"),
 ("vec3 n = D > 0. ? normalize(m + d * (-B - sqrt(D))) : normalize(m);", "vec3 n = D > 0. && close < .5 ? normalize(m + d * (-B - sqrt(D))) : normalize(m);   // 真横に近い目では光線が玉を外れるので、まぶたの面の向きで代える"),
 ("float r = acos(clamp(dot(n, gz), -1., 1.)) * EYER;", "float r = acos(clamp(dot(n, gz), -1., 1.)) * EYER * mix(1., 1.30, close);"),
 ("* iris * mix(1., .10, uHall);", "* iris * mix(1., .10, uHall); if (close > 0.) hGlow = vec3(1.05, .92, .84) * smoothstep(.00062, .00028, length((n.xy - gz.xy) * EYER - vec2(.0021, .0014)));   // 横顔の目の光。動画の2コマの4つの目で、黒目の中心から同じだけずれている"),
 ("hSpec = mix(.20, .03, iris); return", "hSpec = mix(.20, .03, iris) * (1. - close); return"),
 ("float bt = (q.x - .0105) / .0500,", "float bt = (q.x - mix(.0105, .0050, close)) / mix(.0500, mix(.0555, .0490, step(p.x, 0.)), close),"),
 (".0012, smoothstep(.55, 1., t));\n  float v = (r.y - by) / bw,", ".0012, smoothstep(.55, 1., t)) * mix(1., .70, close);\n  float v = (r.y - by) / bw,"),
 ("mix(.70, 1., smoothstep(0., .35, t)) *", "mix(mix(.70, 1., smoothstep(0., .35, t)), mix(.12, 1.06, smoothstep(.0, .46, t)) * mix(1., .36, smoothstep(.60, .98, t) * step(p.x, 0.)), close) *"),
 ("* mix(.24, 1., shine); white = mix(white, vec3(.200, .140, .115)", "* mix(.24, 1., shine); if (close > 0.) white = mix(vec3(.215, .118, .105), vec3(.105, .030, .024), smoothstep(.12, .82, abs(e.x + .04))); white = mix(white, vec3(.200, .140, .115)"),
 ("(.92 + .45 * (bh - .42)), 0., .96)", "(.92 + mix(.45, .16, close) * (bh - .42)), 0., .96)"),
 ("mix(vec3(.010, .007, .007), vec3(.030, .017, .012), uHall), lash * mix(1., .90, uHall));", "mix(mix(vec3(.010, .007, .007), vec3(.055, .017, .012), close), vec3(.030, .017, .012), uHall), lash * mix(1., .90, uHall) * (1. - .6 * close * smoothstep(.1, 1., e.x)));"),
 ("mix(vec3(.78, .68, .64), vec3(.56, .46, .42), shine), vec3(1.), smoothstep(.08, .82, face_))", "mix(mix(vec3(.78, .68, .64), vec3(.56, .46, .42), shine), vec3(1.10, 1.04, 1.), close), vec3(1.), smoothstep(.08, .82, face_))"),
 ("(.0007 * age + .0013 * smile * mix(.45, 1., shine))", "(.0007 * age + .0013 * smile * mix(.45, 1., shine)) * mix(1., .35, close)"),
 ("(r.y > mouthY ? vec3(.80, .74, .72) : vec3(1.));", "(r.y > mouthY ? mix(vec3(.80, .74, .72), vec3(.94, .84, .66), close) : vec3(1.)) * mix(vec3(1.), vec3(.52, .42, .42), close * pucker);"),
 ("hR = mix(hR, .34, lips);", "hR = mix(hR, mix(.34, .50, close), lips);"), ("* (1. - .95 * lash); hCoat", "* (1. - .95 * lash) * (1. - .7 * close * lips); hCoat"),
 ("  // ひげ\n", "  c *= mix(vec3(1.), vec3(.74, .54, .46), close * g(length((vec2(q.x, r.y) - vec2(noseW + .0022, noseY + .0080)) * vec2(1., .75)), .0060) * step(.06, r.z));   // 小鼻の横の赤茶の影\n  c *= mix(vec3(1.), vec3(.68, .52, .46), close * step(.075, r.z) * max(g(length((vec2(q.x, r.y) - vec2(noseW - .0010, noseY + .0050)) * vec2(1., 1.05)), .0088), .62 * g(seg(vec2(q.x, r.y), vec2(.0105, -.0130), vec2(.0140, noseY + .0110)), .0062)));   // 小鼻と鼻のわきは、まわりより赤茶に沈む\n  // ひげ\n"),
 (" + .52 * smoothstep(.0180, .0080, al2);", " + .52 * mix(1., .34, close) * smoothstep(.0180, .0080, al2);"),
 ("float oil = (.05 + .85 *", "float oil = mix(1., .16, close * smoothstep(-.026, -.012, r.y)) * (.05 + .85 *"),
 ("  if (cov > 0.) { c = mix(c, cI, cov);", """  if (close > 0.) { vec2 t = clamp(p.yz, vec2(-.118, .026), vec2(.068, .104)) * 10.; c *= exp(""" + TINT + """);   // 横顔のカットの5コマ、約900点で動画と描画の色の比を測り、ゆるやかな面として当てはめた補正
    // 同じ点の比で、面では追えない所: 小鼻から口の横へ下りるひだの明るい山、まゆの間、あごの前、ほお骨、耳たぶの下のかげ
    float ft = (p.y + .051) / -.053, fw = smoothstep(-.12, .12, ft) * smoothstep(1.15, .82, ft), fx = q.x - .0385 + .0045 * ft + .0105 * ft * ft * ft * ft + .0040 * smile + (1. - smile) * (.0020 + .0060 * ft), fold = mix(mix(.70, .40, pucker), 1., smile) * fw * g(fx, .0052), chk = (1. - pucker) * fw * smoothstep(.10, .35, ft) * g(fx - .0125, .0070), phil = (1. - pucker) * g(r.y - mouthY - .0150, .0085) * smoothstep(.037, .027, q.x) * step(.06, r.z);
    c *= exp((.42 * g(length(vec2(q.x, r.y) - vec2(.0205, .0120)), .0085) + .84 * fold - .26 * chk + .48 * g(q.x, .012) * smoothstep(-.012, .004, r.y) * smoothstep(.036, .016, r.y) + .34 * g(q.x, .014) * smoothstep(-.102, -.090, p.y) * smoothstep(-.072, -.082, p.y) + .24 * g(length(q - vec3(.058, -.036, .052)), .017) - .28 * g(length(q - vec3(.068, -.056, .030)), .015)) * vec3(.75, 1.05, 1.12) + (.32 + .12 * smile) * phil); }
  // 横顔でほおとひたいに残る光の点。3コマとも頭の上の同じ場所にあった
  vec2 gp = vec2(abs(p.x), p.y); hGlow += close * (1. - cov) * step(.06, p.z) * vec3(.31, .235, .245) * (.6 + .8 * smoothstep(.35, .75, fine * .5 + mid * .5)) * (g(length(gp - vec2(.0287, -.0270)), .0030) + .6 * g(length(gp - vec2(.0450, -.0275)), .0032) + .34 * g(seg(gp, vec2(.0455, -.0265), vec2(.0550, -.0100)), .0036) + .7 * g(length(gp - vec2(.0134, .0473)), .0046) + .8 * g(length(gp - vec2(.0172, .0258)), .0042) + .6 * g(length(gp - vec2(.0270, .0095)), .0030));
  if (cov > 0.) { c = mix(c, cI, cov);"""),
 ("uniform float H[11];\nfloat hairY(float a) { a = abs(a) * 57.29578; const float A[11] = float[11](0., 28., 42., 54., 62., 70., 78., 84., 108., 130., 180.);", "uniform float H[11], A[11];\nfloat hairY(float a) { a = abs(a) * 57.29578;"),
 ("/** 生えぎわの高さ。角度は 0=正面 180=うしろ */", "/** 生えぎわの高さ。角度は 0=正面 180=うしろ */\nconst ANG = [0, 28, 42, 54, 62, 70, 78, 84, 108, 130, 180];"),
 ("H: { value: hair.line },", "H: { value: hair.line }, A: { value: ANG },"),
 ("({ X, line: h.line,", "({ X, line: h.line, ang: h.ang || ANG,"),
 ("U.H.value = t.line;", "U.H.value = t.line; U.A.value = t.ang;"),
 ("smoothstep(-.013, .019, hy + .007 *", "smoothstep(mix(-.013, -.008, close), mix(.019, .015, close), hy + .007 *"),
 ("window.FACE = { NAMES,", "window.FACE = { HEAD, ANG, NAMES,"),
 ("moles: [[-.007, -.050, .0011], [.0096, -.009, .0010],", side + ", moles: [[-.007, -.050, .0011], [.0096, -.009, .0010],"),
 ("window.makeFace = (i, hair, key, hallHair = hair) => {", "window.makeFace = (i, hair, key, hallHair = hair, sideHair = hair) => {"),
 ("const look = [[A, hair], [B, hallHair]].map(", "const look = [[A, hair], [B, hallHair], [{ ...A, ...A.side }, sideHair]].map("),
 ("  head.userData = { U, face: A, set(...v) {\n    const on = U.uHall.value > 0, { X, ...t } = look[+on],", "  head.userData = { U, face: A, side: false, set(...v) {\n    const on = U.uHall.value > 0, { X, ...t } = look[on ? 1 : this.side ? 2 : 0],"),
],
'body.js': [
 ("const ears = i => [1, -1].map(s => { const e = new THREE.Mesh(EAR, FACE.earMat(i)), A = FACE.FACES[i], k = A.ear || 1; e.position.set(s * .0738, -.0150 - (A.earY || 0), -.0130 + (A.earZ || 0)); e.scale.set(s * k, .98 * k, (A.earW || 1.18) * k); e.rotation.set(-.28, s * -.46, s * -.06, 'YXZ');",
  "const fitEar = (e, s, A) => { const k = A.ear || 1, [x, y] = A.earTurn || [-.28, -.46]; e.position.set(s * (A.earX || .0738), -.0150 - (A.earY || 0), -.0130 + (A.earZ || 0)); e.scale.set(s * k, .98 * k, (A.earW || 1.18) * k); e.rotation.set(x, s * y, s * -.06, 'YXZ'); };\nconst ears = i => [1, -1].map(s => { const e = new THREE.Mesh(EAR, FACE.earMat(i)); fitEar(e, s, FACE.FACES[i]);"),
 # 耳の面を組み立てる所を、2つの耳で使い回せるように分ける
 ("const EAR = (() => {\n  const R = 30, S = 88, v = [], tone = [], ix = [], g = (x, w) => Math.exp(-((x / w) ** 2)), off = (P, x, y) => Math.min(...P.slice(1).map(([c, d], i) => { const [a, b] = P[i], t = clamp(((x - a) * (c - a) + (y - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2), 0, 1); return Math.hypot(x - a - (c - a) * t, y - b - (d - b) * t); }));\n",
  """const bump = (x, w) => Math.exp(-((x / w) ** 2)), off = (P, x, y) => Math.min(...P.slice(1).map(([c, d], i) => { const [a, b] = P[i], t = clamp(((x - a) * (c - a) + (y - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2), 0, 1); return Math.hypot(x - a - (c - a) * t, y - b - (d - b) * t); }));
/** 輪かく rim(角度) の中を R×S に割り、高さ H と明るさ shade で彫る。表と裏の2枚 */
const earMesh = (R, S, rim, H, shade) => {
  const v = [], tone = [], ix = [];
  for (const f of [1, -1]) { const at = v.length / 3; for (let i = 0; i <= R; i++) for (let j = 0; j <= S; j++) { const r = i / R, t = j / S * TAU, [X, Y] = rim(t), x = X * r, y = Y * r, h = H(r, t, x, y); v.push(f > 0 ? h + .004 : h * .45 + .004 - .0042 * Math.sqrt(Math.max(0, 1 - r * r)) - .0004, y, x); const k0 = f > 0 ? shade(r, t, x, y) : .7; tone.push(...(k0.length ? k0 : [k0, k0 * k0, k0 * k0])); if (i < R && j < S) { const k = at + i * (S + 1) + j, q = [k, k + S + 1, k + 1, k + 1, k + S + 1, k + S + 2]; ix.push(...(f > 0 ? q.reverse() : q)); } } }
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
  const g = bump, rim = t => { const c = Math.cos(t), s = Math.sin(t); return [c * (c > 0 ? .0205 : .019) * (1 - (c > 0 ? .12 : .20) * Math.max(0, -s)) - .002 * s, s * (s > 0 ? .030 : .033)]; };
  const Y1 = [[-.0045, -.0125], [-.0081, -.0084], [-.0097, -.0021], [-.0089, .0054], [-.0054, .0114], [-.0017, .0170]], Y2 = [[-.0050, .0100], [.0030, .0100]], shell = [[.0015, .0015], [-.0045, -.0040]];   // 山
  const front = [[.0012, .0254], [.0042, .0212], [.0061, .0158], [.0066, .0090], [.0042, .0037]], fold = [[-.0033, .0075], [.0040, .0062]], hole = [[.0079, -.0002], [.0050, -.0052], [.0050, -.0108], [.0055, -.0163]], root = [[.0148, -.0166], [.0096, -.0320]];   // みぞ
  const back = t => smooth(-Math.cos(t), -.75, .1), lobe = t => smooth(-Math.sin(t), .62, .92), lip = (r, t) => g(r - .66, .14) * smooth(-Math.cos(t), -.35, .25) * (1 - smooth(-Math.sin(t), .45, .85)), bowl = (x, y) => Math.exp(-(Math.hypot((x - .0005) / .0085, (y + .0055) / .0100) ** 4)), deep = y => mix(.0012, .0018, smooth(-y, .006, .015));
  const T = @EARTONE@;   // 明るさのむら。動画の5コマで、耳の面の位置ごとに測った比を、横と縦の4次式にした
  return earMesh(46, 128, rim, (r, t, x, y) => { const F = .84 * x - .0011, up = Math.sin(t);
    return .5 * (F + Math.sqrt(F * F + 9e-6)) - .0110 * smooth(r, .80, 1) * smooth(Math.cos(t), -.12, .36) + .0030 * g(r - .95, .10) * Math.max(back(t), smooth(up, .3, .8)) * (1 - lobe(t)) - .0020 * lip(r, t) + .0024 * Math.max(g(off(Y1, x, y), .0036), .5 * g(off(Y2, x, y), .0030)) + .0014 * g(off(shell, x, y), .0034) - .0020 * g(off(front, x, y), .0014) - .0006 * g(off(fold, x, y), .0014) - .0036 * bowl(x, y) - .0044 * g(off(hole, x, y), deep(y)) + .0012 * g(Math.hypot(x - .0120, y + .0095), .0050) + .003 * lobe(t) * g(r - .75, .3) + .006 * r * r * back(t); },
    (r, t, x, y) => { const k = (1 - .80 * g(off(hole, x, y), deep(y))) * (1 - .42 * g(off(front, x, y), .0013)) * (1 - .10 * g(off(fold, x, y), .0014)) * (1 - .22 * lip(r, t)) * (1 - .10 * bowl(x, y)) * (1 - .26 * g(off(root, x, y), .0018)); return [1, 2, 2].map((p, c) => k ** p * Math.exp(T.reduce((v, row) => v + row[c + 2] * (x / .02) ** row[0] * (y / .03) ** row[1], 0))); });
})();
""".replace('@EARTONE@', EARTONE)),
 ("const ANG = [0, 28, 42, 54, 62, 70, 78, 84, 108, 130, 180]", "const ANG = FACE.ANG"),
 ("    if (i) this.head.add(...ears(i));", "    if (i) this.head.add(...(this.ears = ears(i)));"),
 ("    const nk = .5 + w / 2,", "    const nk = (.5 + w / 2) * (p.shut ? .86 : 1),"),
 ("    place(this.head, add(p.HC, qrot(p.qH, [0, this.look.eye, 0])), p.qH); this.head.userData.set(...face);", "    const A = this.head.userData.face, side = !!(p.shut && A.side); if (side !== this.head.userData.side) { this.head.userData.side = side; this.ears?.forEach((e, k) => { fitEar(e, 1 - 2 * k, side ? { ...A, ...A.side } : A); e.geometry = side ? EAR3 : EAR; e.material.color.b *= side ? 1.16 : 1 / 1.16; }); }\n    place(this.head, add(p.HC, qrot(p.qH, [0, this.look.eye, 0])), p.qH); this.head.userData.set(...face);"),
],
})
