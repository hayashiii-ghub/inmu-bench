# 歌い出しの大写し: センターの顔の幅・まゆ・鼻・髪の幅（屋上の正面だけ。食堂と横顔の値は変えない）
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({
'face.js': [
 (" sock conv close'.split(' ');", " sock conv close browL chinS'.split(' ');"),
 ("sock: 0, conv: 0, close: 0,", "sock: 0, conv: 0, close: 0, browL: .0500, chinS: 0,"),
 ("/ mix(.0500, mix(.0555, .0490, step(p.x, 0.)), close)", "/ mix(browL, mix(.0555, .0490, step(p.x, 0.)), close)"),
 ("crease: .45, faceW: 1.03, jawW: .925, chinW: .83, chinY: -.1173, full: 1, jawY: 0, eyeU: 0.0038, eyeD: 0.0039, eyeT: 0, noseY: -.0418,", "crease: .45, faceW: 1.09, jawW: .965, chinW: 1.06, chinY: -.1255, full: 1.3, jawY: 0, eyeU: 0.0044, eyeD: 0.0044, eyeT: 0, noseY: -.0452, browL: .0555, chinS: .012,"),
 ("mouthY: -.0688, mouthW: 0.0258, lipU: 0.0087, lipD: 0.0116, brow0: 0.018,", "mouthY: -.0700, mouthW: 0.0258, lipU: 0.0087, lipD: 0.0116, brow0: 0.018,"),
 ("brow2: 0.0168, browT: 1.16, browD: 1.08,", "brow2: 0.0168, browT: 1.50, browD: 1.35,"),
 ("vec3(.0315, .0265, .0345)), mix(.012, .026, boxy));", "vec3(.0315, .0265, .0345)), mix(.012, .026, boxy) + chinS);"),
 ("hall: { open: .45, chinY: -.106, mouthY: -.0655,", "hall: { open: .45, faceW: 1.03, jawW: .925, chinW: .83, full: 1, noseY: -.0418, browL: .0500, chinS: 0, eyeU: .0038, eyeD: .0039, browD: 1.08, chinY: -.106, mouthY: -.0655,"),
],
'body.js': [
 ("mix(.22, 1, Math.max(smooth(q[1], .035, .095)", "mix(H.floor ?? .22, 1, Math.max(smooth(q[1], .035, .095)"),
 ("clump: .56, tufts: 1000, taper: 1, rear: 1,", "clump: .56, tufts: 1000, taper: 1, floor: .80, rear: 1,"),
 ("line: [.070, .066, .046, .018, .002, -.009, -.019, -.025, -.030, -.066, -.080],\n    // 横は刈り上げ、", "line: [.073, .070, .061, .030, .008, -.006, -.018, -.025, -.030, -.066, -.080],\n    // 横は刈り上げ、"),
 ("{ ...HAIR[2], color: '#252622',", "{ ...HAIR[2], floor: .22, color: '#252622',"),
],
})

# 表情の表。土台のあごを6mm長くした分、あごの開きを引く。歌い出しは口角と笑いを動画の163コマに合わせる
import re
p=ROOT+'take.js'; L=open(p).read().split('\n')
def fix(m):
    v=[float(x) for x in m.group(1).split(',')]; b=v[0]
    if len(v)!=13 or 27.7<b<31.84 or b>59.5: return m.group(0)
    v[9]=max(0,v[9]-8)
    if 2.25<b<3.9: v[3]-=5; v[4]-=2; v[9]+=3; v[11]=min(v[11],8)
    elif 1.1<b<=2.25: v[11]=min(v[11],14)
    return '['+','.join(f'{x:g}' for x in v)+']'
n0=len(L[11]); L[11]=re.sub(r'\[(-?\d+(?:\.\d+)?(?:,-?\d+(?:\.\d+)?)+)\]',fix,L[11]); assert L[11].count('[')>50 and abs(len(L[11])-n0)<4000; open(p,'w').write('\n'.join(L))
