# 横顔の大写し(16.75〜18.55秒)だけで使う、センターの顔・耳
import json
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
J = json.load(open('/private/tmp/claude-501/s/787324840394/scratchpad/shot/facefit.json')); F = J['F']; E = J['ear']
side = 'side: { ' + ', '.join(f'{k}: {round(v, 4)}' for k, v in F.items()) + ', ' + ', '.join(f'{k}: {v}' for k, v in J.get('fixed', dict(groove=.0025, browR=.010, sock=.008, vee=1, tail=1, conv=.25)).items()) + f', shine: .72, brown: 1, browT: .95, browD: .62, earY: {round(E[0],4)}, earZ: {round(E[1],4)}, ear: {round(E[2],3)}, earW: {round(E[3],3)}, earX: {round(E[6],4)}, earTurn: [{round(E[5],3)}, {round(E[4],3)}] }}'
edits({
'face.js': [
 ("heel brown browP boxy upturn cheekT'.split", "heel brown browP boxy upturn cheekT eyeZ maskZ foreZ oval ramus groove ridge eyeX browR sock vee tail conv'.split"),
 ("upturn: 0, cheekT: 0,", "upturn: 0, cheekT: 0, eyeZ: 0, maskZ: 0, foreZ: 0, oval: 0, ramus: 0, groove: 0, ridge: 0, eyeX: 0, browR: 0, sock: 0, vee: 0, tail: 0, conv: 0,"),
 ("EYE = vec3(.032, 0., .0752); const float EYER = .0122, EYEW = .0146;   // 目の中心・玉の半径・切れ長の半分", "EYE0 = vec3(.032, 0., .0752); const float EYER = .0122, EYEW = .0146;   // 目の中心・玉の半径・切れ長の半分\n#define EYE (EYE0 + vec3(eyeX, 0., eyeZ))"),
 ("smoothstep(-.012, -.070, p.y));\n", "smoothstep(-.012, -.070, p.y)); n = mix(n, 1.9, oval);\n"),
 ("p.z > zc ? .0925 - zc", "p.z > zc ? .0925 + maskZ - zc"),
 ("vec3(0., .041, .0235), vec3(.0665, .052, .0705 +", "vec3(0., .041, .0235), vec3(.0665, .052, .0705 + foreZ +"),
 ("vec3(.001, .0205, .0868), vec3(.05, .0195, .0655)", "vec3(.001, .0205, .0868 + ridge - browR), vec3(.05, .0195, .0655 + ridge - browR)"),
 (".0072 * browZ, .0062), .02);", ".0072 * browZ + browR, .0062 + browR), .02);"),
 ("vec3(.0335, .0040, .1045), vec3(.0225", "vec3(.0335, .0040, .1045 + sock), vec3(.0225"),
 (".045 - .012 * k)", "max(.045 - .012 * k - ramus, .012))"),
 ("  return line + vec2(mix(a, -b * .75, shut), -b);", "  float z = 1. - .90 * tail * smoothstep(.05, .60, v); a *= z; b *= z;   // 笑って細めた目。目尻の側は閉じて線になる\n  return line + vec2(mix(a, -b * .75, shut), -b);"),
 ("mix(c, mouthY + lift - gapH, mix(t, o, smoothstep(.001, .004, gapH))), w);", "mix(c, mouthY + lift - gapH, mix(t, mix(o, pow(max(1. - u * u, 0.), 1.3), vee), smoothstep(.001, .004, gapH))), w);"),
 ("big = smoothstep(.004, .014, gapH);", "big = smoothstep(.004, .014, gapH) * (1. - vee);"),
 ("gz = normalize(vec3(uB.z, uB.w, 1.));", "gz = normalize(vec3(uB.z - side * conv, uB.w, 1.));"),
 ("  // 鼻: すじ", "  d += groove * g(seg(q.xy, vec2(noseW + .0045, noseY + .012), vec2(mouthW + .0070, mouthY - .002)), .0075) * step(.05, q.z);   // 鼻の横から口の横へのくぼみ\n  // 鼻: すじ"),
 ("moles: [[-.007, -.050, .0011], [.0096, -.009, .0010],", side + ", moles: [[-.007, -.050, .0011], [.0096, -.009, .0010],"),
 ("window.makeFace = (i, hair, key, hallHair = hair) => {", "window.makeFace = (i, hair, key, hallHair = hair, sideHair = hair) => {"),
 ("const look = [[A, hair], [B, hallHair]].map(", "const look = [[A, hair], [B, hallHair], [{ ...A, ...A.side }, sideHair]].map("),
 ("  head.userData = { U, face: A, set(...v) {\n    const on = U.uHall.value > 0, { X, ...t } = look[+on],", "  head.userData = { U, face: A, side: false, set(...v) {\n    const on = U.uHall.value > 0, { X, ...t } = look[on ? 1 : this.side ? 2 : 0],"),
],
'body.js': [
 ("const ears = i => [1, -1].map(s => { const e = new THREE.Mesh(EAR, FACE.earMat(i)), A = FACE.FACES[i], k = A.ear || 1; e.position.set(s * .0738, -.0150 - (A.earY || 0), -.0130 + (A.earZ || 0)); e.scale.set(s * k, .98 * k, (A.earW || 1.18) * k); e.rotation.set(-.28, s * -.46, s * -.06, 'YXZ');",
  "const fitEar = (e, s, A) => { const k = A.ear || 1, [x, y] = A.earTurn || [-.28, -.46]; e.position.set(s * (A.earX || .0738), -.0150 - (A.earY || 0), -.0130 + (A.earZ || 0)); e.scale.set(s * k, .98 * k, (A.earW || 1.18) * k); e.rotation.set(x, s * y, s * -.06, 'YXZ'); };\nconst ears = i => [1, -1].map(s => { const e = new THREE.Mesh(EAR, FACE.earMat(i)); fitEar(e, s, FACE.FACES[i]);"),
 ("    if (i) this.head.add(...ears(i));", "    if (i) this.head.add(...(this.ears = ears(i)));"),
 ("    const nk = .5 + w / 2,", "    const nk = (.5 + w / 2) * (p.shut ? .86 : 1),"),
 ("    place(this.head, add(p.HC, qrot(p.qH, [0, this.look.eye, 0])), p.qH); this.head.userData.set(...face);", "    const A = this.head.userData.face, side = !!(p.shut && A.side); if (side !== this.head.userData.side) { this.head.userData.side = side; this.ears?.forEach((e, k) => fitEar(e, 1 - 2 * k, side ? { ...A, ...A.side } : A)); }\n    place(this.head, add(p.HC, qrot(p.qH, [0, this.look.eye, 0])), p.qH); this.head.userData.set(...face);"),
],
})
