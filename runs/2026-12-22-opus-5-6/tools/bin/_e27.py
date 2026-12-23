S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply92.py')
rep("float z = 1. - .70 * close * smoothstep(-.5, .7, v);","float z = 1. - mix(.70, .15, away) * close * smoothstep(-.5, .7, v);")
rep("F.update(bridge=.62, eyeD=.0028,","F.update(bridge=.62, eyeD=.0029, eyeU=.0043,")
i=s.index("'face.js': [")+len("'face.js': [")
s=s[:i]+'''
 ("vec2 lidEdge(float u, float shut) {", "float away = 0.;   // 横顔で、輪かくのきわに見える奥の目を塗るあいだだけ1。奥の目は目尻が隠れ、開いて見える\\nvec2 lidEdge(float u, float shut) {"),
 ("  vec3 p = skew(vLoc), r = rest(p), d", "  away = close * step(0., vLoc.x);\\n  vec3 p = skew(vLoc), r = rest(p), d"),'''+s[i:]
open(S+'bin/apply92.py','w').write(s)
load('bin/apply93.py')
rep("cap = mix(.06, Math.max(0, rim) * .80 + .004, smooth(u, 17, 27) * smooth(u, 66, 54));","cap = Math.max(0, rim) * .80 + .004 + .056 * (1 - Math.max(smooth(u, 17, 27) * smooth(u, 66, 54), bk));")
open(S+'bin/apply93.py','w').write(s)
