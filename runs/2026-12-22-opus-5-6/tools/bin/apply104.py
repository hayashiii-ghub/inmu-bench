# 大写しの2人(mild=1)の、目・まゆ・くちびる・ひげ・頭皮の描き方
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({
'face.js': [
 (" browS lidY keen'.split(' ');", " browS lidY keen mild browX'.split(' ');"),
 (" lidY: 0, keen: 0, brow0: .0189,", " lidY: 0, keen: 0, mild: 0, browX: 0, brow0: .0189,"),
 # くちびるの合わせ目の溝
 ("  d += .0028 * g(p.y - mouthLine(q.x), .0012) * ends;", "  d += .0028 * mix(1., .30, mild) * g(p.y - mouthLine(q.x), .0012) * ends;"),
 # 目: 斜めの大写しでは光線が玉を外れるので、まぶたの面の向きで描く
 ("vec3 n = D > 0. && close < .5 ?", "vec3 n = D > 0. && close + mild < .5 ?"),
 ("  r /= 1. + .13 * star; white *= mix(1., .72, star);", "  r /= 1. + .13 * star; white *= mix(1., .72, star); white = mix(white, vec3(.36, .215, .200) * mix(1., .55, smoothstep(.45, 1., abs(e.x))), mild);"),
 ("  ic = mix(ic, vec3(.090, .027, .0135), .75 * close); vec3 col = mix(white, mix(ic, mix(vec3(.003), vec3(.070, .0220, .0115), close), pup), iris)", "  ic = mix(ic, vec3(.090, .027, .0135), .75 * close); ic = mix(ic, vec3(.058, .0180, .0100), mild); vec3 col = mix(white, mix(ic, mix(vec3(.003), vec3(.070, .0220, .0115), max(close, .42 * mild)), pup), iris)"),
 ("  hGlow = vec3(1., .98, .95) * lit * 1.25 * shine * shine *", "  hGlow = vec3(1., .98, .95) * lit * 1.25 * max(shine * shine, .55 * mild) *"),
 # くちびる
 ("lips *= 1. - .85 * close * (1. - pucker) * smoothstep(.50, .98, uu) * step(r.y, mouthY + corner); c = mix(c, lc, lips * mix(.58, .84, shine)); c *= mix(1., .34, g(r.y - mouthLine(q.x), .0010) * smoothstep(1.10, .92, uu) * step(gapH, .002) * step(.06, r.z));",
  "lips *= 1. - .85 * close * (1. - pucker) * smoothstep(.50, .98, uu) * step(r.y, mouthY + corner); lc *= mix(vec3(1.), r.y > mouthLine(q.x) ? vec3(.62, .52, .44) : vec3(1.) + .25 * g(length((vec2(q.x, r.y - mouthY + lipD * .5)) * vec2(.55, 1.)), .0045), mild); c = mix(c, lc, lips * mix(mix(.58, .84, shine), .84, mild)); c *= mix(vec3(1.), mix(vec3(.34), vec3(.52, .30, .28), mild), g(r.y - mouthLine(q.x), mix(.0010, .0013, mild)) * smoothstep(1.10, .92, uu) * step(gapH, .002) * step(.06, r.z));"),
 # まゆ
 ("  float bt = (q.x - mix(browS, .0050, close))", "  float bx = mix(q.x, abs(p.x - browX), step(.0001, browX)), bt = (bx - mix(browS, .0050, close))"),
 ("bm = smoothstep(mix(1.45, 1.85, close), mix(.30, .05, close), abs(v + .10))", "bm = smoothstep(mix(mix(1.45, 1.85, close), 1.70, mild), mix(mix(.30, .05, close), .30, mild), abs(v + .10))"),
 ("* (.92 + mix(.45, .16, close) * (bh - .42)) * mix(1., .55, star", "* (.92 + mix(.45, .16, max(close, mild)) * (bh - .42)) * mix(1., mix(1.06, .66, smoothstep(.10, .75, t)), mild) * mix(1., .55, star"),
 # まつ毛
 ("mix(vec3(.010, .007, .007), vec3(.055, .017, .012), close), vec3(.030, .017, .012), uHall), lash * mix(1., .90, uHall)", "mix(vec3(.010, .007, .007), vec3(.055, .017, .012), max(close, .8 * mild)), vec3(.030, .017, .012), uHall), lash * mix(1., .90, uHall) * mix(1., .80, mild)"),
 # ひげ: 鼻の下から口角の外へ下りる細い帯
 ("  c = mix(c, vec3(.024, .015, .012), beard * clamp(max(max(mus, side2 * mix(.55, .1, smoothstep(.004, .014, gapH))), goat * .55) * 1.6, 0., 1.)", "  mus = mix(mus, .62 * g((r.y - (mouthY + lipU + .0044 - 19. * q.x * q.x)) / sqrt(1. + 1444. * q.x * q.x), .0036) * smoothstep(.0010, .0060, q.x) * smoothstep(.0345, .0290, q.x), mild); side2 *= 1. - mild; goat *= 1. - .35 * mild;\n  c = mix(c, vec3(.024, .015, .012) + mild * vec3(.030, .014, .008), beard * clamp(max(max(mus, side2 * mix(.55, .1, smoothstep(.004, .014, gapH))), goat * .55) * 1.6, 0., 1.)"),
 (".72, smoothstep(.0003, .0010, fpx)) * .90);", ".72, max(smoothstep(.0003, .0010, fpx), .8 * mild)) * .90);"),
 # 頭皮とあぶらのつや
 ("mix(smoothstep(.30, .80, hair), .30, uHall * uScalp.y));", "mix(smoothstep(.30, .80, hair), .30, max(uHall, .6 * mild) * uScalp.y));"),
 ("hCoat = 1.7 * mix(1., .30, smoothstep(.00035, .0014, length(fwidth(p))))", "hCoat = 1.7 * mix(1., .45, mild) * mix(1., .30, smoothstep(.00035, .0014, length(fwidth(p))))"),
 (" * (1. - .7 * close * lips); hCoat *= 1. - lash;", " * (1. - .7 * max(close, .6 * mild) * lips); hCoat *= 1. - lash;"),
],
'stage.js': [
 (" crew[3].head.userData.U.uScalp.value.x = solo ? .60 : !linked && b >= 27.84 && b < 31.83 ? .68 : .90;", ""),
 ("DANCE.face(b, i)); if (i === 2 && !linked && b < 4.05)", "DANCE.face(b, i)); if (i === 3 && !solo) d.head.userData.U.uScalp.value.x = side ? .68 : .90; if (i === 2 && !linked && b < 4.05)"),
],
})
