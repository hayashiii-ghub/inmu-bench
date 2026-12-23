exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({'hall.js':[
 # 布の減速は、体の動きに対する分だけにする（歩く人の前掛けが置いていかれない）
 ("old.set(x); const out = [];","old.set(x); const out = [], go = [0, 0, 0]; let was;"),
 ("    top.forEach((p, j) => x.set(p, j * 3));\n","    const mid = mul(top.reduce((a, p) => add(a, p), [0, 0, 0]), 1 / top.length); for (let m = 0; m < 3; m++) go[m] = was ? (mid[m] - was[m]) * (1 - drag) : 0; was = mid; top.forEach((p, j) => x.set(p, j * 3));\n"),
 ("const v = clamp((x[k + m] - old[k + m]) * drag, -.03, .03);","const v = clamp((x[k + m] - old[k + m]) * drag + go[m], -.03, .03);"),
 ("for (let n = 933; n <= 1027; n++) { const p = pin(n), b = bars(n); for (let k = n === 933 ? warm : 2; k--;) step(p, b); out.push(Float32Array.from(x)); }",
  "// 1コマを2回に分け、体の形も間を補う\n  let p0 = pin(933), b0 = bars(933); for (let k = warm; k--;) step(p0, b0); out.push(Float32Array.from(x)); const half = (a, b) => a.map((p, i) => typeof p === 'number' ? (p + b[i]) / 2 : half(p, b[i]));\n  for (let n = 934; n <= 1027; n++) { const p = pin(n), b = bars(n); step(half(p0, p), half(b0, b)); step(p, b); p0 = p; b0 = b; out.push(Float32Array.from(x)); }"),
 # 首まわり
 ("[.045, .094, .104, -.080, .104, .4], [.058, .083, .108, -.066, .083, .3], [.050, .078, .100, -.061, .078, .3]];","[.045, .093, .104, -.080, .104, .4], [.060, .079, .110, -.066, .080, .3], [.056, .074, .105, -.061, .075, .3]];"),
 ("float nb = smoothstep(10.32, 10.42, vG.y);","float nb = smoothstep(10.52, 10.60, vG.y);"),
 ("cAO *= 1. - .45 * exp(-pow((vG.y - 10.36) / .10, 2.)); }`","cAO *= 1. - .45 * exp(-pow((vG.y - 10.55) / .08, 2.)); }`"),
 ("up = [.074, .080, .128, -.074, .074], base = [.046, .100, .098, -.088, .100]","up = [.078, .088, .146, -.080, .086], base = [.050, .108, .114, -.096, .114]"),
 ("cut: [[0, .47], [.030, .52], [.068, .74], [.108, .94],","cut: [[0, .53], [.036, .62], [.072, .78], [.108, .94],"),
 # 腰ひも
 (".016 + .006 * Math.sin(Math.PI * t)]), sash);",".004 + .006 * Math.sin(Math.PI * t)]), sash);"),
 ("disc(23.2, 1.95, .015, .026, .016), sash);","disc(23.2, 1.95, .013, .010, .014), sash);"),
 # 顔にはりついた生地
 ("x = Math.cos(a) * .061 * k * s, y = Math.sin(a) * .092 * k * s,","x = Math.cos(a) * .058 * k * s + .006, y = Math.sin(a) * .092 * k * s,"),
 ("v.push(x + .012, y - .030, .099 + .024 * Math.exp(-(x * x) / .0005 - ((y + .010) ** 2) / .0016) - 7.4 * x * x - 1.5 * y * y - .012 * smooth(s, .93, 1) + .0022 * b);","v.push(x, y - .030, .104 + .021 * Math.exp(-(x * x) / .0005 - ((y + .010) ** 2) / .0016) - 5.6 * x * x - 1.2 * y * y - .010 * smooth(s, .93, 1) + .0022 * b);"),
 # ひじの張り
 ("rh: [.94, -.12, .28, -.1, .9, -.4, .52, .45, .05, .5], rp: [-1, -.7, -.1], l: [750, 662, -.52], lh: [-.94, -.12, .28, .1, .9, -.4, .52, .45, .05, .5], lp: [1, -.7, -.1], f: NEUTRAL","rh: [.94, -.12, .28, -.1, .9, -.4, .52, .45, .05, .5], rp: [-.7, -1, -.1], l: [750, 662, -.52], lh: [-.94, -.12, .28, .1, .9, -.4, .52, .45, .05, .5], lp: [.7, -1, -.1], f: NEUTRAL"),
]})
