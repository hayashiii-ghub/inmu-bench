exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
s=open(ROOT+'hall.js').read()
a=s.index("      // 両ひざに渡って食卓へ落ちる、口の開いたトンネルの形。"); b=s.index("    },\n    keys: [[933, { c: [1186,",a)
s=s[:a]+"""      // 両ひざを覆って左右の食卓へ落ちる布。s は腰→すそ、f は左→右。top・side はすその上の端と、食卓に着く端の [高さ, 奥行き]
      const lap = (color, back, half, top, side, sway) => { const C = 56, R = 14, p = (s, f) => { const e = Math.abs(f), h = 1 - smooth(e, .30, 1), z = mix1(-.80, mix1(side[1], top[1], h), s), k = smooth(e, .45, .9) * s;
          return [mix1(.53, .452, s) + f * mix1(.17, half, s) + .010 * k * Math.sin(s * 9 + sway) * f, mix1(z > -.6 ? side[0] : .69, mix1(.76, top[0], smooth(s, 0, .5)) + .026 * Math.sin(Math.PI * s), h) + .007 * k * Math.sin(f * 21 + sway) ** 2 - .010 * h * (.5 - .5 * Math.cos(f * 13)) * s, z + .014 * s * Math.sin(f * 8 + sway)]; };
        return { cols: C, color, lin: back, edge: .0026, folds: [.0014, .005, .005], cut: Array.from({ length: R + 1 }, (_, i) => [i / R * .58, .42 + .10 * i / R]), still: (i, j) => p(i / R, j / C * 2 - 1) }; };
      return { inner: lap('#a8854f', '#5c4526', .138, [.822, -.290], [.759, -.205], 1), robe4: { ...lap('#4a3d32', '#3a2c20', .188, [.846, -.325], [.760, -.165], 4), paint: `c = mix(c, ${glsl('#8d6f4b')}, smoothstep(.42, .22, vG.y));` } };
"""+s[b:]
open(ROOT+'hall.js','w').write(s)
edits({'face.js':[
 # 笑いじわは広く浅く、口の横のすじは笑うと消す
 ("d += (.0007 * age + .0022 * smile) * g(seg(q.xy, vec2(noseW + .003, noseY + .004), vec2(mouthW + .0085, mouthY - .004)), .0030) * step(.06, q.z);","d += (.0007 * age + .0020 * smile) * g(seg(q.xy, vec2(noseW + .003, noseY + .004), vec2(mouthW + .0085, mouthY + .001)), mix(.0030, .0062, smile)) * step(.06, q.z);"),
 ("min(1., jaw * 5.) * .55 * g(seg(","min(1., jaw * 5.) * .55 * (1. - .85 * smile) * g(seg("),
 ("browT: 1.3, browD: 1.05, shine: 1,","browT: 1.15, browD: .92, shine: 1,"),
 ("moles: [[.045, -.054, .0009]","ear: .9, moles: [[.045, -.054, .0009]"),
 ("moles: [[-.052, -.028, .0015]","ear: .82, moles: [[-.052, -.028, .0015]"),
 # 窓からの明かりが、顔のふちに回り込む
 ("{ float dn = .5 - .5 * dot(normal,","#ifdef HALLRIM\n{ float f = 1. - abs(dot(normal, normalize(vViewPosition))), u = dot(normal, (viewMatrix * vec4(0., 1., 0., 0.)).xyz); reflectedLight.directDiffuse += uHall * vec3(.30, .22, .13) * f * f * f * f * smoothstep(-.5, .4, u) * cAO; }\n#endif\n{ float dn = .5 - .5 * dot(normal,"),
 ("s.fragmentShader = s.fragmentShader.replace('void main() {', HEAD + LINE + PAINT + 'void main() {')","s.fragmentShader = '#define HALLRIM\\n' + s.fragmentShader.replace('void main() {', HEAD + LINE + PAINT + 'void main() {')"),
 ],
 'body.js':[
 ("""const scalp = p => melt(melt(el(p, [0, .037, -.0165], [.0765, .0755, .0825]), el(p, [0, .041, .0235], [.0665, .052, .0705]), .03), el(p, [0, -.031, .0265], [.0635, .06, .0625]), .035);""",
  """const scalp = p => { const d = melt(melt(el(p, [0, .037, -.0165], [.0765, .0755, .0825]), el(p, [0, .041, .0235], [.0665, .052, .0705]), .03), el(p, [0, -.031, .0265], [.0635, .06, .0625]), .035); return p[1] > .01 ? d : melt(d, Math.hypot(p[0], p[2] + .014, Math.max(0, p[1] + .030)) - mix(.050, .0655, clamp((-.030 - p[1]) / .042, 0, 1)), .012); };   // 首のうしろにも生えるので、首の丸みも足す"""),
 ("style(p, n, a, p[1]), ds = L / H.k,","style(p, n, a, p[1]), ds = L / H.k, pull = typeof grav === 'function' ? grav : () => grav,"),
 ("-grav * ds, wave * 60 * Math.cos","-pull(q) * ds, wave * 60 * Math.cos"),
 # 頭の上では分け目から真横へ、耳の上まで来たら下へ
 ("""  const u = Math.abs(a), s = Math.sign(p[0] - part) || 1, f = smooth(u, 80, 30) * smooth(y, .02, .06), low = mix(hem, nape, smooth(u, 75, 130)), arc = .0755 * Math.asin(clamp((y - .035) / .0755, -1, 1)) + .035 - low;
  return [Math.max(.02, arc) * (.90 + .13 * rnd()), add(add(mul(flow(p, n), 1 - .5 * f), mul(n, .12 + .30 * f)), [s * (1.2 + 1.4 * smooth(Math.abs(p[0] - part), .03, 0)) * f, .20 * f, -.6 * f]), mix(22, 12, f), wave, lift * (.6 + .8 * rnd()), .45];""",
  """  const u = Math.abs(a), s = Math.sign(p[0] - part) || 1, f = smooth(n[1], .12, .50) * smooth(p[2], -.075, -.030), low = mix(hem, nape, smooth(u, 75, 130)), arc = .0755 * Math.asin(clamp((y - .035) / .0755, -1, 1)) + .035 - low;
  return [Math.max(.02, arc) * (.90 + .13 * rnd()), add(add(mul(flow(p, n), 1 - .92 * f), mul(n, .12 + .10 * f)), [s * 2 * f, .1 * f, -.30 * f]), q => 2 + 24 * smooth(Math.abs(q[0]), .042, .066) + 20 * (1 - f), wave, lift * (.6 + .8 * rnd()), .45];"""),
 ("[1, -1].map(s => { const e = new THREE.Mesh(EAR, FACE.earMat(i)); e.position.set(s * .0712, -.0150, -.0120); e.scale.set(s, .98, 1.18); e.rotation.set(-.28, s * -.38, s * -.06, 'YXZ');","[1, -1].map(s => { const e = new THREE.Mesh(EAR, FACE.earMat(i)), k = FACE.FACES[i].ear || 1; e.position.set(s * .0712, -.0150, -.0120); e.scale.set(s * k, .98 * k, 1.18 * k); e.rotation.set(-.28, s * -.30, s * -.06, 'YXZ');"),
 ("line: [.074, .071, .060, .044, .022, .000, -.018, .004, -.026, -.058, -.072],\n    style: (p, n, a, y) => { const t = smooth(n[1], .10, .85),","edge: .0065, line: [.071, .076, .066, .048, .022, .000, -.018, .004, -.026, -.058, -.072],\n    style: (p, n, a, y) => { const t = smooth(n[1], .10, .85),"),
 ("* 360 / TAU) + bell() * .0035;","* 360 / TAU) + bell() * (H.edge || .0035);"),
 # つやを弱く。食堂では、上の縁に窓の明かりが金色に回る
 ("float hi = pow(clamp(s1 + sh, 0., 1.), 42.) * .035 + pow(clamp(s1 - .03 + sh, 0., 1.), 9.) * .030","float hi = pow(clamp(s1 + sh, 0., 1.), 42.) * .024 + pow(clamp(s1 - .03 + sh, 0., 1.), 9.) * .014"),
 ("mix(uCol, vec3(.45, .5, .56), .5) * .009 * sky","mix(uCol, vec3(.45, .5, .56), .5) * .006 * sky"),
 (") * root * uLit, 1.);",") * root * uLit, 1.); float rim = 1. - abs(dot(N, V)); gl_FragColor.rgb += (1. - uLit) * (.35 * uCol + vec3(.055, .038, .018)) * rim * rim * rim * smoothstep(-.1, .7, dot(N, up)) * root * (.5 + vS.y);"),
 # ふちに回る明かり
 ("reflectedLight.indirectDiffuse *= mix(1., .5 + .7 * f, uFab.z); }`,","reflectedLight.indirectDiffuse *= mix(1., .5 + .7 * f, uFab.z); ${o.rim ? 'reflectedLight.directDiffuse += (diffuseColor.rgb * .8 + .10) * vec3(1., .82, .58) * .85 * f * f * f * f * smoothstep(-.35, .5, dot(normal, (viewMatrix * vec4(0., 1., 0., 0.)).xyz)) * cAO;' : ''} }`,"),
 ("uniforms: u, key: 'cloth:' + (o.kind || ''),","uniforms: u, key: 'cloth:' + (o.rim ? 'rim:' : '') + (o.kind || ''),"),
 ],
 'hall.js':[
 ("const wool = (color, x = {}) => ({ color, sheen: color,","const wool = (color, x = {}) => ({ color, rim: true, sheen: color,"),
 ("kind: 'shin', skin: true, weave: 0, seed: 2 });","kind: L.nape ? 'nape' : 'shin', skin: true, weave: 0, seed: 2, paint: L.nape && `{ float back = 1. - abs(vG.x - 14.) / 14.; c = mix(c, vec3(.0035, .003, .003), .93 * smoothstep(3.0, 3.7, vG.y + 1.2 * (back - .8) + .3 * n2(q * vec2(420., 60.))) * smoothstep(.50, .66, back)); }` });"),
 ("{ who: 3, seed: 5.9,","{ who: 3, nape: true, seed: 5.9,"), ("{ face: 5, seed: 9.1,","{ face: 5, nape: true, seed: 9.1,"),
 ("r: [1124, 722, -.76], rh: [.3, -.8, .5, .9, 0, .3, .3, .3, .1, .3], rp: [-.45, -.2, -1], l: [1262, 722, -.76], lh: [-.3, -.8, .5, -.9, 0, .3, .3, .3, .1, .3], lp: [.45, -.2, -1],","r: [1112, 722, -.78], rh: [.3, -.8, .5, .9, 0, .3, .3, .3, .1, .3], rp: [-.6, -.2, -1], l: [1286, 722, -.78], lh: [-.3, -.8, .5, -.9, 0, .3, .3, .3, .1, .3], lp: [.6, -.2, -1],"),
 ("smoothstep(.022, .034, abs(q.x)) * smoothstep(5., 6., vG.y));","smoothstep(.022, .034, abs(q.x)) * mix(smoothstep(5., 6., vG.y), smoothstep(3.0, 3.2, vG.y), smoothstep(.09, .12, abs(q.x))));"),
 ("p: [1448, 753, .33], b: [-112, 2, 0], e: [1344, 192, .38], h: [-122, 5, 0],","p: [1448, 753, .33], b: [-101, 2, 0], e: [1344, 192, .38], h: [-107, 5, 0],"),
 ("painted('c = vec3(.012, .034, .026) *","painted('c = vec3(.010, .020, .016) *"),
 ]})
