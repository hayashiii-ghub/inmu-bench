S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply91.py')
rep("this.dye = dyed.map(u => u.tint);","this.dye = dyed.filter(u => u.tint.equals(col(L.suit))).map(u => u.tint);")
rep("x0 = h < 7.6 ? 4.8 + .42 * (h + .4) : Math.max(5.2, 8.2 - .5 * (h - 7.6)),","x0 = (h < 7.6 ? 4.8 + .42 * (h + .4) : Math.max(5.2, 8.2 - .5 * (h - 7.6))) - 4.8 * (far / 84) ** 2 * clamp((h + 5) / 10, 0, 1),")
rep("v[1] + up / 100 * smooth(-x, 9, 19)","v[1] + up / 200 * smooth(-x, 9, 19)")
rep("E: up(p.E, .5) }","E: up(p.E, 1.9) }")
rep("[-6.2, 9.8, 4.1], [-5.6, 9.1, 4.6], [-5.4, 8.4, 5.2]","[-5.4, 9.8, 3.2], [-5.2, 9.1, 4], [-5.2, 8.4, 4.8]")
rep("[4.4, 10.4, 2.6], [4.1, 9.4, 3.2], [3.2, 7.1, 4.7], [2.5, 5, 6.2], [1.6, 3.3, 7.7]","[3.5, 10.4, 2.2], [3.2, 9.4, 2.8], [2.4, 7.1, 4.3], [1.8, 5, 5.9], [1.2, 3.3, 7.5]")
rep("[2.8, 8.6, 7.4], [2.3, 7.5, 8.2], [2.4, 6.3, 8.5], [2.7, 4.7, 8.9], [2.8, 3.4, 9.5], [2.6, 1.9, 10.2]","[3.2, 8.4, 7.3], [3.3, 7.4, 8], [3.6, 6.2, 8.3], [3.6, 4.7, 8.8], [3.3, 3.4, 9.5], [2.8, 1.9, 10.2]")
rep("[[3.2, 7, 7.4], [3.4, 5, 8], [3, 2.5, 8.6], [2.4, -0.5, 9.6], [1.6, -5, 10.6]], [[6.1, 6.8, 4.8],","[[2.6, 8.6, 5.4], [2.4, 7, 6.6], [2.6, 5, 7.3], [2.2, 2.5, 8], [1.6, -0.5, 9.2], [1, -5, 10.4]], [[6.4, 8.8, 2.6], [6.1, 6.8, 4.6],")
rep("c = [.66, .62, .69]] of SHIRT","c = [.55, .515, .575]] of part")
rep("+ puff * Math.sin(Math.PI * Math.sqrt(w))","+ puff * Math.min(1, s * 5) * Math.sin(Math.PI * Math.sqrt(w))")
i=s.index("      const v = [], tone = [], ix = [], n = 96, k = 28; for (const [I, O"); s=s[:i]+"      this.linen = [SHIRT.slice(0, 2), SHIRT.slice(2)].map(part => {\n"+s[i:]
rep("this.linen = new THREE.Mesh(q, mat); this.linen.castShadow = this.linen.receiveShadow = true; g.add(this.linen);","const m = new THREE.Mesh(q, mat); m.castShadow = m.receiveShadow = true; g.add(m); return m; });")
rep("place(this.linen, p.C, p.qC);","this.linen.forEach((m, k) => place(m, k && p.tuck ? add(p.C, qrot(p.qC, [-.017 * (p.tuck[0] / 84) ** 2, 0, 0])) : p.C, p.qC));")
open(S+'bin/apply91.py','w').write(s)
load('bin/apply92.py')
for a in ["mix(.0500, .0440, close)","mix(.70, 1., smoothstep(0., .35, t))","mix(.45, .16, close)","vec3(.40, .335, .315)","c *= exp("]: print(a, s.count(a))
