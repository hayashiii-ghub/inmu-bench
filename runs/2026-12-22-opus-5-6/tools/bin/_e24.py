S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply92.py')
rep(".0090 * up - .0045 * agape",".0090 * max(up, close * smoothstep(.25, .45, smile)) - .0045 * agape")
rep("fold = mix(.35, 1., smile) * g(q.x - .0385 + .0045 * ft + .0105 * ft * ft * ft * ft, .0052) * smoothstep(-.12, .12, ft) * smoothstep(1.15, .82, ft);",
    "fw = smoothstep(-.12, .12, ft) * smoothstep(1.15, .82, ft), fx = q.x - .0385 + .0045 * ft + .0105 * ft * ft * ft * ft + (1. - smile) * (.0020 + .0060 * ft), fold = mix(mix(.70, .40, pucker), 1., smile) * fw * g(fx, .0052), chk = (1. - pucker) * fw * smoothstep(.10, .35, ft) * g(fx - .0125, .0070), phil = (1. - pucker) * g(r.y - mouthY - .0150, .0085) * smoothstep(.037, .027, q.x) * step(.06, r.z);")
rep(".44 * fold * (1. + pucker) +",".84 * fold - .26 * chk + (.32 + .12 * smile) * phil +")
i=s.index("'face.js': [")+len("'face.js': [")
s=s[:i]+'''
 ("lip: col(X.lip), scalp:", "lip: col(X.lip), mole: Array.from({ length: 8 }, (_, k) => new THREE.Vector3(...(X.moles?.[k] || [0, 0, 0]))), scalp:"), ("U.uScalp.value = t.scalp;", "U.uScalp.value = t.scalp; U.uMole.value = t.mole;"),'''+s[i:]
open(S+'bin/apply92.py','w').write(s)
