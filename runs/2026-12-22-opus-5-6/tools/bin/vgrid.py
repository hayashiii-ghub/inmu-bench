# 動画のコマだけを目盛りつきで横に並べる: vgrid.py 出力 倍率 コマ:x0,y0,x1,y1 …
import sys; from PIL import Image, ImageDraw
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; k=float(sys.argv[2]); T=[]
for a in sys.argv[3:]:
    n,b=a.split(':'); x0,y0,x1,y1=map(int,b.split(',')); im=Image.open(S+f'f30h/{int(n):04d}.jpg').convert('RGB').resize((1914,1076)).crop((x0,y0,x1,y1)); im=im.resize((int(im.width*k),int(im.height*k)),Image.LANCZOS); d=ImageDraw.Draw(im)
    for x in range(x0-x0%10+10,x1,10): d.line([((x-x0)*k,0),((x-x0)*k,im.height)],fill=(255,255,0) if x%50==0 else (110,110,60)); (x%50==0) and d.text(((x-x0)*k+2,2),str(x),fill=(255,255,0))
    for y in range(y0-y0%10+10,y1,10): d.line([(0,(y-y0)*k),(im.width,(y-y0)*k)],fill=(255,255,0) if y%50==0 else (110,110,60)); (y%50==0) and d.text((2,(y-y0)*k+2),str(y),fill=(255,255,0))
    T.append(im)
W=Image.new('RGB',(sum(t.width+6 for t in T),max(t.height for t in T))); x=0
for t in T: W.paste(t,(x,0)); x+=t.width+6
W.save(S+sys.argv[1],quality=90); print(W.size)
