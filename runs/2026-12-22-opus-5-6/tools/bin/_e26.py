S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply92.py')
rep("float z = 1. - close * smoothstep(.05, .60, v); a *= z; b *= z;   // 横顔の大写しでは笑って目を細め、目尻の側が閉じて線になる","float z = 1. - .70 * close * smoothstep(-.5, .7, v); a *= z; b *= z;   // 横顔の大写しでは笑って目を細め、目尻へ向けてくさび形に細くなる")
rep("vec3(.90, .80, .75) * smoothstep(.00080, .00035,","vec3(1.05, .92, .84) * smoothstep(.00062, .00028,")
rep("smoothstep(-.010, .010, r.y)","smoothstep(-.026, -.012, r.y)")
rep("F.update(noseY=-.0396,","F.update(bridge=.62, eyeD=.0028, noseY=-.0396,")
i=s.index("'face.js': [")+len("'face.js': [")
s=s[:i]+'''
 ("vec3 col = mix(white, mix(ic, vec3(.003), pup), iris)", "ic = mix(ic, vec3(.0115, .0088, .0088), .55 * close); vec3 col = mix(white, mix(ic, mix(vec3(.003), vec3(.0100, .0086, .0088), close), pup), iris)"),
 ("  // まつ毛とまぶたの縁\\n", "  // まつ毛とまぶたの縁\\n  c *= 1. + close * .34 * g(e.y - lid.y + .0021, .0011) * g(e.x + .15, .62) * step(.06, p.z);   // 下まぶたの明るい帯\\n"),'''+s[i:]
open(S+'bin/apply92.py','w').write(s)
load('bin/apply93.py')
rep("mix(1, .28, fade)]","mix(1, .24, Math.max(fade, bk * smooth(rim, .024, .003)))]")
rep(".94 * bk * smooth(rim, .024, .002)",".62 * bk * smooth(rim, .024, .002)")
rep("smoothstep(-.076, -.046, at.y)","smoothstep(-.079, -.047, at.y)")
open(S+'bin/apply93.py','w').write(s)
