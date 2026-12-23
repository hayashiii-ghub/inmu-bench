S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply93.py')
rep(".0040, -.056, -.067]",".0040, -.060, -.071]")
rep("smoothstep(-.074, -.050, at.y)","smoothstep(-.076, -.046, at.y)")
rep("if (rnd() < Math.max(fade","if (u > 63 && u < 100 && rim < .014 || rnd() < Math.max(.62 * smooth(u, 22, 30) * smooth(u, 52, 45) * smooth(rim, .013, .001), fade")
open(S+'bin/apply93.py','w').write(s)
