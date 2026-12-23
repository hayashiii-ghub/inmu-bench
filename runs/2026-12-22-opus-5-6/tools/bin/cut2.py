# 動画と描画を同じ範囲で交互に並べる: cut2.py 出力 x0,x1 秒…
import sys; from PIL import Image, ImageDraw
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,r,*T=sys.argv[1:]; x0,x1=map(int,r.split(',')); L=[]
for t in T:
    n=round(float(t)*30)+1
    for p in ('f30h/%04d.jpg'%n,'frames/full_a_%s.jpg'%t):
        im=Image.open(S+p).convert('RGB').resize((1914,1076)).crop((x0,0,x1,1076)); z=470/(x1-x0); im=im.resize((470,int(1076*z)),Image.LANCZOS); d=ImageDraw.Draw(im)
        for x in range(x0//100*100+100,x1,100): d.line([((x-x0)*z,0),((x-x0)*z,im.height)],fill=(150,150,50))
        for y in range(0,1076,100): d.line([(0,y*z),(470,y*z)],fill=(0,200,200))
        d.text((4,4),t,fill=(255,0,0)); L.append(im)
h=L[0].height+4; o=Image.new('RGB',(4*474,(len(L)+3)//4*h))
for i,im in enumerate(L): o.paste(im,((i%4)*474,(i//4)*h))
o.save(S+out,quality=92); print(o.size)
