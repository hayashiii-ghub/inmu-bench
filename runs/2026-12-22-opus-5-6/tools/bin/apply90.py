exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
import re
b = open(ROOT + 'body.js').read(); i = b.index('const EAR = (() => {'); j = b.index('})();', i) + 5; old = b[i:j]
new = '''const EAR = (() => {
  const R = 30, S = 88, v = [], tone = [], ix = [], g = (x, w) => Math.exp(-((x / w) ** 2)), off = (P, x, y) => Math.min(...P.slice(1).map(([c, d], i) => { const [a, b] = P[i], t = clamp(((x - a) * (c - a) + (y - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2), 0, 1); return Math.hypot(x - a - (c - a) * t, y - b - (d - b) * t); }));
  const rim = t => { const c = Math.cos(t), s = Math.sin(t); return [c * (c > 0 ? .0135 : .019) * (1 - .22 * Math.max(0, -s)) - .002 * s, s * (s > 0 ? .031 : .033)]; };   // x=前後（−が後ろ）, y=上下
  const Y1 = [[.0030, -.0175], [-.0050, -.0130], [-.0092, -.0040], [-.0085, .0070], [-.0045, .0185]], Y2 = [[-.0085, .0070], [.0010, .0118], [.0085, .0118]], root = [[.0125, .0035], [.0020, .0005]];   // 内側のY字の山と、くぼみを上下に分ける山
  const hole = (x, y) => Math.exp(-(Math.hypot((x - .0035) / .0088, (y + .0015) / .0118) ** 4)), lip = (r, t) => g(r - .79, .065) * smooth(-Math.cos(t), -.55, .15) * (1 - smooth(-Math.sin(t), .5, .85));
  const H = (r, t, x, y) => { const back = smooth(-Math.cos(t), -.75, .1), up = Math.sin(t), lobe = smooth(-up, .62, .92);
    return .0048 * g(r - .92, .065) * Math.max(back, smooth(up, .3, .8)) * (1 - lobe) - .0030 * lip(r, t) + .0048 * Math.max(g(off(Y1, x, y), .0031), .8 * g(off(Y2, x, y), .0026)) - .0125 * hole(x, y) + .0024 * g(off(root, x, y), .0022) + .0062 * g(Math.hypot(x - .0120, y + .0065), .0044) + .0036 * g(Math.hypot(x - .0045, y + .0168), .0036) + .003 * lobe * g(r - .75, .3) + .006 * (r * r) * back; };
  for (const f of [1, -1]) { const at = v.length / 3; for (let i = 0; i <= R; i++) for (let j = 0; j <= S; j++) { const r = i / R, t = j / S * TAU, [X, Y] = rim(t), x = X * r, y = Y * r, h = H(r, t, x, y); v.push(f > 0 ? h + .004 : h * .45 + .004 - .0042 * Math.sqrt(Math.max(0, 1 - r * r)) - .0004, y, x); const dark = f > 0 ? 1 - .66 * hole(x, y) * (1 - g(Math.hypot(x - .0120, y + .0065), .0044)) - .34 * lip(r, t) : .7; tone.push(dark, dark * dark, dark * dark); if (i < R && j < S) { const k = at + i * (S + 1) + j, q = [k, k + S + 1, k + 1, k + 1, k + S + 1, k + S + 2]; ix.push(...(f > 0 ? q.reverse() : q)); } } }
  const o = new THREE.BufferGeometry(); o.setAttribute('color', new THREE.Float32BufferAttribute(tone, 3)); o.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); o.setIndex(ix); o.computeVertexNormals(); return o;
})();'''
edits({
'dance.js': [
 ("[[.15, -.30, .36], [1, -.15, -.35], [.1, -.5, 1], [0, 1, .3], .4, .1, 0]", "[[.24, -.27, .10], [1, -.35, -.3], [.1, -.5, 1], [0, 1, .3], .4, .1, 0]"),
 ("s.f += 20 - 34 * smooth(b, 28.55, 29.4); s.c", "s.shut = 1; s.f += 8 - 7 * smooth(b, 28.55, 29.4); s.c"),
 ("const o = { P, qP, C, qC, S: [],", "const o = { P, qP, C, qC, shut: s.shut || 0, S: [],"),
],
'stage.js': [
 ("else if (near.visible) d.tone([1.02, 1.02, 1.05], [1, 1, 1], i === 2 ? .95 : 0);", "else if (near.visible) d.tone([.87, .74, .80], [1, .76, .74], i === 2 ? .95 : 0);"),
 ("d.hair.material.uniforms.uLit.value = 1;", "d.hair.material.uniforms.uLit.value = near.visible ? .4 : 1;"),
],
'body.js': [
 (old, new),
 ("const near = [0, 1].reduce((a, j) => a + smooth(dot(sub(p.W[j], p.S[j]), fw), .12, .42) / 2, 0),", "const shut = p.shut || 0, near = Math.max(shut, [0, 1].reduce((a, j) => a + smooth(dot(sub(p.W[j], p.S[j]), fw), .12, .42) / 2, 0)),"),
 ("d * w), g + h * high - cap *", "d * w), g * (1 - shut * [.6, .6, .6, .55, .5, .45, .4, .3, .2, .1][i]) + h * high - cap *"),
 ("+ near * [0, .04, -.02, -.08, -.16, -.13, 0, 0, 0, 0][i]", "+ (near - shut) * [0, .04, -.02, -.08, -.16, -.13, 0, 0, 0, 0][i]"),
 ("g * (1 - .6 * near)));", "g * (1 - .75 * near)));"),
 ("+ .020 * bk) * (.7 + .5 * rnd()), add(add(flow(p, n, .10), mul(n, mix(.20, .60, t) + .35 * f + w * .7 + .30 * bk)), [bell() * mix(.10, .45, f) - .34 * f, .10 * f - .7 * e,", "+ .020 * bk) * (.7 + .15 * bk + (.5 - .3 * bk) * rnd()), add(add(flow(p, n, .10), mul(n, mix(.20, .60, t) * (1 - .4 * bk) + .35 * f + w * .7)), [bell() * mix(.10, .45, f) - .34 * f, .10 * f - .7 * e - .45 * bk,"),
],
})
