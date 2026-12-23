# 動画のコマを切り出し、目盛り(1914x1076の画素)を付けて拡大する: rule.py 出力 コマ:x0,y0,x1,y1 … 幅 目盛り
import sys; from PIL import Image, ImageDraw, ImageFont
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,*spec,W,step=sys.argv[1:]; W=int(W); step=int(step); ims=[]
for s in spec:
    n,b=s.split(':'); x0,y0,x1,y1=map(int,b.split(',')); src=(S+'f30h/%04d.jpg'%int(n)) if not n.startswith('/') else n
    im=Image.open(src).convert('RGB').crop((x0,y0,x1,y1)); k=W/(x1-x0); im=im.resize((W,round((y1-y0)*k)),Image.LANCZOS); d=ImageDraw.Draw(im,'RGBA')
    for x in range((x0+step-1)//step*step,x1,step): d.line([((x-x0)*k,0),((x-x0)*k,im.height)],fill=(255,255,0,110 if x%(step*5) else 200)); d.text(((x-x0)*k+2,1),str(x),fill=(255,255,0,255))
    for y in range((y0+step-1)//step*step,y1,step): d.line([(0,(y-y0)*k),(W,(y-y0)*k)],fill=(0,255,255,110 if y%(step*5) else 200)); d.text((1,(y-y0)*k+1),str(y),fill=(0,255,255,255))
    d.text((40,16),n,fill=(255,0,0,255)); ims.append(im)
H=sum(i.height for i in ims); o=Image.new('RGB',(W,H)); y=0
for i in ims: o.paste(i,(0,y)); y+=i.height
o.save(S+out,quality=92); print(o.size)
