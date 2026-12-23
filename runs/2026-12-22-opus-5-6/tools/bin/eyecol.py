# 目の横一列の色を、動画と描画で並べる(目の間=1 とした横位置): eyecol.py 秒…
import sys, numpy as np
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/eyerow.py').read().split('R=[]; P=340')[0].replace('out,who=sys.argv[1:3]; W,U,Dn=map(float,sys.argv[3:6]); T=sys.argv[6:]','who="2"; T=sys.argv[1:]'))
X=[-.66,-.62,-.58,-.54,-.50,-.46,-.42,-.38,-.34,.34,.38,.42,.46,.50,.54,.58,.62,.66]
for t,n in zip(T,N):
    a,b=S+f'f30h/{n:04d}.jpg',S+f'frames/full_a_{t}.jpg'; (x0,y0),(x1,y1)=D[str(n)]['eye']; w=np.hypot(x1-x0,y1-y0); cx,cy=(x0+x1)/2,(y0+y1)/2; c,dx,dy=fit(L(a),L(b),int(cx-1.05*w),int(cy-.45*w),int(cx+1.05*w),int(cy+.75*w),int(max(24,.35*w))//2*2)
    for nm,f,ox,oy in (('動画',a,dx,dy),('描画',b,0,0)):
        I=np.asarray(Image.open(f).convert('RGB').resize((1914,1076)),float); ys=np.arange(int(cy+oy-.16*w),int(cy+oy+.10*w)); r=[]
        for x in X:
            u=int(cx+ox+x*w); s=I[ys[0]:ys[-1]+1,u-1:u+2].mean(1); g=s@[.3,.5,.2]; k=int(np.argmin(np.convolve(g,np.ones(max(1,int(.04*w)))/max(1,int(.04*w)),'same')[2:-2]))+2; r.append('%3d/%3d/%3d'%tuple(s[max(0,k-1):k+2].mean(0)))
        print(t,nm,' '.join(r))
