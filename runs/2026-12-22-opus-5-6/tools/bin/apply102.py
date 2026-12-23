# 大写しの2人の、上着のえり元とシャツのえりの形。gridfit.mjs と foldfit.mjs の結果を使う
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
import json
T = json.load(open('/private/tmp/claude-501/s/787324840394/scratchpad/frames/lapel.json'))
rows = lambda t: '[' + ', '.join('[' + ', '.join('[' + ', '.join(str(v) for v in p) + ']' for p in r) + ']' for r in t) + ']'
FOLD = {1: [[.0830, .1821, -.0300], [.0642, .1458, .0115], [.0476, .1154, .0412], [.0413, .1017, .0731], [-.0071, -.115]], 3: [[.0679, .1487, -.0247], [.0622, .1309, .0197], [.0523, .1150, .0515], [.0467, .1077, .0668], [-.0015, -.052]]}
n3 = lambda v: str(v).replace('0.', '.', 1) if abs(v) < 1 and v else str(v)
edits({
'dance.js': [
 ("hang: !linked && i === 2 && b >= 4.05 && b < 8.04 ? 0 : 1 };", "hang: !linked && i === 2 && b >= 4.05 && b < 8.04 ? 0 : 1, solo: deep > .04 };"),
],
'body.js': [
 ("/** 手を頭のうしろに組むと、肩の布が首へ寄り、", "/** 大写しの2人の、上着のえり元の動き(mm)。輪7〜12の、4列ごとの [左右, 上下, 前後]。8.3秒と9.0秒の飾り線の画素から解いた */\nconst LAPEL = { " + ',\n  '.join(f'{i}: {rows(T[str(i)])}' for i in (1, 3)) + " };\n/** 同じ2人の、シャツのえりの折り山(m)。横→前。最後は全体の [横ずれ, 向き(rad)] */\nconst FOLD = { " + ', '.join(f"{i}: [" + ', '.join('[' + ', '.join(n3(v) for v in p) + ']' for p in FOLD[i]) + ']' for i in FOLD) + " };\n\n/** 手を頭のうしろに組むと、肩の布が首へ寄り、"),
 ("    // すそ: 腰の輪からぶら下がる。", "    if (p.solo) this.lapel.forEach((r, k) => r.forEach((v, j) => G.put('jacket', k + 7, j, add(G.get('jacket', k + 7, j), qrot(p.qC, v)))));\n    // すそ: 腰の輪からぶら下がる。"),
 ("const m = this.fold.morphTargetInfluences; m[0] = near; m[1] = this.pull.value = cap; }", "const m = this.fold.morphTargetInfluences; m[0] = near; m[1] = this.pull.value = cap; if (p.solo) m[1] = 0; if (this.lapel) { m[2] = +p.solo; const [x, a] = p.solo ? this.lean : [0, 0]; this.fold.position.x = x; this.fold.rotation.y = a; } }"),
 ("this.chest = new THREE.Group(); g.add(this.chest); this.collar(L);", "this.chest = new THREE.Group(); g.add(this.chest); this.lapel = LAPEL[i]?.map(r => new THREE.CatmullRomCurve3(r.map(v => new THREE.Vector3(...v).multiplyScalar(.001)), false, 'catmullrom', .5).getPoints(48).map(v => v.toArray())); this.lean = FOLD[i]?.[4]; this.collar(L, FOLD[i]);"),
 ("  collar(L) {", "  collar(L, solo) {"),
 ("    const alt = [shape([[.0615, .146,", "    const cap = [[[.0600, .157, -.020], [.0628, .149, .015], [.0575, .130, .043], [.0470, .109, .062]], [[.0690, .122, -.018], [.0668, .114, .026], [.0672, .090, .052], [.0668, .063, .076]], [[.0590, .122, -.016], [.0600, .114, .020], [.0490, .099, .052], [.0341, .082, .078]]];\n    const alt = [shape([[.0615, .146,"),
 ("      shape([[.0600, .157, -.020], [.0628, .149, .015], [.0575, .130, .043], [.0470, .109, .062]], [[.0690, .122, -.018], [.0668, .114, .026], [.0672, .090, .052], [.0668, .063, .076]], [[.0590, .122, -.016], [.0600, .114, .020], [.0490, .099, .052], [.0341, .082, .078]])].map(g => g.attributes);",
  "      shape(...cap), ...(solo ? [shape(...cap.map(S => S.map((v, k) => add(v, sub(solo[k], cap[0][k])))))] : [])].map(g => g.attributes);"),
]})
