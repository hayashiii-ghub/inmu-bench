S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply92.py')
rep("+ (1. - smile) * (.0020 + .0060 * ft), fold","+ .0040 * smile + (1. - smile) * (.0020 + .0060 * ft), fold")
open(S+'bin/apply92.py','w').write(s)
load('bin/apply93.py')
rep(".0040, -.060, -.071]",".0040, -.049, -.071]")
rep("thin = Math.max(side * smooth(u, 66, 58) * smooth(rim, .022, .003), .95 * bk * smooth(rim, .018, .002));","thin = Math.max(.78 * side * smooth(u, 66, 58) * smooth(rim, .022, .003), .94 * bk * smooth(rim, .024, .002));")
rep(", .78 * thin))",", thin))")
rep("fr * vec3(.030, .012, .010)","fr * vec3(.018, .010, .009)")
open(S+'bin/apply93.py','w').write(s)
