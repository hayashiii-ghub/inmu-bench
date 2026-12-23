# 料理人の顔と帽子を別々に照合し、描画を何画素動かすと動画に重なるかを出す: chefshift.py コマ…
import sys, numpy as np
from PIL import Image, ImageFilter
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; import re
H=open(S+'ver/hall.js').read(); i=H.index('{ face: 5,'); K=H[i:]; k=K.index('keys: ['); K=K[k:K.index('keys: [',k+5)]; E={}
for m in re.finditer(r'\[(\d{3,4}), \{([^}]*)\}\]',K):
    e=re.search(r'\be: \[([-\d.]+), ([-\d.]+)',m.group(2))
    if e: E[int(m.group(1))]=(float(e.group(1)),float(e.group(2)))
ks=sorted(E); ex=lambda n:(np.interp(n,ks,[E[q][0] for q in ks]),np.interp(n,ks,[E[q][1] for q in ks]))
def L(f): 
    g=np.asarray(Image.open(f).convert('RGB').resize((1914,1076)).filter(ImageFilter.GaussianBlur(2)),float)@[.3,.5,.2]; return g
def fit(a,b,x0,y0,x1,y1,r=26):
    T=b[y0:y1:2,x0:x1:2]; T=T-T.mean(); best=(-9,0,0)
    for dy in range(-r,r+1,2):
        for dx in range(-r,r+1,2):
            if y0+dy<0 or x1+dx>1914: continue
            Q=a[y0+dy:y1+dy:2,x0+dx:x1+dx:2]; Q=Q-Q.mean(); c=(T*Q).sum()/np.sqrt((T*T).sum()*(Q*Q).sum()+1e-9)
            if c>best[0]: best=(c,dx,dy)
    return best
for n in map(int,sys.argv[1:]):
    a=L(S+f'f30h/{n:04d}.jpg'); b=L(S+f'frames/strip/n{n}.jpg'); u,v=map(int,ex(n))
    f=fit(a,b,max(u-40,0),max(v-30,0),min(u+70,1913),v+85); h=fit(a,b,max(u-30,0),max(v-95,0),min(u+110,1913),max(v-30,30))
    print(n,'目の位置',(u,v),'顔のずれ(右,下)',f[1:],round(f[0],2),' 帽子のふち',h[1:],round(h[0],2))
