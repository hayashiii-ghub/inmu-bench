# 大写しの2人の、そで口・手の陰影・黒目
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({
'body.js': [
 ("G.ring(j ? 'cr' : 'cl', i, mad(p.W[j], f, o - .024 * slip), mul(x, a), mul(y, b)));", "G.ring(j ? 'cr' : 'cl', i, mad(p.W[j], f, o - .024 * slip + (p.solo ? .017 : 0)), mul(x, p.solo ? a * 1.26 : a), mul(y, p.solo ? b * 1.26 : b)));"),
 ("cAO = mix(.25, 1., cAO);", "cAO = mix(.25, 1., cAO); if (uFlat > .001) { cAO = mix(cAO, 1., .85); c *= mix(vec3(.50, .42, .36), vec3(1.42, 1.50, 1.52), smoothstep(-.75, .95, n.y)); }"),
],
'face.js': [
 ("r /= 1. + .13 * star; white", "r /= 1. + .13 * star; r *= 1. + .13 * mild; white"),
],
})
