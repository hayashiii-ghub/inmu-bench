# 動画(上)と描画(下)を、時刻ごとに切り出して並べる: pair2.py 出力 セル幅 "秒:x0,y0,x1,y1" …
import sys; from PIL import Image
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,w,*P=sys.argv[1:]; w=int(w); L=[]; H=0
for p in P:
    t,b=p.split(':'); b=tuple(int(v) for v in b.split(',')); n=round(float(t)*30)+1; h=round(w*(b[3]-b[1])/(b[2]-b[0])); H=max(H,h)
    L.append([Image.open(S+q).convert('RGB').resize((1914,1076)).crop(b).resize((w,h),Image.LANCZOS) for q in (f'f30h/{n:04d}.jpg',f'frames/full_a_{t}.jpg')])
o=Image.new('RGB',(len(L)*(w+4),2*(H+4)))
for i,(a,c) in enumerate(L): o.paste(a,(i*(w+4),0)); o.paste(c,(i*(w+4),H+4))
o.save(S+out,quality=93); print(o.size)
