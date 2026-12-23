# 合わせた寸法を face.js へ書く。小さく写る4人は、ふだんの値へ少し戻す: python3 applyfit.py [人番号...]
import json,re,sys
fn='/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/face.js'; f=open(fn).read(); rows=re.findall(r"  \{ \.\.\.BASE,.*\},\n",f); assert len(rows)==5
C={'jawW':(.88,1.15),'chinW':(.9,1.28),'browZ':(.8,1.2),'cheekZ':(.88,1.15),'full':(.8,1.3)}
D={'eyeT':.0013,'cheekZ':1,'browZ':1,'noseZ':.1235,'chinZ':0,'mouthZ':0}
for i in map(int,sys.argv[1:] or '01234'):
    r=rows[i]; v=json.load(open(f'fit{i}.json')); n=r
    for k,x in v.items():
        if k in('pitch','yaw','sidePitch','sideYaw'): continue
        m=re.search(rf"\b{k}: (-?[\d.]+)",n); old=float(m.group(1)) if m else D[k]
        y=old+(x-old)*(1 if i==2 else (.35 if k in('eyeU','eyeD','eyeT','mouthZ','lipU') else .8)); lo,hi=C.get(k,(-9,9)); y=min(hi,max(lo,y)); y=f'{round(y,4):g}'
        n=re.sub(rf"\b{k}: -?[\d.]+",f'{k}: {y}',n) if m else n.replace('...BASE,',f'...BASE, {k}: {y},',1)
    f=f.replace(r,n)
open(fn,'w').write(f)
