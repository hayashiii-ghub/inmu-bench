import re
S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply91.py')
# 奥のシャツ: えりの内がわから前立てまでを1枚に
i=s.index("  // 奥: えりの内がわ、折れて外へ出る羽根"); j=s.index("];\n",i)
s=s[:i]+"""  // 奥: 首に接する縁から、えりの折り山と前立ての外の縁まで張った1枚（上は内がわのかげの色）、折れて外へ出る羽根、かげになる身ごろ
  [[[4.6, 14.2, -1], [4.4, 13.2, -.4], [4.2, 12.4, .2], [3.8, 11.2, 1.3], [3.7, 10.8, 1.7], [3.4, 10.1, 2.3], [3.2, 9.4, 2.8], [2.9, 8.5, 3.4], [2.6, 7.7, 3.9], [2.4, 7.1, 4.3], [2.2, 6.4, 4.9], [1.8, 5, 5.9], [1.3, 3.6, 7.2], [1, 2.4, 8.2], [.1, -1, 10], [-.4, -5, 11]], [[5.6, 14.6, 2.5], [4.7, 13.4, 4.2], [3.9, 12.4, 5.9], [3.9, 11.1, 6.7], [4.2, 10.7, 6.6], [3.8, 10, 6.6], [3.3, 9.3, 6.7], [3, 8.5, 7.2], [3.1, 7.7, 8.1], [3.4, 7.2, 8.1], [3.7, 6.4, 8.2], [3.7, 4.9, 8.7], [3.4, 3.5, 9.4], [2.9, 2, 10.2], [2, -.6, 11], [1.3, -5, 12]], .2, .1, [.46, .36, .33], [.55, .515, .575]],
  [[[5.6, 14.6, 2.5], [4.7, 13.4, 4.2], [3.9, 12.4, 5.9], [3.9, 11.1, 6.7], [4.2, 10.7, 6.6], [3.8, 10, 6.6], [3.3, 9.3, 6.7], [3, 8.5, 7.2], [3.1, 7.7, 8.1]], [[8, 13.4, 0], [7, 12.2, 2.2], [6.1, 11.2, 4.2], [5.6, 10.4, 5.3], [5.5, 9.9, 5.6], [5.2, 9.3, 5.9], [4.7, 8.8, 6.2], [4.1, 8.2, 6.9], [3.4, 7.6, 7.9]], .25, .12],
  [[[3.3, 7.4, 7], [2.8, 5, 7.3], [2.2, 2.5, 8], [1.6, -.5, 9.2], [1, -5, 10.4]], [[6.2, 7.6, 4], [5.7, 4.3, 7.1], [5.3, 2.3, 9], [4.6, -.5, 10.6], [3.8, -5, 11.8]], .3, .1, [.44, .41, .47]],
"""+s[j:]
rep("puff, h, c = [.55, .515, .575]] of part","puff, h, c0 = [.55, .515, .575], c1 = c0] of part"); rep("tone.push(...c);","tone.push(...mix(c0, c1, smooth(s, .35, .62)));")
# しわ・ひも・裏の色
rep("      const rim2 = new Piece(G, 'nape')","""      // 手前の身ごろのしわ: [幅(cm), [右の前端からの列, 輪, 濃さ(＋は明るい)], …]。541コマの画素から読んだ
      const crease = (w, ...P) => `{ float cm = 9., ck = 0.; ${P.slice(1).map(([x, y, k], i) => { const [a, b, j] = P[i], X = (x - a) * 2, Y = (y - b) * 3, f = v => v.toFixed(4); return `{ vec2 cd = vec2(${f(X)}, ${f(Y)}), cq = cp - vec2(${f(a * 2)}, ${f(b * 3)}); float ct = clamp(dot(cq, cd) / ${f(X * X + Y * Y)}, 0., 1.), cl = length(cq - cd * ct); if (cl < cm) { cm = cl; ck = mix(${f(j)}, ${f(k)}, ct); } }`; }).join(' ')} c *= exp(ck * line(cm, ${w.toFixed(3)})); }`;
      const worn = [[.75, [13.5, 7.03, -.5], [10.67, 7.69, -.6], [8.14, 7.48, -.9], [6.46, 7.07, -1.3], [5.68, 6.64, -1.9], [5.27, 6.25, -2.1], [5.15, 5.6, -1.9]], [.45, [13.95, 7.12, .5], [12.26, 7.74, .6], [9.19, 7.80, .6], [7.6, 7.75, .1]], [.6, [13.4, 7.95, .25], [11.8, 8.5, .35], [10.2, 8.7, .1]], [.4, [9.4, 6.55, .3], [7.28, 6.48, .3]], [.45, [9.4, 6.38, -.3], [7.08, 6.25, -.4], [6.01, 6.1, -.3]], [.4, [8.8, 6.02, -.25], [6.9, 5.9, -.35]],
        [.6, [1.35, 3, -.5], [1.55, 5, -.7], [1.7, 6.1, -.8], [1.85, 6.6, -.8], [2.1, 7.05, -.7], [2.5, 7.6, -.4]], [.6, [9.9, 10.95, -.5], [8.45, 10.7, -.6], [7.5, 10.45, -.3]]].map(a => crease(...a)).join('\\n');
      const rim2 = new Piece(G, 'nape')""")
rep("cloth(g, flat, L, add2(suit, { folds: F, kind: 'bust' })); cloth(g, lap2, L, add2(suit, { folds: F, kind: 'suit' })); cloth(g, nape, L, add2(suit, { folds: F, kind: 'nape' })); cloth(g, rim2, L, add2(trim, { folds: F })); cloth(g, cord2, L, add2(trim, { folds: F }));",
"const lin = '#071f3c', color = '#b4b4d2'; cloth(g, flat, L, add2(suit, { folds: F, kind: 'bust', lin, paint: `if (vG.x > 24.) { vec2 cp = vec2((48. - vG.x) * 2., vG.y * 3.);\\n${worn} }` })); cloth(g, lap2, L, add2(suit, { folds: F, kind: 'suit', lin })); cloth(g, nape, L, add2(suit, { folds: F, kind: 'nape', lin })); cloth(g, rim2, L, add2(trim, { folds: F, color })); cloth(g, cord2, L, add2(trim, { folds: F, color }));")
rep("cord2.cord(edge.map(m), .00095, .0050);","cord2.cord(edge.map(m), X(0) ? .00095 : .0007, .0050);")
# 腕を横へ上げたときの肩
rep("return up && x < -9 ? [v[0], v[1] + up / 200 * smooth(-x, 9, 19) * smooth(y, -8, 6), v[2]] : v;","return up && x < -9 ? [(x < -14 ? -14 + (x + 14) * (1 - .1 * up) : x) / 100, v[1] + up / 400 * smooth(-x, 9, 19) * smooth(y, -8, 6), v[2]] : v;")
rep("S: up(p.S, 1), E: up(p.E, 1.9) }","S: up(p.S, 1.5), E: up(p.E, 2.4) }")
# 奥の肩を折るときは、中の胸の肌も一緒に折る
k=s.index(' ("const e = (this.look.nape || 0) * [0, .7, 1, 0][i];'); s=s[:k]+''' ("    [1, -1].forEach((g, j) => {\\n      const slip =", "    if (p.tuck?.[0]) for (let i = 0; i < 5; i++) for (let c = 0; c < 28; c++) G.put('skin', i, c, add(p.C, qrot(p.qC, tuck(qrot(qinv(p.qC), sub(G.get('skin', i, c), p.C)), [p.tuck[0], 0]))));\\n    [1, -1].forEach((g, j) => {\\n      const slip ="),
'''+s[k:]
rep("e.geometry = side ? EAR3 : EAR","e.geometry = side ? EAR3 : EAR",s.count("e.geometry = side ? EAR3 : EAR"))
open(S+'bin/apply91.py','w').write(s)
load('bin/apply92.py')
n=s.count("e.geometry = side ? EAR3 : EAR;"); assert n==1,n
rep("e.geometry = side ? EAR3 : EAR;","e.geometry = side ? EAR3 : EAR; e.material.color.b *= side ? 1.16 : 1 / 1.16;")
rep(", .0032) * smoothstep(-.12, .12, ft)",", .0052) * smoothstep(-.12, .12, ft)"); rep("exp((.58 * fold","exp((.44 * fold")
open(S+'bin/apply92.py','w').write(s)
load('bin/apply93.py')
rep("line: [.0695, .0695, .0625, .0475, .0330, .0255, .0060, -.0135, .0060, .0155, -.068]","line: [.0695, .0695, .0625, .0475, .0330, .0255, .0060, -.0135, -.0020, .0100, -.068]")
rep("thin = side * smooth(y - lineAt(HAIR3, a), .014, 0);","thin = side * smooth(u, 62, 56) * smooth(y - lineAt(HAIR3, a), .014, 0);")
rep("今の顔から同じ高さまで押し出す\\n#endif","今の顔から同じ高さまで押し出す\\n  float fr = smoothstep(.030, .078, at.z) * smoothstep(.104, .080, at.y); vGlow = vec3(.0085, .0095, .0125) + fr * vec3(.030, .012, .010) + smoothstep(.072, .046, at.y) * (1. - fr) * vec3(.013, .0095, .0085);   // 髪を透ける光。前とこめかみは茶色く見える\\n#else\\n  vGlow = vec3(0.);\\n#endif")
rep(' ("function makeHair(H, key) {",',''' ("attribute vec3 aT, aN; attribute vec4 aS;", "attribute vec3 aT, aN; attribute vec4 aS; varying vec3 vGlow;"), ("uniform vec3 uCol, uKey, uRim; uniform float uLit;", "uniform vec3 uCol, uKey, uRim; uniform float uLit; varying vec3 vGlow;"),
 ("smoothstep(-.1, .7, dot(N, up)) * root * (.5 + vS.y);\\n}`", "smoothstep(-.1, .7, dot(N, up)) * root * (.5 + vS.y) + vGlow * root * (.3 + 1.4 * vS.y);\\n}`"),
 ("function makeHair(H, key) {",''')
open(S+'bin/apply93.py','w').write(s)
load('bin/apply94.py')
t=open(S+'bin/apply94_e.py').read(); a=t.index("[[27.84, -1.9, -0.65, 45, 0.09]"); old=t[a:t.index("]]",a)+2]; a=s.index("[[27.84, "+str(round(.06+(-1.9-.06)*.906,3))); s=s[:a]+old+s[s.index("]]",a)+2:]
rep("new THREE.CylinderGeometry(.038, .038, 5, 12), bar, 0, 1.345, -1.12)","new THREE.CylinderGeometry(.050, .050, 5, 12), bar, 0, 1.329, -1.12)"); rep("'#2b2a30'","'#3a383d'"); rep("'#5d524e'","'#8a7a72'")
rep("side ? .020 : .00045","side ? .014 : .00045")
open(S+'bin/apply94.py','w').write(s)
