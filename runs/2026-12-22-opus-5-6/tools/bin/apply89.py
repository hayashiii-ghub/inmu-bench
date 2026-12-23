exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
import re, ast
# 横顔のカットだけ、まぶたと笑いを弱める（目が線になり、ほおの溝が濃く出すぎていた）
p = ROOT + 'take.js'; s = open(p).read().split('\n'); row = ast.literal_eval(s[11].strip().rstrip(','))
if True:
    for r in row:
        if 28.9 <= r[0] < 31.83:
            a = '[' + ','.join(repr(v) for v in r) + ']'; assert a in s[11], a
            r[10] = round(r[10] * .35); r[11] = round(r[11] * .5); s[11] = s[11].replace(a, '[' + ','.join(repr(v) for v in r) + ']')
edits({
'dance.js': [
 ("  sway:  [[-.014,", "  wide:  [[.15, -.30, .36], [1, -.15, -.35], [.1, -.5, 1], [0, 1, .3], .4, .1, 0],   // 横顔の大写し。ひじを張って前へ出す\n  sway:  [[-.014,"),
 ("{ s.aL = s.aR = ARMS.idle.flat(); s.f += 6; s.c = [-8, 0, 0]; s.r = [0, 2, 0]; }   // 横顔の大写しでは腕を下ろしている", "{ s.aL = s.aR = ARMS.wide.flat(); s.f += 20 - 34 * smooth(b, 28.55, 29.4); s.c = [-8, 0, 0]; s.r = [0, 2, 0]; }   // 横顔の大写し。胸は、はじめ真横、途中からこちらへ向く"),
],
'face.js': [("noseZ: 0.1095, upturn: .0030,", "noseZ: 0.1095, earZ: .012, earW: 1.34, heel: 1.5, upturn: .0030,")],
'body.js': [
 (".98 * k, 1.18 * k)", ".98 * k, (A.earW || 1.18) * k)"),
 ("shirt: '#dfe1e7', gloss: .72,", "shirt: '#dfe1e7', nape: .006, gloss: .72,"),
 ("G.ring('skin', i + 5, c, mul(nx, a * nk), mul(nz, d * nk)));", "{ const e = (this.look.nape || 0) * [0, .7, 1, 0][i]; G.ring('skin', i + 5, mad(c, nz, -e), mul(nx, a * nk), mul(nz, d * nk + e)); });"),
 ("G.ring('shirt', i, c, X(f, a), Z(f, d), g));", "G.ring('shirt', i, c, X(f, a), Z(f, d), g * (1 - .6 * near)));"),
 ("this.sink = .020 * cap; this.up = up;", "this.sink = .020 * cap; this.up = up; if (this.fold) this.fold.morphTargetInfluences[0] = near;   // 腕を前へ出すと、胸がせばまってえり元が閉じる"),
 # えり: 開いた形と閉じた形
 ("    const F = [[0, .160, -.074], [.040, .157, -.062], [.0615, .146, -.020], [.0650, .126, .018], [.0600, .100, .050], [.0430, .068, .068]];", "    const geo = k0 => {\n    const F = [[0, .160, -.074], [.040, .157, -.062], [.0615, .146, -.020], [.0650, .126, .018], [.0600 - .007 * k0, .100, .050 + .008 * k0], [.0430 - .026 * k0, .068 - .004 * k0, .068 + .012 * k0]];"),
 ("[.0800, .058, .060], [.0660, .031, .084]], B =", "[.0800 - .010 * k0, .058, .060 + .010 * k0], [.0660 - .024 * k0, .031 - .008 * k0, .084 + .014 * k0]], B ="),
 ("[.0560, .066, .052], [.0360, .040, .076]];", "[.0560 - .007 * k0, .066, .052 + .008 * k0], [.0360 - .024 * k0, .040 - .004 * k0, .076 + .010 * k0]];"),
 ("unit(sub(run(E, s), run(F, s))))); }, mat = new THREE.MeshPhysicalMaterial({ color: L.shirt, roughness: L.gloss, specularIntensity: L.shirt === LOOK[0].shirt ? .1 : 1, side: THREE.DoubleSide });", "unit(sub(run(E, s), run(F, s))))); };"),
 ("q.setIndex(ix); q.computeVertexNormals();\n    const o = new THREE.Mesh(q, mat);", "q.setIndex(ix); q.computeVertexNormals(); return q; }, q = geo(0), shut = geo(1).attributes; q.morphAttributes = { position: [shut.position], normal: [shut.normal] };\n    const o = this.fold = new THREE.Mesh(q, new THREE.MeshPhysicalMaterial({ color: L.shirt, roughness: L.gloss, specularIntensity: L.shirt === LOOK[0].shirt ? .1 : 1, side: THREE.DoubleSide }));"),
 # そでの付け根は上着の中にある。前が開くと見えるので、裏地と同じ暗さにする
 ("cloth(g, new Piece(G, k).all(44, 120), L, add2(suit, { folds: F, seed: suit.seed + j * 5 + 2, kind: 'suit' }));", "cloth(g, new Piece(G, k).all(44, 120), L, add2(suit, { folds: F, seed: suit.seed + j * 5 + 2, kind: 'sleeve', paint: 'float inn = smoothstep(2.1, 1.6, vG.y); c = mix(c, uLin, inn); cAO *= 1. - .8 * inn;' }));"),
 # センターの後ろ頭は、髪がふくらんでいる
 ("smooth(q[1], .035, .095)) : 1);", "Math.max(smooth(q[1], .035, .095), (H.rear || 0) * smooth(-q[2], .02, .07))) : 1);"),
 ("k: 8, clump: .56, tufts: 1000, taper: 1, wide: .00042, edge: .005, line: [.070, .066, .049, .026, .010, -.003, -.012, -.022, -.030, -.066, -.080],", "k: 8, clump: .56, tufts: 1000, taper: 1, rear: 1, wide: .00042, edge: .005, line: [.070, .066, .046, .018, .002, -.009, -.019, -.025, -.030, -.066, -.080],"),
 ("style: (p, n, a, y) => { const t = smooth(y, .025, .085), u = Math.abs(a), f = smooth(u, 50, 34)", "style: (p, n, a, y) => { const t = smooth(y, .025, .085), bk = smooth(-p[2], .015, .075) * smooth(y, -.060, .015), u = Math.abs(a), f = smooth(u, 50, 34)"),
 ("return [mix(mix(mix(.010, .036, t), .025 * jag * (.7 + .5 * rnd()), f), .010, e) * (.7 + .5 * rnd()), add(add(flow(p, n, .10), mul(n, mix(.20, .60, t) + .35 * f + w * .7)),", "return [(mix(mix(mix(.010, .036, t), .025 * jag * (.7 + .5 * rnd()), f), .010, e) + .020 * bk) * (.7 + .5 * rnd()), add(add(flow(p, n, .10), mul(n, mix(.20, .60, t) + .35 * f + w * .7 + .30 * bk)),"),
 (".0018 + (.0030 + .0165 * t * r) * (.4 + .6 * rnd()) + .004 * f + w * .006,", ".0018 + (.0030 + .0165 * t * r + .018 * bk) * (.4 + .6 * rnd()) + .004 * f + w * .006,"),
],
})
open(p, 'w').write('\n'.join(s))
