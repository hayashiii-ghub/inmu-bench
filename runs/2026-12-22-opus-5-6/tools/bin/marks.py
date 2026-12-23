# 目印の点を、動画と描画の両方に重ねる: marks.py 出力 倍率 コマ:描画jpg:x0,y0,x1,y1 …
import sys,json; from PIL import Image, ImageDraw
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,z,*a=sys.argv[1:]; z=float(z); MK=json.load(open(S+'shot/marks.json')); rows=[]
C={'edge':(255,255,0),'cheek':(0,255,255),'jaw':(0,255,0),'tip':(255,0,255),'alar':(255,0,255),'corner':(255,0,0),'mole':(255,255,255),'inner':(0,0,255),'innerF':(0,0,255),'outer':(0,0,255),'up':(255,128,0),'lo':(255,128,0),'bot':(255,128,0),'brow':(128,0,255)}
for s in a:
    n,p,b=s.split(':'); b=tuple(map(int,b.split(','))); r=[]
    for f in ('f30h/%04d.jpg'%int(n),p):
        im=Image.open(S+f).convert('RGB').resize((1914,1076)).crop(b).resize((round((b[2]-b[0])*z),round((b[3]-b[1])*z)),Image.LANCZOS); d=ImageDraw.Draw(im)
        for k,c in C.items():
            v=MK[n].get(k)
            if not v: continue
            for q in (v if isinstance(v[0],list) else [v]):
                if q is None: continue
                X,Y=(q[0]-b[0])*z,(q[1]-b[1])*z; d.ellipse((X-3,Y-3,X+3,Y+3),outline=c,width=2)
        r.append(im)
    w=Image.new('RGB',(r[0].width*2+6,r[0].height)); w.paste(r[0],(0,0)); w.paste(r[1],(r[0].width+6,0)); rows.append(w)
o=Image.new('RGB',(max(r.width for r in rows),sum(r.height+4 for r in rows))); y=0
for r in rows: o.paste(r,(0,y)); y+=r.height+4
o.save(S+out,quality=92); print(o.size)
