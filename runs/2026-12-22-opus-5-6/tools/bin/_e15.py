import re
S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply92.py')
a=s.index("  const g = bump, rim = t =>"); e=s.index("})();",a)
s=s[:a]+'''  const g = bump, rim = t => { const c = Math.cos(t), s = Math.sin(t); return [c * (c > 0 ? .0205 : .019) * (1 - (c > 0 ? .12 : .20) * Math.max(0, -s)) - .002 * s, s * (s > 0 ? .030 : .033)]; };
  const Y1 = [[-.0045, -.0125], [-.0081, -.0084], [-.0097, -.0021], [-.0089, .0054], [-.0054, .0114], [-.0017, .0170]], Y2 = [[-.0050, .0100], [.0030, .0100]], shell = [[.0015, .0015], [-.0045, -.0040]];   // 山
  const front = [[.0012, .0254], [.0042, .0212], [.0061, .0158], [.0066, .0090], [.0042, .0037]], fold = [[-.0033, .0075], [.0040, .0062]], hole = [[.0079, -.0002], [.0050, -.0052], [.0050, -.0108], [.0055, -.0163]], root = [[.0148, -.0166], [.0096, -.0320]];   // みぞ
  const back = t => smooth(-Math.cos(t), -.75, .1), lobe = t => smooth(-Math.sin(t), .62, .92), lip = (r, t) => g(r - .66, .14) * smooth(-Math.cos(t), -.35, .25) * (1 - smooth(-Math.sin(t), .45, .85)), bowl = (x, y) => Math.exp(-(Math.hypot((x - .0005) / .0085, (y + .0055) / .0100) ** 4)), deep = y => mix(.0012, .0018, smooth(-y, .006, .015));
  const T = EARTONE;   // 明るさのむら。動画の5コマで、耳の面の位置ごとに測った比を、横と縦の4次式にした
  return earMesh(46, 128, rim, (r, t, x, y) => { const F = .84 * x - .0011, up = Math.sin(t);
    return .5 * (F + Math.sqrt(F * F + 9e-6)) - .0125 * smooth(r, .60, 1) * smooth(Math.cos(t), -.20, .36) + .0030 * g(r - .95, .10) * Math.max(back(t), smooth(up, .3, .8)) * (1 - lobe(t)) - .0020 * lip(r, t) + .0024 * Math.max(g(off(Y1, x, y), .0036), .5 * g(off(Y2, x, y), .0030)) + .0014 * g(off(shell, x, y), .0034) - .0020 * g(off(front, x, y), .0014) - .0006 * g(off(fold, x, y), .0014) - .0036 * bowl(x, y) - .0044 * g(off(hole, x, y), deep(y)) + .0012 * g(Math.hypot(x - .0120, y + .0095), .0050) + .003 * lobe(t) * g(r - .75, .3) + .006 * r * r * back(t); },
    (r, t, x, y) => { const k = (1 - .80 * g(off(hole, x, y), deep(y))) * (1 - .42 * g(off(front, x, y), .0013)) * (1 - .10 * g(off(fold, x, y), .0014)) * (1 - .22 * lip(r, t)) * (1 - .10 * bowl(x, y)) * (1 - .26 * g(off(root, x, y), .0018)); return [1, 2, 2].map((p, c) => k ** p * Math.exp(T.reduce((v, row) => v + row[c + 2] * (x / .02) ** row[0] * (y / .03) ** row[1], 0))); });
'''+s[e:]
rep("const dark = f > 0 ? shade(r, t, x, y) : .7; tone.push(dark, dark * dark, dark * dark);","const k0 = f > 0 ? shade(r, t, x, y) : .7; tone.push(...(k0.length ? k0 : [k0, k0 * k0, k0 * k0]));")
rep("edits({\n'face.js': [","EP = S+'shot/eartint.json'; EARTONE = json.dumps([[i, j, *row] for (i, j), row in zip([(i, j) for i in range(5) for j in range(5 - i)], json.load(open(EP)))]) if os.path.exists(EP) else '[]'\nedits({\n'face.js': [")
rep("import json\n","import json, os\nS = '/private/tmp/claude-501/s/787324840394/scratchpad/'\n")
rep("  const T = EARTONE;","  const T = "+chr(1)+";")
# 生えぎわまでの距離は、縁に垂直に測る。もみあげの縁は傾きが急で、縦の距離のままだと硬い線になる
i=s.index("'face.js': [")+len("'face.js': [")
s=s[:i]+'''
 ("float hy = r.y - hairY(atan(q.x, r.z)) +", "float ha = atan(q.x, r.z), hs = close * (hairY(ha + .035) - hairY(max(ha - .035, 0.))) / (.07 * length(q.xz)), hy = (r.y - hairY(ha)) / sqrt(1. + hs * hs) +"),'''+s[i:]
rep("vec3(.0450, -.040, -.002), vec3(.0400, -.085, .010), .0185, .0170), .028)","vec3(.0475, -.040, .006), vec3(.0425, -.085, .020), .0185, .0170), .034)")
open(S+'bin/apply92.py','w').write(s)
load('bin/apply93.py')
rep("ang: [0, 18, 28, 34, 41, 50, 53, 60, 66, 86, 180], line: [.0695, .0695, .0625, .0475, .0330, .0255, .0060, -.0135, -.0020, .0100, -.068]","ang: [0, 18, 28, 41, 50, 53, 60, 66, 88, 114, 180], line: [.0695, .0695, .0625, .0330, .0255, .0060, -.0135, -.0020, .0200, -.058, -.088]")
rep("edge = smooth(y - lineAt(HAIR3, a), 0, .026)","rim = (y - lineAt(HAIR3, a)) / Math.hypot(1, (lineAt(HAIR3, u + 2) - lineAt(HAIR3, Math.max(0, u - 2))) / .0054), edge = smooth(y - lineAt(HAIR3, a), 0, .026)")
rep("low = bk * smooth(y, .000, -.045)","low = bk * smooth(y, -.020, -.070)")
rep("thin = side * smooth(u, 62, 56) * smooth(y - lineAt(HAIR3, a), .014, 0);","thin = Math.max(side * smooth(rim, .013, .001), .95 * bk * smooth(rim, .018, .002));")
rep("smooth(q[1], -.070, .030)","smooth(q[1], -.092, .015)")
open(S+'bin/apply93.py','w').write(s)
