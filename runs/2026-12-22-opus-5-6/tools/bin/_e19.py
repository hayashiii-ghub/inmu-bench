S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply92.py')
# 目
rep("vec3(.80, .72, .68) * smoothstep(.0012, .0006, length((n.xy","vec3(.90, .80, .75) * smoothstep(.00080, .00035, length((n.xy")
rep("vec3(2.6, 1.7, 1.3), close)","vec3(1.35, 1., 1.), close)")
rep("vec3(.33, .205, .185), vec3(.15, .042, .034)","vec3(.215, .118, .105), vec3(.105, .030, .024)")
# まゆ
rep("(q.x - .0105) / mix(.0500, .0440, close * step(p.x, 0.))","(q.x - mix(.0105, .0050, close)) / mix(.0500, mix(.0555, .0490, step(p.x, 0.)), close)")
rep("mix(.30, 1.06, smoothstep(.04, .36, t))","mix(.12, 1.06, smoothstep(.0, .46, t))")
rep("mix(1., .78, close * smoothstep(.12, .40, t))","mix(1., .70, close)")
rep("browT: 1.12, browD: .92","browT: 1.12, browD: .80"); rep("sock: .008","sock: .002")
i=s.index("'face.js': [")+len("'face.js': [")
s=s[:i]+'''
 ("bm = smoothstep(1.45, .30, abs(v + .10))", "bm = smoothstep(mix(1.45, 1.85, close), mix(.30, .05, close), abs(v + .10))"),
 ("c = mix(c, mix(vec3(.016, .011, .010), vec3(.032, .021, .015), uHall), clamp(bm", "c = mix(c, mix(vec3(.016, .011, .010) + close * vec3(.020, .011, .009), vec3(.032, .021, .015), uHall), clamp(bm"),
 ("c = mix(c, vec3(.30, .13, .11), .5 * out_ * smoothstep(.0012, .0002, lo) * step(-.0004, lo)); }", "c = mix(c, mix(vec3(.30, .13, .11), vec3(.16, .052, .042), close), mix(.5, .8, close) * out_ * smoothstep(mix(.0012, .0017, close), .0002, lo) * step(-.0004, lo)); }"),
 (".62 * mix(.25, 1., shine) * g(length((q.xy - vec2(.0142, .0035))", ".62 * (1. - .85 * close) * mix(.25, 1., shine) * g(length((q.xy - vec2(.0142, .0035))"),
 ("c *= mix(vec3(1.), vec3(.10, .05, .045), nos);", "c *= mix(vec3(1.), mix(vec3(.10, .05, .045), vec3(.36, .22, .19), close), nos);"),
 ("c *= mix(vec3(1.), vec3(.80, .70, .62), .7 * smoothstep(noseY + .0050,", "c *= mix(vec3(1.), mix(vec3(.80, .70, .62), vec3(.98, .58, .48), close), .7 * smoothstep(noseY + .0050,"),'''+s[i:]
a=s.index("hGlow += close * (1. - cov)"); e=s.index(";",a)
s=s[:a]+"vec2 gp = vec2(abs(p.x), p.y); hGlow += close * (1. - cov) * step(.06, p.z) * vec3(.46, .38, .37) * (.6 + .8 * smoothstep(.35, .75, fine * .5 + mid * .5)) * (g(length(gp - vec2(.0287, -.0270)), .0030) + .8 * g(length(gp - vec2(.0450, -.0270)), .0034) + .7 * g(length(gp - vec2(.0134, .0473)), .0046) + .8 * g(length(gp - vec2(.0172, .0258)), .0042) + .6 * g(length(gp - vec2(.0270, .0095)), .0030))"+s[e:]
open(S+'bin/apply92.py','w').write(s)
load('bin/apply93.py')
rep(".0200, -.058, -.088]",".0200, -.056, -.078]")
open(S+'bin/apply93.py','w').write(s)
