exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
p='/private/tmp/claude-501/s/787324840394/scratchpad/bin/cookkeys.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# 32.8秒: 奥の手は手前のそでに隠れる
r("988:(('B',1411,288)","985:(('B',1405,291),.26,(1441,645),None,(1301,242),None,\"r: [1268, 478, -.05], rh: [-.70, -.60, -.3, .2, .6, -.6, .3, .4, .10, .25]\"),\n988:(('B',1411,288)")
# 後半: 手前の手首はもっとカメラ寄り
r("l: [1428, 782, .55]","l: [1428, 782, .60]"); r("l: [1448, 788, .57]","l: [1448, 788, .66]"); r("l: [1492, 800, .60]","l: [1492, 800, .74]"); r("l: [1535, 808, .60]","l: [1535, 808, .76]"); r("l: [1572, 815, .60]","l: [1572, 815, .76]"); r("l: [1651, 830, .60]","l: [1651, 830, .76]")
open(p,'w').write(s)
edits({'hall.js':[
 ("qrot(o.qC, [1, 0, 0]), qrot(o.qC, [0, 0, 1]), .080, .056], [mad(o.N, nd, .010), nx, nz, .054, .050], [mix(o.N, T, .45), nx, nz, .053, .053]","qrot(o.qC, [1, 0, 0]), qrot(o.qC, [0, 0, 1]), .064, .040], [mad(o.N, nd, .010), nx, nz, .050, .044], [mix(o.N, T, .45), nx, nz, .051, .051]"),
 ("add(rib(yb, zb * thin(i)), mul(up, lift))","add(rib(yb, zb * (1 + thin(i)) / 2), mul(up, lift))"),
 # そでの根もとの口は胴の中へすぼめる
 ("const f = mix1(1, fat, smooth(i, 9, 4)); return [t, a * f, d * f]; })","const f = mix1(1, fat, smooth(i, 9, 4)) * (fat > 1 && i < 2 ? [.40, .78][i] : 1); return [t, a * f, d * f]; })"),
 ("    topPaint: () => `c *= 1.27; cAO *= 1. - .35 * line(q.x - .094, .0012) * step(2.8, vG.y) * step(12., vG.x) * step(vG.x, 36.);`,","    topPaint: () => 'c *= 1.27;',"),
 ("308, 22).scale(1, .85, 1.20), q = cap","308, 22).scale(1.05, .85, 1.20), q = cap"),
 ("{ side: THREE.DoubleSide }), [0, .012, .007], [-.62, 0, 0]]); };","{ side: THREE.DoubleSide }), [0, .008, .007], [-.70, 0, 0]]); };"),
],'face.js':[("ear: .80, earY: .006,","ear: .80, earY: .009,")]})
