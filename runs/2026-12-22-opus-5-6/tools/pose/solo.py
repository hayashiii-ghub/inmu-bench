# ソロの拡大図: solo.py out who cols cellw half t...  検出した関節を番号つきで重ね、100pxごとに目盛りを引く
import sys,json
from PIL import Image,ImageDraw,ImageFont
out,cx0,cols,cw,half=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); ts=sys.argv[6:]
D={json.loads(l)['n']:json.loads(l)['p'] for l in open('all.jsonl')}
R={}
for l in open('rot.jsonl'):
    j=json.loads(l); R[j['n']]=j['p']
E=[('ls','rs'),('ls','lel'),('lel','lw'),('rs','rel'),('rel','rw'),('ls','lh'),('rs','rh'),('lh','rh'),('lh','lk'),('lk','la'),('rh','rk'),('rk','ra'),('nose','ls'),('nose','rs')]
F=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',13); sheet=Image.new('RGB',(cols*cw,-(-len(ts)//cols)*cw))
for i,a in enumerate(ts):
    t,cx,cy=a.split(','); t,cx,cy=float(t),float(cx),float(cy); n=round(t*30)+1; s=cw/(2*half)
    im=Image.open(f'../f30/{n:04d}.jpg').convert('RGB').transform((cw,cw),Image.AFFINE,(1/s,0,cx-half,0,1/s,cy-half),Image.BICUBIC); d=ImageDraw.Draw(im)
    X=lambda p:((p[0]-cx+half)*s,(p[1]-cy+half)*s)
    for g in range(0,1300,100):
        x,_=X((g,0)); _,y=X((0,g))
        if 0<x<cw: d.line([x,0,x,cw],fill='#00000040'); d.text((x+2,cw-15),str(g),fill='yellow',font=F)
        if 0<y<cw: d.line([0,y,cw,y],fill='#00000040'); d.text((2,y),str(g),fill='yellow',font=F)
    best=None
    for src,c in ((D,'cyan'),(R,'lime')):
        for p in src.get(n,[]):
            q=p['d2'] if 'd2' in p else p
            if src is R: q={k:[1280-v[0],720-v[1],v[2]] for k,v in q.items()}
            k=[v for v in q.values() if v[2]>.3]
            if len(k)<6: continue
            mx=sum(v[0] for v in k)/len(k); my=sum(v[1] for v in k)/len(k)
            if abs(mx-cx)<90 and abs(my-cy)<130 and cx0=='on':
                for a1,b1 in E:
                    if a1 in q and b1 in q and q[a1][2]>.2 and q[b1][2]>.2: d.line([*X(q[a1]),*X(q[b1])],fill=c if a1[0]!='r' else ('orange' if src is D else 'magenta'),width=2)
                print(n,'%.2f'%t,c,{k:(round(v[0]),round(v[1])) for k,v in q.items() if v[2]>.25})
    d.rectangle([0,0,118,16],fill='black'); d.text((3,1),f'{t:.2f} b{(t-4.189)*133/60:.2f}',fill='yellow',font=F); sheet.paste(im,((i%cols)*cw,(i//cols)*cw))
sheet.save(out,quality=90)
