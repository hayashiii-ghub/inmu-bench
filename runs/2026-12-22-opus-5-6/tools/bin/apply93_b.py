# 横顔の大写しだけで使う、センターの髪・まゆ・目・口の細部
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({
'body.js': [
 ("const HAIRMAT = (H, key) =>", """/** 横顔の大写しだけで使うセンターの髪。厚みは動画4コマの輪かくから読んだ（後頭部25mm・頭頂17mm・前髪13mm）。もみあげとこめかみは短く刈ってあり、肌が透ける */
const HAIR3 = { ...HAIR[2], n: 30000, k: 10, clump: .50, tufts: 1100, taper: 0, wide: .00034, edge: .003, scalp: .90, rim: [.012, .013, .017], line: [.074, .069, .044, .014, -.012, .003, .011, .017, -.002, -.030, -.068],
  style: (p, n, a, y) => {
    const u = Math.abs(a), side = smooth(u, 40, 52) * smooth(u, 118, 98), short = side * smooth(y, .056, .034), bk = smooth(u, 96, 128), f = smooth(u, 50, 34) * smooth(y, .096, .080), low = bk * smooth(y, .000, -.045), r = rnd();
    if (short > .5 && rnd() < .42) return [0];
    const L = mix(mix(mix(mix(.040, .017, side), .036, bk), .008, short), .012, low) * (1 - .10 * f) * (.60 + .65 * rnd());
    const thick = mix(mix(mix(.0165, .0085, side), .0235, bk), .0110, f);
    const down = [bell() * .10, -1, -.18], d = add(add(flow(p, n, .08), mul(n, .35 * (1 - side) + .10)), [bell() * .12, 0, 0]);
    return [L, add(mul(d, 1 - Math.max(short, low)), add(mul(down, Math.max(short, low) + .55 * side), mul(add(mul(n, .35), [bell() * .3 - .10, -.55, .60]), f))), mix(mix(5, 9, side), 24, f), .0014, q => thick * (.10 + .90 * Math.sqrt(r)) * mix(.10, 1, u > 96 ? smooth(q[1], -.070, .030) : smooth(q[1], .022, .072)), .45 * (1 - f)];
  } };
const HAIRMAT = (H, key) =>"""),
 ("this.head = makeFace(i, H, key, HAIR2[i]);", "this.head = makeFace(i, H, key, HAIR2[i], i === 2 ? HAIR3 : H);"),
 ("this.head.add(this.hair = makeHair(H, key));", "this.head.add(this.hair = makeHair(H, key)); if (i === 2) { this.head.add(this.hair3 = makeHair(HAIR3, key)); this.hair3.visible = false; }"),
 ("this.head.userData.side = side; ", "this.head.userData.side = side; if (this.hair3) { [this.hair, this.hair3] = [this.hair3, this.hair]; this.hair3.visible = false; } "),
],
})
