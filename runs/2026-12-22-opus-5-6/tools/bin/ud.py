# 上=描画 下=動画 で並べ、100画素ごとの目盛りを付ける: ud.py 出力 "画像名:コマ:x0,y0,x1,y1" …（縦に積む）
import sys; from PIL import Image, ImageDraw
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,*a=sys.argv[1:]; rows=[]
for s in a:
    f,n,b=s.split(':'); b=tuple(map(int,b.split(','))); k=1914/(b[2]-b[0]) if len(a)==1 else 1914/(b[2]-b[0])
    for p in (f'frames/{f}.jpg',f'f30h/{int(n):04d}.jpg'):
        im=Image.open(S+p).convert('RGB').crop(b).resize((1914,round((b[3]-b[1])*k)),Image.LANCZOS); d=ImageDraw.Draw(im)
        for x in range(-(-b[0]//100)*100,b[2],100): d.line([((x-b[0])*k,0),((x-b[0])*k,im.height)],fill=(255,255,0)); d.text(((x-b[0])*k+2,1),str(x),fill=(255,60,60))
        for y in range(-(-b[1]//100)*100,b[3],100): d.line([(0,(y-b[1])*k),(1914,(y-b[1])*k)],fill=(255,255,0)); d.text((2,(y-b[1])*k+1),str(y),fill=(255,60,60))
        rows.append(im)
o=Image.new('RGB',(1914,sum(r.height+4 for r in rows))); y=0
for r in rows: o.paste(r,(0,y)); y+=r.height+4
o.save(out,quality=92)
