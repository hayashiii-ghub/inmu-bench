import re
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
P='/private/tmp/claude-501/s/787324840394/scratchpad/pose/'
L=lambda c:(c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4); S=lambda c:(12.92*c if c<=.0031308 else 1.055*c**(1/2.4)-.055)
def tint(h,k):
    k=k if isinstance(k,tuple) else (k,)*3; return '#'+''.join('%02x'%round(255*min(1,S(L(int(h[i:i+2],16)/255)*q))) for i,q in zip((1,3,5),k))
# 肌の色を、動画との倍率で直す（顔と、手・首）
f=open(ROOT+'face.js').read().split('\n'); b=open(ROOT+'body.js').read().split('\n'); K={0:1.04,1:1.20,2:(1,1.03,1.13),3:1.26,4:1.34}
for i,k in K.items():
    n=0
    for src,ln in ((f,10+i),(b,next(j for j,s in enumerate(b) if s.startswith('const LOOK'))+1+i)):
        s=src[ln]; m=re.search(r"skin: '(#[0-9a-f]{6})'",s); assert m,(i,ln); src[ln]=s.replace(m[0],"skin: '%s'"%tint(m[1],k if src is f else (1.0 if i!=2 else k)),1)
j=next(j for j,s in enumerate(f) if "#a87358" in s); f[j]=f[j].replace("'#a87358'","'#94705f'",1)
f[12]=re.sub(r'browT: [\d.]+','browT: 1.16',f[12]); f[12]=re.sub(r'brow1: [\d.]+','brow1: 0.0234',f[12])
open(ROOT+'face.js','w').write('\n'.join(f)); open(ROOT+'body.js','w').write('\n'.join(b))
bk=open(P+'bake.py').read(); a=bk.index('MANUAL=['); z=bk.index('SKEW=lambda b:')
bk=bk[:a]+"""MANUAL=[(13.3,19.5,[(10.2,[18,14,3,3,1,0,0,0,16,8,60]),(10.3,[24,20,5,3,1,0,0,0,25,14,88]),(10.6,[33,20,6,3,2,0,0,0,35,16,96]),(10.8,[17,16,4,4,1,0,0,0,15,16,80]),(10.94,[3,4,1,0,0,0,0,0,2,14,40]),(11.05,[0,-2,-1,0,0,0,0,0,0,12,25]),(11.15,[12,12,3,2,1,0,0,0,12,14,60]),(11.3,[37,22,6,3,2,0,0,0,38,14,100]),(11.6,[37,22,6,3,2,0,0,0,38,14,100]),(11.9,[37,20,6,3,1,0,0,0,38,16,100]),(12.02,[24,14,4,5,1,0,0,0,22,20,85]),(12.1,[15,8,3,5,1,0,0,0,3,26,60]),(12.3,[17,-22,1,5,1,0,0,0,7,16,30]),(12.5,[19,22,5,5,1,0,0,0,9,18,70]),(12.7,[13,-18,1,5,1,0,0,0,4,16,28]),(12.97,[16,-8,1,4,1,0,0,0,10,10,20])]),
  (33.0,34.6,[(19.2,[28,16,5,3,1,0,0,0,28,12,88]),(19.32,[29,18,5,3,1,0,0,0,29,12,92]),(19.6,[15,12,3,4,1,0,0,0,5,18,62]),(19.75,[12,4,2,3,1,0,0,0,5,12,45])])]
"""+bk[z:]; open(P+'bake.py','w').write(bk)
edits({'face.js':[
 ("vec3(2.1, 2.0, 1.45), uHall * (1. - shine)","vec3(1.78, 1.68, 1.36), uHall * (1. - shine)"),
 ("(.0007 * age + .0007 * smile) * g(seg(q.xy, vec2(noseW + .003, noseY + .004), vec2(mouthW + .0085, mouthY + .001)), mix(.0030, .0062, smile))","(.0007 * age + .0013 * smile) * g(seg(q.xy, vec2(noseW + .003, noseY + .004), vec2(mouthW + .0095, mouthY + .001)), mix(.0030, .0052, smile))"),
 # 口の端のすぐ外は、あごと上あごの境で座標が一気に動く。くちびるの色を細い線として残さない
 ("smoothstep(1.05, .95, uu) * step(.07, r.z);\n  vec3 lc","smoothstep(1.05, .95, uu) * step(.07, r.z) * mix(1., smoothstep(.0024, .0004, abs(p.x) - m.z), smoothstep(.002, .008, gapH));\n  vec3 lc"),
 ("hN = cor; hR = .3; hSpec = mix(.20, .03, iris); return col;","hN = cor; hR = .3; hSpec = mix(.20, .03, iris); return col * mix(.5, 1., shine);"),
 ],
 'body.js':[
 ("[-.05, .092, .106], [.12, .101, .112], [.38, .096, .104],","[-.05, .092, .118], [.12, .101, .120], [.38, .096, .108],"),
 ("[.028, .158, .119], [.06, .157, .120], [.105, .150, .114], [.135, .148, .112]]","[.028, .156, .109], [.06, .157, .114], [.105, .150, .113], [.135, .148, .112]]"),
 ("smooth(dot(sub(p.W[j], p.S[j]), fw), .12, .42) / 2, 0), high = [0, 1]","smooth(dot(sub(p.W[j], p.S[j]), fw), .12, .42) / 2, 0), high = (1 - .9 * near) * [0, 1]"),
 ("near * (1 - high) * [.26, .29, .06, -.09, -.16, -.12, 0, 0, 0, 0][i]","near * [0, .04, -.02, -.08, -.16, -.13, 0, 0, 0, 0][i]"),
 ("line: [.074, .072, .060, .041, .023, .006, -.010, -.022, -.030, -.066, -.080]","line: [.070, .066, .049, .026, .010, -.003, -.012, -.022, -.030, -.066, -.080]"),
 ("new THREE.MeshStandardMaterial({ color: '#030304', roughness: .28, envMapIntensity: .22 }), rubber = new THREE.MeshStandardMaterial({ color: '#030303', roughness: .8, envMapIntensity: .4 })","new THREE.MeshPhysicalMaterial({ color: '#030304', roughness: .30, specularIntensity: .30 }), rubber = new THREE.MeshPhysicalMaterial({ color: '#030303', roughness: .8, specularIntensity: .3 })"),
 ],
 'dance.js':[("thumb: [[-.03, .205, .495],","thumb: [[-.05, .160, .515],")],
 'stage.js':[
 ("inst(box, wall, B); inst(prism, tile, R);","wall.color.set('#c6c6ca'); tile.color.set('#c9cbd2'); inst(box, wall, B); inst(prism, tile, R);"),
 ("new THREE.Color().setRGB(.58, .61, .65), .0014)","new THREE.Color().setRGB(.58, .61, .65), .0009)"),
 ("[9.67, 30], [11.5, 30], [11.51, 9], [19.56, 9]","[9.67, 30], [11.5, 30], [11.51, 6], [19.56, 6]"),
 ],
 'hall.js':[("lp: [.25, -.2, -1], r: [1440, 802, .16]","lp: [.65, -.2, -1], r: [1440, 802, .16]")],
 })
