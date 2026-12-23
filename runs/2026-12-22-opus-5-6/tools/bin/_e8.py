S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply91.py')
rep("S: up(p.S, 1.3, 1.3), E: up(p.E, 2.3, 0) }","S: up(p.S, 1.7, 1.3), E: up(p.E, 2.7, 0) }")
# 腕を横へ上げたとき、そでの付け根を閉じた丸い肩にする
k=s.index(' ("    [1, -1].forEach((g, j) => {\\n      const slip ='); s=s[:k]+''' ("SLEEVE, .24, w); G.limb(", "SLEEVE, .24, w); if (j && p.tuck?.[1]) { const o = [0, 5, 10, 15].reduce((v, c) => mad(v, G.get('sr', 0, c), .25), [0, 0, 0]), a = unit(sub(p.S[1], p.E[1])); for (let c = 0; c < 20; c++) G.put('sr', 0, c, mad(o, a, .02)); } G.limb("),
 ("const f = [.0016", "const f = [.0016") if False else ("kind: 'sleeve', paint: 'float inn = smoothstep(2.1, 1.6, vG.y);", "kind: 'sleeve', paint: 'float inn = smoothstep(2.1, 1.6, vG.y) * step(uLin.b, .02);"),
'''+s[k:]
rep("o3.userData.tint = u.uCol.value;","o3.userData.tint = u.uCol.value;",s.count("o3.userData.tint = u.uCol.value;"))
open(S+'bin/apply91.py','w').write(s)
load('bin/apply92.py')
rep("white = mix(vec3(.46, .29, .265), vec3(.22, .062, .050)","white = mix(vec3(.33, .205, .185), vec3(.15, .042, .034)")
open(S+'bin/apply92.py','w').write(s)
load('bin/apply94.py')
rep("side ? .014 : .00045","side ? .017 : .00045")
rep("[30.3, -1.3, -0.45, 65, 0.04], [30.85, -0.7, -0.45, 65, 0.04], [31.1, -0.45, -0.45, 65, 0.04], [31.83, -0.42, -0.45, 65, 0.04]","[30.3, -1.24, -0.38, 85, 0.04], [30.85, -0.67, -0.38, 85, 0.04], [31.1, -0.435, -0.38, 85, 0.04], [31.83, -0.405, -0.38, 85, 0.04]")
rep("[30.54, -0.58, -0.65, 45, 0.09], [30.84, -0.44, -0.65, 45, 0.05], [30.98, -0.36, -0.65, 45, 0.05], [31.83, -0.42, -0.65, 45, 0.04]","[30.54, -0.58, -0.65, 45, 0.09], [30.84, -0.40, -0.55, 45, 0.09], [30.98, -0.33, -0.55, 45, 0.09], [31.83, -0.385, -0.55, 45, 0.08]")
open(S+'bin/apply94.py','w').write(s)
