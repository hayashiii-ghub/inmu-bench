exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
p='/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/hall.js'; s=open(p).read()
def cut(a,b): i=s.index(a); return s[i:s.index(b,i)]
E=[]
# 型紙に、列ごとの丈（hem）を持たせる
E.append((" *  cut は型紙で、上から順に [上端からの距離, その高さでの長さ]。"," *  cut は型紙で、上から順に [上端からの距離, その高さでの長さ]。hem(0〜1) は列ごとの丈の割合。"))
E.append(("const drape = (cut, C, pin, bars, start, { hold = 1, board = false, warm = 110, drag = .965, grip = .06 } = {}) => {","const reach = ({ cut, cols, hold = 1, hem }) => (i, j) => { const s = cut[i][0], s0 = cut[hold - 1][0]; return hem && i >= hold ? s0 + (s - s0) * hem(j / cols) : s; }, girth = (cut, s) => { const k = clamp(cut.findIndex(c => c[0] >= s), 1, cut.length - 1); return [k, (s - cut[k - 1][0]) / (cut[k][0] - cut[k - 1][0])]; };\nconst drape = (cut, C, pin, bars, start, o = {}) => {\n  const { hold = 1, board = false, warm = 110, drag = .965, grip = .06 } = o;"))
E.append((cut("  cut.forEach(([s, l], i) => { const h = l / C, [s1, l1] = cut[i + 1]","  old.set(x); const out = []"),
"""  const S = reach(o), H = (i, j) => { const [k, f] = girth(cut, S(i, j)); return mix1(cut[k - 1][1], cut[k][1], f) / C; }, tieTo = (i, j, y, z, k, m = 1) => { if (y < R && z <= C && z >= 0) link(i, j, y, z, Math.hypot((H(i, j) + H(y, z)) / 2 * (z - j) , S(y, z) - S(i, j)) * m, k); };
  cut.forEach((_, i) => { for (let j = 0; j <= C; j++) { tieTo(i, j, i, j + 1, 1); tieTo(i, j, i + 1, j, 1); tieTo(i, j, i + 1, j + 1, .4); tieTo(i, j, i + 1, j - 1, .4); tieTo(i, j, i, j + 2, -.25); tieTo(i, j, i + 2, j, -.12); x.set(start(i, j), id(i, j)); } });
"""))
E.append((cut("const lay = (G, k, cut, C) => {","/** 体を棒の集まりで表したもの。"),
"""const lay = (G, name, d) => { const { cut, cols } = d, S = reach(d), y = [0]; cut.forEach(([s, l], i) => { if (i) y.push(y[i - 1] - Math.sqrt(Math.max(1e-6, (s - cut[i - 1][0]) ** 2 - ((l - cut[i - 1][1]) / TAU) ** 2))); }); cut.forEach((_, i) => { for (let j = 0; j <= cols; j++) { const [k, f] = girth(cut, S(i, j)), r = mix1(cut[k - 1][1], cut[k][1], f) / TAU, t = TAU * j / cols; G.put(name, cut.length - 1 - i, j, [Math.sin(t) * r, mix1(y[k - 1], y[k], f), Math.cos(t) * r]); } }); };
"""))
E.append(("lay(G, k, d.cut, d.cols); G.keep();","lay(G, k, d); G.keep();"))
# 肩掛け: 後ろ約38cm・横約31cm・前約29cm
E.append(("return { cape: { cols: C, hold: 2,","const hem = u => { const a = Math.abs(u * 2 - 1); return .89 - .17 * smooth(a, 0, .55) - .06 * smooth(a, .55, 1); };\n      return { cape: { cols: C, hold: 2, hem,"))
E.append(("s = Math.max(0, .040 * i - .035); return add(hoop(o.C, o.qC, base, w, t)","s = Math.max(0, .040 * i - .035) * hem(j / C); return add(hoop(o.C, o.qC, base, w, t)"))
# 右腕
E+= [("r: [486, 578, -.38], rh: [.93, .36, .05, -.3, .8, -.3, .72, .45, .05, .05], rp: [-.2, -1, .4],","r: [487, 587, -.50], rh: [.93, .36, .05, -.3, .8, -.3, .72, .45, .05, .05], rp: [.30, -.69, .65],"),
 ("[944, { r: [482, 580, -.38],","[944, { r: [477, 587, -.50],"), ("r: [470, 586, -.38], rh: [.86","r: [466, 587, -.49], rp: [.30, -.70, .65], rh: [.86"),
 ("e: [430, 501, -.50], r: [452, 586, -.38] }]","e: [430, 501, -.50] }], [970, { r: [424, 600, -.48], rp: [.29, -.61, .74] }]"),
 ("r: [407, 602, -.38], f: [1, 4","r: [390, 607, -.50], rp: [.35, -.65, .68], f: [1, 4"), ("r: [350, 612, -.38], f: [5, 4","r: [340, 620, -.52], rp: [.38, -.70, .60], f: [5, 4"),
 ("r: [304, 628, -.36], l: [272, 702","r: [272, 640, -.42], rp: [.12, -.55, .83], l: [272, 702"), ("[1008, { r: [258, 650, -.35], l: [280","[1008, { r: [222, 660, -.40], rp: [.01, -.46, .89], l: [280"),
 ("[1012, { r: [243, 700, -.34],","[1012, { r: [207, 686, -.42], rp: [.04, -.41, .91],"), ("[1016, { r: [265, 677, -.32],","[1016, { r: [207, 698, -.39], rp: [0, -.38, .92],"),
 ("[1020, { r: [250, 732, -.28],","[1020, { r: [202, 726, -.37], rp: [-.04, -.28, .96],"), ("r: [240, 787, -.16], rh: [1, -.04, .1, .1, .1, -1, .12, .4, .12, .1], rp: [-1, .1, .5], l: [362, 716, -.64]","r: [194, 774, -.28], rh: [1, -.04, .1, .1, .1, -1, .12, .4, .12, .1], rp: [-.17, 0, .98], l: [345, 722, -.64]")]
edits({'hall.js':E})
