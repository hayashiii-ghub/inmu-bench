# 目盛りつきの拡大: gridcrop.py 出力 画像:x0,y0,x1,y1 … 倍率 目盛り
import sys; from PIL import Image, ImageDraw
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,*a,z,g=sys.argv[1:]; z=float(z); g=int(g); L=[]
for s in a:
    p,b=s.split(':'); x0,y0,x1,y1=map(int,b.split(',')); im=Image.open(S+p).convert('RGB').resize((1914,1076)).crop((x0,y0,x1,y1)); im=im.resize((int(im.width*z),int(im.height*z)),Image.LANCZOS); d=ImageDraw.Draw(im)
    for x in range((x0//g+1)*g,x1,g): d.line([((x-x0)*z,0),((x-x0)*z,im.height)],fill=(255,255,0) if x%(2*g)==0 else (120,120,40),width=1); d.text(((x-x0)*z+2,1),str(x),fill=(255,255,0))
    for y in range((y0//g+1)*g,y1,g): d.line([(0,(y-y0)*z),(im.width,(y-y0)*z)],fill=(0,255,255) if y%(2*g)==0 else (40,120,120),width=1); d.text((1,(y-y0)*z+1),str(y),fill=(0,255,255))
    L.append(im)
W=max(i.width for i in L); H=sum(i.height+6 for i in L); o=Image.new('RGB',(W,H)); y=0
for i in L: o.paste(i,(0,y)); y+=i.height+6
o.save(S+out,quality=92); print(o.size)
