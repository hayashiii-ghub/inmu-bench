S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply93.py')
rep("aS.w * mix(1., .84,","aS.w * mix(1., .52, smoothstep(.050, .108, at.y)) * mix(1., .84,")
rep("[.0660, .0620, .0550,","[.0730, .0680, .0560,")
rep("add(mul(n, .40), [bell() * .35 - .10, hang ? -.60 : .10, .55])","add(mul(n, .28), [bell() * .35 - .10, hang ? -.85 : -.28, .42])")
open(S+'bin/apply93.py','w').write(s)
