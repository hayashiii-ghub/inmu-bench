# 食堂の顔: 人ごとの色の面と、全員に共通の陰。眉・目・首の色・頭の位置
import json,re
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; T=json.load(open(S+'frames/hall_feat.json')); N=json.load(open(S+'frames/hall_neck.json'))
n2=lambda x:re.sub(r'^(-?)0\.',r'\1.',f'{x:.2f}') if abs(x)>=.005 else '0'
f=lambda v:'['+', '.join(map(n2,v))+']'; v3=lambda v:'vec3('+', '.join(f'{x:.2f}' for x in v)+')'
tone=lambda i:'tone: ['+', '.join(f(r) for r in T['poly'][i])+'], '+f"neckTint: {f(N[str(i)])}, "
SH={0:"g(length((a - vec2(.031, .0085)) * vec2(.55, 1.3)), .0085)",1:"g(length((a - vec2(.031, -.0105)) * vec2(.6, 1.)), .0055)",2:"g(a.x, .0045) * smoothstep(-.042, -.034, a.y) * smoothstep(.010, -.002, a.y)",4:"g(a.y - noseY + .0015, .0042) * smoothstep(.021, .013, a.x)",5:"g(a.y - (mouthY + noseY) * .5, .0050) * smoothstep(.026, .016, a.x)",6:"g(length((a - vec2(0., mouthY - .0075)) * vec2(.55, 1.)), .0050)",8:"g(length(a - vec2(mouthW + .002, mouthY - .002)), .0055)",9:"g(length(a - vec2(.040, -.026)), .0130)",10:"g(length((a - vec2(0., chinY + .013)) * vec2(.8, 1.)), .0100)",11:"g(length((a - vec2(0., .042)) * vec2(.6, 1.)), .0140)",12:"g(length((a - vec2(.060, .020)) * vec2(1., .7)), .0110)"}
glsl=' + '.join(f"{v3(T['feat'][k])} * {s}" for k,s in SH.items())
E=lambda a,b:(f'e: [{a}]',f'e: [{b}]')
edits({
 'face.js': [
  ("uniform float uMess, uHall, uFill, uShade; uniform vec3 uGlow,", "uniform float uMess, uHall, uFill, uShade; uniform vec3 uTone[6], uGlow,"),
  ("  if (mild > 0.) { float w = step(.5, beard),", "  // 食堂の顔。約3万点で動画と描画の色の比を測り、人ごとのゆるやかな面(uTone)と、全員に共通の陰(目のくぼみ・目の下・鼻筋・鼻の下・人中・下くちびる・口角・ほお・あご・ひたい・こめかみ)に分けて当てはめた補正\n  if (uHall > 0.) { vec2 a = vec2(q.x, r.y), t = clamp(vec2(r.y, p.x) * 10., vec2(-1.2, -.7), vec2(.6, .7)); c *= exp(uTone[0] + uTone[1] * t.x + uTone[2] * t.y + uTone[3] * t.x * t.x + uTone[4] * t.x * t.y + uTone[5] * t.y * t.y + smoothstep(.0, .03, r.z) * ("+glsl+")); }\n  if (mild > 0.) { float w = step(.5, beard),"),
  ("uGlow: { value: new THREE.Vector3(1.78, 1.68, 1.36) },", "uGlow: { value: new THREE.Vector3(1.78, 1.68, 1.36) }, uTone: { value: Array.from({ length: 6 }, () => new THREE.Vector3()) },"),
  ("  float v = (r.y - by + .3 * browX * fr) / bw,", "  bw *= 1. + .65 * uHall; float v = (r.y - by + .3 * browX * fr) / bw,"),
  ("clamp(bm * browD * mix(1., .94, uHall) *", "clamp(bm * browD * mix(1., .80, uHall) *"),
  ("smoothstep(mix(.0026, .0025, star), mix(.0007, .0009, star), up)", "smoothstep(mix(.0026, .0025, star) + .0010 * uHall, mix(.0007, .0009, star), up)"),
  ("vec3(.060, .036, .027), .25 * uHall);", "vec3(.060, .036, .027), .50 * uHall);"),
  ("hall: { open: .45, browP: .58,", "hall: { open: .25, browP: .58,"),
  ("browP: .48, browT: .78, browD: .7, stubble: .06,", "browP: .48, browT: .95, browD: .95, stubble: .06,"),
 ],
 'hall.js': [
  ("{ who: 0, glow:", "{ who: 0, "+tone(0)+"glow:"), ("{ who: 1, glow:", "{ who: 1, "+tone(1)+"glow:"), ("{ who: 2, glow:", "{ who: 2, "+tone(2)+"glow:"), ("{ who: 3, glow:", "{ who: 3, "+tone(3)+"glow:"), ("{ who: 4, glow:", "{ who: 4, "+tone(4)+"glow:"), ("{ face: 5, glow:", "{ face: 5, "+tone(5)+"glow:"),
  (".multiplyScalar(L.neckTone || 1), lin: L.skin,", ".multiplyScalar(L.neckTone || 1).multiply(new THREE.Color(...(L.neckTint || [1, 1, 1]))), lin: L.skin,"),
  ("if (L.glow) own.userData.U.uGlow.value.set(...L.glow); }", "own.userData.U.uGlow.value.set(...L.glow); L.tone?.forEach((v, i) => own.userData.U.uTone.value[i].set(...v)); }"),
  ("d.head.userData.U.uGlow.value.set(...f.L.glow);", "d.head.userData.U.uGlow.value.set(...f.L.glow); f.L.tone.forEach((v, i) => d.head.userData.U.uTone.value[i].set(...v));"),
  E('476, 508, -.50','477, 511, -.50'), E('456, 503, -.50','455, 506, -.50'), E('430, 501, -.50','431, 505, -.50'),
  E('674, 503, -.86','677, 508, -.86'), E('667, 498, -.86','667, 503, -.86'), E('655, 495, -.86','658, 499, -.86'), E('652, 494, -.86','657, 496, -.86'), E('653, 492, -.86','658, 494, -.86'), E('664, 490, -.86','667, 492, -.86'),
  E('950, 500, -.87','944, 500, -.87'), E('949, 498, -.87','946, 499, -.87'), E('950, 485, -.87','950, 487, -.87'), E('947, 475, -.87','952, 477, -.87'),
  E('1192, 490, -.87','1199, 491, -.87'), ("[964, { c: [1204, 558, -.92], e: [1202, 488, -.87],", "[952, { e: [1205, 490, -.87] }], [964, { c: [1204, 558, -.92], e: [1203, 488, -.87],"), ("[985, { c: [1218, 560, -.92], h: [0, 4, 0], e: [1212, 480, -.87] }]", "[972, { e: [1204, 485, -.87] }], [985, { c: [1218, 560, -.92], h: [0, 4, 0], e: [1210, 481, -.87] }]"),
  E('1677, 249, 0.44','1672, 253, 0.44'), E('1557, 229, 0.445','1552, 233, 0.445'), E('1483, 216, 0.445','1480, 221, 0.445'), E('1446, 210, 0.45','1443, 212, 0.45'), E('1466, 163, 0.44','1461, 165, 0.44'),
 ]})
