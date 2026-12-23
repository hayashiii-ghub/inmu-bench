# 食堂の顔: 人ごとの色の面と、全員に共通の陰。眉・目・首の色・頭の位置
import json,re
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; T=json.load(open(S+'frames/hall_shade.json')); N=json.load(open(S+'frames/hall_neck.json'))
n2=lambda x:re.sub(r'^(-?)0\.',r'\1.',f'{x:.2f}') if abs(x)>=.005 else '0'
f=lambda v:'['+', '.join(map(n2,v))+']'; v3=lambda v:'vec3('+', '.join(f'{x:.2f}' for x in v)+')'
tone=lambda i:'tone: ['+', '.join(f(r) for r in T['poly'][i])+'], '+f"neckTint: {f(N[str(i)])}, "
glsl=' + '.join(f"uForm[{k}] * {g}" for k,(_,g,_n) in enumerate(T['shade'])); K=len(T['shade']); rows=lambda key:'['+', '.join(f(c) for c,_,_n in T[key])+']'
E=lambda a,b:(f'e: [{a}]',f'e: [{b}]')
edits({
 'face.js': [
  ("uniform float uMess, uHall, uFill, uShade; uniform vec3 uGlow,", f"uniform float uMess, uHall, uFill, uShade; uniform vec3 uTone[6], uForm[{K}], uGlow,"),
  ("  if (mild > 0.) { float w = step(.5, beard),", "  // 食堂の顔。約3万点で動画と描画の色の比を測り、人ごとのゆるやかな面(uTone)と、目鼻まわりの陰の強さ(uForm)に分けて当てはめた補正\n  if (uHall > 0.) { vec2 a = vec2(q.x, r.y), t = clamp(vec2(r.y, p.x) * 10., vec2(-1.2, -.7), vec2(.6, .7)); c *= exp(uTone[0] + uTone[1] * t.x + uTone[2] * t.y + uTone[3] * t.x * t.x + uTone[4] * t.x * t.y + uTone[5] * t.y * t.y + smoothstep(.0, .03, r.z) * ("+glsl+")); }\n  if (mild > 0.) { float w = step(.5, beard),"),
  ("uGlow: { value: new THREE.Vector3(1.78, 1.68, 1.36) },", "uGlow: { value: new THREE.Vector3(1.78, 1.68, 1.36) }, uTone: { value: Array.from({ length: 6 }, () => new THREE.Vector3()) }, uForm: { value: Array.from({ length: "+str(K)+" }, () => new THREE.Vector3()) },"),
  ("  float v = (r.y - by + .3 * browX * fr) / bw,", "  bw *= 1. + .30 * uHall; float v = (r.y - by + .3 * browX * fr) / bw,"),
  ("clamp(bm * browD * mix(1., .94, uHall) *", "clamp(bm * browD * mix(1., .80, uHall) *"),
  ("smoothstep(mix(.0026, .0025, star), mix(.0007, .0009, star), up)", "smoothstep(mix(.0026, .0025, star) + .0006 * uHall, mix(.0007, .0009, star), up)"),
  ("vec3(.060, .036, .027), .25 * uHall);", "vec3(.060, .036, .027), .50 * uHall);"),
  ("hall: { open: .45, browP: .58,", "hall: { open: -.10, browP: .58,"),
  ("browP: .48, browT: .78, browD: .7, stubble: .06,", "browP: .55, browL: .0400, browT: 1.20, browD: .44, stubble: .06,"),
  ("hall: { open: .45, browT: 1.05 }", "hall: { open: .40, browT: 1.05, brow0: .0142, brow1: .0140, brow2: .0098 }"),
  ("brow0: .0130, brow1: .0172, brow2: .0130, stubble: .3, browT: 1.15, lip: '#84503f' }", "brow0: .0150, brow1: .0174, brow2: .0150, stubble: .3, browT: 1.36, lip: '#84503f' }"),
  ("hall: { open: .14, beard: .6, stubble: .3, browT: .82, browD: .95 }", "hall: { open: .14, beard: .6, stubble: .3, browT: .92, browD: 1.08, browL: .0440 }"),
 ],
 'hall.js': [
  ("{ who: 0, glow:", "{ who: 0, "+tone(0)+"glow:"), ("{ who: 1, glow:", "{ who: 1, "+tone(1)+"glow:"), ("{ who: 2, glow:", "{ who: 2, "+tone(2)+"glow:"), ("{ who: 3, glow:", "{ who: 3, "+tone(3)+"glow:"), ("{ who: 4, glow:", "{ who: 4, "+tone(4)+"glow:"), ("{ face: 5, glow:", "{ face: 5, "+tone(5)+"form: "+rows('chef')+", glow:"),
  (".multiplyScalar(L.neckTone || 1), lin: L.skin,", ".multiplyScalar(L.neckTone || 1).multiply(new THREE.Color(...(L.neckTint || [1, 1, 1]))), lin: L.skin,"),
  ("const COLLAR = [[", "/** 顔の陰の強さ [赤, 緑, 青]。並びは face.js の uForm: "+'・'.join(x[2] for x in T['shade'])+" */\nconst FORM = "+rows('shade')+";\nconst paint = (U, L) => { if (L.glow) U.uGlow.value.set(...L.glow); L.tone?.forEach((v, i) => U.uTone.value[i].set(...v)); (L.form || FORM).forEach((v, i) => U.uForm.value[i].set(...v)); };\nconst COLLAR = [["),
  ("if (L.glow) own.userData.U.uGlow.value.set(...L.glow); }", "paint(own.userData.U, L); }"),
  ("d.head.userData.U.uGlow.value.set(...f.L.glow);", "paint(d.head.userData.U, f.L);"),
  E('476, 508, -.50','477, 511, -.50'), E('456, 503, -.50','455, 506, -.50'), E('430, 501, -.50','431, 505, -.50'),
  E('674, 503, -.86','677, 508, -.86'), E('667, 498, -.86','667, 503, -.86'), E('655, 495, -.86','658, 499, -.86'), E('652, 494, -.86','657, 496, -.86'), E('653, 492, -.86','658, 494, -.86'), E('664, 490, -.86','667, 492, -.86'),
  E('950, 500, -.87','944, 500, -.87'), E('949, 498, -.87','946, 499, -.87'), E('950, 485, -.87','950, 487, -.87'), E('947, 475, -.87','952, 477, -.87'),
  E('1192, 490, -.87','1199, 491, -.87'), ("[964, { c: [1204, 558, -.92], e: [1202, 488, -.87],", "[952, { e: [1205, 490, -.87] }], [964, { c: [1204, 558, -.92], e: [1203, 488, -.87],"), ("[985, { c: [1218, 560, -.92], h: [0, 4, 0], e: [1212, 480, -.87] }]", "[972, { e: [1204, 485, -.87] }], [985, { c: [1218, 560, -.92], h: [0, 4, 0], e: [1210, 481, -.87] }]"),
  E('1677, 249, 0.44','1672, 253, 0.44'), E('1557, 229, 0.445','1552, 233, 0.445'), E('1483, 216, 0.445','1480, 221, 0.445'), E('1446, 210, 0.45','1443, 212, 0.45'), E('1466, 163, 0.44','1461, 165, 0.44'),
 ]})
