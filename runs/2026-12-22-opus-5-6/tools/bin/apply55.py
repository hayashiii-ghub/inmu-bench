exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
def m(h,k):
    f=lambda c:((c/255+.055)/1.055)**2.4 if c>10 else c/255/12.92; g=lambda v:round(255*(1.055*max(v,0)**(1/2.4)-.055)) if v>.0031308 else round(255*12.92*v)
    k=k if isinstance(k,tuple) else (k,)*3; return '#'+''.join(f'{min(255,max(0,g(f(int(h[i:i+2],16))*q))):02x}' for i,q in zip((1,3,5),k))
C=lambda a,h,k,b='':(a+h+b,a+m(h,k)+b)
edits({'hall.js':[
 # 杯と器の大きさ
 ("const goblet = p => { const o = mesh(cup, pewter); o.position.set(p[0], TOP, p[2]); return o; };","const goblet = (p, s = .77) => { const o = mesh(cup, pewter); o.position.set(p[0], TOP, p[2]); o.scale.setScalar(s); return o; };"),
 ("cup = T.goblet(rest),","cup = T.goblet(rest, .88),"), ("bowl(P(708, 0, -.16), 1, 1);","bowl(P(708, 0, -.16), .92, .90);"),
 # 机の下の暗さと、布の明るさ
 (".replace('#include <roughnessmap_fragment>', 'float roughnessFactor = rf;');\n  };",""".replace('#include <roughnessmap_fragment>', 'float roughnessFactor = rf;')
      .replace('#include <aomap_fragment>', 'vec2 tb = abs(vWp.xz - vec2(0., -.36)) - vec2(.80, .16); vec3 under = mix(vec3(.30, .24, .17), vec3(1.), smoothstep(0., .62, length(max(tb, 0.)))); reflectedLight.indirectDiffuse *= under; reflectedLight.indirectSpecular *= under;');
  };"""),
 ("diffuseColor.rgb *= 1. + .05 * fbm(vQ * 6.) + .03 * n2(vQ * 900.);","diffuseColor.rgb *= mix(vec3(.84, .88, .96), vec3(.64, .67, .70), smoothstep(-.01, .02, vQ.y)) * (1. + .05 * fbm(vQ * 6.) + .03 * n2(vQ * 900.));"),
 # 胴着の肩を、そでの付け根に塗る。yoke は [本人の左, 右]
 ("...(L.sleevePaint && { kind: 'sleeve' + L.seed, paint: L.sleevePaint, spec: .4 }) })));","...(L.sleevePaint && { kind: 'sleeve' + L.seed, paint: L.sleevePaint, spec: .4 }), ...(L.yoke && { kind: k + L.seed, paint: `{ float yr = vG.y - 2.7 - .06 * n2(q * 30.); c = mix(c, ${glsl(L.yoke[j])}, smoothstep(.05, -.05, yr)); cAO *= 1. - .5 * exp(-pow((yr - .09) / .10, 2.)); }` }) })));"),
 ("cuff = L.cuff || [.050, .052], [fat, back]","cuff = L.cuff || [.050, .052], reach = [].concat(L.reach || 0), [fat, back]"),
 ("return [t + (L.reach || 0) * smooth(i, 8, 11)","return [t + (reach[j] ?? reach[0]) * smooth(i, 8, 11)"),
 ("f = sandal(L.skin); g.add(f)","f = sandal(lin(L.skin).multiplyScalar(.42)); g.add(f)"),
 # 人1
 ("seed: 1.3, size: 1, w: .95, belly: 1.02,","seed: 1.3, size: 1, w: .95, belly: 1.02, reach: [-.35, 0],"),
 # 人2
 C("sleeve: '#decbaa', cuff: [.044, .048], neck: '#ddd2bb', robe: '","#3d1413",.42,"', under: '#8a785c'"),
 ("seed: 2.7, size: 1.02, w: .98,","seed: 2.7, size: 1.02, w: .98, yoke: ['#762e23', '#762e23'],"),
 C(".050, .006, 1.6, '","#a86d22",(.62,.52,.80),"'"),
 # 人3
 C("seed: 4.1, size: 1, w: 1.05, top: '","#492a2d",(1.9,1.25,1.4),"', sleeve: '#d9cfba'"),
 C("neck: '#e2d8c6', robe: '","#2f0d11",.42,"'"),
 C(".064, .007, 2.2, '","#327398",(.60,.74,.92),"'"), C(".075, .012, 3, '","#25516d",(.22,.22,.28),"', 'robe'"),
 ("cuff: [.052, .060], neck: '#e2d8c6'",f"cuff: [.052, .060], yoke: ['{m('#327398',(.60,.74,.92))}', '{m('#492a2d',(1.9,1.25,1.4))}'], neck: '#e2d8c6'"),
 ("rp: [-1, -.75, .15], l: [1056, 662, -.56], lh: [-.45, -.18, .88, -.9, 0, -.4, .25, .3, .15, .25], lp: [1, -.6, -.1],","rp: [-.45, -1, .1], l: [1056, 662, -.56], lh: [-.45, -.18, .88, -.9, 0, -.4, .25, .3, .15, .25], lp: [.4, -1, -.2],"),
 ("[1000, { c: [938, 540, -.92], e: [937, 451, -.87], h: [0, -3, 0] }], [1027, { c: [941, 548, -.92], e: [938, 456, -.87] }]]","[1000, { c: [938, 540, -.92], e: [937, 451, -.87], h: [0, -3, 0], r: [822, 700, -.52], l: [1066, 694, -.54], rp: [-.4, -1, -.2] }], [1007, { r: [838, 736, -.66], l: [1050, 736, -.66], rp: [-.35, -.2, -1], lp: [.35, -.2, -1] }], [1027, { c: [941, 548, -.92], e: [938, 456, -.87] }]]"),
 # 人4
 ("seed: 5.9, size: .98, w: 1.02,","seed: 5.9, size: .92, w: 1.02,"),
 C(".054, .006, 1.6, '","#7e433a",(.68,.60,.57),"'"),
 ("sleeve: '#ab8147', cuff: [.046, .050], shins: true,",f"sleeve: '#ab8147', cuff: [.046, .050], yoke: ['{m('#7e433a',(.68,.60,.57))}', '#483f3a'], shins: true,"),
 # 人5
 C("slim: .62, gap: .065, top: '","#d98f66",(.74,.62,.52),"'"), C("neck: '#c9c8b4', robe: '","#c57e58",.52,"'"), C("under: '","#93a083",.6,"', long: 1.13"), C("const vest = wool('","#1b4d57",(.72,.62,.66),"'"),
 ("[.004, .092, -.014], [-.30, 0, -.17]]);","[.006, .064, -.030], [-.52, 0, -.27]]);"),
 ("LAUGH = [27, 16, 7, 5, 3, 0, 0, 0, 27, 58, 95]","LAUGH = [29, 17, 7, 5, 3, 0, 0, 0, 28, 42, 95]"),
],'body.js':[
 ("{ ...HAIR[0], clump: .60, tufts: 380, sweep: 11, style: bob(.014, -.060, -.088, .013, .0022, .85) },","{ ...HAIR[0], clump: .60, tufts: 700, sweep: 6, rim: [.030, .036, .042], style: bob(.012, -.058, -.092, .016, .0030, .45) },"),
 ("{ ...HAIR[1], color: '#2c1a0e', sweep: 4,","{ ...HAIR[1], color: '#20150c', rim: [.30, .17, .060], sweep: 4,"),
 ("uWide: { value: 1 }, uLit: { value: 1 } },","uWide: { value: 1 }, uLit: { value: 1 }, uRim: { value: new THREE.Vector3(...(H.rim || [.055, .038, .018])) } },"),
 ("uniform vec3 uCol, uKey; uniform float uLit;","uniform vec3 uCol, uKey, uRim; uniform float uLit;"),
 ("(.35 * uCol + vec3(.055, .038, .018))","(.35 * uCol + uRim)"),
]})
