exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({
'dance.js':[
 ("if (s[a][2] < -.04) s[a] = [s[a][0] - deep * smooth(-s[a][2], .04, .1), ...s[a].slice(1)];",
  "if (s[a][2] < -.04) { s[a] = [s[a][0] - deep * smooth(-s[a][2], .04, .1), ...s[a].slice(1)]; if (deep > .04) s[a].splice(3, 3, 1, -.15, .55); }"),
 ("センターは指先が触れるだけ、ほかの人は深く組む","センターは指先が触れるだけ、ほかの人は深く組む。大写しの2人はひじが前へ出る"),
],
'body.js':[
 # 肩: 首まわりとえりは形を保ち、肩先だけを持ち上げる
 ("const sh = mul(add(p.S[0], p.S[1]), .5), sx = unit(sub(p.S[0], p.S[1])), up = sub(sh, p.C), fw = qrot(p.qC, [0, 0, 1]);",
  "const sh = mul(add(p.S[0], p.S[1]), .5), sx = unit(sub(p.S[0], p.S[1])), Yc = qrot(p.qC, [0, 1, 0]), lift = Math.max(0, dot(sub(sh, p.C), Yc) - (this.me.sh || 0)), up = mad(sub(sh, p.C), Yc, -lift), fw = qrot(p.qC, [0, 0, 1]);"),
 ("    // 手を頭へ上げると、肩先だけが首より高く盛り上がる\n    if (raise > .01) for (let i = 7; i < 13; i++) for (let j = 0; j <= 48; j++) { const v = G.get('jacket', i, j), x = Math.abs(dot(sub(v, p.C), sx)) / w; G.put('jacket', i, j, mad(v, qrot(p.qC, [0, 1, 0]), raise * ([.045, .045, .036, .026, .020, 0][i - 7] * smooth(x, .08, .17) - (i > 9 ? .018 : 0) * smooth(x, .10, .06)))); }",
  "    // 腕を上げると、えりの外側の肩先だけが盛り上がる。えりと首まわりは形を保って少し下がる\n    this.sink = .014 * raise; this.up = up;\n    if (lift + raise > .002) for (let i = 7; i < 13; i++) for (let j = 0; j <= 48; j++) { const v = G.get('jacket', i, j), x = Math.abs(dot(sub(v, p.C), sx)) / w, m = i - 7; G.put('jacket', i, j, mad(v, Yc, (raise * [.045, .045, .030, .012, .006, 0][m] + lift * [0, .4, .9, 1, .9, .5][m]) * smooth(x, .11, .17) - (m ? this.sink : 0) * (1 - smooth(x, .11, .15)))); }"),
 ("place(this.chest, mad(p.C, sub(mul(add(p.S[0], p.S[1]), .5), p.C), .5), p.qC); this.chest.position.y -= .022;","place(this.chest, mad(p.C, this.up, .5), p.qC); this.chest.position.y -= .022 + this.sink;"),
 # 遠くの手: 指の断面を9角にして、すき間を作らない
 ("for (const [list, d] of [[ix, 1], [low, 3]]) if (i % d + j % d === 0) { const k = (c * (R + 1) + i) * W + j; list.push(k, k + d, k + d * W, k + d, k + d * W + d, k + d * W); }",
  "for (const [list, d, e] of [[ix, 1, 1], [low, 3, 2]]) if (i % d + j % e === 0) { const k = (c * (R + 1) + i) * W + j; list.push(k, k + e, k + d * W, k + e, k + d * W + e, k + d * W); }"),
],
'stage.js':[("d.head.userData.U.uScalp.value.x = i === 3 ? solo ? .62 : .9 : 1;","")] if False else [
 ("const inHall = b >= HALL.FROM;","crew[3].head.userData.U.uScalp.value.x = solo ? .32 : .62; const inHall = b >= HALL.FROM;"),
],
})
p='/private/tmp/claude-501/s/787324840394/scratchpad/pose/bake.py'; s=open(p).read()
s=s.replace("W[:,9]=np.where(d>90,W[:,9],24-10*lau)","W[:,9]=np.where(d>90,np.maximum(W[:,9],14),30-14*lau)")
if '最初の大写し: ' not in s:
    a="    if s not in (0,27.84):   # 引きの場面: "; assert s.count(a)==1
    s=s.replace(a,"    if s==0: g=np.clip((W[:,1]+10)/10,0,1); W[:,2]+=1.5*g; W[:,10]=np.maximum(W[:,10],35*g)   # 最初の大写し: 「お」の形以外は、口角が上がった笑顔で歌う\n"+a)
open(p,'w').write(s)
