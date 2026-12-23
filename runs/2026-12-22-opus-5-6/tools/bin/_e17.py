S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply91.py')
i=s.index("'body.js': [")+len("'body.js': [")
s=s[:i]+'''
 ("cAO *= mix(1., .34, smoothstep(5.0, 7.3, vG.y) * smoothstep(.62, .30, a)); cR = .46;", "float close = step(.0005, uFab.y); cAO *= mix(1., .34, smoothstep(5.0, 7.3, vG.y) * smoothstep(mix(.62, .42, close), mix(.30, .18, close), a)); cR = .46;"),
 ("smoothstep(5.2, 6.1, vG.y + 2.4 * (back - .80)) * smoothstep(.66, .80, back));` });", "mix(smoothstep(5.2, 6.1, vG.y + 2.4 * (back - .80)) * smoothstep(.66, .80, back), smoothstep(-.20, .30, vG.y - 7. - 5. * (.76 - back)), close));` }); this.throat = throat.userData.fab;"),
 ("    const nk = (.5 + w / 2)", "    this.throat.y = p.shut ? .001 : 0;   // 肌では織り目を使わないので、横顔の大写しの印にする\\n    const nk = (.5 + w / 2)"),'''+s[i:]
open(S+'bin/apply91.py','w').write(s)
load('bin/apply93.py')
rep("for (int i = 0; i < 2; i++) at += aN * (aS.w - head(at));","for (int i = 0; i < 2; i++) at += aN * (aS.w - min(head(at), at.y < -.012 ? collar(at) : 1.));")
rep("(U ? '#define WORN\\\\n' + FACE.HEAD : '')","(U ? '#define WORN\\\\n' + FACE.HEAD + 'float collar(vec3 p) { float t = clamp((-.030 - p.y) / .042, 0., 1.4); return (length(vec2(p.x, p.z + mix(.010, .0225, t)) / vec2(mix(.061, .0686, t), mix(.0455, .068, t))) - 1.) * .055; }\\\\n' : '')")
rep("side * smooth(rim, .013, .001)","side * smooth(rim, .022, .003)")
open(S+'bin/apply93.py','w').write(s)
load('bin/apply92.py')
rep("mix(-.013, -.006, close), mix(.019, .008, close)","mix(-.013, -.008, close), mix(.019, .015, close)")
open(S+'bin/apply92.py','w').write(s)
