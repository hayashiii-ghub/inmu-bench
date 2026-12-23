exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({'body.js':[
 ("  { ...HAIR[0], clump: .60, tufts: 700, sweep: 6, rim: [.030, .036, .042], style: bob(.012, -.058, -.092, .016, .0030, .45) },",
  "  { ...HAIR[0], color: '#0b0d10', n: 17000, clump: .45, tufts: 900, sweep: 1.5, wide: .00040, rim: [.028, .038, .046], line: [.080, .072, .058, .036, .010, -.006, -.014, .000, -.030, -.060, -.080],\n    // 前の毛束は分け目から顔の両わきへ落ちる\n    style: (p, n, a, y) => { const [l, d, g, w, v, f] = bob(.012, -.050, -.100, .022, .0030, .10)(p, n, a, y), t = smooth(Math.abs(a), 100, 40); return [l, add(d, [0, 0, .5 * t]), g, w, v, f * .5]; } },"),
]})
