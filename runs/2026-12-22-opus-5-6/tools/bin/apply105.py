# 大写しの2人の、髪と生えぎわ
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({
'body.js': [
 ("/** 毛の束。", "/** 毛の束。") if False else ("const HAIRMAT = (H, key, U) =>", """/** 大写しの2人の髪。生えぎわは、動画の画素を頭の表面へ戻して取った。2人目は毛先が波打ち、前髪は額にかからず踊り手の右へ流れる */
const SOLO = {
  1: { ...HAIR[1], n: 26000, k: 14, clump: .78, tufts: 430, wide: .00030, edge: .0045, gloss: 1.6, ang: [0, 15, 22, 27, 38, 47, 54, 61, 78, 112, 180], line: [.0700, .0668, .0600, .0480, .0385, .0160, -.0120, -.0270, .0060, -.045, -.074],
    style: (p, n, a, y) => { const u = Math.abs(a), t = smooth(y, .01, .08), f = smooth(p[2], .015, .055) * t * smooth(u, 40, 24), e = smooth(u, 18, 38) * smooth(y, .098, .055), g = smooth(u, 44, 52) * smooth(u, 76, 68) * smooth(y, .036, .010), L = mix(mix(mix(.036, .058, t), .046, Math.max(f, e * .6)), .020, g); return [L * (.62 + .5 * rnd()), add(add(add(mul(flow(p, n, .2), (1 - f) * (1 - e)), mul([-.75, .30, .40], f)), mul([0, mix(-.45, -.95, g), mix(-.80, -.25, g)], e)), mul(n, mix(.34, .80, t) * (1 - .55 * e))), 8 + 5 * f, .060, mix(.005 + (.006 + .018 * t) * rnd() + .005 * f, .0085, g), .35]; } },
  3: { ...HAIR[3], scalp: .60, ang: [0, 8, 33, 40, 46, 52, 58, 65, 80, 115, 180], line: [.0615, .0665, .0680, .0645, .0490, .0250, .0170, .0130, .0160, -.052, -.070] },
};
const HAIRMAT = (H, key, U) =>"""),
 ("this.head = makeFace(i, H, key, HAIR2[i], i === 2 ? HAIR3 : H);", "this.head = makeFace(i, H, key, HAIR2[i], i === 2 ? HAIR3 : SOLO[i] || H);"),
 ("if (i === 2) { const at = seed; this.head.add(this.hair3 = makeHair(HAIR3, key, this.head.userData.U)); this.hair3.visible = false; seed = at; }",
  "if (i === 2 || SOLO[i]?.n) { const at = seed; this.head.add(this.hair3 = i === 2 ? makeHair(HAIR3, key, this.head.userData.U) : makeHair(SOLO[i], key)); this.hair3.visible = false; seed = at; }"),
],
'face.js': [
 ("bx = mix(q.x, abs(p.x - browX), step(.0001, browX))", "fr = step(0., p.x), bx = q.x - browX * fr"),
 ("  float v = (r.y - by) / bw,", "  float v = (r.y - by + .3 * browX * fr) / bw,"),
 ("ic = mix(ic, vec3(.058, .0180, .0100), mild);", "ic = mix(ic, vec3(.034, .0115, .0072), mild);"),
 ("a *= z; b *= z;", "z *= 1. - .62 * mild * smoothstep(.10, .95, v); a *= z; b *= z;"),
 ("(smoothstep(.9885, .9935, dot(R, a)) + smoothstep(.9885, .9935, dot(R, b)))", "(smoothstep(mix(.9885, .9950, mild), mix(.9935, .9975, mild), dot(R, a)) + smoothstep(mix(.9885, .9950, mild), mix(.9935, .9975, mild), dot(R, b)))"),
 ("lips * mix(mix(.58, .84, shine), .84, mild));", "lips * mix(mix(.58, .84, shine), .74, mild));"),
 ("mix(.34, .10, star) * noise(vec3(p.x * 900., p.y * 160., 2.)))", "mix(.34, .10, max(star, .9 * mild)) * noise(vec3(p.x * 900., p.y * 160., 2.)))"),
 ("float lips = smoothstep(-.0013, .0014, min(top - r.y, r.y - bot))", "float lips = smoothstep(-.0013 - .0010 * mild, .0014 + .0012 * mild, min(top - r.y, r.y - bot))"),
 ("mix(1.06, .66, smoothstep(.10, .75, t)), mild)", "mix(1.10, .70, smoothstep(.10, .75, t)), mild)"),
 ("mus = mix(mus, .62 *", "mus = mix(mus, .85 *"),
],
})
