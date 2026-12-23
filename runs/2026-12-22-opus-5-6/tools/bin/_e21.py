S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply93.py')
rep("ang: [0, 18, 28, 41, 50, 53, 60, 66, 88, 114, 180], line: [.0695, .0695, .0625, .0330, .0255, .0060, -.0135, -.0020, .0200, -.056, -.078]",
    "ang: [0, 26, 33, 38, 47, 51, 56, 66, 96, 122, 180], line: [.0660, .0620, .0550, .0330, .0215, .0080, -.0120, -.0105, .0040, -.056, -.067]")
# もみあげの、耳に接する側はまばらにしない
rep("thin = Math.max(side * smooth(rim, .022, .003)","thin = Math.max(side * smooth(u, 66, 58) * smooth(rim, .022, .003)")
rep("fade > .6 ? .80 : 0","fade > .6 ? mix(.80, .45, smooth(u, 56, 66)) : 0")
# こめかみの毛は生えぎわを越えない
rep("low) * mix(1, .60, f) * (.60 + .65 * rnd());","low) * mix(1, .60, f) * (.60 + .65 * rnd()), cap = mix(.06, Math.max(0, rim) * .80 + .004, smooth(u, 17, 27) * smooth(u, 66, 54));")
rep("return [L, add(mul(d,","return [Math.min(L, cap), add(mul(d,")
rep("aS.w * mix(.10, 1., smoothstep(-.076, -.030, at.y))","aS.w * mix(1., .84, smoothstep(.045, .005, at.y) * smoothstep(-.010, -.045, at.z)) * mix(1., 1.42, smoothstep(-.014, -.046, at.y)) * smoothstep(-.074, -.050, at.y)")
open(S+'bin/apply93.py','w').write(s)
load('bin/apply92.py')
rep(".8 * g(length(gp - vec2(.0450, -.0270)), .0034)",".6 * g(length(gp - vec2(.0450, -.0275)), .0032) + .34 * g(seg(gp, vec2(.0455, -.0265), vec2(.0550, -.0100)), .0036)")
open(S+'bin/apply92.py','w').write(s)
