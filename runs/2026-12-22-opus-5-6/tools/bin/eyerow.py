# 屋上の人の目もと・頭を、位置ずれを直して 上=動画 下=描画 で並べる: eyerow.py 出力 人(0-4) 横 上 下 秒…  (横・上・下は両目の間を1とした広さ)
import sys, json, subprocess, os, numpy as np
from PIL import Image, ImageFilter
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,who=sys.argv[1:3]; W,U,Dn=map(float,sys.argv[3:6]); T=sys.argv[6:]; N=[round(float(t)*30)+1 for t in T]
D=json.loads(subprocess.run(['node',S+'shot/roofgrid.mjs',who,*map(str,N)],capture_output=True,text=True,env={**os.environ,'APP':S+'ver/'},cwd=S+'shot').stdout.strip().split('\n')[-1])
src=open(S+'bin/roofline.py').read(); exec(src[src.index('def L(f)'):src.index('A=list(')])
R=[]; P=340
for t,n in zip(T,N):
    a,b=S+f'f30h/{n:04d}.jpg',S+f'frames/full_a_{t}.jpg'; (x0,y0),(x1,y1)=D[str(n)]['eye']; w=np.hypot(x1-x0,y1-y0); cx,cy=(x0+x1)/2,(y0+y1)/2
    c,dx,dy=fit(L(a),L(b),int(cx-.74*w),int(cy-.38*w),int(cx+.74*w),int(cy+1.15*w),int(max(24,.35*w))//2*2); print(t,'目の間',round(w),'ずれ',(dx,dy),'一致',round(c,2))
    k=[Image.open(f).convert('RGB').resize((1914,1076)).crop((int(cx+ox-W*w),int(cy+oy-U*w),int(cx+ox+W*w),int(cy+oy+Dn*w))) for f,ox,oy in ((a,dx,dy),(b,0,0))]; R.append([i.resize((P,int(P*(U+Dn)/(2*W))),Image.LANCZOS) for i in k])
h=R[0][0].height; I=Image.new('RGB',((P+4)*len(R),2*h+4))
for i,(p,q) in enumerate(R): I.paste(p,(i*(P+4),0)); I.paste(q,(i*(P+4),h+4))
I.save(S+out,quality=92); print(I.size)
