S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply92.py')
rep("ic = mix(ic, vec3(.0115, .0088, .0088), .55 * close);","ic = mix(ic, vec3(.050, .023, .016), .65 * close);")
rep("mix(vec3(.003), vec3(.0100, .0086, .0088), close), pup)","mix(vec3(.003), vec3(.038, .0195, .0135), close), pup)")
rep(".84 * fold - .26 * chk + (.32 + .12 * smile) * phil +",".84 * fold - .26 * chk +")
rep("vec3(.75, 1.05, 1.12)); }","vec3(.75, 1.05, 1.12) + (.32 + .12 * smile) * phil); }")
open(S+'bin/apply92.py','w').write(s)
