exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
import re
p='/private/tmp/claude-501/s/787324840394/scratchpad/bin/cookkeys.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r("l: [1482, 764, .55], lp: [.24, -.28, .95], lh: [-.45, -.86, -.20,","l: [1482, 764, .60], lp: [-.05, .15, 1], lh: [-.40, -.88, -.12,")
for a,b in (("l: [1520, 764, .53]","l: [1520, 764, .61]"),("l: [1537, 768, .52]","l: [1535, 768, .62]"),("l: [1573, 778, .51]","l: [1572, 778, .62]"),("l: [1612, 790, .50]","l: [1610, 790, .62]"),("l: [1668, 798, .50]","l: [1664, 798, .62]"),("l: [1696, 802, .50]","l: [1692, 802, .62]")): r(a,b)
open(p,'w').write(s)
edits({'hall.js':[
 ("add(rib(yb, zb * (1 + thin(i)) / 2), mul(up, lift))","add(rib(yb - (1 - thin(i)) * .06, zb * (1 + thin(i)) / 2), mul(up, lift))"),
]})
