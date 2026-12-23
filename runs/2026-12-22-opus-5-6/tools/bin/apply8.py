exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({'face.js':[
 ("jawY full chinZ mouthZ heel brown'.split","jawY full chinZ mouthZ heel brown browP'.split"),
 ("mouthZ: 0, heel: 1, brown: 0 };","mouthZ: 0, heel: 1, brown: 0, browP: .58 };"),
 ("by = t < .58 ? mix(brow0, brow1, smoothstep(0., .58, t)) : mix(brow1, brow2, pow((t - .58) / .42, 1.7))","by = t < browP ? mix(brow0, brow1, smoothstep(0., browP, t)) : mix(brow1, brow2, pow((t - browP) / (1. - browP), 1.7))"),
 # 人2
 ("eyeU: 0.0040, eyeD: 0.0030, eyeT: 0, noseY: -0.043, noseW: 0.0195,","eyeU: .0032, eyeD: .0023, eyeT: 0, noseY: -0.043, noseW: 0.0195,"),
 ("brow0: 0.015, brow1: 0.0165, brow2: 0.0175,","brow0: .0128, brow1: .0162, brow2: .0128, browP: .45,"),
 ("crease: .6, bridge: 1.1, browT: 1, browD: 1, stubble: .3,","crease: .6, bridge: 1.1, browT: 1.25, browD: 1, stubble: .3,"),
 # 人4
 ("eyeU: 0.0040, eyeD: 0.0028, eyeT: 0, noseY: -0.0407,","eyeU: .0032, eyeD: .0022, eyeT: 0, noseY: -0.0407,"),
 ("brow0: 0.0148, brow1: 0.0197, brow2: 0.0162,","brow0: .0132, brow1: .0180, brow2: .0128, browP: .42,"),
 ("crease: .4, browT: .85, browD: .8, stubble: .5, beard: .8,","crease: .4, browT: 1.1, browD: .9, stubble: .5, beard: 1,"),
 # 人1・人5
 ("brow0: 0.0184, brow1: 0.02, brow2: 0.0138,","brow0: .0168, brow1: .0190, brow2: .0125, browP: .48,"),
 ("brow0: 0.0168, brow1: 0.0218, brow2: 0.0155,","brow0: .0155, brow1: .0200, brow2: .0135, browP: .48,"),
 ("brow0: .0165, brow1: .0205, brow2: .0165, browT: .85,","brow0: .0150, brow1: .0192, brow2: .0140, browP: .48, browT: 1,"),
 # 口ひげは口角の外まで弓なりに
 ("float mus = g(r.y - (mouthY + lipU + .0052 - .10 * q.x), .0040) * smoothstep(.0022, .006, q.x) * smoothstep(.031, .021, q.x), side2 = g(seg(q.xy, vec2(.0275, mouthY + .003), vec2(.029, mouthY - .012)), .0032),",
  "float mus = g(r.y - (mouthY + lipU + .0040 - 11. * q.x * q.x), .0046) * mix(.55, 1., smoothstep(.0010, .005, q.x)) * smoothstep(.0335, .026, q.x), side2 = g(seg(q.xy, vec2(.0275, mouthY + .001), vec2(.0305, mouthY - .008)), .0036),"),
 ("* step(.05, r.z) * (.66 + .34 * smoothstep(.20, .70, stroke * .5 + hair * .5)) * .80);","* step(.05, r.z) * (.66 + .34 * smoothstep(.20, .70, stroke * .5 + hair * .5)) * .86);"),
 ],
 'body.js':[
 # 人2: 前髪は踊り手の右寄りで分け、ひたいへななめに下ろす
 ("""style: (p, n, a, y) => { const u = Math.abs(a), s = p[0] < -.022 + .02 * bell() ? -1 : 1, t = smooth(y, .01, .08), f = smooth(p[2], .01, .05) * t, e = smooth(u, 48, 80) * smooth(y, .095, .05), L = mix(mix(mix(.022, .058, t), s > 0 ? .070 : .052, f), .034, e);
      return [L * (.5 + .7 * rnd()), add(add(add(mul(flow(p, n, .2), (1 - f) * (1 - e)), mul([s * .9, .35, .15], f)), [0, -.30 * e, -.95 * e]), mul(n, mix(.35, .95, t) * (1 - .6 * e))), 8 + 4 * f, .0055, .004 + (.005 + .022 * t) * rnd(), .30]; } },""",
  """style: (p, n, a, y) => { const u = Math.abs(a), s = p[0] < -.026 + .012 * bell() ? -1 : 1, t = smooth(y, .01, .08), f = smooth(p[2], .015, .055) * t, e = smooth(u, 48, 80) * smooth(y, .095, .05), L = mix(mix(mix(.026, .056, t), s > 0 ? .066 : .046, f), .040, e);
      return [L * (.62 + .5 * rnd()), add(add(add(mul(flow(p, n, .2), (1 - f) * (1 - e)), mul([s * .85, .10, .55], f)), [0, -.75 * e, -.55 * e]), mul(n, mix(.30, .55, t) * (1 - .6 * e))), 9 + 9 * f, .0045, .004 + (.005 + .012 * t) * rnd() + .004 * f, .35]; } },"""),
 ]})
