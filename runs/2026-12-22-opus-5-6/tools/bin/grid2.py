# 動画(左)と描画(右)の同じ範囲を拡大し、目盛りを重ねる: grid2.py 出力 倍率 目盛りpx 秒:x0,y0,x1,y1 [a|b]
import sys; from PIL import Image, ImageDraw
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,k,g,p=sys.argv[1:5]; v=sys.argv[5] if len(sys.argv)>5 else 'a'; k=float(k); g=int(g); t,b=p.split(':'); b=tuple(int(q) for q in b.split(',')); n=round(float(t)*30)+1
w,h=round((b[2]-b[0])*k),round((b[3]-b[1])*k); o=Image.new('RGB',(2*w+6,h))
for i,q in enumerate((f'f30h/{n:04d}.jpg',f'frames/full_{v}_{t}.jpg')):
    m=Image.open(S+q).convert('RGB').resize((1914,1076)).crop(b).resize((w,h),Image.LANCZOS); d=ImageDraw.Draw(m)
    for x in range((b[0]//g+1)*g,b[2],g): d.line([((x-b[0])*k,0),((x-b[0])*k,h)],fill=(255,255,0) if x%(g*5)==0 else (90,200,90),width=1); x%(g*2)==0 and d.text(((x-b[0])*k+1,0),str(x),fill=(255,255,0))
    for y in range((b[1]//g+1)*g,b[3],g): d.line([(0,(y-b[1])*k),(w,(y-b[1])*k)],fill=(255,255,0) if y%(g*5)==0 else (90,200,90),width=1); y%(g*2)==0 and d.text((0,(y-b[1])*k),str(y),fill=(255,255,0))
    o.paste(m,(i*(w+6),0))
o.save(S+out,quality=93); print(o.size)
