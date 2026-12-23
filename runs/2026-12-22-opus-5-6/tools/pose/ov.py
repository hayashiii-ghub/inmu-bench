import json,sys
from PIL import Image,ImageDraw,ImageFont
# ov.py out cols t1 t2 ...  上=2D骨格の重ね、下=3D骨格（正面/横）
B=[('ls','rs'),('ls','lel'),('lel','lw'),('rs','rel'),('rel','rw'),('lh','rh'),('lh','lk'),('lk','la'),('rh','rk'),('rk','ra'),('neck','root')]
D={}
for l in open('all.jsonl'):
    j=json.loads(l); D[j['n']]=j['p']
out=sys.argv[1]; cols=int(sys.argv[2]); ts=[float(x) for x in sys.argv[3:]]
f=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',18)
cw,ch=640,360; gh=220
rows=-(-len(ts)//cols); im=Image.new('RGB',(cols*cw,rows*(ch+gh)),(18,18,18)); d=ImageDraw.Draw(im)
for i,t in enumerate(ts):
    n=round(t*30)+1; x0,y0=(i%cols)*cw,(i//cols)*(ch+gh)
    a=Image.open(f'../f30/{n:04d}.jpg').resize((cw,ch)); im.paste(a,(x0,y0))
    P=sorted([p for p in D.get(n,[]) if 'neck' in p['d2'] ],key=lambda p:p['d2']['neck'][0])
    for k,p in enumerate(P):
        q=p['d2']
        for u,v in B:
            if u in q and v in q and min(q[u][2],q[v][2])>.15:
                c=(255,80,80) if u[0]=='l' else (80,200,255)
                if u=='neck' or u[1:]!=v[1:] and 0: c=(255,255,0)
                d.line([x0+q[u][0]/2,y0+q[u][1]/2,x0+q[v][0]/2,y0+q[v][1]/2],fill=c,width=3)
        if 'd3' in p:
            q=p['d3']; s=75
            for view in (0,1):
                cx=x0+(k+.28+.45*view)*cw/max(5,len(P)); cy=y0+ch+105
                for u,v in B:
                    c=(255,80,80) if u[0]=='l' else (80,200,255)
                    if u=='neck': c=(255,255,0)
                    g=(lambda j:(cx+q[j][0]*s,cy-q[j][1]*s)) if view==0 else (lambda j:(cx+q[j][2]*s,cy-q[j][1]*s))
                    d.line([*g(u),*g(v)],fill=c,width=2)
    d.rectangle((x0,y0,x0+72,y0+20),fill=(0,0,0)); d.text((x0+3,y0),f'{t:.2f}',fill=(255,255,0),font=f)
im.save(out,quality=88)
