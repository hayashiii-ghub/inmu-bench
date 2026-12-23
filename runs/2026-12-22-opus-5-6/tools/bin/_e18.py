S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply93.py')
rep("at += aN * (aS.w - min(head(at)","at += aN * (aS.w * mix(.10, 1., smoothstep(-.076, -.030, at.y)) - min(head(at)")
rep("fade > .6 ? .50 : 0","fade > .6 ? .80 : 0")
rep("low = bk * smooth(y, -.020, -.070)","low = bk * smooth(y, -.010, -.050)")
open(S+'bin/apply93.py','w').write(s)
load('bin/earfit.py')
rep("a[0]<.05","a[0]<.13")
open(S+'bin/earfit.py','w').write(s)
