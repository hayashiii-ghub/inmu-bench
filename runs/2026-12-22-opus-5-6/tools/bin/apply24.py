import re
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
P='/private/tmp/claude-501/s/787324840394/scratchpad/pose/'
bk=open(P+'bake.py').read()
for a,z in [("(12.1,[15,8,3,5,1,0,0,0,3,26,60])","(12.1,[15,8,3,5,1,0,0,0,0,26,45])"),("(12.3,[17,-22,1,5,1,0,0,0,7,16,30])","(12.3,[15,-22,1,5,1,0,0,0,0,16,20])"),("(12.5,[19,22,5,5,1,0,0,0,9,18,70])","(12.5,[17,22,5,5,1,0,0,0,1,18,55])"),("(12.7,[13,-18,1,5,1,0,0,0,4,16,28])","(12.7,[13,-18,1,5,1,0,0,0,0,16,20])"),("(19.6,[15,12,3,4,1,0,0,0,5,18,62])","(19.6,[14,12,3,4,1,0,0,0,0,18,50])")]:
    assert bk.count(a)==1,a; bk=bk.replace(a,z)
edits({'face.js':[
 ("  r.x = p.x * mix(1., mouthW / m.z, mw);","  // 口の端の外では皮ふが縦に伸びる。あごと一緒に回すと、くちびるの線がもう1本出てしまう\n  r.y = mix(r.y, sm(r.y, mouthY - .0004 - .30 * max(m.x - p.y, 0.), .006), smoothstep(-.0002, .0012, ax - m.z) * g(o, .030) * step(p.y, m.x) * smoothstep(0., .05, th));\n  r.x = p.x * mix(1., mouthW / m.z, mw);"),
 ("col = gum ? vec3(.36, .12, .11) :","float cov = smoothstep(0., .0008, (h.y - tip) * s); col = gum ? vec3(.36, .12, .11) :"),
 ("* mix(1., .5, smoothstep(.012, .03, ax));\n","* mix(1., .5, smoothstep(.012, .03, ax)); col = mix(vec3(.030, .007, .006), col, cov);\n"),
 (".0022 * pow(ax / .02, 2.) + .0008 * pow(abs(w - .5) * 2., 4.) +",".0022 * pow(ax / .02, 2.) + .0005 * pow(abs(w - .5) * 2., 4.) +"),
 (".5 * g(length(q.xy - vec2(0., chinY + .016)), .012)",".28 * g(length(q.xy - vec2(0., chinY + .008)), .012)"),
 ],
 'body.js':[
 ("o3.frustumCulled = false; o3.receiveShadow = true; group.add(o3);","o3.frustumCulled = false; o3.receiveShadow = true; o3.userData.fab = u.uFab.value; group.add(o3);"),
 ("  /** 遠い頭は髪の本数を減らし","  /** カットに合わせて、肌の色合いと上着のつやを変える */\n  tone(skin, shine) { const u = this.head.userData.U.uSkin.value; u.copy(this.skin0 ||= u.clone()).multiply(new THREE.Color(...skin)); this.suit.forEach(f => f.w = shine); }\n  /** 遠い頭は髪の本数を減らし"),
 ("    const H = HAIR[i]; this.head = makeFace(i, H, key);","    this.suit = g.children.map(o => o.userData.fab).filter(f => f?.w === suit.spec);\n    const H = HAIR[i]; this.head = makeFace(i, H, key);"),
 ("n: 18500, k: 8, clump: .74, tufts: 720,","n: 20000, k: 8, clump: .56, tufts: 1000,"),
 ("jag = 1 + .42 * Math.sin(a * .34 + 1.1) * Math.sin(a * .19 + .5) + .22 * Math.sin(a * .83);","jag = 1 + (.26 * Math.sin(a * .34 + 1.1) * Math.sin(a * .19 + .5) + .16 * Math.sin(a * .83)) * smooth(u, 42, 24);"),
 ("[bell() * mix(.18, .60, f) - .34 * f,","[bell() * mix(.10, .45, f) - .34 * f,"),
 ("n: 21000, k: 14, clump: .74, tufts: 460,","n: 21000, k: 14, clump: .62, tufts: 620,"),
 ("n: 15000, k: 8, clump: .74, tufts: 520,","n: 15000, k: 8, clump: .60, tufts: 700,"),
 ],
 'stage.js':[
 ("d.update(p, DANCE.pose(Math.max(0, b - .15), i, linked), DANCE.face(b, i));","d.update(p, DANCE.pose(Math.max(0, b - .15), i, linked), DANCE.face(b, i)); if (i === 2) d.tone(!linked && b < 4.05 ? [.84, .72, .63] : [1.02, 1.02, 1.05], near.visible ? .95 : .30);"),
 ],
 'hall.js':[
 ("i < 2 ? X(o.qC, a) : mul(sx, a * w), 0, Math.PI));","i < 2 ? X(o.qC, a * chest(i)) : mul(sx, a * w * chest(i)), 0, Math.PI));"),
 ("    TORSO.forEach(([yf, zf, yb, zb, a, lift], i) => ring(","    const chest = i => i < 4 ? L.chest || 1 : 1; TORSO.forEach(([yf, zf, yb, zb, a, lift], i) => ring("),
 ("stand: true, flare: .80, collar: true,","stand: true, flare: .80, chest: .84, collar: true,"),
 ("{ face: 5, nape: true, seed: 9.1, size: 1, w: .92,","{ face: 5, nape: true, seed: 9.1, size: .94, w: .92,"),
 ("if (d) { d.head.userData.U.uMess.value","if (d) { if (f.L.who === 2) d.tone([1, 1, 1], .30); d.head.userData.U.uMess.value"),
 ("h: [-48, 3, 0], l: [1540, 828, .60]","h: [-42, 3, 0], l: [1540, 828, .60]"), ("h: [-44, 3, 0], l: [1580, 842, .60]","h: [-37, 3, 0], l: [1580, 842, .60]"), ("h: [-42, 3, 0], l: [1636, 868, .60]","h: [-35, 3, 0], l: [1636, 868, .60]"),
 ],
 })
open(P+'bake.py','w').write(bk)
