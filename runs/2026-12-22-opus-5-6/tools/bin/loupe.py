# 動画のコマの一部を目盛りつきで拡大: loupe.py 出力 倍率 目盛り コマ:x0,y0,x1,y1 …（jpg の道を : のあとに足すと描画のほうを使う）
import sys; from PIL import Image, ImageDraw
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,z,g,*a=sys.argv[1:]; z=float(z); g=int(g); rows=[]
for s in a:
    n,b,*p=s.split(':'); b=tuple(map(int,b.split(',')))
    im=Image.open(S+(p[0] if p else 'f30h/%04d.jpg'%int(n))).convert('RGB').resize((1914,1076)).crop(b).resize((round((b[2]-b[0])*z),round((b[3]-b[1])*z)),Image.LANCZOS); d=ImageDraw.Draw(im)
    for x in range(-(-b[0]//g)*g,b[2],g): X=(x-b[0])*z; d.line((X,0,X,8),fill=(255,255,0)); d.text((X+2,0),str(x),fill=(255,255,0)); d.line((X,im.height-6,X,im.height),fill=(255,255,0))
    for y in range(-(-b[1]//g)*g,b[3],g): Y=(y-b[1])*z; d.line((0,Y,8,Y),fill=(0,255,255)); d.text((10,Y-6),str(y),fill=(0,255,255)); d.line((im.width-6,Y,im.width,Y),fill=(0,255,255))
    rows.append(im)
o=Image.new('RGB',(max(r.width for r in rows),sum(r.height+4 for r in rows))); y=0
for r in rows: o.paste(r,(0,y)); y+=r.height+4
o.save(S+out,quality=93); print(o.size)
