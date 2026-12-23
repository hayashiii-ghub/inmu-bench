# センターの引きの場面: 生えぎわ(5コマの明るさの表から。6°ずれている)・前髪・横幅・目と眉の色・ほくろ
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({
 'body.js': [
  ("const lineAt = ({ line: h, ang: A = ANG }, a) => { a = Math.abs(a);", "const lineAt = ({ line: h, ang: A = ANG, skew = 0 }, a) => { a = Math.abs(a + skew);"),
  ("wide: .00042, edge: .005, gloss: 2.4, ang: [0, 30, 46, 51, 58, 69, 76, 82, 108, 130, 180], line: [.073, .072, .067, .054, .031, .020, .000, -.022, -.030, -.066, -.080],", "wide: .00042, edge: .008, gloss: 2.4, skew: 9, ang: [0, 9, 21, 33, 40, 46, 54, 66, 78, 120, 180], line: [.0750, .0735, .0715, .0635, .0610, .0510, .0330, .0245, .0020, -.050, -.080],"),
  ("u = Math.abs(a), f = smooth(u, 60, 46) * smooth(y - .07, .024, .004), e = smooth(u, 45, 54)", "u = Math.abs(a), f = smooth(u, 60, 46) * smooth(y - lineAt(HAIR[2], a), .024, .004), e = smooth(u, 45, 54)"),
  ("smooth(u, 42, 24);   // 前髪は束ごとに長さがちがう\n", "smooth(u, 42, 24);   // 前髪は束ごとに長さがちがう\n      if (rnd() < .72 * smooth(Math.abs(a + 9), 32, 42) * smooth(Math.abs(a + 9), 72, 62) * smooth(y - lineAt(HAIR[2], a), .034, .006)) return [0];   // こめかみはまばらで、肌が透ける\n"),
  ("hang = f > .4 && rnd() < .38, sd", "hang = f > .3 && rnd() < .25 + .55 * smooth(Math.sin(a * .41 + 1.3) + Math.sin(a * .23), -.2, .9), sd"),
  ("* (hang ? 1.15 : 1), hang ? add(mul(n, .30), [bell() * .35 - .12, -.9, .30])", "* (hang ? .85 : 1), hang ? add(mul(n, .20), [bell() * .35 - .30, -.9, .20])"),
  ("(.0195 - .0040 * smooth(q[1], .098, .122))", "(.0125 + .0030 * smooth(q[1], .075, .100))"),
  (": .0018 + (.0030 + .0165 * t * r + .018 * bk) * k + .004 * f + w * .006, stray ? .08 : w ? .2 : .6 - .35 * f]; } },", ": hang ? .0012 + .0030 * k : .0018 + (.0030 + .0165 * t * r + .018 * bk) * k + .004 * f + w * .006, stray ? .30 : w ? .2 : .6 - .35 * f]; } },"),
  ("{ ...HAIR[2], gloss: 1, ang: undefined, floor: .22,", "{ ...HAIR[2], gloss: 1, skew: 0, edge: .005, ang: undefined, floor: .22,"),
  ("const HAIR3 = { ...HAIR[2], gloss: 1, n: 30000,", "const HAIR3 = { ...HAIR[2], gloss: 1, skew: 0, n: 30000,"),
  ("smoothstep(.100, .080, at.y) * vec3(.020, .012, .010));", "smoothstep(.100, .080, at.y) * vec3(.010, .006, .005) + exp(-dot(at.xy - vec2(-.056, .100), at.xy - vec2(-.056, .100)) / .0008) * smoothstep(-.03, .02, at.z) * vec3(.046, .032, .034));"),
 ],
 'face.js': [
  ("uniform float uMess, uHall, uFill, uShade;", "uniform float uMess, uHall, uFill, uShade, uSkew, uFar;"),
  ("float ha = atan(q.x, r.z), hs", "float ha = abs(atan(p.x, r.z) + uSkew), hs"),
  ("mix(smoothstep(-.004, .007, hy), smoothstep(mix(-.013", "mix(smoothstep(-.004, mix(.007, .020, star * uFar), hy), smoothstep(mix(-.013"),
  ("  // つや: 鼻・ひたい・ほお骨・あごはあぶらと汗で光る", "  c *= mix(vec3(1.), vec3(.34, .19, .15), star * uFar * smoothstep(-.019, -.002, hy) * smoothstep(1.05, .80, ha)) * (1. + .30 * star * uFar * g(length(vec2(q.x - .0135, (r.y - .0255) * 1.3)), .0075));   // 前髪が額へ落とす茶色い陰と、眉の間の上の光\n  // つや: 鼻・ひたい・ほお骨・あごはあぶらと汗で光る"),
  ("uShade: { value: 1 },", "uShade: { value: 1 }, uSkew: { value: 0 }, uFar: { value: 0 },"),
  ("line: h.line, ang: h.ang || ANG,", "line: h.line, skew: (h.skew || 0) * Math.PI / 180, ang: h.ang || ANG,"),
  ("U.H.value = t.line;", "U.H.value = t.line; U.uSkew.value = t.skew;"),
  # 白目: 寄りは目じり側を赤みに、引きは肌に近い暖かい色に
  ("vec3 white = mix(vec3(.40, .335, .315), vec3(.20, .115, .10), smoothstep(.36, .92, abs(e.x + .04)))", "vec3 white = mix(mix(vec3(.40, .335, .315), vec3(.42, .325, .300), star), mix(vec3(.20, .115, .10), vec3(.30, .155, .150), star), smoothstep(.36, .92, abs(e.x + .04)))"),
  ("ic = mix(ic, vec3(.034, .0115, .0072), mild); vec3 col = mix(white, mix(ic, mix(vec3(.003), vec3(.070, .0220, .0115), max(close, .42 * mild)), pup), iris)", "ic = mix(ic, vec3(.034, .0115, .0072), mild); float far = star * uFar; white = mix(white, vec3(.40, .215, .175), .80 * far); ic = mix(ic, vec3(.066, .017, .008), far); vec3 col = mix(white, mix(ic, mix(vec3(.003), vec3(.070, .0220, .0115), max(max(close, .42 * mild), .55 * far)), pup), iris)"),
  ("max(shine * shine, .55 * mild) * (smoothstep", "max(shine * shine, .55 * mild) * mix(1., .45, star * uFar) * (smoothstep"),
  ("lash * mix(1., .90, uHall) * mix(1., .80, mild)", "lash * mix(1., mix(.95, .50, smoothstep(.40, .95, abs(e.x))), star * uFar) * mix(1., .90, uHall) * mix(1., .80, mild)"),
  ("* mix(1., .55, star * smoothstep(-.2, 1.2, v)), 0., .96));", "* mix(1., .55, star * smoothstep(-.2, 1.2, v)) * mix(1., .80 - .30 * smoothstep(.50, .95, t), star * uFar), 0., .96));"),
  ("moles: [[-.007, -.050, .0011], [.0096, -.009, .0010], [-.008, .051, .0007], [.036, .036, .0006], [.048, -.072, .0006], [.039, -.086, .0007]], hall:", "moles: [[-.0058, -.0490, .0018], [.0096, -.010, .0011], [-.008, .051, .0007], [.036, .036, .0006], [.048, -.072, .0006], [.039, -.086, .0007]], hall:"),
 ],
 'stage.js': [
  ("piping3.forEach(c => c.set(b < 4.05 ? '#f2fbff' : '#93a6d4'));", "piping3.forEach(c => c.set(b < 4.05 ? '#f2fbff' : '#93a6d4')); crew[2].head.userData.U.uFar.value = b < 4.05 ? 0 : 1;"),
 ],
})
