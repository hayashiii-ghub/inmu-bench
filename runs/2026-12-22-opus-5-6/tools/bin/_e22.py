S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply92.py')
rep("F.update(brow0=.0172, brow1=.0205, brow2=.0178)","F.update(noseY=-.0396, upturn=.0010, brow0=.0172, brow1=.0205, brow2=.0178)")
rep("lip: \\'#9a5c66\\', earY","lip: \\'#9a5c66\\', moles: [[-.0046, -.0425, .0011], [.0096, -.009, .0010], [-.008, .051, .0007], [.036, .036, .0006], [.048, -.072, .0006], [.039, -.086, .0007]], earY")
rep("vec3(.98, .58, .48), close * smoothstep(noseY - .0085","vec3(.94, .72, .64), close * smoothstep(noseY - .0085")
rep("step(.06, r.z));   // 小鼻の横の赤茶の影\\n","step(.06, r.z));   // 小鼻の横の赤茶の影\\n  c *= mix(vec3(1.), vec3(.68, .52, .46), close * step(.075, r.z) * max(g(length((vec2(q.x, r.y) - vec2(noseW - .0010, noseY + .0050)) * vec2(1., 1.05)), .0088), .62 * g(seg(vec2(q.x, r.y), vec2(.0105, -.0130), vec2(.0140, noseY + .0110)), .0062)));   // 小鼻と鼻のわきは、まわりより赤茶に沈む\\n")
i=s.index("'face.js': [")+len("'face.js': [")
s=s[:i]+'''
 ("c = mix(c, lc, lips * mix(.58, .84, shine));", "lips *= 1. - .85 * close * (1. - pucker) * smoothstep(.50, .98, uu) * step(r.y, mouthY + corner); c = mix(c, lc, lips * mix(.58, .84, shine));"),'''+s[i:]
open(S+'bin/apply92.py','w').write(s)
load('bin/apply93.py')
rep(".0040, -.056, -.067]",".0040, -.060, -.071]")
rep("smoothstep(-.074, -.050, at.y))","smoothstep(-.076, -.046, at.y))")
rep("if (rnd() < Math.max(fade","if (u > 63 && u < 100 && rim < .014 || rnd() < Math.max(.62 * smooth(u, 22, 30) * smooth(u, 52, 45) * smooth(rim, .013, .001), fade")
open(S+'bin/apply93.py','w').write(s)
