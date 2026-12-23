# 最初の大写しの顔: 陰29か所の強さ(frames/form1.json)・鼻の位置・下くちびる
import json; exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
Q=[json.load(open('/private/tmp/claude-501/s/787324840394/scratchpad/frames/form%d.json' % i)) for i in (1,2)]; f=lambda v:(('%.2f'%v).replace('0.','.',1) if abs(v)<1 else '%.2f'%v) if abs(v)>=.005 else '0.'; m=lambda v:('%.4f'%v).rstrip('0').replace('0.','.',1) if v else '0.'
P=Q[0]['P']; n=len(P); arr=lambda t,name,L:'const %s %s[%d] = %s[%d](%s);' % (t,name,len(L),t,len(L),', '.join(L)); v3=lambda k:'vec3('+', '.join(f(x) for x in k)+')'
edits({
 'face.js': [
  ("  if (mild > 0.) { float w = step(.5, beard)", "  if (star > .5) { " + arr('vec4','P',['vec4('+', '.join(m(x) for x in p)+')' for p in P]) + ' ' + arr('vec3','KA',[v3(k) for k in Q[0]['K']]) + ' ' + arr('vec3','KB',[v3(k) for k in Q[1]['K']]) + " float t = clamp(r.y * 10., -1.2, .6), s = clamp(p.x * 10., -.65, .65); vec3 k = vec3(0.); for (int i = 0; i < %d; i++) { vec2 d = i < 5 ? vec2(0.) : (vec2(q.x, r.y) - P[i - 5].xy) / P[i - 5].zw; k += mix(KA[i], KB[i], uFar) * (i > 4 ? exp(-dot(d, d)) : i == 0 ? 1. : i == 1 ? t : i == 2 ? s : i == 3 ? t * t : s * s); } c *= exp(k * smoothstep(.0, .03, r.z)); }   // センターの正面の顔。動画と描画の色の比を頭の座標で測り、鼻の脇・ひげ・目の下などの陰の型の強さとして当てはめた補正。KA=最初の大写し KB=引き\n  if (mild > 0.) { float w = step(.5, beard)" % (n + 5)),
  ("noseY: -.0452, browL: .0555,", "noseY: -.0478, browL: .0555,"),
  ("lipU: 0.0087, lipD: 0.0116, brow0: .0165,", "lipU: 0.0087, lipD: 0.0130, brow0: .0165,"),
 ],
})
edits({
 'body.js': [
  # もみあげは左右とも耳の前へまっすぐ下りる。ずれ(skew)は額とこめかみだけ
  ("a = Math.abs(a + skew);", "a = Math.abs(a + skew * smooth(Math.abs(a), 82, 62));"),
  ("skew: 9, ang: [0, 9, 21, 33, 40, 46, 54, 66, 78, 120, 180], line: [.0750, .0735, .0715, .0635, .0610, .0510, .0330, .0245, .0020, -.050, -.080],", "skew: 9, ang: [0, 9, 21, 33, 40, 46, 54, 66, 73, 79, 180], line: [.0750, .0735, .0715, .0635, .0610, .0510, .0330, .0245, .0200, -.0220, -.080],"),
  ("g * (1 - .75 * near) * (1 - .40 * cap)))", "g * (1 - .75 * near) * (1 - (i > 8 ? .22 : .40) * cap)))"),
 ],
 'face.js': [
  ("star * stubble * step(.05, r.z)", "star * stubble * (1. - .60 * uFar) * step(.05, r.z)"),
  ("float ha = abs(atan(p.x, r.z) + uSkew), hs", "float ha = atan(q.x, r.z); ha = abs(ha + sign(p.x) * uSkew * smoothstep(1.431, 1.082, ha)); float hs"),
  ("star * thin(length(max(vec2(abs(p.x) - m.z - .0050, 0.), 0.)) + abs(p.y - mouthY - corner + .10 * max(abs(p.x) - m.z, 0.)), .0008) * smoothstep(-.0030, .0005, abs(p.x) - m.z) * step(.06, r.z))", "star * g(length(vec2((abs(p.x) - m.z - .0010) * .50, p.y - mouthY - corner)), .0021) * smoothstep(-.0030, .0005, abs(p.x) - m.z) * step(.06, r.z))"),
 ],
})
edits({
 'stage.js': [
  ("crew[2].head.userData.U.uFar.value = b < 4.05 ? 0 : 1;", "crew[2].head.userData.U.uFar.value = b < 4.05 ? 0 : 1; if (!side) crew[2].ears.forEach(e => e.material.color.set(FACE.FACES[2].skin).multiply(b < 4.05 ? EARS[1] : EARS[0]));"),
  ("? [.95, .89, .87] : TAN[i], undefined, i === 2 ? .16", "? [.95, .89, .87] : i === 2 && b >= 11.51 && b < 19.57 ? [.73, .62, .66] : i === 2 && b >= 35.75 && b < 51.93 ? [.82, .76, .82] : TAN[i], undefined, i === 2 ? .16"),
  ("window.makeStage = canvas => {", "const EARS = [[1, .84, .80], [.73, .53, .43]].map(c => new THREE.Color(...c));   // 耳の色。最初の大写しでは、動画の耳は暗く赤い\nwindow.makeStage = canvas => {"),
 ],
})
edits({ 'face.js': [("lips * mix(mix(.58, .84, shine), .74, mild)); c *=", "lips * mix(mix(.58, .84, shine), .74, mild) * (1. - .34 * star * uFar)); c *=")] })
