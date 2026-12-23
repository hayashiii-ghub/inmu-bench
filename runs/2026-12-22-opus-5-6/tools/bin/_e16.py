S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply92.py')
rep('''"  if (close > 0.) d = sm(d, cone(b, vec3(.0475, -.040, .006), vec3(.0425, -.085, .020), .0185, .0170), .034);   // あごの角のうしろを首へなだらかにつなぐ\\n  d = sm(d, el(b, vec3(0., chinY + .0190, .0755 + chinZ)"''','''"  d = sm(d, el(b, vec3(0., chinY + .0190, .0755 + chinZ)"''')
i=s.index("'face.js': [")+len("'face.js': [")
s=s[:i]+'''
 ("vec3(.0525 * jawW, -.056 + jawY, .004)", "vec3(.0525 * jawW, -.056 + jawY, .004 + .022 * close)"), ("zc = .010 + .040 * k;", "zc = .010 + .040 * k + .012 * close;"),'''+s[i:]
rep(".0125 * smooth(r, .60, 1) * smooth(Math.cos(t), -.20, .36)",".0110 * smooth(r, .80, 1) * smooth(Math.cos(t), -.12, .36)")
open(S+'bin/apply92.py','w').write(s)
load('bin/apply91.py')
rep("[.0105, .008], [.002, .007]]","[.0085, .009], [-.004, .016]]")
open(S+'bin/apply91.py','w').write(s)
