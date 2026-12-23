S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply91.py')
rep("[1.3, -5, 12]], .2, .1, [.46, .36, .33]","[1.3, -5, 12]], 0, .1, [.46, .36, .33]")
rep("up = (v, k) => [v[0], add(v[1], qrot(p.qC, [0, h * k, 0]))]","up = (v, k, m) => [v[0], add(v[1], qrot(p.qC, [h * m, h * k, 0]))]"); rep("S: up(p.S, 1.5), E: up(p.E, 2.4) }","S: up(p.S, 1.3, 1.3), E: up(p.E, 2.3, 0) }")
open(S+'bin/apply91.py','w').write(s)
load('bin/apply93.py')
rep("vec3(.0085, .0095, .0125) + fr","vec3(.0075, .0085, .0115) + fr"); rep("vGlow * root * (.3 + 1.4 * vS.y)","vGlow * root * (.12 + 2.6 * vS.y * vS.y * vS.y)")
open(S+'bin/apply93.py','w').write(s)
load('bin/apply94.py')
rep("[29.1, 0.268, 0.56, 180, -0.055]","[29.063, 0.36, 0.56, 180, -0.055], [29.137, 0.262, 0.56, 180, -0.055]"); rep("[28.9, 0.712, 0.56, 180, -0.055]","[28.9, 0.76, 0.56, 180, -0.055]")
rep("[29.58, -0.245, 0.56, 235, -0.055], [29.62, -0.36, 0.56, 255, -0.055]","[29.58, -0.31, 0.56, 235, -0.055], [29.62, -0.42, 0.56, 255, -0.055]")
open(S+'bin/apply94.py','w').write(s)
