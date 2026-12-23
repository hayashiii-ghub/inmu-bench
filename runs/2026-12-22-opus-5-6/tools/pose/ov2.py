import sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
# ov2.py out cols cw t...  : 解いた骨格を重ね、下に横から見た共通姿勢
S=['ls','rs','lel','rel','lw','rw','lh','rh','lk','rk','la','ra'];I={k:i for i,k in enumerate(S)}
B=[('ls','rs'),('ls','lel'),('lel','lw'),('rs','rel'),('rel','rw'),('lh','rh'),('lh','lk'),('lk','la'),('rh','rk'),('rk','ra'),('ls','lh'),('rs','rh')]
sol={s:np.load(f'sol_{s}.npz') for s in 'BEGIJKMNO'}
out,cols,cw=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); ts=[float(x) for x in sys.argv[4:]]
ch=cw*9//16; gh=int(cw*.34); f=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',18)
rows=-(-len(ts)//cols); im=Image.new('RGB',(cols*cw,rows*(ch+gh)),(18,18,18)); d=ImageDraw.Draw(im); k=cw/1280
for i,t in enumerate(ts):
    x0,y0=(i%cols)*cw,(i//cols)*(ch+gh); n=round(t*30)+1
    im.paste(Image.open(f'../f30/{n:04d}.jpg').resize((cw,ch)),(x0,y0))
    for s,z in sol.items():
        q=np.abs(z['t']-t)
        if q.min()<.02:
            j=q.argmin(); p=z['proj'][j]
            for m in range(5):
                for a,b in B:
                    c=(255,90,90) if a[0]=='l' else (90,210,255)
                    u,v=p[m,I[a]],p[m,I[b]]; pts=[x0+np.clip(u[0],0,1279)*k,y0+np.clip(u[1],0,719)*k,x0+np.clip(v[0],0,1279)*k,y0+np.clip(v[1],0,719)*k]
                    d.line(pts,fill=c,width=3)
            X=z['X'][j]; sc=gh/2.1
            for vi,(cx,ax,sg) in enumerate(((x0+cw*.25,0,1),(x0+cw*.72,2,1))):
                for a,b in B:
                    c=(255,90,90) if a[0]=='l' else (90,210,255)
                    d.line([cx+sg*X[I[a],ax]*sc,y0+ch+gh-8-X[I[a],1]*sc,cx+sg*X[I[b],ax]*sc,y0+ch+gh-8-X[I[b],1]*sc],fill=c,width=3)
            d.text((x0+4,y0+ch+2),f'{s} f={float(z["f"]):.0f}',fill=(200,200,200),font=f)
    d.rectangle((x0,y0,x0+72,y0+20),fill=(0,0,0)); d.text((x0+3,y0),f'{t:.2f}',fill=(255,255,0),font=f)
im.save(out,quality=88)
