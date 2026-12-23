# 屋上の人の生えぎわを、頭皮の角度×高さの明るさの表で、動画と描画(frames/full_a_<秒>.jpg)で比べる: roofline.py 人(0-4) 秒…
import sys, json, subprocess, os, numpy as np
from PIL import Image, ImageFilter
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; who=sys.argv[1]; T=sys.argv[2:]; N=[round(float(t)*30)+1 for t in T]
D=json.loads(subprocess.run(['node',S+'shot/roofgrid.mjs',who,*map(str,N)],capture_output=True,text=True,env={**os.environ,'APP':S+'ver/'},cwd=S+'shot').stdout.strip().split('\n')[-1])
def L(f): return np.asarray(Image.open(f).convert('RGB').resize((1914,1076)).filter(ImageFilter.GaussianBlur(1.2)),float)@[.3,.5,.2]
def fit(a,b,x0,y0,x1,y1,r=44):
    x0,y0,x1,y1=max(x0,0),max(y0,0),min(x1,1913),min(y1,1075); B=b[y0:y1:2,x0:x1:2]; B=B-B.mean(); best=(-9,0,0)
    for dy in range(-r,r+1,2):
        for dx in range(-r,r+1,2):
            if y0+dy<0 or x0+dx<0 or x1+dx>1914 or y1+dy>1076: continue
            Q=a[y0+dy:y1+dy:2,x0+dx:x1+dx:2]; Q=Q-Q.mean(); c=(B*Q).sum()/np.sqrt((B*B).sum()*(Q*Q).sum()+1e-9)
            if c>best[0]: best=(c,dx,dy)
    return best
A=[-90,-86,-82,-78,-74,-70,-66,-62,-58,-54,-50,50,54,58,62,66,70,74,78,82,86,90]; YS=[y/1000 for y in range(69,-31,-6)]; acc={'動画':{},'描画':{}}
for t,n in zip(T,N):
    a=L(S+f'f30h/{n:04d}.jpg'); b=L(S+f'frames/full_a_{t}.jpg'); (x0,y0),(x1,y1)=D[str(n)]['eye']; w=np.hypot(x1-x0,y1-y0); cx,cy=(x0+x1)/2,(y0+y1)/2
    c,dx,dy=fit(a,b,int(cx-.74*w),int(cy-.38*w),int(cx+.74*w),int(cy+1.15*w)); print(t,'目の間',round(w),'画素  ずれ(右,下)',(dx,dy),'一致',round(c,2))
    for nm,I,ox,oy in (('動画',a,dx,dy),('描画',b,0,0)):
        for an,y,u,v,f in D[str(n)]['q']:
            i,j=round(v+oy),round(u+ox)
            if 0<=i<1076 and 0<=j<1914: acc[nm].setdefault((int(an),round(round(y*1000-3)/6)*6+3),[]).append(I[i,j])
print('高さmm '+' '.join(f'{a:4d}' for a in A)+'  |  '+' '.join(f'{a:4d}' for a in A)+'   (左=動画 右=描画)')
for y in YS:
    k=round(y*1000); r=[' '.join(f'{np.median(acc[nm][(a,k)]):4.0f}' if len(acc[nm].get((a,k),[]))>1 else '   .' for a in A) for nm in ('動画','描画')]; print(f'{k:5d}  '+r[0]+'  |  '+r[1])
