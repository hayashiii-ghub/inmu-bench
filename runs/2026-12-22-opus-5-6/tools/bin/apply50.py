exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
p='/private/tmp/claude-501/s/787324840394/scratchpad/bin/cookkeys.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r("l: [1448, 788, .66], lp: [.55, -.1, .9]","l: [1448, 788, .72], lp: [.5, -.1, .87]"); r("l: [1478, 795, .70]","l: [1478, 795, .78]"); r("l: [1500, 800, .74]","l: [1500, 800, .82]"); r("l: [1552, 812, .76]","l: [1552, 812, .84]"); r("l: [1592, 818, .76]","l: [1592, 818, .84]"); r("l: [1650, 828, .76]","l: [1650, 828, .84]"); r("l: [1672, 832, .76]","l: [1672, 832, .84]")
open(p,'w').write(s)
edits({'hall.js':[("emissive.set('#5a564c');   // 裏まで明るく見える const","emissive.set('#5a564c'); const")]})
