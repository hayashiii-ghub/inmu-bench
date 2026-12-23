"""動画だけを拡大し、10画素ごとの目盛りを付ける: vid.py 出力 幅 列数 "コマ:中心u,v,半幅" …"""
import sys; from PIL import Image, ImageDraw
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,w,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); it=sys.argv[4:]; rows=-(-len(it)//cols); o=Image.new('RGB',(cols*(w+4),rows*(w+4)))
for i,q in enumerate(it):
    f,c=q.split(':'); u,v,r=map(float,c.split(',')); x0,y0=round(u-r),round(v-r); k=w/(2*r); im=(Image.open(S+(f'f30h/{int(f):04d}.jpg' if f.isdigit() else f'frames/{f}.jpg')).convert('RGB').crop((x0,y0,round(u+r),round(v+r))).resize((w,w),Image.LANCZOS)); d=ImageDraw.Draw(im)
    for x in range(-(-x0//10)*10,int(x0+2*r),10): d.line([((x-x0)*k,0),((x-x0)*k,14 if x%50==0 else 5)],fill=(255,255,0)); x%50==0 and d.text(((x-x0)*k+2,2),str(x),fill=(255,80,80))
    for y in range(-(-y0//10)*10,int(y0+2*r),10): d.line([(0,(y-y0)*k),(14 if y%50==0 else 5,(y-y0)*k)],fill=(255,255,0)); y%50==0 and d.text((2,(y-y0)*k+1),str(y),fill=(255,80,80))
    d.text((w-90,2),f,fill=(80,255,80)); o.paste(im,((i%cols)*(w+4),(i//cols)*(w+4)))
o.save(S+out,quality=93); print(o.size)
