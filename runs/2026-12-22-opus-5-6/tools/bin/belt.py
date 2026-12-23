# センターのベルトの上下・腰の幅・中心を測る: python -I belt.py 画像…
import sys; from PIL import Image; import numpy as np
S='/private/tmp/claude-501/s/787324840394/scratchpad/'
for f in sys.argv[1:]:
    a=np.asarray(Image.open(S+f).convert('RGB').resize((1914,1076)),float); r,g,b=a[...,0],a[...,1],a[...,2]; white=(r>120)&(b>120); blue=(b>55)&(b>1.7*r)&(b>1.15*g); dark=(a.max(-1)<75)&~blue
    out=[]
    for x in range(860,1080,6):
        c=np.r_[dark[:,x].astype(int),0]; s=None
        for y in range(len(c)):
            if c[y] and s is None: s=y
            if not c[y] and s is not None:
                if 24<y-s<75 and white[max(0,s-22):max(1,s-4),x].mean()>.5 and y+25<1076 and blue[y+6:y+25,x].mean()>.6: out.append((s,y,x))
                s=None
    if len(out)<4: print(f, 'ベルトなし', len(out)); continue
    t=np.median([o[0] for o in out]); e=np.median([o[1] for o in out]); xs=np.median([o[2] for o in out]); res=[]
    for d in (30,60,100):
        y=int(e+d)
        if y>=1076: res.append('-'); continue
        row=blue[y-2:y+3].mean(0)>.4; x=int(xs); l=x
        while l>300 and row[max(0,l-9):l].any(): l-=1
        q=x
        while q<1600 and row[q+1:q+10].any(): q+=1
        res.append(f'{l}-{q}({q-l})')
    print(f'{f:28s} ベルト {t:.0f}-{e:.0f}  腰 {" ".join(res)}')
