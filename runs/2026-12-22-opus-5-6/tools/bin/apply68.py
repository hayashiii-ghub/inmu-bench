exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({'body.js':[
 ("for (const [k, [rings, cols, sq = 2, open = false]] of Object.entries(defs)) {","for (const [k, [rings, cols, sq = 2, open = false]] of Object.entries(defs)) { if (cols + open > COLS) throw new Error(`格子 ${k} の列 ${cols} が表の幅 ${COLS} を超えている`);"),
],'hall.js':[
 ("R = 14, C = (rows[0].length - 1) * 3; return { cols: C,","R = 14, C = (rows[0].length - 1) * 2; return { cols: C,"),
 ("P = f.map(g => g(j / 3)); return","P = f.map(g => g(j / 2)); return"),
 ("folds: [.0012, .004, .004], cut: Array.from({ length: R + 1 }","folds: [.0005, .0012, .0012], cut: Array.from({ length: R + 1 }"),
 ("smoothstep(11.5, 13.5, min(vG.x, 66. - vG.x))","smoothstep(7.7, 9., min(vG.x, 44. - vG.x))"),
 ("smoothstep(9., 17., min(vG.x, 48. - vG.x) + 3. * n2(q * 20.))","smoothstep(6., 11.3, min(vG.x, 32. - vG.x) + 2. * n2(q * 20.))"),
 ("steel = std('#4a4a48', .40, { metalness: .9 })","steel = std('#2c2b29', .55, { metalness: .6 })"),
 ("fork(P(885, 0, -.42)[0], -.42, 1.35, -1)","fork(P(885, 0, -.42)[0], -.42, 1.50, -1)"),
 ("chair(scene, .59, -1.25, 0, .33, .33); chair(scene, -.57, -1.25, 0, .36, .34);","chair(scene, .60, -1.25, 0, .34, .33); chair(scene, -.689, -1.25, 0, .36, .34);"),
 ("b(.034, .47, .038, s * w / 2, .63, -d / 2 - .035, -.09)","b(.034, .495, .038, s * w / 2, .6425, -d / 2 - .035, -.09)"),
 ("b(w, .032, .022, 0, .24, d / 2)","b(w, .034, .022, 0, .215, d / 2)"),
]})
