exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
import re
s=open(ROOT+'hall.js').read()
# 人4の えり は切れ込みの下端を読んでいたので、えりぐりの高さへ 15px 上げる
a=s.index("{ who: 3, seed: 5.9"); b=s.index("{ who: 4, seed: 7.7")
blk=s[a:b]; blk=re.sub(r"c: \[(\d+), (\d+), (-\.9[23])\]", lambda m:f"c: [{m[1]}, {int(m[2])-14}, {m[3]}]", blk); s=s[:a]+blk+s[b:]
open(ROOT+'hall.js','w').write(s)
edits({'hall.js':[
 # 布のすべりにくさ
 ("{ hold = 1, board = false, warm = 110, drag = .965 } = {}) => {","{ hold = 1, board = false, warm = 110, drag = .965, grip = .06 } = {}) => {"),
 ("if (d < r) { const e = r / d - 1; x[k] += dx * e; x[k + 1] += dy * e; x[k + 2] += dz * e; for (let m = 0; m < 3; m++) old[k + m] += (x[k + m] - old[k + m]) * .35; } }",
  "if (d < r) { const e = r / d - 1; x[k] += dx * e; x[k + 1] += dy * e; x[k + 2] += dz * e; const mx = x[k] - old[k], my = x[k + 1] - old[k + 1], mz = x[k + 2] - old[k + 2], q = (mx * dx + my * dy + mz * dz) / (d * d); x[k] -= (mx - dx * q) * grip; x[k + 1] -= (my - dy * q) * grip; x[k + 2] -= (mz - dz * q) * grip; for (let m = 0; m < 3; m++) old[k + m] += (x[k + m] - old[k + m]) * .35; } }"),
 ("board: true, warm: 160, cut,","board: true, grip: .55, warm: 160, cut,"),
 # 人4: 腕・足首
 ("r: [1106, 676, -.80], rh: [.3, -.8, .5, .9, 0, .3, .3, .3, .1, .3], rp: [-1, -.4, -.3], l: [1278, 676, -.80], lh: [-.3, -.8, .5, -.9, 0, .3, .3, .3, .1, .3], lp: [1, -.4, -.3],","r: [1124, 722, -.76], rh: [.3, -.8, .5, .9, 0, .3, .3, .3, .1, .3], rp: [-.45, -.2, -1], l: [1262, 722, -.76], lh: [-.3, -.8, .5, -.9, 0, .3, .3, .3, .1, .3], lp: [.45, -.2, -1],"),
 ("seat: [[.56, .56, -.88], [.49, .825, -.55], [.462, .815, -.12]]","seat: [[.56, .56, -.88], [.49, .820, -.55], [.460, .815, -.07]]"),
 # 足の裏は、つま先を寄せてかかとを開く
 ("[[-1, .416, .045], [1, .489, -.012]].forEach(([d, x, tilt]) => {","[[-1, .404, .115], [1, .514, -.08]].forEach(([d, x, tilt]) => {"),
 ("f.position.set(x, TOP - .004, -.016); f.rotation.set(-.05, 0, -tilt);","f.position.set(x, .737, .006); f.rotation.set(-.05, 0, -tilt);"),
 # 人5: ひざを細く、左手は甲を上に、たれは明るく
 ("belly: 1.04, slim: .86,","belly: 1.04, slim: .62, gap: .065,"),
 ("seat: [[1.43, .50, -.72], [1.20, .53, -.36], [1.17, .09, -.36]]","seat: [[1.38, .50, -.72], [1.18, .53, -.36], [1.07, .09, -.30]]"),
 ("lh: [-.88, -.25, .35, -.2, .8, .55, .4, .3, .1, .4], lp: [1, -.5, -.2]","lh: [-.86, -.30, .32, -.2, .45, -.8, .42, .3, .1, .42], lp: [1, -.5, -.2]"),
 ("vec3(.36, .150, .008) * (.80 + .30 * n2(q * 60.))","vec3(.50, .215, .010) * (.80 + .30 * n2(q * 60.))"),
 ("float ms = max(smoothstep(.004, -.003, y - .070 - .17 * pow(.5 + .5 * sin(q.x * 92. + 1.2), 3.) - .02 * w1) * smoothstep(.074, .064, abs(q.x) + .012 * n2(vec2(q.y * 40., 2.))),","float ms = max(smoothstep(.004, -.003, y - .105 - .15 * pow(.5 + .5 * sin(q.x * 165. + 1.2 + 2. * w1), 2.5) - .03 * w1) * smoothstep(.066, .056, abs(q.x) + .012 * n2(vec2(q.y * 40., 2.))),"),
 ("std('#8a4c22', .30, { side: THREE.DoubleSide }), [.004, .088, -.014], [-.10, 0, -.20]]);","std('#84512f', .34, { side: THREE.DoubleSide }), [.004, .092, -.014], [-.10, 0, -.20]]);"),
 # 料理人: 上着のすそは前掛けの内がわへ収め、足は布から出さない
 ("arm: .91, stand: true, flare: .94, collar: true,","arm: .91, stand: true, flare: .80, collar: true,"),
 ("bars: n => bars(at(n), w, .014, true),\n        start: (i, j) => { const o = at(933); return add(hoop(o.P, o.qP, [.125,","bars: n => bars(at(n), w, .024, true),\n        start: (i, j) => { const o = at(933); return add(hoop(o.P, o.qP, [.125,"),
 ("LEG.map(([t, a, d]) => L.legs ? [t, a, d] :","LEG.map(([t, a, d]) => L.legs ? [t, a * .80, d * .80] :"),
 # 日の影のまだら
 ("sun.shadow.radius = 3; sun.shadow.bias = -.0006;","sun.shadow.radius = 3; sun.shadow.bias = -.0012; sun.shadow.normalBias = .03;"),
 # 布のしわを細かく
 ("return .0022 * ridge(q * vec2(5., 9.) + 1.7 * n2(q * 4.)) + .0010 * ridge(q * vec2(17., 13.))","return .0010 * ridge(q * vec2(6., 11.) + 1.2 * n2(q * 5.)) + .0009 * ridge(q * vec2(15., 23.) + 1.5 * n2(q * 9.)) + .0004 * ridge(q * vec2(41., 33.))"),
]})
