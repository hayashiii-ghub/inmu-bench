# ソロの当てはめ結果を拡大図に重ねる: ovs.py fit.json out cols cellw half
import sys,json
from PIL import Image,ImageDraw,ImageFont
fit,out,cols,cw,half=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); D=json.load(open(fit)); s=cw/(2*half)
B=[('ls','rs','w'),('lh','rh','w'),('ls','lh','w'),('rs','rh','w'),('ls','lel','#30ff60'),('lel','lw','#30ff60'),('rs','rel','#ff50c0'),('rel','rw','#ff50c0'),('lh','lk','#30ff60'),('lk','la','#30ff60'),('la','lt','#30ff60'),('rh','rk','#ff50c0'),('rk','ra','#ff50c0'),('ra','rt','#ff50c0'),('nose','le','yellow'),('nose','re','yellow'),('le','lea','yellow'),('re','rea','yellow')]
F=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',13); sh=Image.new('RGB',(cols*cw,-(-len(D)//cols)*cw))
for i,q in enumerate(D):
    J=q['J']; cx=(J['lh'][0]+J['rh'][0]+J['ls'][0]+J['rs'][0])/4; cy=(J['lh'][1]+J['rh'][1])/2
    im=Image.open(f"../f30/{round(q['t']*30)+1:04d}.jpg").convert('RGB').transform((cw,cw),Image.AFFINE,(1/s,0,cx-half,0,1/s,cy-half),Image.BICUBIC); d=ImageDraw.Draw(im); X=lambda p:((p[0]-cx+half)*s,(p[1]-cy+half)*s)
    for a,b,c in B: d.line([*X(J[a]),*X(J[b])],fill='white' if c=='w' else c,width=3)
    d.rectangle([0,0,104,15],fill='black'); d.text((2,0),f"{q['t']:.2f} b{q['b']:.2f}",fill='yellow',font=F); sh.paste(im,((i%cols)*cw,(i//cols)*cw))
sh.save(out,quality=88)
