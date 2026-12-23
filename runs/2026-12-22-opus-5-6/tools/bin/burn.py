# 耳の前(顔の面)の明るさを、角度×高さで動画と描画で比べる: burn.py 地図.json 接頭辞(a|b) コマ…  (値は肌=100にそろえる)
import sys, json, math, numpy as np
from PIL import Image, ImageFilter
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; mp,v,*F=sys.argv[1:]; D=json.load(open(S+'frames/'+mp))
def L(f): return np.asarray(Image.open(f).convert('RGB').resize((1914,1076)).filter(ImageFilter.GaussianBlur(1)),float)@[.3,.5,.2]
def fit(a,b,x0,y0,x1,y1,r=44):
    x0,y0,x1,y1=max(x0,0),max(y0,0),min(x1,1913),min(y1,1075); B=b[y0:y1:2,x0:x1:2]; B=B-B.mean(); best=(-9,0,0)
    for dy in range(-r,r+1,2):
        for dx in range(-r,r+1,2):
            if y0+dy<0 or x0+dx<0 or x1+dx>1914 or y1+dy>1076: continue
            Q=a[y0+dy:y1+dy:2,x0+dx:x1+dx:2]; Q=Q-Q.mean(); c=(B*Q).sum()/np.sqrt((B*B).sum()*(Q*Q).sum()+1e-9)
            if c>best[0]: best=(c,dx,dy)
    return best
A=list(range(-84,-47,4))+list(range(48,85,4)); Y=list(range(36,-37,-6)); acc={'動画':{},'描画':{}}
for n in F:
    P=np.array([p for p in D[n] if p[2]==12],float); t=(int(n)-1)/30; t=f'{t:.1f}'; a=L(S+f'f30h/{int(n):04d}.jpg'); b=L(S+f'frames/full_{v}_{t}.jpg'); X,Yy,Z=P[:,3],P[:,4],P[:,5]
    e=[P[(abs(X-s*.032)<.002)&(abs(Yy)<.002)][:,:2].mean(0) for s in (-1,1)]; w=np.hypot(*(e[1]-e[0])); cx,cy=(e[0]+e[1])/2; c,dx,dy=fit(a,b,int(cx-.74*w),int(cy-.38*w),int(cx+.74*w),int(cy+1.15*w)); print(n,t,'目の間',round(w),'ずれ',(dx,dy),'一致',round(c,2))
    an=np.degrees(np.arctan2(X,Z)); px,py=P[:,0].astype(int),P[:,1].astype(int); ch=(abs(X)<.055)&(abs(X)>.012)&(Yy>-.052)&(Yy<-.012)
    for nm,I,ox,oy in (('動画',a,dx,dy),('描画',b,0,0)):
        val=I[np.clip(py+oy,0,1075),np.clip(px+ox,0,1913)]; val=val/np.median(val[ch])*100
        for ai in A:
            for y in Y:
                m=(abs(an-ai)<2)&(abs(Yy*1000-y)<3)
                if m.sum()>3: acc[nm].setdefault((ai,y),[]).append(np.median(val[m]))
print('高さmm '+' '.join(f'{a:4d}' for a in A)+'  |  '+' '.join(f'{a:4d}' for a in A)+'   (左=動画 右=描画)')
for y in Y: r=[' '.join(f'{np.median(acc[nm][(a,y)]):4.0f}' if acc[nm].get((a,y)) else '   .' for a in A) for nm in ('動画','描画')]; print(f'{y:5d}  '+r[0]+'  |  '+r[1])
