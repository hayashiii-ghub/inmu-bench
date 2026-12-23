# 大写しの2人の、頭の向きと顔の形。solofit.mjs の結果を使う
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
import json, re
S='/private/tmp/claude-501/s/787324840394/scratchpad/'
R={i: json.load(open(S+f'frames/solo_{i}.json')) for i in (1,3)}
MORE={1: ", moles: MOLE1", 3: ", moles: MOLE3"}
MORE=json.load(open(S+'frames/solo_more.json'))
OVER={1:{'earZ': .0159, 'earY': .0013}, 3:{'brow0': .0155, 'brow1': .0220, 'lipD': .0105}}
for i in OVER: R[i]['P'].update(OVER[i])
def tab(i): return ', '.join(f'{k}: {v}' for k,v in R[i]['P'].items() if k not in ('eyeY',)) + MORE[str(i)]
# 頭の表の、大写しのあいだの行にだけ、向きの差を足す
T=open(S+'ver/take.js').read().split('\n')
for i,n,(a,b) in ((1,6,(8.04,9.6701)),(3,8,(9.6702,11.5095))):
    d=[round(x-y,1) for x,y in zip(R[i]['ang'],R[i]['A0'])]
    def f(m):
        r=[float(v) for v in m.group(1).split(',')]
        if not (a<r[0]<b) or r[1]!=100: return m.group(0)
        c=m.group(1).split(',')
        for k in range(3): c[2+k]=f'{r[2+k]+d[k]:g}'
        return '['+','.join(c)+']'
    old=T[n]; T[n]=re.sub(r'\[([-\d.,]+)\]',f,old); assert T[n]!=old
open(S+'ver/take.js','w').write('\n'.join(T))
off=lambda i: '['+', '.join(f'{v:.4f}' for v in R[i]['off'])+']'
edits({
'dance.js': [
 ("  return { ...rig(s, { ...me, x: me.x + X / 1000, z: me.z + Z / 1000 }), hang:", "  const o = rig(s, { ...me, x: me.x + X / 1000, z: me.z + Z / 1000 }); if (deep > .04) o.HC = add(o.HC, POISE[i]);\n  return { ...o, hang:"),
 ("const [HEADS, FACES] =", "const POISE = { 1: "+off(1)+", 3: "+off(3)+" };   // 大写しの2人の、首に対する頭の位置(m)\nconst [HEADS, FACES] ="),
],
'face.js': [
 (", hall: { open: .45, browT: 1.05 } },", ", hall: { open: .45, browT: 1.05 }, solo: { "+tab(1)+" } },"),
 (", hall: { open: .14, beard: .6,", ", solo: { "+tab(3)+" }, hall: { open: .14, beard: .6,"),
 ("[{ ...A, ...A.side }, sideHair]", "[{ ...A, ...A.side, ...A.solo }, sideHair]"),
],
'body.js': [
 ("side = !!(p.shut && A.side); if (side !== this.head.userData.side) {", "side = !!(p.shut && A.side || p.solo && A.solo); if (side !== this.head.userData.side) {"),
 ("fitEar(e, 1 - 2 * k, side ? { ...A, ...A.side } : A); e.geometry = side ? EAR3 : EAR; e.material.color.b *= side ? 1.16 : 1 / 1.16; });", "fitEar(e, 1 - 2 * k, side ? { ...A, ...A.side, ...A.solo } : A); if (A.side) { e.geometry = side ? EAR3 : EAR; e.material.color.b *= side ? 1.16 : 1 / 1.16; } });"),
],
})
