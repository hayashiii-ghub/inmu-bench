exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
L=lambda c:((c/255+.055)/1.055)**2.4 if c>10 else c/255/12.92
G=lambda v:round(255*(1.055*min(1,v)**(1/2.4)-.055 if v>.0031308 else 12.92*v))
def m(h,k): return '#'+''.join('%02x'%G(L(int(h[i:i+2],16))*k[j]) for j,i in enumerate((1,3,5)))
edits({'face.js':[
 ("  c *= mix(vec3(1.), vec3(.74, .64, .55), .60 * mix(.40, 1., shine) * g(q.x - (.0112 + .10 * -r.y), .0052)",
  "  // 食堂は上と奥からの光なので、目のくぼみ・ほおの下・側面・下を向いた面が沈む\n"
  "  if (uHall > 0.) { float s = mix(1., .46, smoothstep(.030, -.085, r.y)) * mix(1., .62, g(length((q.xy - vec2(.0310, .0050)) * vec2(.75, 1.35)), .0135) * step(.05, r.z)) * mix(1., .66, smoothstep(.044, .072, q.x)) * mix(1., .66, smoothstep(.15, -.55, hN.y)); c *= mix(vec3(1.), pow(vec3(s), vec3(1., 1.13, 1.26)), uHall * (1. - min(1., cheekT * 1.12))); }\n"
  "  c *= mix(vec3(1.), vec3(.74, .64, .55), .60 * mix(.40, 1., shine) * g(q.x - (.0112 + .10 * -r.y), .0052)"),
 ("c = mix(c, vec3(.010, .007, .007), lash);","c = mix(c, mix(vec3(.010, .007, .007), vec3(.050, .029, .021), uHall), lash * mix(1., .75, uHall));"),
 ("return col * mix(.5, 1., shine);","return mix(col * mix(.5, 1., shine), vec3(.070, .042, .031), .5 * uHall);"),
 (": vec3(1.02, .95, .88) * smoothstep(-.16, .06, edge)",": vec3(1.02, .95, .88) * mix(1., 1.5, uHall) * smoothstep(-.16, .06, edge)"),
 ("c = mix(c, vec3(.016, .011, .010), clamp(bm * browD","c = mix(c, mix(vec3(.016, .011, .010), vec3(.030, .019, .014), uHall), clamp(bm * browD * mix(1., .85, uHall)"),
 ("reflectedLight.directDiffuse += hRim * uFill * diffuseColor.rgb","reflectedLight.directDiffuse += hRim * uHall * uFill * diffuseColor.rgb"),
],'body.js':[
 ("line: [.074, .070, .058, .043, .026, .008, -.010, -.020, -.030, -.060, -.072],\n    style: (p, n, a, y) => { const u = Math.abs(a), t = smooth(n[1], .05, .85), s = p[0] < .026","line: [.068, .064, .044, .018, -.004, -.018, -.025, -.028, -.032, -.060, -.072],\n    style: (p, n, a, y) => { const u = Math.abs(a), t = smooth(n[1], .05, .85), s = p[0] < .026"),
 ("  , { ...HAIR[4], style: (p, n, a, y) => {","  , { ...HAIR[4], line: [.063, .064, .046, .022, .000, -.016, -.023, -.026, -.028, -.058, -.072], style: (p, n, a, y) => {"),
 ("return [l, add(d, [0, 0, .5 * t]), g, w, v, f * .5]; } },","return [l, add(d, [0, 0, .15 * t]), g, w, v, f * .5]; } },"),
 ("${o.rim ? 'reflectedLight.directDiffuse += (diffuseColor.rgb * .8 + .10)","${o.fill ? `reflectedLight.directDiffuse += diffuseColor.rgb * ${o.fill.toFixed(3)} * smoothstep(-.1, 1., dot(normal, normalize((viewMatrix * vec4(.8, 0., .6, 0.)).xyz))) * cAO;` : ''} ${o.rim ? 'reflectedLight.directDiffuse += (diffuseColor.rgb * .8 + .10)"),
 ("key: 'cloth:' + (o.rim ? 'rim:' : '') + (o.kind || '')","key: 'cloth:' + (o.rim ? 'rim:' : '') + (o.fill || '') + (o.kind || '')"),
],'hall.js':[
 ("const wool = (color, x = {}) => ({ color, rim: true,","const wool = (color, x = {}) => ({ color, rim: true, fill: L.lift,"),
 ("sleeve: '#c8b499', cuff: [.055, .068]",f"lift: .40, sleeve: '{m('#c8b499',(.57,.58,.62))}', cuff: [.055, .068]"),
 ("sleeve: '#ab8147'",f"sleeve: '{m('#ab8147',(1,1.05,1.6))}'"),
 ("LAUGH = [29, 17, 7, 5, 3, 0, 0, 0, 28, 32, 95]","LAUGH = [34, 15, 7, 7, 1, 0, 0, 0, 32, 32, 95]"),
 ("f: [30, 12, 7, 6, 3, 0, 0, 0, 28, 62, 100] }]","f: [37, 12, 8, 9, -1, 60, 0, 0, 34, 62, 100] }]"),
 # 人2 頭
 ("e: [680, 500, -.86], h: [-57, 8, 0]","e: [674, 503, -.86], h: [-57, 8, 0]"), ("e: [679, 497, -.86], r: [608","e: [667, 498, -.86], r: [608"),
 ("[965, { h: [-45, 7, 0] }]","[965, { e: [655, 495, -.86], h: [-45, 7, 0] }]"), ("e: [657, 496, -.86], h: [-31, 6, 0]","e: [652, 494, -.86], h: [-31, 6, 0]"),
 ("[1008, { c: [584, 568, -.92], b: [14, 9, 11], e: [612, 467, -.86]","[1006, { e: [624, 466, -.86] }], [1008, { c: [584, 568, -.92], b: [14, 9, 11], e: [616, 464, -.86]"),
 ("[1013, { c: [566, 571, -.92],","[1010, { e: [609, 462, -.86] }], [1013, { e: [595, 461, -.86], c: [566, 571, -.92],"), ("[1018, { c: [543, 575, -.92], b: [18, 8, 17],","[1016, { e: [568, 460, -.86] }], [1018, { e: [562, 457, -.86], c: [543, 575, -.92], b: [18, 8, 17],"),
 ("b: [18, 8, 17], e: [588, 465, -.86], h: [57, -13, 0]","b: [18, 8, 17], e: [566, 459, -.86], h: [57, -13, 0]"), ("b: [22, 8, 15], e: [575, 460, -.86]","b: [22, 8, 15], e: [566, 461, -.86]"),
]})
p='/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/face.js'; s=open(p).read().split('\n')
for i,l in enumerate(s[9:17],9): print(i+1,l[:60],'earZ' in l)
