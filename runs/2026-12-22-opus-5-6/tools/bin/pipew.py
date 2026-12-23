# センターの青い上着の飾り線: 青地にはさまれた細い明るい線を全部さがし、幅(半値)と頂上の色の中央値を出す: pipew.py 秒… （描画は full_a_）
import sys, numpy as np
from PIL import Image
S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def L(f): return np.asarray(Image.open(f).convert('RGB').resize((1914,1076)),float)
def scan(I):
    out=[]; blue=(I[...,2]>I[...,0]+22)&(I[...,2]<130)&(I[...,0]<60)
    for A,B in ((I,blue),(I.transpose(1,0,2),blue.T)):
        g=A.mean(2); H,W=g.shape
        pk=(g[:,8:-8]>=g[:,7:-9])&(g[:,8:-8]>g[:,9:-7])&B[:,:-16]&B[:,16:]
        for y,x in zip(*np.nonzero(pk)):
            x+=8; base=(g[y,x-8]+g[y,x+8])/2; h=g[y,x]-base
            if h<22: continue
            w=0
            for s in (-1,1):
                k=1
                while k<8 and g[y,x+s*k]>base+h/2: k+=1
                a,b=g[y,x+s*(k-1)],g[y,x+s*k]; w+=k-1+(a-base-h/2)/max(a-b,1e-3)
            if w<7: out.append((w,*A[y,x],h))
    return np.array(out)
for t in sys.argv[1:]:
    n=round(float(t)*30)+1; r=[]
    for nm,f in (('動画',S+f'f30h/{n:04d}.jpg'),('描画',S+f'frames/full_a_{t}.jpg')):
        o=scan(L(f)); m=np.median(o,0) if len(o) else np.zeros(5); r.append(f'{nm} 点{len(o):5d} 幅{m[0]:.1f}px 色({m[1]:.0f},{m[2]:.0f},{m[3]:.0f}) 明るさの山{m[4]:.0f}')
    print(t,' | '.join(r))
