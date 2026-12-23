# 正面の髪の外形: 高さごとに、頭の中心から左右の縁までの距離(px)を動画と描画で比べる。hairsil.py 秒:中心x,上y,下y …
import sys; from PIL import Image; import numpy as np
S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def rows(im, cx, y0, y1, step):
    a=np.asarray(im.convert('L').resize((1914,1076))).astype(float); o=[]
    for y in range(y0,y1,step):
        r=a[y-1:y+2].mean(0); d=r<95; x=cx
        if not d[cx-30:cx+30].any(): o.append(None); continue
        L=[i for i in range(cx-260,cx) if d[i:i+5].all()]; R=[i for i in range(cx+260,cx,-1) if d[i-4:i+1].all()]
        o.append((L[0] if L else None,R[0] if R else None))
    return o
for p in sys.argv[1:]:
    t,b=p.split(':'); cx,y0,y1=map(int,b.split(',')); n=round(float(t)*30)+1; st=max(4,(y1-y0)//16)
    v=rows(Image.open(S+f'f30h/{n:04d}.jpg'),cx,y0,y1,st); r=rows(Image.open(S+f'frames/full_a_{t}.jpg'),cx,y0,y1,st)
    print(t); [print(y, '動画',a,'描画',c,'差', None if not(a and c and None not in a+c) else (c[0]-a[0],c[1]-a[1])) for y,a,c in zip(range(y0,y1,st),v,r)]
