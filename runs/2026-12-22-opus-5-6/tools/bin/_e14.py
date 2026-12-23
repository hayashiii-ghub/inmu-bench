S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply92.py')
rep("mix(vec3(.040, .006, .006), vec3(.150, .030, .034), smoothstep(.098, .116, o.z))","mix(vec3(.045, .008, .007), vec3(.240, .098, .112), smoothstep(.012, .002, abs(o.x)))")
rep("vec3(.94, .84, .66), close) : vec3(1.))","vec3(.94, .84, .66), close) : vec3(1.)) * mix(vec3(1.), vec3(.52, .42, .42), close * pucker)")
i=s.index("'face.js': [")+len("'face.js': [")
s=s[:i]+'''
 ("bot = mouthY - lipD * pow(max(1. - pow(u, 2.4), 0.), .62);", "bot = mouthY - lipD * mix(pow(max(1. - pow(u, 2.4), 0.), .62), pow(max(1. - pow(u, 1.8), 0.), .85), close * pucker);"),'''+s[i:]
open(S+'bin/apply92.py','w').write(s)
load('bin/apply91.py')
rep("[[27.84, 90, 12, 4,","[[27.84, 80, 13, 4,"); rep("[28.176, 66, 13, 5,","[28.176, 60, 14, 5.5,")
open(S+'bin/apply91.py','w').write(s)
import json
b=json.load(open(S+'shot/ba0.json')); b['x'][0:3]=[77,12,2]; json.dump(b,open(S+'shot/ba.json','w'))
