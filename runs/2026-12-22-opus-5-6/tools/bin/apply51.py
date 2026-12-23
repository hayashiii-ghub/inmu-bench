exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
p='/private/tmp/claude-501/s/787324840394/scratchpad/bin/cookkeys.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
for a,b in (('(-90,0)','(-85,0)'),('(-81,0)','(-76,0)'),('(-77,0)','(-72,0)'),('(-74,0)','(-69,0)'),('(-68,0)','(-62,0)')): r(a,b)
r("l: [1428, 782, .60]","l: [1445, 762, .56]"); r("l: [1448, 788, .72], lp: [.5, -.1, .87]","l: [1482, 764, .55], lp: [.24, -.28, .95], lh: [-.45, -.86, -.20, -.80, .45, -.1, .74, .55, 0, .74]")
r("l: [1478, 795, .78]","l: [1520, 764, .53]"); r("l: [1500, 800, .82]","l: [1537, 768, .52]"); r("l: [1552, 812, .84]","l: [1573, 778, .51]"); r("l: [1592, 818, .84]","l: [1612, 790, .50]"); r("l: [1650, 828, .84]","l: [1668, 798, .50]"); r("l: [1672, 832, .84]","l: [1696, 802, .50]")
r("l: [1552, 603, .60]","l: [1552, 612, .60], lh: [-.95, .05, .1, .1, .1, 1, .32, .6, .1, .32]"); r("l: [1470, 578, .52], lh: [-.95, .1, 0, .1, .2, 1, .15, .7, .15, .15]","l: [1470, 596, .52], lh: [-.95, .1, 0, .1, .2, 1, .30, .6, .12, .30]")
open(p,'w').write(s)
edits({'hall.js':[
 (".035 * smooth(r[2], .2, .5)])","(L.setback || 0) * (smooth(r[2], .15, .40) - 1) + .035 * smooth(r[2], .2, .5)])"),
 ("cap: [1.10, -.012],","cap: [1.10, -.012], long: .14, setback: .018, weave: .35, creases: [.0020, .013, .016],"),
 ("const f = mix1(1, fat, smooth(i, 9, 4)) * (L.cap && !i ? .5 : 1); return [t, a * f, d * f]; })","const f = mix1(1, fat, smooth(i, 9, 4)) * (L.cap && !i ? .5 : 1); return [t + (L.reach || 0) * smooth(i, 8, 11), a * f, d * f]; })"),
 ("nx, nz, .050, .044], [mix(o.N, T, .45), nx, nz, .051, .052], [mix(o.N, T, .75), nx, nz, .052, .058], ...[[-.066, .050, .064], [-.030, .058, .066]]","nx, nz, .050, .040], [mix(o.N, T, .45), nx, nz, .051, .045], [mix(o.N, T, .75), nx, nz, .052, .060], ...[[-.066, .052, .067], [-.030, .058, .067]]"),
 ("smoothstep(3.76, 3.92, vG.y + 1.8 * (back - 1.)","smoothstep(3.10, 3.34, vG.y + 2.4 * (back - 1.)"),
 ("-.008, -.020, -.026, -.056, -.070], stubble","-.008, -.020, -.026, L.face === 5 ? -.070 : -.056, L.face === 5 ? -.095 : -.070], stubble"),
 ("emissive.set('#5a564c')","emissive.set('#7a7566')"),
 ("away(.074, r), r, .0085, .001, .006).disc(24 + away(.074, r)","away(.078, r), r, .0085, .001, .006).disc(24 + away(.078, r)"),
 ("wool(L.top, { folds: L.stand ? [.0016, .008, .006] : [.0028, .012, .010],","wool(L.top, { weave: L.weave, folds: L.creases || (L.stand ? [.0016, .008, .006] : [.0028, .012, .010]),"),
 ("wool(L.sleeve, { folds: [L.stand ? .0022 : .0040, .016, .010],","wool(L.sleeve, { weave: L.weave, folds: [L.stand ? .0022 : .0040, .016, .010],"),
]})
# long は裾の長さで使用済みなので、そで丈は reach にする
q='/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/hall.js'; t=open(q).read(); assert t.count("long: .14, setback")==1; open(q,'w').write(t.replace("long: .14, setback","reach: .14, setback"))
