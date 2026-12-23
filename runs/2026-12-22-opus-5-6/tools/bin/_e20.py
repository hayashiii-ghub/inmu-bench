S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply92.py')
rep("vec3(.98, .58, .48), close)","vec3(.98, .58, .48), close * smoothstep(noseY - .0085, noseY - .0035, r.y))")
rep("vec3(.46, .38, .37) * (.6 + .8 *","vec3(.31, .235, .245) * (.6 + .8 *")
rep("browD: .80","browD: .88")
rep("c *= exp((.44 * fold * (1. + pucker) +","c *= exp((.42 * g(length(vec2(q.x, r.y) - vec2(.0205, .0120)), .0085) + .44 * fold * (1. + pucker) +")
open(S+'bin/apply92.py','w').write(s)
