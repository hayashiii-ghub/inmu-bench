S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:110]); s=s.replace(a,b)
# 視線: 目の面の点から求め直した値
load('shot/sideset.mjs'); rep("FR = J.pose.map(p => +p[0]);","FR = J.pose.map(p => +p[0]), GAZE = { 506: [-.692, -.042], 513: [-.51, -.016], 520: [-.324, .010], 527: [-.212, -.033], 534: [-.342, .029], 541: [-.248, -.011], 548: [-.155, -.012] }; J.expr.forEach(r => [r[7], r[8]] = GAZE[r[0]]);   // facefit は目玉の球で視線を解くが、斜めの目では光線が球を外れる。まぶたの面の点から求めた値に替える"); open(S+'shot/sideset.mjs','w').write(s)
load('bin/apply92.py')
rep("sock: .008, conv: .25, close: 1","sock: .008, conv: .317, close: 1"); rep("brow0=.0180, brow1=.0205","brow0=.0172, brow1=.0205"); rep("#905868","#9a5c66")
rep('"d += mix(.020, .005, close) * smoothstep(0., .0035,"),   # 深く掘ると、斜めから見たとき奥のくちびるのふちが頂点の粗さでぎざぎざになる。中は光線で描くので浅くてよい','"d += .020 * (1. - close) * smoothstep(0., .0035,"),   # 掘ると、斜めから見たとき奥のくちびるのふちが頂点の粗さでぎざぎざになる。中は光線で描くので、平らでよい')
rep("float up = close * smoothstep(.6, .9, smile);","float up = close * smoothstep(.6, .9, smile), agape = close * smoothstep(.0240, .0270, gapH);")
rep(" - .0060 * smile + .0130 * up - .0010 * pow(ax / .02, 2.)"," - .0060 * smile + .0130 * up - .0085 * agape - .0010 * pow(ax / .02, 2.)")
rep('("mouthY - .0098 + .021 * jaw, s =", "mouthY - .0098 + .021 * jaw + .0130 * up, s ="),','("mouthY - .0098 + .021 * jaw, s =", "mix(mouthY - .0098 + .021 * jaw, tip - .0080, close), s ="), ("mouthY - .0020 + .010 * pucker +", "mouthY - .0020 + .0070 * agape + .010 * pucker +"), ("(.0005 * pow(abs(w - .5) * 2., 4.) + (ax", "(mix(.0005, .0014, close) * pow(abs(w - .5) * 2., 4.) + (ax"), ("mix(smoothstep(-.16, .06, edge), 1., .8 * uHall)", "mix(smoothstep(-.16, mix(.06, .16, close), edge), 1., .8 * uHall)"),')
rep("+ .0090 * up, .0650","+ .0090 * up - .0045 * agape, .0650"); rep("vec3(.60, .235, .270)","vec3(.40, .180, .215)")
i=s.index(' ("* iris * mix(1., .10, uHall);"'); j=s.index('\n',i)
s=s[:i]+''' ("vec3 n = D > 0. ? normalize(m + d * (-B - sqrt(D))) : normalize(m);", "vec3 n = D > 0. && close < .5 ? normalize(m + d * (-B - sqrt(D))) : normalize(m);   // 真横に近い目では光線が玉を外れるので、まぶたの面の向きで代える"),
 ("float r = acos(clamp(dot(n, gz), -1., 1.)) * EYER;", "float r = acos(clamp(dot(n, gz), -1., 1.)) * EYER * mix(1., 1.30, close);"),
 ("* iris * mix(1., .10, uHall);", "* iris * mix(1., .10, uHall); if (close > 0.) hGlow = vec3(.80, .72, .68) * smoothstep(.0012, .0006, length((n.xy - gz.xy) * EYER - vec2(.0021, .0014)));   // 横顔の目の光。動画の2コマの4つの目で、黒目の中心から同じだけずれている"),
 ("hSpec = mix(.20, .03, iris); return", "hSpec = mix(.20, .03, iris) * (1. - close); return"),'''+s[j:]
rep("float bt = (q.x - .0105) / mix(.0500, .0440, close),\"),","float bt = (q.x - .0105) / mix(.0500, .0440, close),\"),\n (\"(.92 + .45 * (bh - .42)), 0., .96)\", \"(.92 + mix(.45, .16, close) * (bh - .42)), 0., .96)\"),")
rep("float oil = mix(1., .45, close * smoothstep(-.010, .010, r.y)) *","float oil = mix(1., .16, close * smoothstep(-.010, .010, r.y)) *"); rep("vec3(.62, .52, .50) * (.55","vec3(.36, .32, .31) * (.55")
rep(''' ("  // ひげ\\n",''',''' ("(.0007 * age + .0013 * smile * mix(.45, 1., shine))", "(.0007 * age + .0013 * smile * mix(.45, 1., shine)) * mix(1., .35, close)"),
 ("(r.y > mouthY ? vec3(.80, .74, .72) : vec3(1.));", "(r.y > mouthY ? mix(vec3(.80, .74, .72), vec3(.94, .84, .66), close) : vec3(1.));"),
 ("hR = mix(hR, .34, lips);", "hR = mix(hR, mix(.34, .50, close), lips);"), ("* (1. - .95 * lash); hCoat", "* (1. - .95 * lash) * (1. - .7 * close * lips); hCoat"),
 ("  // ひげ\\n",''')
open(S+'bin/apply92.py','w').write(s)
load('bin/apply93.py')
i=s.index("  style: (p, n, a, y) => {"); j=s.index("  } };\n",i)
s=s[:i]+"""  style: (p, n, a, y) => {
    const u = Math.abs(a), edge = smooth(y - lineAt(HAIR3, a), 0, .026), side = smooth(u, 28, 42) * smooth(u, 118, 98), fade = side * Math.max(smooth(y, .070, .022), 1 - edge), bk = smooth(u, 96, 128), f = smooth(u, 40, 26) * smooth(y, .096, .080), low = bk * smooth(y, .000, -.045), r = rnd(), hang = f > .5 && rnd() < .3;
    if (fade > .6 && rnd() < .20) return [0];
    const L = mix(mix(mix(mix(.040, .019, side), .036, bk), .0060, fade), .012, low) * mix(1, .60, f) * (.60 + .65 * rnd());
    const thick = mix(mix(mix(.0165, .0095, side), .0235, bk), .0110, f) * (1 - .8 * fade);
    const down = [bell() * .10, -1, -.18], d = add(add(flow(p, n, .08), mul(n, .35 * (1 - side) + .10)), [bell() * .12, 0, 0]);
    return [L, add(mul(d, 1 - Math.max(fade, low)), add(mul(down, Math.max(fade, low) + .25 * side), mul(add(mul(n, .40), [bell() * .35 - .10, hang ? -.60 : .10, .55]), f))), mix(mix(5, 8, side), 16, f), .0014, q => thick * (.10 + .90 * Math.sqrt(r)) * mix(.10, 1, u > 96 ? smooth(q[1], -.070, .030) : smooth(q[1], .022, .078)), .45 * (1 - f), mix(1, .42, fade)];
"""+s[j:]
rep(' ("str.push(g * w, s, r); n++;"',''' ("[L, d0, grav, wave, lift, flat = 0] = H.style(p, n, a, p[1]),", "[L, d0, grav, wave, lift, flat = 0, thin = 1] = H.style(p, n, a, p[1]),"), ("ph = rnd() * 9, out = [p]; if (!L) return null;", "ph = rnd() * 9, out = [p]; if (!L) return null; out.thin = thin;"),
 ("let path = grow(p, N), tone = rnd(); if (!path) continue;", "let path = grow(p, N), tone = rnd(); if (!path) continue; const wide = H.wide * path.thin;"), ("w = H.wide * (1 - .92 * s ** 2.4);", "w = wide * (1 - .92 * s ** 2.4);"),
 ("str.push(g * w, s, r); n++;"''')
open(S+'bin/apply93.py','w').write(s)
