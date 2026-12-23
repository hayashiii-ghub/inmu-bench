exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
P='/private/tmp/claude-501/s/787324840394/scratchpad/pose/'
edits({'face.js':[
 ("mouthZ heel brown browP boxy'.split(' ')","mouthZ heel brown browP boxy tip'.split(' ')"),
 ("brow0: .0189,","tip: 0, brow0: .0189,"),
 ("noseZ: 0.113, crease: .45, faceW: 1.03,","noseZ: 0.1095, tip: .0030, crease: .45, faceW: 1.03,"),
 ("vec3(0., noseY + .0118, noseZ - .0130), .0074 * bridge","vec3(0., noseY + .0118 + tip, noseZ - .0130), .0074 * bridge"),
 ("el(q, vec3(0., noseY + .0084, noseZ - .0100)","el(q, vec3(0., noseY + .0084 + tip, noseZ - .0100)"),
 # 頭のうしろの下半分と、髪の生えるえりあし
 ("vec3(.0765, .0755, .0825));                               // 頭のうしろ","vec3(.0765, .0755, .0825));                               // 頭のうしろ\n  d = sm(d, sm(el(b, vec3(0., -.004, -.036), vec3(.0640, .0520, .0560)), cone(b, vec3(0., -.025, -.036), vec3(0., -.066, -.036), .0500, .0470), .015), .02);   // えりあし"),
 # こめかみのくぼみを埋める
 ("vec3(.0215, .0205, .0310)), .020);        // ほおの前の面","vec3(.0215, .0205, .0310)), .020);        // ほおの前の面\n  d = sm(d, el(b, vec3(.0520, .0070, .0450), vec3(.0170, .0260, .0245)), .016);                      // 目尻の外"),
 ("#define SLIDE (jaw * vec3(0., -.012, .062))","#define SLIDE (jaw * vec3(0., -.012, .042))"),
 ("(pucker * .0085 - smile * .0035)","(pucker * .0125 - smile * .0035)"),
 # 笑うと口角がほおへ引き込まれ、そのまわりの肉が盛り上がる
 ("// 笑うとほおが上がる","// 笑うとほおが上がる\n  r.z += smile * step(.03, p.z) * (.0090 * g(length(vec2(ax - m.z - .001, p.y - mouthY - corner)), .0125) - .0050 * g(length(vec2(ax - .053, p.y + .054)), .018));"),
 # まゆ尻は目尻の上で終わる
 ("smoothstep(1.08, .84, bt)","smoothstep(1.0, .74, bt)"),
 # もみあげ: 筋ではなく細かい毛の濃淡
 ("noise(vec3(p.xz * 900., p.y * 160.))","noise(vec3(p.xz * 700., p.y * 420.))"),
 ("const m = new THREE.MeshStandardMaterial({ color: new THREE.Color(FACES[i].skin).multiply(new THREE.Color(1, .84, .80)), roughness: .46 });","const m = new THREE.MeshStandardMaterial({ color: new THREE.Color(FACES[i].skin).multiply(new THREE.Color(1, .84, .80)), roughness: .46, vertexColors: true });"),
 ],
 'body.js':[
 ("el(p, [0, -.031, .0265], [.0635, .06, .0625]), .035); return p[1] > .01 ? d : melt(d, Math.hypot(p[0], p[2] + .014, Math.max(0, p[1] + .030)) - mix(.050, .0655, clamp((-.030 - p[1]) / .042, 0, 1)), .012); };   // 首のうしろにも生えるので、首の丸みも足す",
  "el(p, [0, -.031, .0265], [.0635, .06, .0625]), .035), t = clamp((-.025 - p[1]) / .041, 0, 1); return melt(d, melt(el(p, [0, -.004, -.036], [.064, .052, .056]), Math.hypot(p[0], p[1] + .025 + .041 * t, p[2] + .036) - mix(.050, .047, t), .015), .02); };"),
 # 耳: 縁を細く、耳の穴のまわりを深く。くぼみは頂点の色で暗くする
 ("    return .0052 * g(r - .9, .09) * Math.max(back, smooth(up, .3, .8)) * (1 - lobe) - .0026 * g(r - .74, .08) * back * (1 - lobe) + .0050 * g(r - .56, .1) * back * (1 - lobe) * (1 - .4 * smooth(up, .5, 1)) - .0105 * g(r, .36) + .004 * g(r - .62, .16) * smooth(Math.cos(t), .6, .95) * g(up + .15, .35) + .003 * lobe * g(r - .75, .3) + .006 * (r * r) * back; };",
  "    return .0046 * g(r - .92, .065) * Math.max(back, smooth(up, .3, .8)) * (1 - lobe) - .0022 * g(r - .78, .07) * back * (1 - lobe) + .0046 * g(r - .58, .12) * back * (1 - lobe) * (1 - .5 * smooth(up, .5, 1)) - hole(r, t) * .0125 + .0052 * g(r - .62, .15) * smooth(Math.cos(t), .6, .95) * g(up + .15, .33) + .003 * lobe * g(r - .75, .3) + .006 * (r * r) * back; };"),
 ("  const H = (r, t) => { const back = smooth(-Math.cos(t), -.75, .1)","  const hole = (r, t) => g(Math.hypot(r * Math.cos(t) - .16, (r * Math.sin(t) + .10) * .85), .33);\n  const H = (r, t) => { const back = smooth(-Math.cos(t), -.75, .1)"),
 ("const R = 22, S = 56, v = [], ix = [], g = (x, w)","const R = 26, S = 64, v = [], tone = [], ix = [], g = (x, w)"),
 ("x * r); if (i < R && j < S) { const k = at + i * (S + 1) + j, q = [k, k + S + 1, k + 1, k + 1, k + S + 1, k + S + 2]; ix.push(...(f > 0 ? q.reverse() : q)); } } }\n  const o = new THREE.BufferGeometry();",
  "x * r); const dark = f > 0 ? 1 - .72 * hole(r, t) - .30 * g(r - .77, .07) * smooth(-Math.cos(t), -.3, .3) * (1 - smooth(-Math.sin(t), .6, .9)) : .7; tone.push(dark, dark * dark, dark * dark); if (i < R && j < S) { const k = at + i * (S + 1) + j, q = [k, k + S + 1, k + 1, k + 1, k + S + 1, k + S + 2]; ix.push(...(f > 0 ? q.reverse() : q)); } } }\n  const o = new THREE.BufferGeometry(); o.setAttribute('color', new THREE.Float32BufferAttribute(tone, 3));"),
 # えりの台は羽根の下に隠れる
 ("mul([-.0125, -.006, .0105], e))","mul([-.0010, -.004, .0010], e))"),
 ("{ suit: '#04265a', sheen: '#123f7c', velvet: 0,","{ suit: '#04265a', sheen: '#123f7c', shine: .75, velvet: 0,"),
 ("rough: L.velvet ? .9 : .78, spec: L.velvet ? .06 : .10,","rough: L.velvet ? .9 : .78, spec: L.shine || (L.velvet ? .06 : .10),"),
 ],
 'stage.js':[
 # 横顔のカットは、光が顔の正面側（画面の右奥）から来て、手前のほおが陰になる
 ("keys[0].intensity = 2.3 * k; keys[1].intensity = 1.8 * k;","const side = near.visible ? 1 : 0; keys[0].intensity = (2.3 - 1.5 * side) * k; keys[1].intensity = (1.8 + .5 * side) * k;"),
 ]})
s=open(P+'bake.py').read(); a=s.index('        hand={505:'); b=s.index('\n',a)
new={505:[5,-30,0,0,0,0,0,0,3,10,0],506:[8,-32,-1,0,0,0,0,0,5,10,0],508:[10,-34,-2,0,0,0,0,0,7,10,0],512:[10,-34,-2,0,0,0,0,0,8,15,0],515:[7,-32,-1,0,0,0,0,0,5,20,0],518:[20,12,1,1,1,0,0,0,15,35,25],521:[30,30,2,2,1,0,0,0,23,50,65],524:[26,34,4,3,1,0,0,0,19,45,80],527:[19,38,5,3,1,0,0,0,14,35,90],530:[9,40,5,3,1,0,0,0,6,45,95],533:[24,34,4,3,1,0,0,0,18,28,85],536:[0,14,2,0,0,0,0,0,0,40,50],539:[13,36,5,3,1,0,0,0,9,38,90],542:[17,32,4,3,1,0,0,0,12,38,85],545:[7,24,4,1,1,0,0,0,4,40,70],548:[0,14,3,0,0,0,0,0,0,45,55],552:[0,12,3,0,0,0,0,0,0,40,55]}
s=s[:a]+'        hand='+repr(new).replace(' ','')+s[b:]; open(P+'bake.py','w').write(s)
s=open(P+'fitside.py').read(); s=s.replace("noseZ=.113,","noseZ=.1095,").replace("P['ck']=","P['tip'][1]+=.0045; P['ck']="); s=s.replace("P['mR']=[-.0355,-.0640,.0805]; P['mL']=[.0355,-.0640,.0805]","P['mR']=[-.0350,-.0650,.0785]; P['mL']=[.0350,-.0650,.0785]"); open(P+'fitside.py','w').write(s)
