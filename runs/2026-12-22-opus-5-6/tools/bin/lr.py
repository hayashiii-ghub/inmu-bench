# 左=描画 右=動画。lr.py 出力 "画像名:コマ:x0,y0,x1,y1" …（縦に積む、幅は片側950）
import sys; from PIL import Image, ImageDraw
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,*a=sys.argv[1:]; rows=[]
for s in a:
    f,n,b=s.split(':'); b=tuple(map(int,b.split(','))); k=950/(b[2]-b[0]); row=Image.new('RGB',(1904,round((b[3]-b[1])*k)))
    for i,p in enumerate((f'frames/{f}.jpg',f'f30h/{int(n):04d}.jpg')):
        im=Image.open(S+p).convert('RGB').crop(b).resize((950,row.height),Image.LANCZOS); d=ImageDraw.Draw(im)
        for x in range(-(-b[0]//50)*50,b[2],50): d.line([((x-b[0])*k,0),((x-b[0])*k,10 if x%100 else 18)],fill=(255,255,0)); d.text(((x-b[0])*k+2,1),str(x),fill=(255,60,60))
        for y in range(-(-b[1]//50)*50,b[3],50): d.line([(0,(y-b[1])*k),(10 if y%100 else 18,(y-b[1])*k)],fill=(255,255,0)); d.text((2,(y-b[1])*k+1),str(y),fill=(255,60,60))
        row.paste(im,(i*954,0))
    rows.append(row)
o=Image.new('RGB',(1904,sum(r.height+4 for r in rows))); y=0
for r in rows: o.paste(r,(0,y)); y+=r.height+4
o.save(S+out,quality=92)
