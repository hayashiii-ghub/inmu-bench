# 腕だけ・体だけに効くキー、跳んで回る所の早さ、20.4秒の一気に引くズーム
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({
'dance.js': [
 ("/** キー列を「拍→全身の状態」にする。書いていない項目は前のキーを引き継ぐ */\nfunction compile(keys) {\n  let s = { ...BASE };\n  const at = curve([...keys].sort((a, b) => a[0] - b[0]).map(([b, k]) => { const { a, ...o } = k; s = { ...s, ...(a ? { aL: a, aR: a } : {}), ...o }; return { b, v: flat(s) }; }));\n  return b => { const v = at(b), o = {}; for (const n of NAMES) { const [i, j] = SLOT[n]; o[n] = j - i === 1 ? v[i] : v.slice(i, j); } return o; };\n}",
  "/** キー列を「拍→全身の状態」にする。書いていない項目は前のキーを引き継ぐ。only: 'arms' のキーは腕だけ、'body' のキーは腕のほかだけに効く */\nfunction compile(keys) {\n  const all = [...keys].sort((a, b) => a[0] - b[0]);\n  const make = skip => { let s = { ...BASE }; return curve(all.filter(([, k]) => k.only !== skip).map(([b, k]) => { const { a, only, ...o } = k; s = { ...s, ...(a ? { aL: a, aR: a } : {}), ...o }; return { b, v: flat(s) }; })); };\n  const body = make('arms'), arms = all.some(([, k]) => k.only) ? make('body') : body;\n  return b => { const v = body(b), w = arms === body ? v : arms(b), o = {}; for (const n of NAMES) { const [i, j] = SLOT[n], u = n[0] === 'a' ? w : v; o[n] = j - i === 1 ? u[i] : u.slice(i, j); } return o; };\n}"),
 ("[45.97, { a: 'wide' }], [47.04, { a: 'chest' }]].sort((a, b) => a[0] - b[0])]],", "[45.97, { a: 'wide', only: 'arms' }], [47.04, { a: 'chest', only: 'arms' }]]]],"),
 ("    [19.42, { a: 'up', p: [0, .86, 0],", "    [19.24, { a: 'up', only: 'arms' }], [19.47, { a: 'head', only: 'arms' }],\n    [19.42, { only: 'body', p: [0, .86, 0],"),
 ("[22.8, { f: 2, p: [0, .74, 0]", "[22.74, { f: 2, p: [0, .74, 0]"),
 ("[23.15, { f: -28, p: [0, .865, 0], r: [0, 5, 0], c: [-16, 0, 0], h: [-34, 0, 0], L: [.335, .05, 0], R: [-.335, -.03, 0],", "[23.07, { f: -28, p: [0, .865, 0], r: [0, 5, 0], c: [-16, 0, 0], h: [-34, 0, 0], L: [.40, .05, .12], R: [-.40, -.03, -.10],"),
 ("[23.45, { f: -96, p: [0, 1.02, 0]", "[23.25, { f: -66, p: [0, .95, 0], L: [.14, .10, .27], R: [-.16, .03, -.24] }],   // 横を向いてまたぐ\n    [23.39, { f: -98, p: [0, 1.02, 0]"),
 ("[23.75, { f: -178, p: [0, .955, 0]", "[23.69, { f: -178, p: [0, .955, 0]"),
 ("  const g = clamp(b + me.lag *", "  if (i < 2) b += .10 * smooth(b, 22.6, 22.9) * (1 - smooth(b, 23.5, 23.9));   // 跳んで回るときは、左の2人が先に回り始める\n  const g = clamp(b + me.lag *"),
 ("[[35.75, .04, 1.5, 2.48, 0, -11.6, 32.4], [35.95, .04, 1.5, 2.6, 0, -11.2, 32.4], [36.07, -.08, 1.52, 5.05, -1, -5.9, 29.8],", "[[35.75, -.08, 1.52, 5.05, -1.8, -6.2, 17.9], [35.98, -.08, 1.52, 5.05, -1.6, -6.2, 18], [36.06, -.08, 1.52, 5.05, -1, -5.9, 29.8], [36.07, -.08, 1.52, 5.05, -1, -5.9, 29.8],"),
],
'stage.js': [
 ("uniform vec4 uNear; uniform float uSeed, uFront;", "uniform vec4 uNear; uniform float uSeed, uFront, uZoom;"),
 ("  // 色: わずかに彩度を落とし、黒を締め、", "  if (uZoom > 0.) { s = vec3(0.); for (float i = 0.; i < 28.; i++) s += textureLod(tC, vec2(.47, .60) + (uv - vec2(.47, .60)) * (1. - uZoom * (i + h(gl_FragCoord.xy)) / 28.), 1.5).rgb; s /= 28.; }   // 一気に引くズームのぶれ\n  // 色: わずかに彩度を落とし、黒を締め、"),
 ("uFront: { value: 0 }, uNear:", "uFront: { value: 0 }, uZoom: { value: 0 }, uNear:"),
 ("const inHall = b >= HALL.FROM;", "U.uZoom.value = linked ? 0 : .5 * Math.max(0, 1 - Math.abs(b - 36.01) / .05); const inHall = b >= HALL.FROM;"),
],
})
