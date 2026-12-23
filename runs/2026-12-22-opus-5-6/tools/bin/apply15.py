exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
import re
s=open(ROOT+'hall.js').read()
# 人4のひざ掛け: 重さの計算では足の間へ落ちてしまうので、両ひざに渡したトンネル形を直接作る
a=s.index("    drapes: (at, w) => {\n      const C = 44, side = j =>"); b=s.index("    keys: [[933, { c: [1186,",a)
s=s[:a]+"""    drapes: (at, w) => {
      // 両ひざに渡って食卓へ落ちる、口の開いたトンネルの形。half はすその幅の半分、top は食卓からの高さ、z はすその奥行き
      const lap = (color, back, half, top, z, sway) => { const C = 48, R = 12, X = .487, p = (s, f) => { const e = Math.abs(f), arch = 1 - e ** 2.6, k = smooth(s, 0, 1), rip = Math.sin(f * 17 + sway) * .5 + Math.sin(f * 31 + sway * 3) * .3; return [mix1(.512, X, s) + f * mix1(.185, half, s ** .8) + .010 * s * Math.sin(f * 9 + sway), mix1(.70 + .05 * arch, TOP + .006 + top * arch, k) + .055 * Math.sin(Math.PI * s) * arch + .010 * rip * s * smooth(e, .15, .6), mix1(-.80, z, s) + .012 * s * Math.sin(f * 7 + sway * 2) - .05 * e * s]; };
        return { cols: C, color, lin: back, edge: .0030, folds: [.0014, .005, .005], cut: Array.from({ length: R + 1 }, (_, i) => [i / R * .36, .60 + .25 * i / R]), still: (i, j) => p(i / R, j / C * 2 - 1) }; };
      return { inner: lap('#a8854f', '#5c4526', .196, .086, -.448, 1), robe4: { ...lap('#4a3d32', '#3a2c20', .226, .112, -.478, 4), paint: `c = mix(c, ${glsl('#8d6f4b')}, smoothstep(.36, .20, vG.y));` } };
    },
"""+s[b:]
open(ROOT+'hall.js','w').write(s)
edits({'hall.js':[
 ("const sim = this.D[k] = drape(d.cut, d.cols, d.pin, d.bars, d.start, d),","const sim = this.D[k] = d.still ? { put: (G, k) => d.cut.forEach((_, i) => { for (let j = 0; j <= d.cols; j++) G.put(k, d.cut.length - 1 - i, j, d.still(i, j)); }) } : drape(d.cut, d.cols, d.pin, d.bars, d.start, d),"),
 # 人1: 肩掛けの下の胴は、前の開き以外を肩掛けと同じ色にする
 ("topPaint: () => `{ float z = smoothstep(2.95, 2.85, vG.y),","topPaint: () => `{ c = mix(c, ${glsl('#4c4f42')}, smoothstep(.022, .034, abs(q.x)) * smoothstep(5., 6., vG.y)); float z = smoothstep(2.95, 2.85, vG.y),"),
 ("bars: n => bars(at(n), w, .012),\n        start: (i, j) => { const o = at(933), t = turn(j, .12),","bars: n => bars(at(n), w, .020),\n        start: (i, j) => { const o = at(933), t = turn(j, .12),"),
 # パンの1切れ
 ("std('#e8d9a6', .8)), sliceAt","std('#efe3c2', .8)), sliceAt"),
 ("stand(slice, sliceAt(n));","stand(slice, sliceAt(n)); slice.scale.setScalar(.74);"),
 ],
 'face.js':[
 ("* mix(.34, 1., shine);","* mix(.24, 1., shine);"),
 ("d -= .0007 * g(ex * .8, .8)","d -= .0007 * mix(.35, 1., flat) * g(ex * .8, .8)"),
 ]})
